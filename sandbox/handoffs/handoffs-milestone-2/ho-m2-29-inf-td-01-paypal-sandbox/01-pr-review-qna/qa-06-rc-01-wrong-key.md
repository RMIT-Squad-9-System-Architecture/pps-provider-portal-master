---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-06 Key PayPal sai]
created: 2026-12-28
updated: 2026-12-28
---
# 💬 QA-06 - RC-01: key PayPal sai thì sửa thế nào?

> [!abstract] TL;DR
> Log giờ ghi thẳng "PayPal rejects the keys", thay vì "No answer of PayPal" dễ tưởng là lỗi mạng. Khoản hoàn vẫn chờ, sửa key xong thì tự trả.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-05-rc-05-missing-key|QA-05 RC-05: thiếu key]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-07-rc-02-circuit-breaker|QA-07 RC-02: cầu dao]]

**PR:** [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7), commit `d0fb779` · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

Câu chuyện đầy đủ của lỗi này ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key|QA-02]].

## 1. Chuyện gì xảy ra

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-06-wrong-key.excalidraw.png]]

*Trước và sau khi sửa. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-06-wrong-key.excalidraw|mở bản Excalidraw]]*

## 2. Sửa trong code

Việc xin vé được tách thành hàm riêng, và bắt đúng lỗi 401 của bước này. [`HttpPayPalClient.java`, dòng 101-118](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClient.java#L101-L118):

```java
catch (HttpClientErrorException.Unauthorized ex) {
	log.error("PayPal rejects the keys: check PAYPAL_CLIENT_ID and PAYPAL_CLIENT_SECRET. ...");
	throw new NoResultYetException("PayPal rejects the keys");   // khoản hoàn vẫn được giữ lại
}
```

**Có hai loại 401, xử lý khác nhau:**

| 401 xảy ra khi | Nghĩa là | Booking làm gì |
|---|---|---|
| Xin vé | Key sai | Ghi log lỗi, chờ người sửa key |
| Hoàn tiền | Vé hết hạn hoặc bị hủy | Bỏ vé cũ, lần sau xin vé mới. Xem [`HttpPayPalClient.java`, dòng 72-74](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClient.java#L72-L74) |

## 3. Test nào chứng minh

[`HttpPayPalClientTests.java`, dòng 135](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/test/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClientTests.java#L135): key sai thì không gửi lệnh hoàn nào; key đúng lại thì hoàn được.

## 4. Còn cần để ý

Booking **vẫn không thử key lúc khởi động**. Dòng `Refunds go to ...` chỉ cho biết là *có* key, không cho biết key *đúng*. Vì vậy phải thử key trước khi đưa lên server, theo [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets|Cấu hình và secret]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 Đọc code hoàn tiền từ đầu tới cuối]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a: khi PayPal lỗi]]
