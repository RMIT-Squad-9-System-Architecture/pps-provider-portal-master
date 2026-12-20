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
> Sprint 5 (23/12 → 29/12): mọi tính năng trên UI mock chạy bằng backend thật, nghiệm thu cuối sprint. Chia theo **domain màn**; backend không có màn ghi ở backlog riêng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 👥 Giao việc theo domain

| Domain | Màn | Plan | Task | Giờ | PIC |
|---|---|---|---|---|---|
| Việc chung | - | - | S5-01 → S5-05 | 5.5 h | `[CẦN ĐIỀN]` |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile\|D01 Auth & Profile]] | Đăng nhập, đăng ký, Profile | PLAN-M2-11 | S5-06 → S5-21 | 47 h | `[CẦN ĐIỀN]` |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/02-dashboard-notifications\|D02 Tổng quan & thông báo]] | Tổng quan, chuông | PLAN-M2-12 | S5-22 → S5-23 | 3.5 h | `[CẦN ĐIỀN]` |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties\|D03 Properties]] | Properties, Room detail | PLAN-M2-13 | S5-24 → S5-30 | 24.5 h | `[CẦN ĐIỀN]` |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts\|D04 Discounts]] | Discounts | PLAN-M2-14 | S5-31 → S5-32 | 6 h | `[CẦN ĐIỀN]` |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings\|D05 Bookings]] | Bookings | PLAN-M2-15 | S5-33 → S5-37 | 15 h | `[CẦN ĐIỀN]` |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings\|D06 Ratings]] | Ratings | PLAN-M2-16 | S5-38 → S5-41 | 9.5 h | `[CẦN ĐIỀN]` |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms\|D07 PMS]] | PMS | PLAN-M2-17 | S5-42 → S5-45 | 11.5 h | `[CẦN ĐIỀN]` |
| [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-non-screen-backlog\|Không màn]] | - | - | S5-46 → S5-55 | 28 h | Theo Epic, giao sau |
| **Tổng** | | | **55 task** | **150.5 h** | |

Khung app (shell, routing, API client, i18n, `/privacy`) đã xong ở [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]].

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/01-overview\|Overview]] | Sprint goal, cách chia việc, lịch, rủi ro |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index\|📁 Screen Domains]] | 7 domain màn: luồng, API, task, kiểm |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-non-screen-backlog\|Backlog không màn]] | Việc phục vụ CP, Shared PMS theo Epic |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-github-backlog\|GitHub Backlog]] | 55 issue `[S5-NN]` để tạo trên board |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-dependencies\|Dependencies]] | Sơ đồ, đường găng, phụ thuộc ngoài |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-definition-of-done\|Definition of Done]] | DoD chung, theo loại, DoD sprint |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/07-pending-questions/00-index\|📁 Pending Questions]] | Mã từ PQ-901; còn mở 1 |

```mermaid
flowchart LR
    O["01 Overview"] --> D["02 Screen Domains"]
    O --> N["03 Không màn"]
    D --> B["04 GitHub Backlog"]
    N --> B
    D --> DEP["05 Dependencies"]
    D --> DoD["06 DoD"]
    O --> Q["07 Pending Questions"]
    style D fill:#1F618D,stroke:#154360,color:#ffffff
    style N fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style Q fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 📊 Trạng thái

⚪ Draft, chia lại theo domain màn ngày 2026-12-20. Thứ tự: chốt PQ-901 → S5-03 → điền PIC → tạo issue `[S5-NN]`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/00-index|PLAN-M2-10 UI Mock Screen Acceptance]] (nghiệm thu theo màn)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|PLAN-M2-03 Squad Milestone Planning]] · [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|PLAN-M2-04 Sprint Task Breakdown]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|HO-M2-07 Dev Onboarding]]
