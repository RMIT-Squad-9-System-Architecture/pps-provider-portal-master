---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-07 Cầu dao PayPal]
created: 2026-12-28
updated: 2026-12-28
---
# 💬 QA-07 - RC-02: cầu dao đếm nhầm thì sửa thế nào?

> [!abstract] TL;DR
> Cầu dao chỉ nên ngắt khi PayPal **hỏng**. Trước đây "đang xử lý" cũng bị đếm là hỏng, làm khách khác bị chậm 30 giây. Giờ các trường hợp đó có tên riêng và không bị đếm.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-06-rc-01-wrong-key|QA-06 RC-01: key sai]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-08-rc-03-already-refunded|QA-08 RC-03: đã hoàn tay]]

**PR:** [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7), commit `d0fb779` · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Cầu dao là gì

Giống cầu dao điện trong nhà. PayPal hỏng liên tục thì Booking tạm ngừng gọi, để khỏi mất thời gian chờ vô ích. Ở đây là 5 trên 10 lần gọi gần nhất bị hỏng thì ngắt 30 giây, sau đó cho 2 lần gọi thử.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-07-breaker.excalidraw.png]]

*Trước và sau khi sửa. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-07-breaker.excalidraw|mở bản Excalidraw]]*

## 2. Sửa trong code

**Sửa 1: đặt tên riêng cho "chưa có kết quả".** [`PayPalClient.java`, dòng 25](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/PayPalClient.java#L25). Các trường hợp `PENDING`, `401`, `409` đều ném lỗi này.

**Sửa 2: bảo cầu dao bỏ qua nó.** [`PayPalGateway.java`, dòng 48](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/PayPalGateway.java#L48):

```java
.ignoreExceptions(DeclinedException.class, NoResultYetException.class, NoKeysException.class)
```

| Trường hợp | PayPal có hỏng không | Có đếm không |
|---|---|---|
| `PENDING`, `409` | Không, đang xử lý | Không |
| `401` | Không, chỉ là vé hoặc key | Không |
| Bị từ chối | Không, đã trả lời rõ | Không |
| `429`, `5xx`, hết giờ chờ | Có | **Có** |

Cách đếm này khớp Rationale R13a.

## 3. Test nào chứng minh

- [`PayPalGatewayTests.java`, dòng 44](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/test/java/com/roomscanner/pps/booking/client/paypal/PayPalGatewayTests.java#L44): nhiều khoản đang chờ, cầu dao vẫn không ngắt.
- [`PayPalGatewayTests.java`, dòng 20](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/test/java/com/roomscanner/pps/booking/client/paypal/PayPalGatewayTests.java#L20): PayPal hỏng thật thì vẫn ngắt.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 Đọc code hoàn tiền từ đầu tới cuối]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a: khi PayPal lỗi]]
