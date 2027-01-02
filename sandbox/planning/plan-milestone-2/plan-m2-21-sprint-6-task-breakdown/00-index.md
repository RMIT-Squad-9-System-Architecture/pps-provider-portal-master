---
id: PLAN-M2-21
tags: [moc, planning, milestone-2, sprint, sprint-6, backlog, pps]
aliases: [PLAN-M2-21, Sprint 6 Task Breakdown, Breakdown Sprint 6]
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 🧱 PLAN-M2-21 - Sprint 6 Task Breakdown (Mục lục)

> [!abstract] Phạm vi
> Sprint 6: bắt đầu 28/12, code merge và deploy xong việc 🔴 **hết 02/01** (riêng S6-07, S6-08 hết 04/01), việc 🟡 và nợ cuối **hết 05/01**; trả hết nợ rồi mới test một đợt 06/01 → 07/01, sửa lỗi 08/01. Làm nốt việc Sprint 5 còn lại, trả nợ kỹ thuật theo khối `I0x-TD`, thêm các US còn thiếu. Mỗi màn có một testing task `T0x`. Chia theo domain màn như Sprint 5.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · ← [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08 Sprint 5]]

## 👥 Giao việc theo domain

PIC, giờ và deadline đã chốt ở [[pps-provider-portal-master/meeting-minutes/sprint-6-27-12-2026/01-2026-12-27-sprint-planning|Sprint 6 Planning 27/12]]. Trạng thái Sprint 5 tính tới 27/12. **Đổi PIC 28/12:** S6-17, S6-10, INF-TD-01 chuyển từ Tran Dinh Hai sang Luong Chi Bach (14 h). **Đổi PIC 29/12:** mọi việc còn lại của Tran Dinh Hai (37.5 h) chuyển sang Luong Chi Bach, trừ INF-TD-03 vì phải cài trên laptop của Tran Dinh Hai; 5 nợ PayPal TD-29NN chuyển sang Tran Nhat Minh, thêm 8 h; deadline xếp lại theo [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt|Gantt]]. **Đổi hạn 02/01:** S6-07, S6-08 lùi từ 01/01 sang 04/01; S6-10 phải làm sau hai việc này nên lùi từ 03/01 sang 05/01.

| Domain | Sprint 5 | Nợ trả | Việc Sprint 6 | Giờ | PIC | Deadline |
|---|---|---|---|---|---|---|
| Việc chung | - | INF-TD: 5 nợ | S6-02, S6-17 | 20 h | Luong Chi Bach; INF-TD-03: Tran Dinh Hai | 05/01 23:59 (INF-TD-11 trả cuối) |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/01-auth-profile\|I01 Auth & Profile]] | ✅ lên `main` 18 · ⬜ chưa làm 2 | I01-TD: 3 nợ | - | 9 h | Tran Nhat Minh | 01/01 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/02-dashboard-notifications\|I02 Tổng quan & thông báo]] | ⬜ chưa làm 2 | Không có | S5-26, S5-27 | 3.5 h | Luong Chi Bach | 02/01 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/03-properties\|I03 Properties & Search]] | ✅ lên `main` 11 | I03-TD: 7 nợ | S6-04, S6-06 | 19.5 h | Luong Chi Bach | 04/01 23:59, I03-TD: 02/01 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/04-discounts\|I04 Discounts]] | ✅ lên `main` 2 | I04-TD: 1 nợ | - | 1 h | Luong Chi Bach | 29/12 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/05-bookings\|I05 Bookings]] | ✅ lên `main` 6 | I05-TD: 4 nợ | S6-07, S6-08, S6-10 | 19 h | Luong Chi Bach | 05/01 23:59; S6-07, S6-08: 04/01; I05-TD: 02/01 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/06-ratings\|I06 Ratings & Event]] | ✅ lên `main` 7 | I06-TD: 3 nợ | S6-11 | 6 h | Luong Chi Bach | 02/01 23:59, I06-TD: 02/01 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/07-pms\|I07 PMS]] | ⬜ chưa làm 4 | TD-2901, TD-2903, TD-2905, TD-2906 | S5-57, S5-54, S5-55, S5-56, S6-13, S6-14, S6-15, S6-16 | 35.5 h | Tran Nhat Minh | 06/01 23:59 |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index\|Testing T01 → T07]] | - | - | T01 → T07 | 20.5 h | Luong Chi Bach; T07: Tran Nhat Minh | 07/01 23:59, bắt đầu 06/01 |
| **Tổng** | | **28 nợ** | **18 task, 7 testing** | **134 h** (🔴 80.5 h · 🟡 53.5 h) | Minh 48.5 h · Hải 1 h · Bách 84.5 h | |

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
| 10 | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/10-s6-17-code-cleanup\|S6-17 Dọn code]] | Việc của Luong Chi Bach; đã tách thành [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/00-index\|PLAN-M2-36]] |

![[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies-chart-v9.excalidraw|1000]]

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]; plan này không đổi design.

## 📊 Trạng thái

🟡 In Progress. Đã lên board 2026-12-27: 25 issue mới [#309](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/309) → [#333](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/333) và 4 task PMS mang sang [#299](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) → [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302). Ngày 29/12 thêm 5 issue nợ PayPal [#339](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/339) → [#343](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/343) (TD-2901, TD-2903 → TD-2906).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08 Sprint 5 Task Breakdown]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|PLAN-M2-03 Squad Milestone Planning]] · [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|PLAN-M2-04 Sprint Task Breakdown]]
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/00-index|PLAN-M2-10 UI Mock Screen Acceptance]]
