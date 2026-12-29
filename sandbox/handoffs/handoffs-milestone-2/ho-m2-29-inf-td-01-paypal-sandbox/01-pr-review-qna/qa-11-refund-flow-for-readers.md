---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-11 Lần theo code hoàn tiền]
created: 2026-12-28
updated: 2026-12-28
---
# 💬 QA-11 - Lần theo code từ lúc hủy đơn tới PayPal thì đi đường nào?

> [!abstract] TL;DR
> Từ `BookingCancellation` **không có đường bấm sang `client/`**. Hủy đơn chỉ ghi một dòng vào bảng `payment_operation` rồi dừng. Mỗi giây Spring tự chạy một hàm khác, đọc dòng đó ra và gọi PayPal. Muốn đọc tiếp thì mở thẳng `BookingScheduler`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-10-owner-payments|QA-10 Khách của squad khác trả tiền]]

**PR:** [pps-booking-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10), commit `ae7fb77` · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Ai cầm tiền, ai trả lại

Chị Lan đặt phòng 243 USD trên Customer Portal (CP) và trả bằng PayPal.

| Việc | Ai làm |
|---|---|
| Thu 243 USD vào tài khoản PayPal chung | CP |
| Gửi đơn sang Provider Portal (PP), kèm mã giao dịch PayPal | CP |
| Ghi sổ là đang giữ hộ 243 USD (escrow) | PP |
| Hủy đơn thì hoàn tiền cho chị Lan | **PP** |
| Hiện cho chị Lan là đã hoàn tiền | CP, theo kết quả PP báo |

"Giữ hộ" không phải một giao dịch trên PayPal. Tiền nằm yên trong tài khoản chung; đang giữ cho đơn nào là do PP tự ghi ở bảng `escrow_transaction`.

## 2. Bắt đầu đọc từ đâu

| Đầu mối | Ai kích hoạt | Dấu hiệu trong code | Với đơn của chị Lan |
|---|---|---|---|
| Listener | CP gửi tin Kafka | `@KafkaListener` | Nhận đơn: [`CpRequestListener.java`, dòng 59](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/listener/CpRequestListener.java#L59) |
| Controller | Lễ tân bấm nút trên web | `@PostMapping`, `@GetMapping` | Hủy đơn: [`BookingController.java`, dòng 79](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/controller/BookingController.java#L79) |
| Scheduler | Spring, theo đồng hồ | `@Scheduled` | Gửi lệnh hoàn tiền: [`BookingScheduler.java`, dòng 22](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/scheduler/BookingScheduler.java#L22) |

**Nhận đơn thì không gọi PayPal.** Listener gọi [`CpBookingService.java`, dòng 132](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/CpBookingService.java#L132), hàm này gọi [`CpBookingService.java`, dòng 166](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/CpBookingService.java#L166). `book` lưu đơn và ghi dòng `HELD` kèm mã giao dịch. `checkPayment` chỉ đọc những gì CP viết trong tin, không hỏi PayPal.

## 3. Hủy đơn rồi gọi PayPal: hai nửa rời nhau

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-11-two-halves.excalidraw.png]]

*Hai nửa chỉ gặp nhau ở bảng payment_operation. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-11-two-halves.excalidraw|mở bản Excalidraw]]*

Hai đầu nối nằm cùng file `EscrowRepository`:

| Nửa | Code | Làm gì |
|---|---|---|
| 1 | [`EscrowRepository.java`, dòng 31](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/repository/EscrowRepository.java#L31) | Ghi dòng `REQUESTED` rồi hết |
| 2 | [`EscrowRepository.java`, dòng 47](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/repository/EscrowRepository.java#L47) | Đọc các dòng `REQUESTED` ra |

Tách như vậy để PayPal có hỏng thì lễ tân vẫn hủy đơn được, tiền được hoàn sau.

## 4. Đọc nửa 2 tới tận PayPal

1. [`BookingScheduler.java`, dòng 22](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/scheduler/BookingScheduler.java#L22): Spring gọi hàm này. Xong một lượt thì nghỉ 1 giây rồi chạy lại. Công tắc bật là `@EnableScheduling` ở [`BookingConfig.java`, dòng 9](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/config/BookingConfig.java#L9).
2. [`EscrowService.java`, dòng 58](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/EscrowService.java#L58): tìm các khoản đang chờ, khóa từng khoản để hai máy không cùng xử lý.
3. [`EscrowService.java`, dòng 73](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/service/EscrowService.java#L73): **cùng tên `send` nhưng là hàm khác**, nhận hai tham số. Hàm này gọi `payPal.refund(...)`.
4. [`PayPalGateway.java`, dòng 70](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/client/paypal/PayPalGateway.java#L70): gọi `client.refund(refund)`, nằm sau dấu `->`. Bỏ qua `call`, hàm đó chỉ lo cầu dao và đổi lỗi thành kết quả.
5. [`HttpPayPalClient.java`, dòng 69](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/ae7fb77/src/main/java/com/roomscanner/pps/booking/client/paypal/HttpPayPalClient.java#L69): **gọi PayPal ở đây**.

> [!tip] Bị kẹt ở bước 4
> Bấm vào `client.refund` thì IDE dừng ở `PayPalClient`, vì đó là interface, không có code. Nhảy tới code thật bằng `Ctrl + Alt + B` (IntelliJ) hoặc `Ctrl + F12` (VS Code), rồi chọn `HttpPayPalClient`. `SimulatedPayPalClient` chỉ dùng trong test.

PayPal trả lời xong thì kết quả quay về `switch` ở bước 3. Bảng từng kết quả nằm ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04]].

## 5. Ba hàm hẹn giờ trong `BookingScheduler`

| Hàm | Nghỉ | Tìm khoản nào |
|---|---|---|
| `sendNew` | 1 giây | Khoản hoàn mới, chưa gửi PayPal |
| `reconcile` | 1 phút | Khoản đã gửi mà chưa rõ kết quả. Gửi lại bằng đúng khóa cũ nên không hoàn hai lần |
| `settleOwnerPayments` | 5 giây | Tiền của khách squad khác: thu, tìm khoản không có booking, rồi hoàn. Xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-10-owner-payments|QA-10]] |

## 6. `client/` dùng để làm gì

`client/` là để **mình gọi ra** hệ thống khác, không phải để PayPal gọi vào. PayPal trả lời ngay trong lần gọi đó. Chiều PayPal chủ động báo sang mình gọi là webhook; dự án chưa dùng, nên PP tự hỏi lại bằng `reconcile` và `settleOpen`.

## 7. Cách tự lần code

- **Ai gọi hàm này?** IntelliJ: `Alt + F7`. VS Code: `Shift + F12`. Lần ngược tới khi gặp một trong ba dấu hiệu ở mục 2.
- **Class này có gọi PayPal không?** Nhìn các biến ở đầu class. Có `PayPalGateway` thì mới gọi.
- **Hàm ghi database rồi dừng?** Tìm tên bảng trong cả project. Chỗ `SELECT` từ bảng đó là nửa còn lại.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 Đọc code hoàn tiền từ đầu tới cuối]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-10-owner-payments|QA-10 Khách của squad khác trả tiền]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/01-design|Design của PLAN-M2-29]]
