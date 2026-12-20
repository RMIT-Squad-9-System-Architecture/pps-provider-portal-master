---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, overview, pps]
aliases: [PLAN-M2-08 Overview, Sprint 5 Overview]
status: Draft
created: 2026-12-19
updated: 2026-12-20
---
# 🧭 PLAN-M2-08 Overview - Sprint 5

> [!abstract] TL;DR
> Sprint 5 là sprint code đầu tiên. UI mock đã có đủ 9 màn, nên mục tiêu là **mọi tính năng trên UI chạy bằng backend thật trên `main`**, nghiệm thu ngày 29/12 và cải tiến ở Sprint 6.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|Screen Domains]]

## 1. Sprint 3, 4 thực tế

| Sprint | Kế hoạch (PLAN-M2-04) | Thực tế |
|---|---|---|
| Sprint 3 (07/12 → 15/12) | Nền móng, đồng bộ 3 squad | Branding, repo, CI, contract PMS; 7 task còn mở |
| Sprint 4 (16/12 → 22/12) | Code 57 US | Rollout infra, CI/CD ([[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index\|PLAN-M2-07]]); UI mock 9 màn ([[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/00-index\|PLAN-M2-10]]); **0/67 US đóng** |

Đã có cho dev: merge vào `main` là deploy, 15 PostgreSQL, 4 Redis, Elasticsearch, Kafka, Resend, R2, Google OAuth client, Datadog.

## 2. Sprint goal

> [!important] Cuối Sprint 5, trên `https://app-pp.roomscanner.me`
> Mọi màn chạy bằng API thật: đăng nhập, Profile, Tổng quan, Properties, Discounts, Bookings, Ratings, PMS. Backend phục vụ CP (Search, booking, Event) trả đúng với message mẫu. Có seed VN, TH.

## 3. Cách chia việc

```mermaid
flowchart LR
    UI["UI mock 9 màn<br/>(đã xong)"] --> D["02 Domain màn<br/>màn + backend ẩn"]
    D --> NS["03 Backlog không màn<br/>theo Epic"]
    D --> A["Nghiệm thu 29/12<br/>PLAN-M2-10"]
    NS --> A
    A --> S6["Sprint 6<br/>cải tiến"]
    style D fill:#1F618D,stroke:#154360,color:#ffffff
    style A fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

| Quy tắc | Nội dung |
|---|---|
| Theo màn | Mỗi domain gồm việc nối màn và mọi backend màn đó cần, kể cả phần không thấy |
| Không màn | Backend phục vụ CP, Shared PMS ghi ở backlog theo Epic, giao sau |
| Đụng nhau | Hai người tự trao đổi và rebase nhánh của nhau |
| PIC | Để `[CẦN ĐIỀN]`, Luong Chi Bach điền theo Epic |

## 4. Lịch còn lại của M2

Đề xuất, chốt ở PQ-901 rồi ghi vào PLAN-M2-03 (S5-03).

| Sprint | Ngày | Trọng tâm |
|---|---|---|
| **Sprint 5** | 23/12 → 29/12 | Mọi tính năng trên UI chạy thật, nghiệm thu |
| Sprint 6 | 30/12 → 05/01 | Cải tiến sau nghiệm thu, backlog không màn còn lại, E2E với CP và Shared PMS |
| Sprint 7 | 06/01 → 13/01 18:00 | Bonus nếu kịp, đóng băng, report, nộp |

## 5. Rủi ro

| Rủi ro | Cách giảm |
|---|---|
| 150.5 h trong 1 tuần, nhiều hơn bản trước (116.5 h) | Ưu tiên đường găng ([[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-dependencies\|05]]); màn chưa đạt thì sửa ở Sprint 6 |
| CP chưa có client Kafka | Message mẫu theo D06 |
| PayPal Sandbox chưa có (TD-07) | Adapter giả cho S5-36, S5-42 |
| Nghỉ Giáng sinh 24/12, 25/12 | Đợt deadline 1 chỉ gồm việc nền |
| Resend 100 mail/ngày | Test ở local với Mailpit |

## 6. Đồng bộ với PLAN-M2-03, PLAN-M2-04

Task S5-03 làm trước khi tạo issue (AGENTS §3j):

1. PLAN-M2-03: ghi Sprint 3, 4 thực tế và lịch mới (mục 4).
2. PLAN-M2-04: bảng tuần → sprint, Sprint Allocation mới; ghi "backlog từ Sprint 5 ở PLAN-M2-08".
3. Status Tracking: dòng PLAN-M2-03, PLAN-M2-04, PLAN-M2-08.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview|PLAN-M2-04 Overview]]
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/07-pending-questions/00-index|Pending Questions]]
