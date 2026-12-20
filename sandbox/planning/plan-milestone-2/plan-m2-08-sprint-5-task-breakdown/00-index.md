---
id: PLAN-M2-08
tags: [moc, planning, milestone-2, sprint, sprint-5, backlog, pps]
aliases: [PLAN-M2-08, Sprint 5 Task Breakdown, Breakdown Sprint 5]
status: Draft
created: 2026-12-19
updated: 2026-12-20
---
# 🧱 PLAN-M2-08 - Sprint 5 Task Breakdown (Mục lục)

> [!abstract] Phạm vi
> Sprint 5 (21/12 → 29/12): mọi tính năng trên UI mock chạy bằng backend thật, nghiệm thu cuối sprint. Chia theo **domain màn**; mỗi domain gồm cả backend ẩn, bảo mật và việc phục vụ CP của nó.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 👥 Giao việc theo domain

| Domain | Màn | Plan | Task | Giờ | PIC | Deadline |
|---|---|---|---|---|---|---|
| Việc chung | - | - | S5-01 → S5-05 | 5.5 h | Để sau (phi chức năng) | Sau 27/12 |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile\|I01 Auth & Profile]] | Đăng nhập, đăng ký, Profile | PLAN-M2-11 | S5-06 → S5-25 | 58.5 h | Tran Nhat Minh | 23/12 23:59 (PR sớm 22/12 23:59) |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/02-dashboard-notifications\|I02 Tổng quan & thông báo]] | Tổng quan, chuông | PLAN-M2-12 | S5-26 → S5-27 | 3.5 h | Để sau (phi chức năng) | Sau 27/12 |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties\|I03 Properties & Search]] | Properties, Room detail | PLAN-M2-13 | S5-28 → S5-38 | 38 h | Tran Dinh Hai | 23/12 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts\|I04 Discounts]] | Discounts | PLAN-M2-14 | S5-39 → S5-40 | 6 h | Tran Dinh Hai | 26/12 12:00 |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings\|I05 Bookings]] | Bookings | PLAN-M2-15 | S5-41 → S5-46 | 20 h | Tran Dinh Hai | 23/12 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings\|I06 Ratings & Event]] | Ratings | PLAN-M2-16 | S5-47 → S5-53 | 17 h | Tran Dinh Hai | 23/12 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms\|I07 PMS]] | PMS | PLAN-M2-17 | S5-54 → S5-57 | 11.5 h | Tran Nhat Minh | 27/12 12:00 |
| **Tổng** | | | **57 task** | **160.5 h** (🔴 134 h · 🟡 26.5 h) | | |

Khung app (shell, routing, API client, i18n, `/privacy`) đã xong ở [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]].

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/01-overview\|Overview]] | Sprint goal, cách chia việc, lịch, rủi ro |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index\|📁 Screen Domains]] | 7 domain: luồng, task, API, kiểm |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-github-backlog\|GitHub Backlog]] | 57 issue `[S5-NN]` để tạo trên board |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies\|Dependencies]] | Thứ tự theo domain, lịch song song, đường găng |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done\|Definition of Done]] | DoD chung, theo loại, sprint, checklist bảo mật |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-pending-questions/00-index\|📁 Pending Questions]] | Mã từ PQ-901; đã chốt hết |

```mermaid
flowchart LR
    O["01 Overview"] --> D["02 Screen Domains"]
    D --> B["03 GitHub Backlog"]
    D --> DEP["04 Dependencies"]
    D --> DoD["05 DoD"]
    O --> Q["06 Pending Questions"]
    style D fill:#1F618D,stroke:#154360,color:#ffffff
    style Q fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 📊 Trạng thái

⚪ Draft, chia lại theo domain màn ngày 2026-12-20; gộp việc không màn và bảo mật vào domain. Giao việc ở [[pps-provider-portal-master/meeting-minutes/sprint-5-21-12-2026/01-2026-12-21-sprint-planning\|Sprint 5 Planning 2026-12-21]]; 50 issue `[S5-NN]` đã lên board (#253 → #302); Luong Chi Bach review mọi PR.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/00-index|PLAN-M2-10 UI Mock Screen Acceptance]] (nghiệm thu theo màn)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|PLAN-M2-03 Squad Milestone Planning]] · [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|PLAN-M2-04 Sprint Task Breakdown]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|HO-M2-07 Dev Onboarding]]
