---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-10 Khách của squad khác trả tiền]
created: 2026-12-28
updated: 2026-12-28
---
# 💬 QA-10 - Khách của squad khác trả tiền cho mình thì code chạy như thế nào?

> [!abstract] TL;DR
> Khách của Squad 10 đặt phòng của mình thì **Booking của mình tự thu và tự hoàn tiền** qua PayPal. Code phần tiền đã xong và đã chạy thật trên PayPal Sandbox. Phần nhận tin từ PMS (S6-14, S6-16) chưa có, nên khách squad khác chưa đặt được phòng ngay sau khi merge.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-09-rc-04-timeout|QA-09 RC-04: chờ quá lâu]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-11-refund-flow-for-readers|QA-11 Lần theo code hoàn tiền]]

**PR:** [pps-booking-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10), commit `ae7fb77` · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Câu chuyện

Chị Lan dùng Customer Portal của Squad 10, chọn một phòng ở Hà Nội của mình giá 243 USD.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-10-owner-payment.excalidraw.png]]

*Từ lúc xin báo giá tới lúc hoàn tiền. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-10-owner-payment.excalidraw|mở bản Excalidraw]]*

## 2. Đọc code từng bước

| Bước | Hàm trong `OwnerPaymentService` | Hàm này làm gì |
|---|---|---|
| Báo giá | `open`: [`OwnerPaymentService.java`, dòng 104-130](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/OwnerPaymentService.java#L104-L130) | Ghi đơn vào database, rồi mới xin link PayPal. Không có link thì không trả báo giá. Gửi lại cùng đơn thì nhận lại đúng link cũ |
| Chị Lan đổi ngày | `closeReplaced`: [`OwnerPaymentService.java`, dòng 183-201](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/OwnerPaymentService.java#L183-L201) | Đóng link cũ trước khi đưa link mới. Chị lỡ trả ở tab cũ thì Booking không thu khoản đó |
| Đặt phòng | `paidFor`: [`OwnerPaymentService.java`, dòng 208-256](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/OwnerPaymentService.java#L208-L256) | Tự hỏi PayPal xem chị Lan đã trả chưa, không tin lời bên gọi. Trả đúng tiền và đúng hạn mới cho đặt |
| Giữ phòng | `use`: [`OwnerPaymentService.java`, dòng 270-272](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/OwnerPaymentService.java#L270-L272) | Gắn khoản tiền vào booking, chạy cùng transaction với việc lưu booking |
| Hết phòng | `refuse`: [`OwnerPaymentService.java`, dòng 275-281](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/OwnerPaymentService.java#L275-L281) | Từ chối và hoàn đủ 243 USD |
| Hủy | `refundBooking`: [`OwnerPaymentService.java`, dòng 284-286](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/OwnerPaymentService.java#L284-L286) | Ghi khoản cần hoàn, chạy cùng transaction với việc hủy |
| Trả xong đóng tab | `recoverUnused`: [`OwnerPaymentService.java`, dòng 333-337](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/OwnerPaymentService.java#L333-L337) | 5 phút sau khi khách trả hoặc báo giá hết hạn (tính theo mốc muộn hơn), khoản không có booking tự được hoàn |

`BookingScheduler` cứ 5 giây chạy `settleOpen`, `recoverUnused`, `sendRefunds` một lần.

**Cách viết code:** mỗi nhánh `if`, `else`, `case` có một dòng comment. Lỗi được báo bằng `if (...) throw`. `HttpPayPalClient` và `PayPalGateway` mỗi file chỉ còn một `try/catch`: một chỗ để đọc nội dung hỏng, một chỗ để đổi lỗi PayPal thành kết quả.

## 3. Vì sao tiền không bị mất hay trả hai lần

| Tình huống | Code xử lý |
|---|---|
| Đang thu tiền thì PayPal không trả lời | Giữ trạng thái đang thu, hỏi lại. Không bao giờ kết luận là chị Lan chưa trả |
| Vừa đặt phòng vừa hoàn tiền cùng lúc | Database chỉ cho một bên thắng |
| Chị Lan đồng ý trả sau khi báo giá hết hạn | Booking không thu, nên không có gì phải hoàn |
| Gửi lại yêu cầu hoàn | Luôn cùng một khóa. Sau 24 giờ thì hỏi PayPal kết quả thay vì gửi lại |

## 4. Đã thử những gì

| Test | Kết quả |
|---|---|
| [`PayPalSandboxE2ETests.java`, dòng 66](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/test/java/com/roomscanner/pps/booking/PayPalSandboxE2ETests.java#L66): **PayPal Sandbox thật**, PostgreSQL và Kafka thật | 6/6 |
| [`OwnerPaymentTests.java`, dòng 67](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/test/java/com/roomscanner/pps/booking/OwnerPaymentTests.java#L67): từng luật của contract, PayPal giả | 25/25 |
| Cài 9 lỗi vào một bản copy của code | 12 test báo đỏ |
| Toàn bộ test của Booking trên laptop | 118 xanh, 6 test Sandbox bỏ qua vì lần chạy này không đưa key |

6 bài Sandbox: hủy đơn của Customer Portal; gửi hoàn tiền hai lần; khách squad khác đặt rồi hủy; khách trả rồi đóng tab; khách trả ở link cũ; khách không trả. Thẻ thử của PayPal đứng thay cho khách, nên **chưa ai bấm nút trên trang PayPal thật**.

## 5. Còn cần để ý

- **S6-16** (Tran Nhat Minh) nhận tin từ PMS rồi gọi `open`, `paidFor`, `use`, `refuse`, `cancelUnresolved`. **S6-14** đọc `pp.booking.payment-outcome` và chuyển sang `pms.reservation.payment.outcome`.
- Squad 10 chưa cho biết địa chỉ web của họ. Tới lúc có thì Booking từ chối mọi báo giá của Squad 10.
- Màn Bookings chưa hiện trạng thái hoàn tiền của loại đơn này. Hoàn tiền thất bại thì có hàm `refundedByHand`, nhưng chưa có nút hay API gọi nó.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/05-spec-check|Đối chiếu spec]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 Đọc code hoàn tiền từ đầu tới cuối]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Danh mục tin Kafka]]
