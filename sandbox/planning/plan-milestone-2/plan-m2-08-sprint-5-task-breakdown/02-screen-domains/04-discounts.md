---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, discount, catalogue, pps]
aliases: [I04 Discounts, Sprint 5 Discounts]
domain: I04
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 🏷️ I04 Discounts

> [!abstract] TL;DR
> Màn Discounts: gói giảm giá cho khách Premium, chọn gói cho từng phòng (Room Catalogue Service). Phần ẩn: phát chính sách giảm giá cho Booking.
> **2 task · 6 h · PIC Tran Dinh Hai · Deadline 26/12 12:00 · Reviewer Luong Chi Bach**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties|I03 Properties]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings|I05 Bookings]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index|PLAN-M2-14]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    UI["🖥️ Discounts"] --> GW["Gateway"] --> CAT["Room Catalogue<br/>S5-39, S5-40"]
    CAT --> K["Kafka<br/>chính sách giảm giá"]
    K -. "M2-07.6 (I05, Sprint 6)" .-> BK["Booking áp giá"]
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style K fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 2. Việc

Mức: 🔴 bắt buộc trước deadline domain (26/12 12:00) · 🟡 được trễ sang Sprint 6.

| ID | Việc | US | Loại | Mức | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-39 | Tạo, sửa gói giảm giá | M2-05.7 | Màn | 🔴 | 26/12 12:00 | 3 h |
| S5-40 | Chọn gói cho từng phòng, phát chính sách | M2-05.7 | Màn | 🔴 | 26/12 12:00 | 3 h |
| | **Tổng** | | | | | **6 h** |

## 3. API màn đang gọi

| Method | Path | Task |
|---|---|---|
| `GET`, `POST`, `PUT` | `/api/v1/discounts`, `/api/v1/discounts/{id}` | S5-39 |
| `GET` | `/api/v1/discounts/policies` | S5-40 |
| `PUT` | `/api/v1/discounts/policies/{roomId}` | S5-40 |

Tiền tố `/api/v1` (client tự ghép). Nguồn: `discountService.ts`. Danh sách chi nhánh dùng `GET /api/v1/branches` của I03.

## 4. Chi tiết task

### S5-39 Gói giảm giá

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Nút "+" tạo gói, icon bút sửa; thẻ gói hiện %, hiệu lực, số phòng áp dụng |
| ⚙️ Backend | Nhiều gói mỗi provider; % 1-90; ngày kết thúc sau ngày bắt đầu; trạng thái tính theo ngày |
| 🔍 Kiểm | Ngày kết thúc trước ngày bắt đầu bị `400` |

### S5-40 Gói cho từng phòng

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Bảng phòng: tìm, lọc chi nhánh và gói (kể cả "Không giảm giá"), sắp xếp, phân trang; Room detail hiện tên gói |
| ⚙️ Backend | Một gói (hoặc không) mỗi phòng; hết hạn gói thì hết hiệu lực; phát event chính sách để Booking lưu snapshot |
| 🔍 Kiểm | Gán gói cho 2 phòng, lọc theo gói ra đúng 2 phòng |

## 5. Xong khi

- [ ] Tạo gói, gán gói cho phòng bằng dữ liệu thật
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD]]; màn 8 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]]
