---
id: HO-M2-13
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I03
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-04 - RC-02 của Catalogue#4: các việc chạy nền dùng chung một luồng là sao?

> [!abstract] TL;DR
> Catalogue có 5 việc tự chạy ngầm nhưng chỉ có **một luồng** để làm, nên việc này chậm thì việc kia phải chờ. Không mất dữ liệu, chỉ **trễ**. Sửa bằng vài dòng cấu hình. Đây là góp ý, không chặn merge.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-03-pg-trgm-machine-6|QA-03]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-05-correlation-id|QA-05]]

**PR:** [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/05-pps-catalogue-service-pr-4|RC-02]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-04-one-scheduler-thread.excalidraw]]

## 2. "Luồng" là gì?

Luồng (thread) giống **một nhân viên**: mỗi lúc chỉ làm được một việc. Spring mặc định chỉ thuê **một** nhân viên cho tất cả việc có gắn `@Scheduled`. Muốn thêm người thì phải khai báo trong cấu hình, và Catalogue chưa khai báo.

Việc của người dùng bấm trên web **không** bị ảnh hưởng, vì có nhóm luồng riêng.

## 3. Năm việc đang chung một người

| Việc | File | Bao lâu một lần |
|---|---|---|
| Gửi tin đang chờ lên Kafka | [`OutboxRelay:41`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/OutboxRelay.java#L41) | Nghỉ 1 giây rồi chạy tiếp |
| Cập nhật các phòng khi gói giảm giá đổi | [`DiscountApplier:46`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/DiscountApplier.java#L46) | Nghỉ 1 giây rồi chạy tiếp |
| Quét phòng còn dùng gói đã hủy | [`DiscountApplier:97`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/DiscountApplier.java#L97) | 10 phút |
| Dọn tin đã gửi | [`OutboxRelay:77`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/OutboxRelay.java#L77) | 1 giờ |
| Dọn thay đổi giảm giá đã làm xong | [`DiscountApplier:60`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/DiscountApplier.java#L60) | 1 giờ |

## 4. Chuyện gì có thể xảy ra?

| Tình huống | Hậu quả |
|---|---|
| Lễ tân sửa một gói đang gán cho rất nhiều phòng | Catalogue cập nhật từng phòng. Trong lúc đó **không tin nào được gửi**, nên Search và Booking nhận trễ thông tin của **mọi** phòng, kể cả phòng không giảm giá |
| Kafka chậm hoặc hỏng | Mỗi tin có thể chờ tới 10 giây. Việc cập nhật và gỡ giảm giá phải chờ theo |

Tình huống đầu đáng để ý hơn. Ở tình huống sau, dù cập nhật kịp thì tin cũng chưa gửi được, vì Kafka đang chậm.

**Không mất dữ liệu:** việc chưa làm vẫn nằm trong database, tới lượt sẽ được làm.

## 5. Cách sửa

Thêm vào [`application.yaml`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/resources/application.yaml), dưới `spring:`

```yaml
  task:
    scheduling:
      pool:
        # The outbox, the discount changes and the clean-up do not wait for each other
        size: 3
```

| Service | Số việc chạy nền | Số luồng |
|---|---|---|
| Account | 9 | 9 |
| Booking | 7 | 4 |
| Rating | 5 | 3 |
| Event Notification | 3 | 2 |
| **Catalogue** | **5** | **chưa đặt, là 1** |
| Search | 2 | chưa đặt, là 1 |

Đề xuất 3 vì có ba nhóm việc: gửi tin, cập nhật giảm giá, quét và dọn dẹp.

**Chạy cùng lúc có giẫm chân nhau không?** Không thấy rủi ro khi đọc code: việc gửi tin và việc cập nhật giảm giá có khóa riêng, và mỗi phòng được khóa khi sửa.

> [!note] Mức độ kiểm chứng
> Rút ra từ việc đọc code `173d75c` và cấu hình. Chưa đo thời gian thật, nên chưa biết bao nhiêu phòng thì bắt đầu trễ rõ.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/05-pps-catalogue-service-pr-4|Comment Catalogue#4, RC-02]]
- [[technical-documents/c4/10-component-catalogue-service|C4 Component Catalogue (D20): Outbox Relay, Catalogue Scheduler]]
