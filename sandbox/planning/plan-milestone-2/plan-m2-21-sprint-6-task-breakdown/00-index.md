---
id: PLAN-M2-21
tags: [moc, planning, milestone-2, sprint, sprint-6, backlog, pps]
aliases: [PLAN-M2-21, Sprint 6 Task Breakdown, Breakdown Sprint 6]
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# 🧱 PLAN-M2-21 - Sprint 6 Task Breakdown (Mục lục)

> [!abstract] Phạm vi
> Sprint 6: bắt đầu 28/12, code merge và deploy xong **hết 02/01**, test và sửa lỗi hết 04/01, riêng PMS **hết 07/01**. Làm nốt việc Sprint 5 còn lại, trả nợ kỹ thuật theo khối `I0x-TD`, thêm các US còn thiếu. Mỗi màn có một testing task `T0x`. Chia theo domain màn như Sprint 5.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · ← [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08 Sprint 5]]

## 👥 Giao việc theo domain

PIC, giờ và deadline đã chốt ở [[pps-provider-portal-master/meeting-minutes/sprint-6-27-12-2026/01-2026-12-27-sprint-planning|Sprint 6 Planning 27/12]]. Trạng thái Sprint 5 tính tới 27/12.

| Domain | Sprint 5 | Nợ trả | Việc Sprint 6 | Giờ | PIC | Deadline |
|---|---|---|---|---|---|---|
| Việc chung | - | INF-TD: 5 nợ | S6-02, S6-17 | 20 h | Luong Chi Bach; S6-17, INF-TD-01, 03: Tran Dinh Hai | 02/01 23:59, S6-17: 28/12 12:00, INF-TD-11: 05/01 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/01-auth-profile\|I01 Auth & Profile]] | ✅ lên `main` 18 · ⬜ chưa làm 2 | I01-TD: 4 nợ | - | 9 h | Tran Nhat Minh | 01/01 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/02-dashboard-notifications\|I02 Tổng quan & thông báo]] | ⬜ chưa làm 2 | Không có | S5-26, S5-27 | 3.5 h | Luong Chi Bach | 31/12 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/03-properties\|I03 Properties & Search]] | ✅ lên `main` 11 | I03-TD: 7 nợ | S6-04, S6-06 | 19.5 h | Tran Dinh Hai | 30/12 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/04-discounts\|I04 Discounts]] | ✅ lên `main` 2 | I04-TD: 1 nợ | - | 1 h | Tran Dinh Hai | 28/12 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/05-bookings\|I05 Bookings]] | ✅ lên `main` 6 | I05-TD: 4 nợ | S6-07, S6-08, S6-10 | 19 h | Tran Dinh Hai | 02/01 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/06-ratings\|I06 Ratings & Event]] | ✅ lên `main` 7 | I06-TD: 3 nợ | S6-11 | 6 h | Tran Dinh Hai | 01/01 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/07-pms\|I07 PMS]] | ⬜ chưa làm 4 | Không có | S5-57, S5-54, S5-55, S5-56, S6-13, S6-14, S6-15, S6-16 | 27.5 h | Tran Nhat Minh | 06/01 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index\|Testing T01 → T07]] | - | - | T01 → T07 | 20.5 h | Luong Chi Bach; T07: Tran Nhat Minh | 03/01 23:59, T07: 07/01 23:59 |
| **Tổng** | | **24 nợ** | **18 task, 7 testing** | **126 h** (🔴 80.5 h · 🟡 45.5 h) | Minh 40.5 h · Hải 52.5 h · Bách 33 h | |

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/01-overview\|Overview]] | Sprint goal, lịch từng ngày, rủi ro |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index\|📁 Screen Domains]] | 7 domain: việc, khối nợ, cách kiểm |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/03-github-backlog\|GitHub Backlog]] | Issue nào, của ai, hạn nào |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies\|Dependencies]] | Sơ đồ ai chờ ai |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done\|Definition of Done]] | DoD của task, khối nợ, sprint |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/06-pending-questions/00-index\|📁 Pending Questions]] | PQ-2101 → 2104 đã chốt, không còn câu mở |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td\|INF-TD]] | Toàn bộ nợ hạ tầng: là gì, ai chờ |
| 08 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt\|Gantt]] | Ba người, ai làm gì ngày nào |
| 09 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index\|📁 Testing Tasks]] | T01 → T07: setup, cách thử, kết quả phải thấy |
| 10 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/10-s6-17-code-cleanup\|S6-17 Dọn code]] | Việc của Tran Dinh Hai, hạn 12:00 trưa 28/12: chỗ cần sửa ở từng service |

![[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies-chart-v9.excalidraw|1000]]

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]; plan này không đổi design.

## 📊 Trạng thái

🟡 In Progress. Đã lên board 2026-12-27: 25 issue mới [#309](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/309) → [#333](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/333) và 4 task PMS mang sang [#299](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) → [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08 Sprint 5 Task Breakdown]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|PLAN-M2-03 Squad Milestone Planning]] · [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|PLAN-M2-04 Sprint Task Breakdown]]
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/00-index|PLAN-M2-10 UI Mock Screen Acceptance]]
