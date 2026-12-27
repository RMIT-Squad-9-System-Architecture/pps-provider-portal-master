---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# 💬 HO-M2-29 - PR Review QnA Log

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]]

| Mã | Ngày | PR | Người hỏi | Người trả lời | Câu hỏi | Trả lời ngắn | Chi tiết | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| QA-01 | 2026-12-27 | deploy#30, Booking#7 | Luong Chi Bach | Claude | Cần secret gì để merge và deploy? | Chỉ 2 key mới: `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET`. Các secret khác đã có | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets\|Cấu hình và secret]] | ✅ |
| QA-02 | 2026-12-27 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | RC-01 của Booking#7: key PayPal sai thì chuyện gì xảy ra? | Khách bị hủy đơn chưa nhận lại được tiền, tiền vẫn nằm ở tài khoản PayPal của RoomScanner, và không ai được báo. Sửa key xong thì Booking tự trả khách. Bách cần thử key trước khi đưa lên server | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key\|QA-02]] | ✅ |
| QA-03 | 2026-12-27 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | Luong Chi Bach | Claude | Booking đăng nhập PayPal như thế nào? | Dùng key xin vé, rồi dùng vé hoàn tiền. Key sai thì không có vé nên yêu cầu hoàn tiền không được gửi | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow\|QA-03]] | ✅ |
