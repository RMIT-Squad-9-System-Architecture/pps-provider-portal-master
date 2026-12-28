---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-05 Thiếu key PayPal]
created: 2026-12-28
updated: 2026-12-28
---
# 💬 QA-05 - RC-05: server thiếu key PayPal thì sửa thế nào?

> [!abstract] TL;DR
> Trước đây thiếu key thì Booking dùng PayPal giả và báo "đã hoàn tiền" dù không trả đồng nào. Giờ khoản hoàn **nằm chờ**, có key thì tự hoàn. Đây là comment 🔴 duy nhất.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 Đọc code hoàn tiền từ đầu tới cuối]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-06-rc-01-wrong-key|QA-06 RC-01: key sai]]

**PR:** [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7), commit `d0fb779` · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Chuyện gì xảy ra

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-05-missing-key.excalidraw.png]]

*Trước và sau khi sửa. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-05-missing-key.excalidraw|mở bản Excalidraw]]*

Chị Lan bị hủy đơn khi server chưa có key. Bản cũ báo "đã hoàn tiền" và **đóng khoản**, nên sau này thêm key chị Lan cũng không nhận được tiền.

## 2. Sửa trong code

**Sửa 1: không có key thì từ chối gửi, không giả vờ thành công.** [`PayPalConfig.java`, dòng 20-27](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/PayPalConfig.java#L20-L27):

```java
if (clientId.isBlank() || clientSecret.isBlank()) {
	log.error("... is not set: refunds wait until both are set");
	return refund -> { throw new NoKeysException(); };   // trước đây: trả về PayPal giả
}
```

**Sửa 2: hiểu lỗi này là "chưa gửi gì".** [`PayPalGateway.java`, dòng 64-65](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/PayPalGateway.java#L64-L65) trả `NotSent`, và [`EscrowService.java`, dòng 80](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/service/EscrowService.java#L80) không đổi gì trong database. Khoản vẫn là `REQUESTED`, giây sau thử lại.

**Sửa 3: chuyển PayPal giả sang thư mục test** (`SimulatedPayPalClient`), để server không thể dùng nhầm.

**Sửa 4: booking mẫu mới không giữ tiền.** [`BookingSeeder.java`, dòng 111](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/worker/BookingSeeder.java#L111). Không ai trả tiền cho booking mẫu nên không có gì để hoàn.

## 3. Test nào chứng minh

[`BookingFlowTests.java`, dòng 273](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/test/java/com/roomscanner/pps/booking/BookingFlowTests.java#L273): thiếu key thì khoản vẫn `REQUESTED`, có key lại thì thành `REFUNDED`.

## 4. Còn cần để ý

- Thiếu key thì **lễ tân chỉ thấy "Đang hoàn tiền"**, không biết lý do. Người deploy phải xem log lúc khởi động.
- **Booking mẫu cũ trên server chưa được đổi.** Trình nạp dữ liệu mẫu bỏ qua booking đã có, nên các booking mẫu 2, 5, 8, 11, 14 đã nạp từ trước vẫn ở dạng giữ tiền với mã thanh toán giả. Sau khi có key, hủy một trong số này thì PayPal không tìm thấy giao dịch và màn hình báo "Hoàn tiền thất bại". Không ai mất tiền, nhưng dễ gặp lúc demo. Đã ghi nháp thành RC-06.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 Đọc code hoàn tiền từ đầu tới cuối]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a: khi PayPal lỗi]]
