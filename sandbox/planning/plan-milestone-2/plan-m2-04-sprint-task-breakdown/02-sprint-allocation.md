---
id: PLAN-M2-04
tags: [planning, milestone-2, sprint, epic, user-story, pps]
aliases: [Sprint Allocation M2, PLAN-M2-04 Sprint Allocation]
status: Draft
created: 2026-12-09
updated: 2026-12-09
---
# 🗂️ PLAN-M2-04 Sprint Allocation - Epic và US theo sprint

> [!abstract] Tóm tắt
> 67 US và 14 Epic của PLAN-M2-02 được gán vào sprint **phải xong**, theo việc của Squad 9 từng tuần trong PLAN-M2-03 §5: Sprint 3 có 1 US (shell web app), **Sprint 4 có 57 US** (PLAN-M2-03: T2 code xong mọi tính năng, kể cả PMS Integration), Sprint 5 có 3, Sprint 6 có 2, Sprint 7 có 4. Epic lấy sprint của US xong muộn nhất.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|🏠 PLAN-M2-04]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview|Overview]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|Sprint 3 Backlog]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Cách xếp]] |
| 2 | [[#2. US theo sprint]] |
| 3 | [[#3. Epic theo sprint]] |
| 4 | [[#4. Tổng hợp và rủi ro]] |

## 1. Cách xếp

| # | Quy tắc | Căn cứ PLAN-M2-03 |
|---|---|---|
| 1 | US là nền FE để repo chạy local → Sprint 3 | §5 T1: khởi tạo repo FE từ branding, cổng G1 |
| 2 | Mọi US tính năng (W1, W2, W3, cả 🎁) → Sprint 4 | §5 T2: code xong mọi US, gồm PMS Integration; cổng G2 |
| 3 | US cần môi trường cloud hoặc chỉ làm được sau khi deploy → Sprint 5 | §5 T3: deploy, seed data, sửa regression; cổng G3 |
| 4 | US cần drill (GĐ5) hoặc PMS v1.1 → Sprint 6 | §5 T4, §8: GĐ5 drill; G4 Squad 4 end-to-end với v1.1 |
| 5 | US nộp bài và deploy trọn GĐ7 → Sprint 7 | §5 T5: đóng băng, ZIP (GĐ7) |
| 6 | Wave vẫn là thứ tự ưu tiên **trong** sprint: W1 → W2 → W3 | §8 rủi ro: W3 có thể trượt sang Sprint 5, không quá G3 |

## 2. US theo sprint

### 2.1. Sprint 3 (T1, 07/12 → 15/12) - 1 US

| US | Issue | Tên | Wave | Lý do |
|---|---|---|---|---|
| M2-11.1 | [#216](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/216) | App shell, routing and auth guard | W1 | Khởi tạo FE từ branding (D01), repo FE chạy local ở G1 |

Các việc khác của T1 (branding, repo BE, git flow, VM, contract v1.0, mock, đánh giá design change) là **task** của Sprint 3, gắn dưới M2-11.1, M2-12.1, M2-13.1 hoặc Epic M2-04 ([[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|Sprint 3 Backlog]]).

### 2.2. Sprint 4 (T2, 16/12 → 22/12) - 57 US

| Epic | US (issue) | Số US |
|---|---|---|
| M2-01 API Gateway | M2-01.1 (#159), M2-01.2 (#160), M2-01.3 (#161), M2-01.4 (#162) | 4 |
| M2-02 Account | M2-02.1 → M2-02.12 (#164 → #175) | 12 |
| M2-03 i18n | M2-03.1 (#176), M2-03.2 (#177) | 2 |
| M2-04 PMS Integration | M2-04.1 → M2-04.5 (#178 → #182); **ưu tiên trước** vì D04 cần PMS thật trước 22/12 | 5 |
| M2-05 Room Catalogue | M2-05.1 → M2-05.8 (#183 → #190) | 8 |
| M2-06 Search | M2-06.1 → M2-06.7 (#191 → #197) | 7 |
| M2-07 Booking | M2-07.1 → M2-07.6 (#198 → #203), M2-07.8 (#205) | 7 |
| M2-08 Rating | M2-08.1 → M2-08.4 (#206 → #209) | 4 |
| M2-09 Event Notification | M2-09.1 → M2-09.4 (#210 → #213) | 4 |
| M2-10 Discovery | M2-10.1 (#214), M2-10.2 (#215) | 2 |
| M2-11 Web app foundation | M2-11.2 (#217), M2-11.3 (#218) | 2 |

### 2.3. Sprint 5 (T3, 23/12 → 29/12) - 3 US

| US | Issue | Tên | Lý do |
|---|---|---|---|
| M2-07.7 | [#204](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/204) | Standby Booking instance and shards | Failover giữa hai instance chỉ kiểm được khi đã deploy Máy 1, 2 (GĐ4) |
| M2-11.4 | [#219](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/219) | Usability pass with Nielsen heuristics | Rà trên bản chạy đủ trang, cùng đợt sửa regression |
| M2-13.1 | [#221](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/221) | Seed data for every core feature | G3: seed data đủ; seed ID chung đã chốt ở Sprint 3 (task S3-13) |

### 2.4. Sprint 6 (T4, 30/12 → 05/01) - 2 US

| US | Issue | Tên | Lý do |
|---|---|---|---|
| M2-01.5 | [#163](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/163) | Per-instance circuit breakers and single retry | AC cần failover drill (GĐ5, T4). Code breaker làm ở Sprint 4 cùng Gateway |
| M2-13.2 | [#222](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/222) | End-to-end checks with CP and the Shared PMS | D05 test trên cloud (T3) rồi G4 chạy với PMS v1.1 (T4) |

### 2.5. Sprint 7 (T5, 06/01 → 13/01) - 4 US

| US | Issue | Tên | Lý do |
|---|---|---|---|
| M2-12.1 | [#220](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/220) | Follow PLAN-M2-01 stages GD0 to GD7 | Trải mọi sprint (GĐ1 → GĐ2 ở Sprint 3, GĐ3 Sprint 4, GĐ4 Sprint 5, GĐ5 → GĐ6 Sprint 6); xong khi GĐ7 xong |
| M2-14.1 | [#223](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/223) | M2 report with GitHub statistics | Viết dần từ Sprint 5; xong khi nộp |
| M2-14.2 | [#224](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/224) | Contribution Declaration for Milestone 2 | Điền khi task đã chốt |
| M2-14.3 | [#225](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/225) | Presentation and interview preparation | Tuần ôn thi |

## 3. Epic theo sprint

Field Sprint chỉ chọn được một giá trị, nên Epic ghi sprint của US **xong muộn nhất**; cột "Trải từ" cho biết Epic bắt đầu sprint nào.

| Epic | Issue | Tên | Trải từ | Sprint (xong) |
|---|---|---|---|---|
| M2-01 | [#145](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/145) | API Gateway | Sprint 4 | **Sprint 6** |
| M2-02 | [#146](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/146) | Account Service | Sprint 4 | **Sprint 4** |
| M2-03 | [#147](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/147) | i18n | Sprint 4 | **Sprint 4** |
| M2-04 | [#148](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/148) | PMS Integration Service | Sprint 3 (contract, mock) | **Sprint 4** |
| M2-05 | [#149](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/149) | Room Catalogue Service | Sprint 4 | **Sprint 4** |
| M2-06 | [#150](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/150) | Search Service | Sprint 4 | **Sprint 4** |
| M2-07 | [#151](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/151) | Booking Service | Sprint 4 | **Sprint 5** |
| M2-08 | [#152](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/152) | Rating Service | Sprint 4 | **Sprint 4** |
| M2-09 | [#153](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/153) | Event Notification Service | Sprint 4 | **Sprint 4** |
| M2-10 | [#154](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/154) | Discovery Service | Sprint 4 | **Sprint 4** |
| M2-11 | [#155](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/155) | Web app foundation | Sprint 3 | **Sprint 5** |
| M2-12 | [#156](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/156) | Deployment | Sprint 3 | **Sprint 7** |
| M2-13 | [#157](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/157) | Seed data and partner integration tests | Sprint 3 (seed ID) | **Sprint 6** |
| M2-14 | [#158](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/158) | M2 report and contribution | Sprint 5 | **Sprint 7** |

## 4. Tổng hợp và rủi ro

| Sprint | Số US | Epic xong trong sprint |
|---|---|---|
| Sprint 3 | 1 | - |
| Sprint 4 | 57 | M2-02, 03, 04, 05, 06, 08, 09, 10 |
| Sprint 5 | 3 | M2-07, M2-11 |
| Sprint 6 | 2 | M2-01, M2-13 |
| Sprint 7 | 4 | M2-12, M2-14 |
| **Tổng** | **67** | 14 |

> [!warning] Sprint 4 rất nặng
> 57 US trong một tuần là đúng ý PLAN-M2-03 (T2 code xong mọi tính năng) nhưng rủi ro cao. Cách lùi đã có ở PLAN-M2-03 §8: làm theo wave W1 → W2 → W3; US W3 chưa xong thì chuyển sang Sprint 5, **không quá G3 (29/12)**. Khi chuyển, sửa bảng này và board cùng đợt, ghi nhật ký ở [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview#5. Nhật ký đồng bộ|Overview §5]].

> [!info] Việc chưa có US
> PLAN-M2-03 giao Squad 9 dựng **Shared PMS thật** (D04, trước 22/12), đưa PMS lên cloud (D05) và ra **contract v1.1** cho Squad 4 (D07). PLAN-M2-02 chỉ có US phía PP (M2-04), chưa có US cho chính Shared PMS. PQ-402 hủy 2026-12-19.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan#5. Việc của từng squad theo tuần|PLAN-M2-03 §5 Việc theo tuần]]
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/05-pending-questions/00-index|PLAN-M2-04 Pending Questions]]
