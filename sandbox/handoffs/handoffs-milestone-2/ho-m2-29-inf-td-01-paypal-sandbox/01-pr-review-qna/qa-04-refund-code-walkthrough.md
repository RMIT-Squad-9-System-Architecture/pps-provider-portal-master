---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-04 Đọc code hoàn tiền]
created: 2026-12-28
updated: 2026-12-28
---
# 💬 QA-04 - Đọc code hoàn tiền PayPal từ đầu tới cuối

> [!abstract] TL;DR
> Lễ tân hủy đơn thì Booking chỉ **ghi lại khoản cần trả**. Một tác vụ chạy ngầm lấy khoản đó ra, gọi PayPal, rồi dịch câu trả lời thành trạng thái. Cách chia này giúp lễ tân vẫn hủy được đơn khi PayPal hỏng, và khách không nhận tiền hai lần.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow|QA-03]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-05-rc-05-missing-key|QA-05 RC-05: thiếu key]]

**PR:** [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7), commit `d0fb779` · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

Ví dụ dùng suốt các note: **chị Lan** trả 243 USD qua PayPal, sau đó đơn bị hủy.

## 1. Cả luồng trong một hình

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-1-refund-flow.excalidraw.png]]

*Một lần hoàn tiền thành công. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-1-refund-flow.excalidraw|mở bản Excalidraw]]*

| File | Lo việc gì |
|---|---|
| `BookingCancellation` | Hủy đơn, trả phòng trống, ghi khoản cần hoàn |
| `EscrowRepository` | Đọc và ghi khoản hoàn trong database |
| `BookingScheduler` | Đồng hồ: gọi `EscrowService` theo giờ |
| `EscrowService` | Lấy khoản ra làm, lưu kết quả |
| `PayPalGateway` | Cầu dao, và dịch lỗi thành 4 kết quả |
| `HttpPayPalClient` | Nói chuyện với PayPal |
| `PayPalConfig` | Lúc khởi động: có key hay không |

## 2. Đọc code từng bước

### Bước 1: hủy đơn và ghi khoản cần trả

[`BookingCancellation.java`, dòng 42](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/service/BookingCancellation.java#L42) gọi [`EscrowRepository.java`, dòng 20-44](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/repository/EscrowRepository.java#L20-L44).

- Đơn chuyển từ `HELD` (đang giữ tiền) sang `REFUND_PENDING`.
- Bảng `payment_operation` thêm một dòng `REQUESTED`, kèm mã riêng dạng `<mã booking>-ESCROW_REFUND-1`.

Hai việc nằm chung một transaction với việc hủy đơn: hoặc cả hai được ghi, hoặc không gì được ghi. Lúc này Booking **chưa gọi PayPal**.

### Bước 2: tác vụ ngầm lấy khoản ra làm

[`BookingScheduler.java`, dòng 18-24](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/worker/BookingScheduler.java#L18-L24) chạy hai việc: mỗi giây làm các khoản mới (`REQUESTED`), mỗi phút hỏi lại các khoản chưa rõ (`UNKNOWN`).

[`EscrowRepository.java`, dòng 56-66](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/repository/EscrowRepository.java#L56-L66) khóa dòng đó bằng `FOR UPDATE ... SKIP LOCKED`. Booking chạy trên hai máy, nên máy nào khóa trước thì làm, máy kia bỏ qua.

### Bước 3: qua cầu dao

[`PayPalGateway.java`, dòng 57-69](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/PayPalGateway.java#L57-L69). PayPal vừa hỏng nhiều lần thì cầu dao ngắt 30 giây và Booking không gọi nữa. Bình thường thì đi tiếp.

### Bước 4: xin vé rồi hoàn tiền

[`HttpPayPalClient.java`, dòng 47-89](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClient.java#L47-L89). Xin vé bằng key, sau đó gửi lệnh hoàn kèm mã riêng ở header `PayPal-Request-Id`. PayPal thấy cùng mã thì hiểu là cùng một việc và chỉ trả một lần.

### Bước 5: lưu kết quả

[`EscrowService.java`, dòng 73-88](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/d0fb779/src/main/java/com/roomscanner/pps/booking/service/EscrowService.java#L73-L88). Có kết quả rõ (thành công hoặc bị từ chối) thì đóng khoản và ghi tin báo Customer Portal. Chưa rõ thì để lại, lần sau làm tiếp.

## 3. PayPal trả lời gì thì Booking làm gì

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-2-answers.excalidraw.png]]

*Năm nhóm câu trả lời. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-2-answers.excalidraw|mở bản Excalidraw]]*

## 4. Năm comment nằm ở đâu trong luồng

| Comment | Bước | Giải thích |
|---|---|---|
| RC-05 | Khởi động, bước 3 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-05-rc-05-missing-key\|QA-05 RC-05: thiếu key]] |
| RC-01 | Bước 4, xin vé | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-06-rc-01-wrong-key\|QA-06 RC-01: key sai]] |
| RC-02 | Bước 3, cầu dao | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-07-rc-02-circuit-breaker\|QA-07 RC-02: cầu dao]] |
| RC-03 | Bước 4, đọc câu trả lời | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-08-rc-03-already-refunded\|QA-08 RC-03: đã hoàn tay]] |
| RC-04 | Bước 2 và 4 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-09-rc-04-timeout\|QA-09 RC-04: chờ quá lâu]] |

> [!note] Đã kiểm tới đâu
> Đọc toàn bộ code ở trên và CI của Booking#7 xanh. Ngày 28/12 đã hoàn thử tiền thật trên PayPal Sandbox với code của [Booking#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10), xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-10-owner-payments|QA-10]]. Trên server thì chưa thử.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow|QA-03 Booking đăng nhập PayPal như thế nào]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a: khi PayPal lỗi]]
