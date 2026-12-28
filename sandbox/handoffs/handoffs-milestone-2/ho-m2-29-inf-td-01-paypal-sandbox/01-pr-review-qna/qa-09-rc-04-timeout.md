---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-09 Chờ PayPal quá lâu]
created: 2026-12-28
updated: 2026-12-28
---
# 💬 QA-09 - RC-04: chờ PayPal quá lâu thì sửa thế nào?

> [!abstract] TL;DR
> Mỗi lần gọi PayPal giờ chờ tối đa **5 giây** thay vì 10. Kết nối database bị giữ tối đa khoảng 14 giây thay vì 24. Kết nối vẫn bị giữ trong lúc chờ, chỉ ngắn hơn.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-08-rc-03-already-refunded|QA-08 RC-03: đã hoàn tay]]

**PR:** [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7), commit `d0fb779` · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Chuyện gì xảy ra

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-09-timeout.excalidraw.png]]

*Trước và sau khi sửa. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-09-timeout.excalidraw|mở bản Excalidraw]]*

Mỗi máy chỉ có 5 kết nối cho mỗi shard. Hoàn tiền giữ một kết nối suốt lúc chờ PayPal, nên PayPal chậm thì người đang đặt phòng cũng có thể bị chậm.

## 2. Sửa trong code

[`HttpPayPalClient.java`, dòng 40](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClient.java#L40):

```java
factory.setReadTimeout(Duration.ofSeconds(5));   // trước đây là 10
```

| | Trước | Sau |
|---|---|---|
| Một lần gọi (2 giây kết nối + chờ trả lời) | 12 giây | 7 giây |
| Hai lần gọi (xin vé, rồi hoàn tiền) | 24 giây | 14 giây |

Phần lớn thời gian Booking đã có vé, nên chỉ cần một lần gọi.

**Hết giờ chờ có làm mất tiền không?** Không. Khoản chuyển sang `UNKNOWN`, một phút sau hỏi lại với cùng mã. Nếu PayPal đã trả rồi thì nó trả lại đúng kết quả cũ.

## 3. Vì sao vẫn giữ kết nối trong lúc chờ

Khóa ở [`EscrowRepository.java`, dòng 62](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/repository/EscrowRepository.java#L62) giúp hai máy không cùng gửi một khoản. Bỏ khóa trước khi gọi PayPal thì phải thêm trạng thái "đang gửi" và cách xử lý khi máy chết giữa chừng. Với lượng hoàn tiền của dự án thì chưa đáng.

## 4. Còn cần để ý

- Không có test riêng cho con số 5 giây.
- [[technical-documents/c4/01-context-provider-portal|C4 01]] vẫn ghi 10 giây cho PayPal, còn R13a, C4 04 và code là 5 giây. Cần sửa C4 01.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 Đọc code hoàn tiền từ đầu tới cuối]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a: khi PayPal lỗi]]
