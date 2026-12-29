---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
status: In Progress
created: 2026-12-27
updated: 2026-12-28
---
# 💬 HO-M2-29 - PR Review QnA Log

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]]

| Mã | Ngày | PR | Người hỏi | Người trả lời | Câu hỏi | Trả lời ngắn | Chi tiết | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| QA-01 | 2026-12-27 | deploy#30, Booking#7 | Luong Chi Bach | Claude | Cần secret gì để merge và deploy? | Chỉ 2 key mới: `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET`. Các secret khác đã có | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets\|Cấu hình và secret]] | ✅ |
| QA-02 | 2026-12-27 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | RC-01 của Booking#7: key PayPal sai thì chuyện gì xảy ra? | Khách bị hủy đơn chưa nhận lại được tiền, tiền vẫn nằm ở tài khoản PayPal của RoomScanner, và không ai được báo. Sửa key xong thì Booking tự trả khách. Bách cần thử key trước khi đưa lên server | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key\|QA-02]] | ✅ |
| QA-03 | 2026-12-27 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | Booking đăng nhập PayPal như thế nào? | Dùng key xin vé, rồi dùng vé hoàn tiền. Key sai thì không có vé nên yêu cầu hoàn tiền không được gửi | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow\|QA-03]] | ✅ |
| QA-04 | 2026-12-28 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | Code hoàn tiền PayPal chạy như thế nào? | Ghi khoản cần trả, tác vụ ngầm gọi PayPal, dịch câu trả lời thành trạng thái | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough\|QA-04]] | ✅ |
| QA-05 | 2026-12-28 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | RC-05 sửa thế nào? | Thiếu key thì khoản hoàn nằm chờ, không báo đã hoàn | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-05-rc-05-missing-key\|QA-05]] | ✅ |
| QA-06 | 2026-12-28 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | RC-01 sửa thế nào? | Key sai thì log nói thẳng, khoản hoàn vẫn chờ | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-06-rc-01-wrong-key\|QA-06]] | ✅ |
| QA-07 | 2026-12-28 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | RC-02 sửa thế nào? | Cầu dao không đếm các trường hợp đang xử lý | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-07-rc-02-circuit-breaker\|QA-07]] | ✅ |
| QA-08 | 2026-12-28 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | RC-03 sửa thế nào? | Đã hoàn hết từ trước thì coi là xong | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-08-rc-03-already-refunded\|QA-08]] | ✅ |
| QA-09 | 2026-12-28 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | RC-04 sửa thế nào? | Chờ PayPal tối đa 5 giây mỗi lần gọi | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-09-rc-04-timeout\|QA-09]] | ✅ |
| QA-10 | 2026-12-28 | [pps-booking-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10) | Luong Chi Bach | Claude | Khách của squad khác trả tiền cho mình thì code chạy như thế nào? | Booking tự tạo link, tự kiểm tra, tự thu và tự hoàn tiền; đã chạy thật trên Sandbox | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-10-owner-payments\|QA-10]] | ✅ |
| QA-11 | 2026-12-28 | [pps-booking-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10) | Luong Chi Bach | Claude | Từ `BookingCancellation` sao không lần được sang `client/`? | Hai nửa nối nhau qua bảng `payment_operation`; Spring tự chạy nửa gọi PayPal | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-11-refund-flow-for-readers\|QA-11]] | ✅ |
