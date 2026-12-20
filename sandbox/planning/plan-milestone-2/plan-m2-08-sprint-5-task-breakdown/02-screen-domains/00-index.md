---
id: PLAN-M2-08
tags: [moc, planning, milestone-2, sprint-5, domain, pps]
aliases: [Sprint 5 Screen Domains, PLAN-M2-08 Screen Domains]
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 🧩 Sprint 5 - Breakdown theo domain màn (Mục lục)

> [!abstract] Phạm vi
> 7 domain, mỗi domain là một nhóm màn của `pps-provider-client`. Một domain gồm **cả việc nối màn lẫn mọi backend màn đó cần**, kể cả phần không nhìn thấy (outbox, consumer, replica). Việc backend không có màn nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-non-screen-backlog|03 Backlog không màn]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]]

## 📚 Danh sách

| # | Domain | Màn | Epic chạm tới | Task | Giờ |
|---|---|---|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile\|Auth & Profile]] | Đăng nhập, đăng ký, kích hoạt, Profile | M2-02, M2-01, M2-10 | S5-06 → S5-21 | 47 h |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/02-dashboard-notifications\|Tổng quan & thông báo]] | Tổng quan, chuông | (dùng API của 03, 05, 06, 07) | S5-22 → S5-23 | 3.5 h |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties\|Properties]] | Properties, Room detail | M2-05 | S5-24 → S5-30 | 24.5 h |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts\|Discounts]] | Discounts | M2-05 | S5-31 → S5-32 | 6 h |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings\|Bookings]] | Bookings | M2-07 | S5-33 → S5-37 | 15 h |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings\|Ratings]] | Ratings | M2-08 | S5-38 → S5-41 | 9.5 h |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms\|PMS]] | PMS | M2-04 | S5-42 → S5-45 | 11.5 h |
| | **Tổng** | | | **40 task** | **117 h** |

Khung app (shell, routing, API client, i18n, `/privacy`) đã xong: [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]].

## 📐 Quy ước một note domain

- **Màn:** UI mock đã có ([[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]]). Việc FE còn lại là bỏ nhánh mock trong `components/<pkg>/service/*Service.ts`, nối API thật, sửa chỗ lệch contract.
- **Backend ẩn:** việc không thấy trên màn nhưng màn cần mới chạy đúng (ví dụ PMS cần replica provider, chi nhánh, phòng).
- **Infra + seed:** topic, biến môi trường, seed của service đó; người làm domain tự mở PR `pps-deploy`.
- Đụng code domain khác: hai người tự trao đổi rồi rebase nhánh của nhau, không chờ điều phối.

## 🔗 Phụ thuộc giữa các domain

```mermaid
flowchart LR
    A["01 Auth & Profile<br/>Gateway, JWE"]
    P["03 Properties"]
    D["04 Discounts"]
    B["05 Bookings"]
    R["06 Ratings"]
    M["07 PMS"]
    O["02 Tổng quan<br/>& thông báo"]
    A --> P --> D
    P --> B
    A --> R
    A --> M
    P --> M
    P --> O
    B --> O
    R --> O
    M --> O
    style A fill:#1F618D,stroke:#154360,color:#ffffff
    style O fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

Chi tiết từng task: [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-dependencies|05 Dependencies]].
