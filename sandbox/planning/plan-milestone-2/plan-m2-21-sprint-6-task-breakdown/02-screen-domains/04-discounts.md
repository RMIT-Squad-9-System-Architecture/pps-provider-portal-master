---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, domain, pps]
aliases: [I04 Sprint 6, Sprint 6 Discounts]
domain: I04
status: Draft
created: 2026-12-27
updated: 2026-12-27
---
# 🏷️ I04 Discounts - Sprint 6

> [!abstract] TL;DR
> Code đã lên `main`. Chỉ còn tắt mock; phần trừ tiền Premium nằm ở I05 (S6-07).
> **1 h · PIC đề xuất Tran Dinh Hai · Deadline 28/12 23:59**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/03-properties|I03]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/05-bookings|I05]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index|PLAN-M2-14]]

## 1. Từ Sprint 5

| Trạng thái (27/12) | Task |
|---|---|
| ✅ Đã lên `main` | S5-39, S5-40 |

## 2. Khối nợ I04-TD

🔴 · PIC đề xuất Tran Dinh Hai · hạn 28/12 23:59 · 1 h · nguồn: [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/08-technical-debt|Technical Debt]]

**Trả ở Sprint 6**

| Mã | Nợ | Cách trả, xong khi |
|---|---|---|
| TD-I04-02 | Màn Discounts trên web chung còn mock | Catalogue #4, client #9 đã lên `main`: tắt mock ngay khi deploy xong |

**Trả bằng task riêng:** TD-I04-01 trừ giảm giá Premium (S6-07)

**Giữ lại:** TD-I04-03 phòng nhận thay đổi gói trễ vài giây (Do outbox, chấp nhận) · TD-I04-04 xóa thẻ gói đã hủy chỉ có tác dụng trên trình duyệt đó (SM-06 không có bước xóa)

## 3. Phụ thuộc

- ➡ **Cho I05:** chính sách giảm giá (S5-40) cho S6-07

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|I04 ở Sprint 5]] (chi tiết task S5)
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]
