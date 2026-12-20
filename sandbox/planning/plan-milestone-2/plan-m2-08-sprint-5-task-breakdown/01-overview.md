---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, overview, pps]
aliases: [PLAN-M2-08 Overview, Sprint 5 Overview]
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🧭 PLAN-M2-08 Overview - Sprint 5

> [!abstract] TL;DR
> Sprint 3, 4 dùng cho infra và PMS nên Sprint 5 là sprint code đầu tiên. Mục tiêu: **luồng chính chạy trên `main`** (đăng nhập, phòng, tìm kiếm, booking, rating, sự kiện) bằng các US W1. W2, W3 và bonus sang Sprint 6. Tải lệch mạnh về một owner (47 h): cần chia lại ở Sprint Planning.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sprint 3, 4 thực tế]] |
| 2 | [[#2. Sprint goal]] |
| 3 | [[#3. Phạm vi]] |
| 4 | [[#4. Lịch còn lại của M2]] |
| 5 | [[#5. Rủi ro]] |
| 6 | [[#6. Việc đồng bộ với PLAN-M2-03, PLAN-M2-04]] |

## 1. Sprint 3, 4 thực tế

| Sprint                   | Kế hoạch (PLAN-M2-04)              | Thực tế (2026-12-19)                                                                                                                                                                                                                            |
| ------------------------ | ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sprint 3 (07/12 → 15/12) | Nền móng, đồng bộ 3 squad, cổng G1 | Branding, repo FE và BE, CI, contract PMS; 7 task còn mở trên board (S3-01, 06, 07, 09, 11, 18, 20)                                                                                                                                             |
| Sprint 4 (16/12 → 22/12) | Code xong 57 US, cổng G2           | Rollout infra và CI/CD ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index\|PLAN-M2-07]], [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/00-index\|HO-M2-07]]) và PMS Integration; **0/67 US đóng** |

Đã có sẵn cho dev: merge vào `main` là tự deploy, 15 PostgreSQL, 4 Redis, Elasticsearch, Kafka, SMTP Resend, R2, Google OAuth client, Datadog, manual onboarding.

## 2. Sprint goal

> [!important] Cuối Sprint 5, trên `https://app-pp.roomscanner.me`
> Provider đăng ký, đăng nhập, tạo chi nhánh và phòng có ảnh; Search trả provider và phòng còn trống; booking tạo từ message mẫu và lễ tân duyệt được; rating, sự kiện, PMS replica nhận event. Có seed data VN, TH.

Điều kiện kiểm: DoD sprint SG1 → SG6 ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done#3. DoD sprint|04 DoD §3]].

## 3. Phạm vi

| Vào Sprint 5 | Ra khỏi Sprint 5 |
|---|---|
| Mọi US **W1** của 10 Epic service và Epic chung | US W2, W3, bonus 🎁 (Sprint 6, chờ PQ-904) |
| M2-01.2 (Gateway kiểm JWE), M2-02.5 (logout) dù là W2: cần cho chuỗi đăng nhập và S11-7 | M2-04.1 mua gói PMS: cần PayPal Sandbox (TD-07 hoãn) |
| Việc treo từ PLAN-M2-07: TD-08 `/privacy`, S11-7, monitor Datadog, `setup-db-viewer -Via` | M2-02.7 Google SSO (W3), redirect URI Google |
| Khởi động: onboarding, đóng Sprint 3, đồng bộ lịch | M2-12.1 giai đoạn GĐ5 → GĐ7, M2-14 report |

Quy tắc chọn: US có AC kiểm được trên `main` trong sprint và không phụ thuộc CP xong infra. Task phụ thuộc CP thì kiểm bằng message mẫu (03 Dependencies §4).

## 4. Lịch còn lại của M2

Đề xuất, chốt ở PQ-901 rồi ghi vào PLAN-M2-03 (task S5-03).

| Sprint | Ngày | Trọng tâm |
|---|---|---|
| **Sprint 5** | 23/12 → 29/12 | US W1: luồng chính chạy trên `main` |
| Sprint 6 | 30/12 → 05/01 | US W2, E2E với CP và Shared PMS (M2-13.2), PMS v1.1 cho Squad 4 |
| Sprint 7 | 06/01 → 13/01 18:00 | W3, bonus nếu kịp; **tolerance 09/01**; đóng băng, report, nộp |

## 5. Rủi ro

| Rủi ro | Ảnh hưởng | Giảm |
|---|---|---|
| Owner Epic Catalogue, Search, Booking là một người: 47 h trong 1 tuần | Đường găng sự kiện dữ liệu trễ, Search không có dữ liệu | Chia lại ở Sprint Planning (PQ-902) |
| Epic M2-11 (web app), M2-12, M2-13 chưa có owner | Mọi trang FE chờ S5-15, S5-16 | Chốt owner ngày đầu sprint (PQ-903) |
| CP chưa có client Kafka | Không E2E được search, booking | Message mẫu theo D06; E2E dời Sprint 6 |
| Giáng sinh (24/12, 25/12) và Tết dương lịch (01/01) | Ít giờ làm hơn | Đợt deadline 1 là 24/12 cho việc nền |
| Free tier: Resend 100 mail/ngày | Test đăng ký nhiều lần bị chặn | Test ở local với Mailpit, `main` chỉ kiểm cuối |

## 6. Việc đồng bộ với PLAN-M2-03, PLAN-M2-04

AGENTS §3j: lịch chỉ đổi ở PLAN-M2-03 rồi đồng bộ xuống. Task S5-03 làm các việc sau, **trước** khi tạo issue Sprint 5:

1. PLAN-M2-03: ghi T1, T2 thực tế (mục 1), lịch mới (mục 4), dời cổng G2 → G5.
2. PLAN-M2-04: bảng tuần → sprint mới, Sprint Allocation mới cho 67 US, nhật ký đồng bộ; ghi "backlog từ Sprint 5 ở PLAN-M2-08".
3. AGENTS §3j: thêm PLAN-M2-08 là nơi giữ backlog từ Sprint 5.
4. Status Tracking: dòng PLAN-M2-03, PLAN-M2-04, PLAN-M2-08.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview|PLAN-M2-04 Overview]] (quy ước board, quy tắc đồng bộ)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|PLAN-M2-07 Plan Status Tracking]]
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-pending-questions/00-index|Pending Questions]]
