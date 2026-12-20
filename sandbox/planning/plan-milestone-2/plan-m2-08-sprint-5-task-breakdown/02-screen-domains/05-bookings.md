---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, booking, pps]
aliases: [D05 Bookings, Sprint 5 Bookings]
domain: D05
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 📅 D05 Bookings

> [!abstract] TL;DR
> Màn Bookings cho lễ tân: lọc, duyệt, từ chối, hủy, lưu trữ, gửi lại hoàn tiền. Phần ẩn: giữ phòng, inventory snapshot, báo CP mỗi quyết định. Booking đến từ CP nằm ở backlog không màn; màn chạy bằng seed.
> **5 task · 15 h · PIC `[CẦN ĐIỀN]`**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|D04 Discounts]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings|D06 Ratings]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-15-domain-bookings/00-index|PLAN-M2-15]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    CP["CP<br/>(backlog không màn)"] -. "booking mới" .-> BK
    UI["🖥️ Bookings"] --> GW["Gateway"] --> BK["Booking Service<br/>S5-33 → S5-36"]
    BK --> K1["Kafka: outcome<br/>báo CP"]
    BK --> K2["Kafka: inventory<br/>snapshot S5-35"]
    K2 --> CAT["Catalogue, Search"]
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style K1 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style K2 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style CP fill:#eaecee,stroke:#7f8c8d,color:#1a1a1a
```

## 2. Việc

| ID | Việc | US | Loại | Deadline | Giờ |
|---|---|---|---|---|---|
| S5-33 | Danh sách: lọc, tìm, sắp xếp, số đếm, chi tiết | M2-07.3 | Màn | 27/12 | 4 h |
| S5-34 | Duyệt, từ chối, hủy, lưu trữ, khôi phục; báo CP | M2-07.3 | Màn | 27/12 | 4 h |
| S5-35 | Giữ phòng, inventory snapshot | M2-07.2 | Ẩn | 27/12 | 3 h |
| S5-36 | Trạng thái hoàn tiền, gửi lại khi lỗi | M2-07.4 | Màn | 29/12 12:00 | 3 h |
| S5-37 | Infra + seed booking 4 trạng thái | M2-13.1 | Infra | 27/12 | 1 h |
| | **Tổng** | | | | **15 h** |

## 3. API màn đang gọi

| Method | Path | Task |
|---|---|---|
| `GET` | `/bookings`, `/bookings/{id}`, `/bookings/counts`, `/bookings/branches` | S5-33 |
| `POST` | `/bookings/{id}/approval`, `/bookings/{id}/cancellation` | S5-34 |
| `POST`, `DELETE` | `/bookings/{id}/archive` | S5-34 |
| `POST` | `/bookings/{id}/funds/retry` | S5-36 |

Nguồn: `bookingService.ts`. Mọi lệnh gửi `version` qua header `If-Match`.

## 4. Chi tiết task

### S5-33 Danh sách

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Right bar lọc trạng thái (có số đếm) và chi nhánh; Chờ duyệt mới nhất lên đầu; tìm tên khách hoặc mã |
| ⚙️ Backend | Query theo provider từ Gateway, cursor keyset; endpoint số đếm |
| 🔍 Kiểm | Seed 12 booking, phân trang 10/trang đúng |

### S5-34 Quyết định của lễ tân

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Đổi trạng thái theo D10; `version` lệch thì `409`; chỉ role lễ tân duyệt; từ chối, hủy cần lý do; duyệt trừ số trống; outbox báo CP |
| 🔍 Kiểm | Duyệt thì thấy event outcome; hai tab cùng duyệt, tab sau nhận `409` |

### S5-35 Giữ phòng

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Giữ phòng không hết hạn tới khi lễ tân quyết định; số phòng ≤ người lớn + trẻ em; phát inventory snapshot |
| 🔍 Kiểm | Booking 2 phòng thì số trống ở Room detail giảm 2; từ chối thì trả lại |

### S5-36 Hoàn tiền

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Booking hoàn tiền lỗi có nút gửi lại |
| ⚙️ Backend | Trạng thái hoàn tiền riêng với trạng thái hủy; lỗi thì gửi lý do cho CP. PayPal qua adapter, chạy giả tới TD-07; escrow thật là M2-07.5 |
| 🔍 Kiểm | Bấm gửi lại thì trạng thái đổi, có event cho CP |

### S5-37 Infra + seed

Topic booking request, reply, outcome, inventory snapshot qua PR `pps-deploy`; seed đủ 4 trạng thái cho `owner.vn`, `owner.th`.

## 5. Phụ thuộc

| Hướng | Domain | Cái gì |
|---|---|---|
| ⬅ Cần | D01, D03 | Route bảo vệ, role lễ tân; phòng có thật |
| ➡ Cho | D03 | Booking active (chặn lưu trữ) |
| ➡ Cho | D02 | Booking chờ duyệt cho chuông |
| ➡ Cho | Backlog không màn | Inventory snapshot cho Search |

## 6. Xong khi

- [ ] Lễ tân duyệt, từ chối, hủy, lưu trữ, khôi phục trên app-pp; CP nhận outcome
- [ ] Số trống đổi đúng khi giữ, duyệt, từ chối
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-definition-of-done|DoD]]; màn 6 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 FE Business]]
