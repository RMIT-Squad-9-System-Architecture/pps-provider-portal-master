---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, dependencies, pps]
aliases: [Sprint 5 Dependencies, PLAN-M2-08 Dependencies]
status: Draft
created: 2026-12-19
updated: 2026-12-20
---
# 🔗 Sprint 5 - Phụ thuộc

> [!abstract] TL;DR
> Ba đường găng: **đăng nhập** (mọi màn chờ), **dữ liệu phòng** (Bookings, PMS, Search chờ), **Search** (Event chờ). Việc phụ thuộc CP kiểm bằng message mẫu.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-github-backlog|GitHub Backlog]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-definition-of-done|DoD]]

## 1. Sơ đồ

```mermaid
flowchart TB
    subgraph D1["24/12 nền"]
        S06["S5-06 Discovery"] --> S07["S5-07 Route"]
        S11["S5-11 Đăng nhập"] --> S08["S5-08 JWE"]
        S07 --> S08
        S09["S5-09 Đăng ký"] --> S19["S5-19 ProviderChanged"]
        S24["S5-24 Chi nhánh"] --> S25["S5-25 Phòng"]
    end
    subgraph D2["27/12 tính năng"]
        S25 --> S26["S5-26 Danh sách phòng"]
        S25 --> S35["S5-35 Giữ phòng"]
        S35 --> S29["S5-29 Lưu trữ"]
        S25 --> S32["S5-32 Gói cho phòng"]
        S25 --> S51["S5-51 Booking từ CP"]
        S51 --> S35
        S19 --> S47["S5-47 Search read model"]
        S25 --> S47
        S52["S5-52 Rating summary"] --> S47
    end
    subgraph D3["29/12 tích hợp"]
        S47 --> S48["S5-48 Search"]
        S48 --> S54["S5-54 Top 2"]
        S19 --> S44["S5-44 Replica"]
        S25 --> S44
        S26 --> S22["S5-22 Tổng quan"]
        S08 --> S20["S5-20 Kiểm main"]
    end
    style D1 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style D2 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style D3 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 2. Đường găng

| Đường | Chuỗi | Cách giảm |
|---|---|---|
| Đăng nhập | S5-06 → S5-07 → S5-11 → S5-08 → S5-20 | Làm đợt 1; màn khác dùng token test tới khi xong |
| Dữ liệu phòng | S5-24 → S5-25 → S5-35 → S5-47 → S5-48 | Topic (S5-30, S5-55) xong ngày đầu; seed thay cho booking từ CP |
| Search → Event | S5-47 → S5-48 → S5-54 | Search dựng read model từng loại snapshot khi có |

## 3. Phụ thuộc ngoài sprint

| Phụ thuộc | Task | Cách làm trong Sprint 5 |
|---|---|---|
| CP gửi request qua Kafka | S5-40, S5-48, S5-51, S5-53 | Message mẫu theo D06; E2E ở M2-13.2 |
| API contract, message catalog D06 | Mọi task API, Kafka | Lệch thì sửa contract qua PR trước |
| PayPal Sandbox (TD-07) | S5-36, S5-42 | Adapter giả, đổi sang thật không sửa API |
| Redirect URI Google | S5-15 | Chốt và thêm vào Google Console đầu sprint |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]]
