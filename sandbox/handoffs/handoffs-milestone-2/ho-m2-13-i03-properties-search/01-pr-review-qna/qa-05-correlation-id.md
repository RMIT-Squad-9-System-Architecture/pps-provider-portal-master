---
id: HO-M2-13
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I03
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-05 - RC-03 của Catalogue#4: correlationId ngẫu nhiên có sai không?

> [!abstract] TL;DR
> `correlationId` là mã để ghép câu trả lời với câu hỏi. Tin của Catalogue là tin báo một chiều, không ai chờ trả lời, và mã vẫn giữ nguyên khi gửi lại. Kiểm kỹ thì **không thấy sai specs**. Góp ý trên PR đổi thành nhờ làm rõ câu trong Kafka catalog.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-04-one-scheduler-thread|QA-04]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-06-one-bad-discount-breaks-search|QA-06]]

**PR:** [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/05-pps-catalogue-service-pr-4|RC-03]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-05-correlation-id.excalidraw]]

## 2. Các mã trên một tin

Mỗi tin Kafka giống một lá thư, có vài mã ghi ngoài phong bì:

| Mã | Ý nghĩa | Tin phòng Lotus đổi giá |
|---|---|---|
| `messageId` | Mã của lá thư | Ngẫu nhiên |
| `aggregateId` | Thư nói về **cái gì** | ID của phòng Lotus |
| `correlationId` | Thư thuộc **cuộc trao đổi nào** | Ngẫu nhiên, đây là chỗ RC-03 nhắc tới |

Tin hỏi đáp rất cần `correlationId`: sai mã là không biết trả lời cho câu hỏi nào. Tin báo một chiều thì không có gì để ghép.

## 3. RC-03 nói gì, và vì sao yếu?

Kafka catalog ghi: *"Event dùng ID nghiệp vụ ổn định làm correlation"*. Bản nháp hiểu câu này là phải dùng một ID cố định của phòng. Kiểm lại thì không đúng như vậy:

| Kiểm | Kết quả |
|---|---|
| "Ổn định" nghĩa là gì? | Catalog giải thích ở `BookingStatusChanged`: mã **giữ nguyên khi gửi lại** |
| Code có giữ nguyên không? | Có. [`CatalogueEvents:97`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/CatalogueEvents.java#L97) tạo mã một lần, lưu cùng tin vào bảng chờ; gửi lại vẫn là tin đó |
| Có bắt buộc trùng ID phòng không? | Không. Ví dụ JSON của D06 có `correlationId` **khác** `aggregateId` |
| Contract với CP ghi gì? | Tin một chiều dùng "ID của sự kiện", không phải ID của phòng |
| Muốn tra log theo phòng thì sao? | Đã có `aggregateId` là ID phòng, và cũng là khóa của tin |
| Service khác làm thế nào? | Account (đã merge) và Booking cũng tạo mã ngẫu nhiên như vậy |

## 4. Kết luận

- Không có lỗi, không cần sửa code.
- Đã đăng thành [I03-RC08](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5060299083): không yêu cầu sửa code, chỉ nhờ bổ sung một câu làm rõ vào Kafka catalog.
- RC-03 của Booking#5 có cùng nội dung: đề xuất bỏ, chờ Luong Chi Bach quyết.

## 🔗 Liên kết kiến thức
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog (D06), mục 2 Envelope]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/05-pps-catalogue-service-pr-4|Comment Catalogue#4, RC-03]]
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-pr-review/03-pps-booking-service-pr-5|Comment Booking#5, RC-03]]
