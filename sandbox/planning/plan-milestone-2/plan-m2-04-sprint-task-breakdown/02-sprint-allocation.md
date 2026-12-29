---
id: PLAN-M2-04
tags: [planning, milestone-2, sprint, epic, user-story, pps]
aliases: [Sprint Allocation M2, PLAN-M2-04 Sprint Allocation]
status: Draft
created: 2026-12-09
updated: 2026-12-29
---
# 🗂️ PLAN-M2-04 Sprint Allocation - Epic và US theo sprint

> [!abstract] Tóm tắt
> 67 US và 14 Epic được gán vào sprint **phải xong**, khớp với board ngày 29/12: Sprint 3 có 1 US, Sprint 4 có 4, **Sprint 5 có 42**, **Sprint 6 có 16**, Sprint 7 có 4. Epic lấy sprint của US xong muộn nhất.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|🏠 PLAN-M2-04]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview|Overview]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|Sprint 3 Backlog]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Cách xếp]] |
| 2 | [[#2. US theo sprint]] |
| 3 | [[#3. Epic theo sprint]] |
| 4 | [[#4. Tổng hợp và rủi ro]] |

## 1. Cách xếp

> [!note] Đây là cách xếp ban đầu, ngày 09/12
> Kế hoạch lúc đó là code xong mọi tính năng ở Sprint 4. Thực tế phần lớn tính năng làm ở Sprint 5, phần còn lại ở Sprint 6. Bảng ở mục 2, 3 và 4 là bản thực tế.

| # | Quy tắc | Căn cứ PLAN-M2-03 |
|---|---|---|
| 1 | US là nền FE để repo chạy local → Sprint 3 | §5 T1: khởi tạo repo FE từ branding, cổng G1 |
| 2 | Mọi US tính năng (W1, W2, W3, cả 🎁) → Sprint 4 | §5 T2: code xong mọi US, gồm PMS Integration; cổng G2 |
| 3 | US cần môi trường cloud hoặc chỉ làm được sau khi deploy → Sprint 5 | §5 T3: deploy, seed data, sửa regression; cổng G3 |
| 4 | US cần drill (GĐ5) hoặc PMS v1.1 → Sprint 6 | §5 T4, §8: GĐ5 drill; G4 Squad 4 end-to-end với v1.1 |
| 5 | US nộp bài và deploy trọn GĐ7 → Sprint 7 | §5 T5: đóng băng, ZIP (GĐ7) |
| 6 | Wave vẫn là thứ tự ưu tiên **trong** sprint: W1 → W2 → W3 | §8 rủi ro: W3 có thể trượt sang Sprint 5, không quá G3 |

## 2. US theo sprint

Lấy từ field Sprint trên board ngày 29/12.

### 2.1. Sprint 3 (07/12 → 15/12) - 1 US

| Epic | US (issue) | Số US |
|---|---|---|
| M2-11 Web app foundation and headless components | [M2-11.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/216) | 1 |

### 2.2. Sprint 4 (16/12 → 20/12) - 4 US

| Epic | US (issue) | Số US |
|---|---|---|
| M2-03 i18n | [M2-03.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/176), [M2-03.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/177) | 2 |
| M2-11 Web app foundation and headless components | [M2-11.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/217), [M2-11.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/218) | 2 |

### 2.3. Sprint 5 (21/12 → 29/12) - 42 US

| Epic | US (issue) | Số US |
|---|---|---|
| M2-01 API Gateway | [M2-01.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/159), [M2-01.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/160), [M2-01.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/161), [M2-01.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/162) | 4 |
| M2-02 Account | [M2-02.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/164), [M2-02.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/165), [M2-02.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/166), [M2-02.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/167), [M2-02.5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/168), [M2-02.6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/169), [M2-02.7](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/170), [M2-02.8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/171), [M2-02.9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/172), [M2-02.10](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/173), [M2-02.11](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/174), [M2-02.12](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/175) | 12 |
| M2-05 Room Catalogue | [M2-05.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/183), [M2-05.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/184), [M2-05.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/185), [M2-05.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/186), [M2-05.5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/187), [M2-05.6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/188), [M2-05.7](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/189), [M2-05.8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/190) | 8 |
| M2-06 Search | [M2-06.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/191), [M2-06.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/192), [M2-06.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/193), [M2-06.7](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/197) | 4 |
| M2-07 Booking | [M2-07.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/198), [M2-07.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/199), [M2-07.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/200), [M2-07.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/201) | 4 |
| M2-08 Rating | [M2-08.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/206), [M2-08.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/207), [M2-08.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/208), [M2-08.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/209) | 4 |
| M2-09 Event Notification | [M2-09.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/210), [M2-09.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/211) | 2 |
| M2-10 Discovery | [M2-10.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/214), [M2-10.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/215) | 2 |
| M2-11 Web app foundation and headless components | [M2-11.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/219) | 1 |
| M2-13 Seed data and partner integration tests | [M2-13.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/221) | 1 |

### 2.4. Sprint 6 (28/12 → 08/01) - 16 US

| Epic | US (issue) | Số US |
|---|---|---|
| M2-01 API Gateway | [M2-01.5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/163) | 1 |
| M2-04 PMS Integration | [M2-04.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/178), [M2-04.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/179), [M2-04.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/180), [M2-04.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/181), [M2-04.5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/182) | 5 |
| M2-06 Search | [M2-06.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/194), [M2-06.5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/195), [M2-06.6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/196) | 3 |
| M2-07 Booking | [M2-07.5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/202), [M2-07.6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/203), [M2-07.7](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/204), [M2-07.8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/205) | 4 |
| M2-09 Event Notification | [M2-09.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/212), [M2-09.4](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/213) | 2 |
| M2-13 Seed data and partner integration tests | [M2-13.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/222) | 1 |

M2-01.5 và M2-13.2 xếp ở Sprint 6 từ đầu. 11 US được hoãn sang đây ở Sprint 5 Planning 21/12. M2-04.1, M2-04.2, M2-04.5 chuyển sang ngày 27/12 vì Sprint 5 chưa làm kịp. Bốn US M2-01.5, M2-06.5, M2-07.7, M2-09.4 đã deploy, chờ test.

### 2.5. Sprint 7 (09/01 → 13/01 18:00) - 4 US

| Epic | US (issue) | Số US |
|---|---|---|
| M2-12 Deployment | [M2-12.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/220) | 1 |
| M2-14 M2 report, GitHub statistics and contribution | [M2-14.1](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/223), [M2-14.2](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/224), [M2-14.3](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/225) | 3 |

## 3. Epic theo sprint

Field Sprint chỉ chọn được một giá trị, nên Epic ghi sprint của US **xong muộn nhất**; cột "Trải từ" cho biết Epic bắt đầu sprint nào.

| Epic | Issue | Tên | Trải từ | Sprint (xong) |
|---|---|---|---|---|
| M2-01 | [#145](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/145) | API Gateway | Sprint 5 | **Sprint 6** |
| M2-02 | [#146](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/146) | Account Service | Sprint 5 | **Sprint 5** |
| M2-03 | [#147](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/147) | i18n | Sprint 4 | **Sprint 4** |
| M2-04 | [#148](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/148) | PMS Integration Service | Sprint 3 (contract, mock) | **Sprint 6** |
| M2-05 | [#149](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/149) | Room Catalogue Service | Sprint 5 | **Sprint 5** |
| M2-06 | [#150](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/150) | Search Service | Sprint 5 | **Sprint 6** |
| M2-07 | [#151](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/151) | Booking Service | Sprint 5 | **Sprint 6** |
| M2-08 | [#152](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/152) | Rating Service | Sprint 5 | **Sprint 5** |
| M2-09 | [#153](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/153) | Event Notification Service | Sprint 5 | **Sprint 6** |
| M2-10 | [#154](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/154) | Discovery Service | Sprint 5 | **Sprint 5** |
| M2-11 | [#155](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/155) | Web app foundation | Sprint 3 | **Sprint 5** |
| M2-12 | [#156](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/156) | Deployment | Sprint 3 | **Sprint 7** |
| M2-13 | [#157](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/157) | Seed data and partner integration tests | Sprint 3 (seed ID) | **Sprint 6** |
| M2-14 | [#158](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/158) | M2 report and contribution | Sprint 5 | **Sprint 7** |

## 4. Tổng hợp và rủi ro

| Sprint | Số US | Epic xong trong sprint |
|---|---|---|
| Sprint 3 | 1 | - |
| Sprint 4 | 4 | M2-03 |
| Sprint 5 | 42 | M2-02, M2-05, M2-08, M2-10, M2-11 |
| Sprint 6 | 16 | M2-01, M2-04, M2-06, M2-07, M2-09, M2-13 |
| Sprint 7 | 4 | M2-12, M2-14 |
| **Tổng** | **67** | 14 |

> [!warning] Sprint 6 còn nặng
> Còn trọn phần PMS và các US hoãn từ Sprint 5. Luật cắt ở [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/01-overview|PLAN-M2-21 Overview]]: tới hết 02/01 còn việc 🔴 thì chuyển việc 🟡 và 🎁 sang Sprint 7. Khi chuyển, sửa note này và board cùng đợt, ghi nhật ký ở [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview#5. Nhật ký đồng bộ|Overview §5]].

> [!info] Việc chưa có US
> PLAN-M2-03 giao Squad 9 dựng **Shared PMS thật** (D04, trước 22/12), đưa PMS lên cloud (D05) và ra **contract v1.1** cho Squad 4 (D07). PLAN-M2-02 chỉ có US phía PP (M2-04), chưa có US cho chính Shared PMS. PQ-402 hủy 2026-12-19.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan#5. Việc của từng squad theo tuần|PLAN-M2-03 §5 Việc theo tuần]]
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/05-pending-questions/00-index|PLAN-M2-04 Pending Questions]]
