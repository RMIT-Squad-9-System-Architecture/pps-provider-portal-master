---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, booking, pps]
aliases: [I05 Bookings, Sprint 5 Bookings]
domain: I05
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 📅 I05 Bookings

> [!abstract] TL;DR
> Màn Bookings cho lễ tân: lọc, duyệt, từ chối, hủy, lưu trữ, gửi lại hoàn tiền. Phần ẩn: nhận booking từ CP qua Kafka, giữ phòng, inventory snapshot, báo CP mỗi quyết định.
> **6 task · 20 h · PIC Tran Dinh Hai · Deadline 23/12 23:59 · Reviewer Luong Chi Bach**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|I04 Discounts]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings|I06 Ratings & Event]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    CP["CP"] -- "quote, eligibility,<br/>create S5-44" --> BK["Booking Service"]
    UI["🖥️ Bookings"] --> GW["Gateway"] --> BK
    BK --> K1["Kafka: outcome,<br/>hoàn tiền → CP"]
    BK --> K2["Kafka: inventory<br/>snapshot S5-43"]
    K2 --> CAT["I03 Catalogue, Search"]
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style K1 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style K2 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style CP fill:#eaecee,stroke:#7f8c8d,color:#1a1a1a
```

## 2. Việc

Mức: 🔴 bắt buộc trước deadline domain (23/12 23:59) · 🟡 được trễ sang Sprint 6.

| ID | Việc | US | Loại | Mức | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-41 | Danh sách: lọc, tìm, sắp xếp, số đếm, chi tiết | M2-07.3 | Màn | 🔴 | 23/12 23:59 | 4 h |
| S5-42 | Duyệt, từ chối, hủy, lưu trữ, khôi phục; báo CP | M2-07.3 | Màn | 🔴 | 23/12 23:59 | 4 h |
| S5-43 | Giữ phòng, inventory snapshot | M2-07.2 | Ẩn | 🔴 | 23/12 23:59 | 3 h |
| S5-44 | Nhận quote, eligibility, create từ CP qua Kafka | M2-07.1 | Ẩn | 🔴 | 23/12 23:59 | 5 h |
| S5-45 | Trạng thái hoàn tiền, gửi lại khi lỗi | M2-07.4 | Màn | 🟡 | 23/12 23:59 | 3 h |
| S5-46 | Infra + seed: topic booking request, reply, outcome, inventory; seed 4 trạng thái | M2-13.1 | Infra | 🔴 | 23/12 23:59 | 1 h |
| | **Tổng** | | | | | **20 h** |

Sau Sprint 5: M2-07.5 escrow PayPal 🎁 (chờ TD-07), M2-07.6 áp giảm giá Premium (dùng chính sách của I04), M2-07.7 instance dự phòng và shard, M2-07.8 API trạng thái booking cho CP (Sprint 6).

## 3. API màn đang gọi

Tiền tố `/api/v1`. Nguồn: `bookingService.ts`; mọi lệnh gửi `version` qua header `If-Match`.

| Method | Path | Task |
|---|---|---|
| `GET` | `/api/v1/bookings`, `/{id}`, `/counts`, `/branches` | S5-41 |
| `POST` | `/api/v1/bookings/{id}/approval`, `/{id}/cancellation` | S5-42 |
| `POST`, `DELETE` | `/api/v1/bookings/{id}/archive` | S5-42 |
| `POST` | `/api/v1/bookings/{id}/funds/retry` | S5-45 |

## 4. Chi tiết task

### S5-41 Danh sách

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Right bar lọc trạng thái (có số đếm) và chi nhánh; Chờ duyệt mới nhất lên đầu; tìm tên khách hoặc mã |
| ⚙️ Backend | Query theo `providerId` trong security context, cursor keyset; endpoint số đếm |
| 🔍 Kiểm | Seed 12 booking, phân trang 10/trang đúng; provider khác không thấy booking này |

### S5-42 Quyết định của lễ tân

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Đổi trạng thái theo D10; `version` lệch thì `409`; booking phải thuộc provider đang đăng nhập (`403`); từ chối, hủy cần lý do; duyệt trừ số trống; outbox báo CP |
| 📌 Role | Tài khoản provider tự duyệt (PQ-905); tài khoản lễ tân riêng để Sprint 6 nếu cần |
| 🔍 Kiểm | Duyệt thì thấy event outcome; hai tab cùng duyệt, tab sau nhận `409` |

### S5-43 Giữ phòng

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Giữ phòng không hết hạn tới khi quyết định; số phòng ≤ người lớn + trẻ em; phát inventory snapshot |
| 🔍 Kiểm | Booking 2 phòng thì số trống ở Room detail giảm 2; từ chối thì trả lại |

### S5-44 Booking từ CP

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Consumer quote, eligibility, create; lưu reservation kèm khách và thành viên; reply kèm correlation ID; idempotent theo `messageId` (inbox); message sai schema vào DLT |
| 🔍 Kiểm | Message create mẫu → booking hiện ở màn Bookings; gửi lại cùng message không tạo booking thứ hai |

### S5-45 Hoàn tiền

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Booking hoàn tiền lỗi có nút gửi lại |
| ⚙️ Backend | Trạng thái hoàn tiền riêng với trạng thái hủy; lỗi thì gửi lý do cho CP. PayPal qua adapter, chạy giả tới TD-07 |
| 🔍 Kiểm | Bấm gửi lại thì trạng thái đổi, có event cho CP |

### S5-46 Infra + seed

Topic booking request, reply, outcome, inventory snapshot qua PR `pps-deploy`; seed đủ 4 trạng thái cho `owner.vn`, `owner.th`.

## 5. Phụ thuộc

| Hướng | Domain | Cái gì |
|---|---|---|
| ⬅ Cần | I01, I03 | Route, security filter; phòng có thật |
| ➡ Cho | I03 | Inventory snapshot (lưu trữ phòng, Search) |
| ➡ Cho | I02 | Booking chờ duyệt cho chuông |

## 6. Xong khi

- [ ] Duyệt, từ chối, hủy, lưu trữ, khôi phục trên app-pp; CP nhận outcome
- [ ] Message create mẫu tạo được booking; số trống đổi đúng
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD]]; màn 6 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 FE Business]]
