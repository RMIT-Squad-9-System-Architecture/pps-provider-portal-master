---
id: PLAN-M2-42
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I03
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 📜 PLAN-M2-42 - Lịch sử đã chốt

> [!abstract] TL;DR
> 2 câu đã chốt.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/04-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/04-pending-questions/01-open-questions|Câu hỏi mở]]

| Mã | Câu hỏi | Kết quả | Nguồn |
|---|---|---|---|
| PQ-4201 | Catalogue hỏi Booking bằng cách nào trước khi lưu trữ phòng? | **Cách D:** dùng `status=ARCHIVED` có sẵn ở `ListingChanged` và `InventoryChanged`, dùng `outbox_message` để nhớ phòng đang chờ. Không đổi contract và ERD. Giải thích: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-archive-room\|QA-01]] | Luong Chi Bach 2026-12-30 |
| PQ-4202 | Yêu cầu không đổi contract và ERD có áp dụng cho cả đợt không? | **Có.** Để lại trong sổ nợ: TD-I03-12, TD-I05-09, TD-I06-04, TD-I06-06, TD-I06-08. Cùng ngày, TD-I06-08 chuyển sang trả trong đợt này vì có cách không đổi ERD (PQ-4502) | Luong Chi Bach 2026-12-30 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design|Design]]
