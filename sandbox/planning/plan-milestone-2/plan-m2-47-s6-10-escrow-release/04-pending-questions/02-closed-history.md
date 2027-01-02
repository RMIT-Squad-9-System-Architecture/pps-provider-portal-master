---
id: PLAN-M2-47
tags: [planning, milestone-2, sprint-6, pps]
domain: I05
status: Draft
created: 2026-12-31
updated: 2027-01-02
---

# 🗃️ PLAN-M2-47 - Lịch sử đã chốt

> [!abstract] TL;DR
> 3 câu đã chốt ngày 02/01, đều theo đề xuất.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/04-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/04-pending-questions/01-open-questions|Câu hỏi mở]]

| Mã | Câu hỏi | Kết quả | Nguồn |
|---|---|---|---|
| PQ-4701 | Tới ngày nhận phòng mà provider chưa khai nơi nhận tiền thì làm gì? | **Giữ tiền ở `HELD`, không báo lỗi cho CP.** Web nhắc provider khai trong Hồ sơ; khai xong thì job lần sau tự chuyển | Luong Chi Bach 2027-01-02 |
| PQ-4702 | Các provider đã có tài khoản từ trước: lấy `payee` vào Booking bằng cách nào? | **Booking đọc lại topic `pp.account.provider-changed` từ đầu một lần**, vì topic giữ bản mới nhất của mỗi provider. Phải thử trên laptop trước | Luong Chi Bach 2027-01-02 |
| PQ-4703 | Dùng lệnh nào của PayPal để chuyển tiền? | **PayPal Payouts**, vì nhận được cả email lẫn mã merchant như ERD. Phải kiểm quyền Payouts của ứng dụng sandbox trước khi code; việc này chưa làm | Luong Chi Bach 2027-01-02 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/00-index|PLAN-M2-47]]
