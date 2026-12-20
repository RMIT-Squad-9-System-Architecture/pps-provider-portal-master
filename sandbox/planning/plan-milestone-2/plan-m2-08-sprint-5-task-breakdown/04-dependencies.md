---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, dependencies, pps]
aliases: [Sprint 5 Dependencies, PLAN-M2-08 Dependencies]
status: Draft
created: 2026-12-19
updated: 2026-12-20
---
# 🔗 Sprint 5 - Phụ thuộc và thứ tự làm

> [!abstract] TL;DR
> Tran Nhat Minh làm I01 rồi I07; Tran Dinh Hai làm I03, I05, I06 rồi I04. Minh merge **S5-09 security filter** và **S5-22** trong 22/12 vì Hai cần; phần chưa có thì dùng seed, token test, message mẫu.
> Hai chỗ phải chờ nhau thật: chuỗi **dữ liệu cho CP** (I03 → I05 → I03 Search → I06 Event) và **I02** (làm cuối).

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-github-backlog|GitHub Backlog]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD]]

## 1. Domain cần gì của nhau

```mermaid
flowchart TB
    I01["I01 Auth & Profile<br/>Gateway, security filter,<br/>ProviderChanged"]
    I03["I03 Properties & Search"]
    I04["I04 Discounts"]
    I05["I05 Bookings"]
    I06["I06 Ratings & Event"]
    I07["I07 PMS"]
    I02["I02 Tổng quan<br/>(làm cuối)"]
    I01 --> I03 & I04 & I05 & I06 & I07
    I03 -- "phòng" --> I04 & I05 & I07
    I05 -- "inventory" --> I03
    I06 -- "rating summary" --> I03
    I03 -- "Search top 2" --> I06
    I03 & I05 & I06 & I07 --> I02
    style I01 fill:#1F618D,stroke:#154360,color:#ffffff
    style I02 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

| Domain | Cần từ domain khác | Cho domain khác |
|---|---|---|
| I01 | Không | Route, security filter S5-09, `ProviderChanged` S5-22 |
| I02 | Phòng (I03), booking chờ (I05), rating (I06), gói PMS (I07) | Không |
| I03 | S5-09, S5-22; inventory S5-43; rating summary S5-50 | Phòng cho I04, I05, I07; Search cho I06 |
| I04 | S5-09; phòng S5-29 | Chính sách giảm giá cho M2-07.6 (Sprint 6) |
| I05 | S5-09; phòng S5-29 | Inventory S5-43 cho I03; booking chờ cho I02 |
| I06 | S5-09; Search S5-35 (cho S5-52) | Rating summary S5-50 cho I03; số liệu cho I02 |
| I07 | S5-09; S5-22, event phòng S5-28, S5-29 | Gói PMS cho I01 Profile, I02 |

## 2. Thứ tự trong từng domain

| Domain | Thứ tự (→ là phải chờ, `,` là song song) |
|---|---|
| I01 | S5-25, S5-23 · S5-06 → S5-07 → S5-08, S5-10, S5-11 · S5-09 · S5-12 → S5-14 → S5-13, S5-15, S5-16, S5-17, S5-18 · S5-12 → S5-19 → S5-20, S5-21 · S5-12 → S5-22 · tất cả 🔴 → S5-24 |
| I02 | (S5-30, S5-47, S5-54) → S5-26 · (S5-41, S5-47, S5-54) → S5-27 |
| I03 | S5-38 → S5-28 → S5-29 → S5-30, S5-31, S5-32 · (S5-30, S5-43) → S5-33 · (S5-22, S5-29, S5-43, S5-50) → S5-34 → S5-35 → S5-36, S5-37 |
| I04 | S5-39 · (S5-29, S5-39) → S5-40 |
| I05 | S5-46 → S5-41 · S5-29 → S5-44 → S5-43 → S5-42 → S5-45 |
| I06 | S5-53 → S5-47, S5-48, S5-51 · S5-47 → S5-49, S5-50 · (S5-35, S5-51) → S5-52 |
| I07 | S5-57 → S5-54 → S5-55 · (S5-22, S5-28, S5-29) → S5-56 |

## 3. Lịch làm song song

Giao việc ngày 2026-12-21. Hai người chạy song song; trong mỗi người, việc trong cùng ô làm song song hoặc xen kẽ.

| Người | 21 → 22/12 | 23/12 | 24 → 26/12 | 27/12 |
|---|---|---|---|---|
| Tran Nhat Minh | **I01 trước:** S5-25, S5-06 → S5-07 → S5-08, **S5-09**, S5-12, S5-14, **S5-22** · PR sớm trước **22/12 23:59** | I01 còn lại: S5-10, S5-11, S5-13, S5-15 → S5-21, S5-23, S5-24 · **Hạn I01 23:59** | I07: S5-57 → S5-54 → S5-55, S5-56 | **Hạn I07 12:00** |
| Tran Dinh Hai | Infra S5-38, S5-46, S5-53 · I03 S5-28 → S5-29 → S5-30 → S5-33 · I05 S5-41, S5-44 → S5-43 → S5-42 · I06 S5-47, S5-48, S5-50 | Search S5-34 → S5-35 → S5-36, S5-37 · S5-45, S5-49, S5-51 → S5-52 · **Hạn I03, I05, I06 23:59** | I04: S5-39 → S5-40 · **Hạn I04 26/12 12:00** | |
| Chưa giao | S5-01 → S5-05 (việc chung) | | | I02: S5-26, S5-27 (sau khi I03 → I07 lên `main`) |

| Điểm chờ giữa hai người | Ai chờ ai | Cách xử lý |
|---|---|---|
| Security filter S5-09, route S5-07 | Hai chờ Minh | Minh merge trong 22/12; trước đó Hai dùng profile `local` với token test |
| `ProviderChanged` S5-22 | Hai (S5-34) chờ Minh | Minh merge trong 22/12; Hai dùng message mẫu theo D06 |
| Event chi nhánh, listing S5-28, S5-29 | Minh (S5-56) chờ Hai | Hai merge trong 22/12 |

## 4. Đường găng

| Đường | Chuỗi | Đi qua | Cách giảm |
|---|---|---|---|
| Bảo mật | S5-06 → S5-07 → S5-08 · S5-09 | I01 → mọi domain | Minh merge trong 22/12 (cùng PR sớm); trước đó service chạy profile `local` với token test |
| Dữ liệu cho CP | S5-28 → S5-29 → S5-44 → S5-43 → S5-34 → S5-35 → S5-52 | I03 → I05 → I03 → I06 | Cả chuỗi do Hai làm; Search dựng read model từng loại snapshot khi có |
| Snapshot provider | S5-12 → S5-22 → S5-34, S5-56 | I01 → I03, I07 | S5-22 làm ngay sau đăng ký, trong 22/12 |
| Tổng quan | I03, I05, I06, I07 → S5-26, S5-27 | Mọi domain → I02 | Làm sau 27/12; mock vẫn chạy nếu một API trễ |

## 5. Chạy trước khi phụ thuộc xong

| Chưa có | Dùng tạm |
|---|---|
| Gateway, S5-09 | Profile `local`, token test ký bằng khóa dev |
| Phòng thật (I03) | Seed chi nhánh, phòng của S5-38 |
| Booking từ CP | Seed booking 4 trạng thái của S5-46 |
| CP gửi Kafka | Message mẫu theo catalog D06 |
| PayPal Sandbox (TD-07) | Adapter giả (S5-45, S5-54) |
| API của domain khác trên màn | Giữ nhánh mock của service đó tới khi API lên `main` |

## 6. Phụ thuộc ngoài sprint

| Phụ thuộc | Task | Cách làm |
|---|---|---|
| CP gửi request qua Kafka | S5-35, S5-44, S5-49, S5-51 | Message mẫu; E2E ở M2-13.2 (Sprint 6) |
| API contract, catalog D06 | Mọi task API, Kafka | Lệch thì sửa contract qua PR trước |
| PayPal Sandbox (TD-07) | S5-45, S5-54 | Adapter giả |
| Redirect URI Google | S5-18 | Chốt và thêm vào Google Console đầu sprint |
| Role lễ tân (PQ-905) | S5-42 | Sprint 5 provider tự duyệt |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]]
