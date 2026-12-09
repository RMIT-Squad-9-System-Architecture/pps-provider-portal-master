---
id: PLAN-M2-02
tags: [planning, milestone-2, backlog, epic, user-story, pps]
aliases: [PLAN-M2-02 Overview, M2 Epic and User Story Overview]
---
# 🧩 PLAN-M2-02 Overview - Epic và User Story Milestone 2

> [!abstract] Tóm tắt
> Milestone 2 là code và deploy. Backlog chia **14 Epic**: 10 Epic theo service (đúng bảng service owner chốt 2026-12-03) và 4 Epic chung (nền web app, deploy, seed data + tích hợp, report). Mỗi Epic tách thành **User Story (US)**, tổng **67 US**, mỗi US gắn requirement ID của SRS/Common và một **wave** ưu tiên. Tất cả đã log lên [GitHub Project](https://github.com/orgs/RMIT-Squad-9-System-Architecture/projects/1): Epic nhãn `epic`, US nhãn `user-story` và là **sub-issue** của Epic.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/00-index|🏠 PLAN-M2-02]] · [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|User Stories]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Căn cứ]] |
| 2 | [[#2. Cách chia Epic và US]] |
| 3 | [[#3. Danh sách Epic]] |
| 4 | [[#4. Khối lượng theo người]] |
| 5 | [[#5. Quy ước trên board]] |
| 6 | [[#6. Còn để ngỏ]] |

## 1. Căn cứ

| Nguồn | Dùng cho |
|---|---|
| [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning\|Sprint 2 Planning]], quyết định #5, #6 (bổ sung 2026-12-03) | Owner của từng Epic service |
| [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog#3.6. Service owner cho Milestone 2 (2026-12-03)\|Sprint 2 Backlog §3.6]] | Mã M2-01 → M2-10, issue #145 → #154 (nay là Epic) |
| [[assignment-requirements/vi/03-provider-portal-srs-vi\|PP SRS]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|Traceability matrix D01]] | Requirement ID → service → US |
| [[assignment-requirements/milestone-2/01-milestone-2-overview\|Milestone 2 Overview]] | Rubric M2, seed data, GitHub statistics, Contribution Declaration |
| [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index\|PLAN-M2-01]] | Epic M2-12 chỉ trỏ về roadmap GĐ0 → GĐ7, không tách lại (AGENTS §3f) |

## 2. Cách chia Epic và US

1. **Epic = một service** (hoặc một mảng chung). Owner Epic là owner service; người đó làm cả backend lẫn phần frontend của service (trang, hook, service gọi API), nên mỗi US là **một lát cắt dọc FE + BE** chạy được.
2. **US viết theo mẫu** "As a <vai trò>, I want <...>, so that <...>", có acceptance criteria và cột requirement ID. Mọi ID Ultimo và ID cấp dưới còn hiệu lực trong ma trận D01 đều nằm trong ít nhất một US (ID bị thay ở D01 §3.4 không có US riêng).
3. **Wave** (ưu tiên khi xếp sprint, không phải sprint):
   - **W1**: chức năng Simplex và nền móng các wave sau cần (route Gateway, Discovery, snapshot Kafka, shell web app).
   - **W2**: chức năng Medium.
   - **W3**: Ultimo và bonus 🎁 ([[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]]: vẫn làm cả 4 bonus).
4. US làm theo design M1 đã chốt; muốn đổi thiết kế thì viết rationale trước (AGENTS §4).

## 3. Danh sách Epic

| Epic | Issue | Tên | Owner | Số US | W1 / W2 / W3 | Design nguồn |
|---|---|---|---|---|---|---|
| M2-01 | [#145](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/145) | API Gateway | Luong Chi Bach | 5 | 2 / 1 / 2 | D07, D08 |
| M2-02 | [#146](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/146) | Account Service | Luong Chi Bach | 12 | 5 / 3 / 4 | D04 cluster A, D05, D07, D08, D19 |
| M2-03 | [#147](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/147) | i18n (en / vi / th) on the web app | Luong Chi Bach | 2 | 1 / 1 / 0 | D09 F11 (design by Tran Dinh Hai, PR #125) |
| M2-04 | [#148](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/148) | PMS Integration Service | Tran Nhat Minh + Tran Dinh Hai | 5 | 2 / 2 / 1 | D11, D18, pms-master contract |
| M2-05 | [#149](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/149) | Room Catalogue Service | Tran Nhat Minh | 8 | 6 / 2 / 0 | D20, D04 cluster B, D19 |
| M2-06 | [#150](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/150) | Search Service | Tran Nhat Minh | 7 | 4 / 1 / 2 | D05 section 7, D06, CL-02, CL-04 |
| M2-07 | [#151](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/151) | Booking Service (Reservation + Payment/Escrow) | Tran Nhat Minh | 8 | 3 / 3 / 2 | D10, D04 cluster C, D14 S1, S3 |
| M2-08 | [#152](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/152) | Rating Service | Tran Dinh Hai | 4 | 2 / 1 / 1 | D04 cluster C, D06 |
| M2-09 | [#153](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/153) | Event Notification Service | Tran Dinh Hai | 4 | 2 / 0 / 2 | D04 cluster C, D06, D14 WT-06 |
| M2-10 | [#154](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/154) | Discovery Service | Tran Dinh Hai | 2 | 2 / 0 / 0 | D07 section 4, D08 L2 |
| M2-11 | [#155](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/155) | Web app foundation and headless components | [CẦN ĐIỀN] | 4 | 2 / 2 / 0 | D09, D12, D13 |
| M2-12 | [#156](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/156) | Deployment (PLAN-M2-01 stages GD0 to GD7) | [CẦN ĐIỀN] | 1 | 1 / 0 / 0 | D15, PLAN-M2-01 |
| M2-13 | [#157](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/157) | Seed data and partner integration tests | [CẦN ĐIỀN] | 2 | 1 / 1 / 0 | API contract, D16 |
| M2-14 | [#158](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/158) | M2 report, GitHub statistics and contribution | [CẦN ĐIỀN] | 3 | 0 / 2 / 1 | M2 overview |

## 4. Khối lượng theo người

Đếm theo số US (chưa có effort). US của PMS Integration (M2-04) tính cho cả Minh và Hải.

| Thành viên | Epic | Tổng US | W1 | W2 | W3 |
|---|---|---|---|---|---|
| Luong Chi Bach | M2-01, M2-02, M2-03 | 19 | 8 | 5 | 6 |
| Tran Nhat Minh | M2-04, M2-05, M2-06, M2-07 | 28 | 15 | 8 | 5 |
| Tran Dinh Hai | M2-04, M2-08, M2-09, M2-10 | 15 | 8 | 3 | 4 |
| Chưa giao ([CẦN ĐIỀN]) | M2-11, M2-12, M2-13, M2-14 | 10 | 4 | 5 | 1 |

> [!warning] Lệch khối lượng
> Theo số US, Minh nhiều nhất (28, gồm 3 service lớn và PMS chung), Hải ít nhất (15). Số US chưa phản ánh effort: Account (12 US) có nhiều luồng bảo mật, Discovery chỉ 2 US. Ở Sprint Planning M2 cần ước lượng effort từng US và giao 4 Epic chung (M2-11 → M2-14) để cân lại; contribution M2 tính theo đóng góp thực, rubric trừ điểm theo tỷ lệ đóng góp.

## 5. Quy ước trên board

| Mục | Quy ước |
|---|---|
| Tiêu đề | Epic: `[EPIC M2-NN] <tên>` · US: `[M2-NN.k] <tên>` |
| Nhãn | `epic`, `user-story` |
| Quan hệ | US là sub-issue của Epic (thanh "Sub-issues progress" trên board) |
| Milestone / Status / Deadline | "Milestone 2" · Product Backlog · 13/01/2027 |
| Sprint, Reviewer, Effort | Sprint đã gán 2026-12-09 theo [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/02-sprint-allocation\|PLAN-M2-04 Sprint Allocation]] (field Sprint có thêm Sprint 3 → 7); reviewer, effort điền ở từng Sprint Planning M2 |
| Task kỹ thuật nhỏ | Tạo khi vào sprint, làm sub-issue của US |

## 6. Còn để ngỏ

| # | Việc | Ai chốt |
|---|---|---|
| 1 | Owner Epic M2-11 (nền web app), M2-12 (deploy), M2-13 (seed data, tích hợp), M2-14 (report, contribution) | Team, ở Sprint Planning M2 |
| 2 | Lịch sprint M2 (05/12/2026 → 13/01/2027), reviewer, effort từng US | Team, ở Sprint Planning M2 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
- [[sandbox/status-tracking|Status Tracking]]
