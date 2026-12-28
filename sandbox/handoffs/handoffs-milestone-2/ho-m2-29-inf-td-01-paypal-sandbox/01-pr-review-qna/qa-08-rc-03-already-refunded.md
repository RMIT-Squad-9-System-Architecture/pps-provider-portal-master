---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-08 Đã hoàn tay]
created: 2026-12-28
updated: 2026-12-28
---
# 💬 QA-08 - RC-03: tiền đã hoàn tay từ trước thì sửa thế nào?

> [!abstract] TL;DR
> Có người đã hoàn tay trên PayPal thì PayPal báo `CAPTURE_FULLY_REFUNDED`. Trước đây Booking hiểu là thất bại; giờ hiểu là **đã xong**, vì khách đã có tiền.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-07-rc-02-circuit-breaker|QA-07 RC-02: cầu dao]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-09-rc-04-timeout|QA-09 RC-04: chờ quá lâu]]

**PR:** [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7), commit `d0fb779` · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Chuyện gì xảy ra

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-08-already-refunded.excalidraw.png]]

*Trước và sau khi sửa. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-08-already-refunded.excalidraw|mở bản Excalidraw]]*

## 2. Sửa trong code

Lỗi 422 có nhiều nguyên nhân, nên code đọc thêm mã lỗi trong nội dung trả về. [`HttpPayPalClient.java`, dòng 63-70](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClient.java#L63-L70):

```java
if ("CAPTURE_FULLY_REFUNDED".equals(detail(error, "issue"))) {
	return refund.captureReference();                  // khách đã có tiền: coi là xong
}
throw new DeclinedException(reason(ex, error));        // nguyên nhân khác: vẫn là bị từ chối
```

Câu trả lời này không kèm mã hoàn tiền, nên Booking lưu **mã giao dịch gốc**. Muốn tra thì mở giao dịch đó trên PayPal.

## 3. Test nào chứng minh

- [`HttpPayPalClientTests.java`, dòng 92](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/test/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClientTests.java#L92): đã hoàn hết thì coi là xong.
- [`HttpPayPalClientTests.java`, dòng 83](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/test/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClientTests.java#L83): quá hạn hoàn tiền thì vẫn báo thất bại kèm lý do.

## 4. Còn cần để ý

Chỉ áp dụng khi giao dịch đã hoàn **hết**. Nếu mới hoàn tay một phần rồi Booking xin hoàn đủ, PayPal trả lỗi khác và đơn vẫn báo thất bại; lễ tân phải xử lý tay.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 Đọc code hoàn tiền từ đầu tới cuối]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a: khi PayPal lỗi]]
