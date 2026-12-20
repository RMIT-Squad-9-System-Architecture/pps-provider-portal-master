---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, rating, event-notification, pps]
aliases: [I06 Ratings & Event, Sprint 5 Ratings]
domain: I06
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# ⭐ I06 Ratings & Event

> [!abstract] TL;DR
> Màn Ratings: điểm tổng, phân bố sao, 3 hạng mục, bình luận. Phần ẩn: hỏi thống kê từ CP qua Kafka, phát rating summary cho Search, và **Event Notification** (top 2 provider theo rating cho sự kiện CP).
> **7 task · 17 h · PIC Tran Dinh Hai · Deadline 23/12 23:59 · Reviewer Luong Chi Bach**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings|I05 Bookings]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms|I07 PMS]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    UI["🖥️ Ratings"] --> GW["Gateway"] --> RT["Rating Service<br/>S5-47, S5-48"]
    RT <-- "request, response<br/>S5-49" --> CP["CP qua Kafka"]
    RT -- "summary S5-50" --> SE["I03 Search"]
    CP -- "rs.event.favorite<br/>S5-51" --> EV["Event Notification"]
    SE -- "top 2 S5-52" --> EV
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style CP fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 2. Việc

Mức: 🔴 bắt buộc trước deadline domain (23/12 23:59) · 🟡 được trễ sang Sprint 6.

| ID | Việc | US | Loại | Mức | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-47 | Điểm tổng, phân bố sao, bình luận | M2-08.1 | Màn | 🔴 | 23/12 23:59 | 3 h |
| S5-48 | 3 hạng mục: số, % mỗi lựa chọn | M2-08.2 | Màn | 🔴 | 23/12 23:59 | 3 h |
| S5-49 | Hỏi CP qua Kafka khi reload, gửi lại khi lỗi | M2-08.3 | Ẩn | 🟡 | 23/12 23:59 | 3 h |
| S5-50 | Phát rating summary cho Search | M2-08.4 | Ẩn | 🔴 | 23/12 23:59 | 2 h |
| S5-51 | Event: nhận favorite, sự kiện, thành phố từ CP | M2-09.1 | Ẩn | 🟡 | 23/12 23:59 | 2 h |
| S5-52 | Event: trả 2 provider điểm cao nhất của thành phố | M2-09.2 | Ẩn | 🟡 | 23/12 23:59 | 3 h |
| S5-53 | Infra + seed: topic rating, event; seed rating | M2-13.1 | Infra | 🔴 | 23/12 23:59 | 1 h |
| | **Tổng** | | | | | **17 h** |

Sau Sprint 5: M2-09.3 publish thông báo lên topic CP 🎁, M2-09.4 lịch báo theo mốc 2 tháng, đổi ngày, rút favorite 🎁 (Sprint 6, 7).

## 3. API màn đang gọi

Tiền tố `/api/v1`. Nguồn: `ratingService.ts`. Event không có REST.

| Method | Path | Task |
|---|---|---|
| `GET` | `/api/v1/ratings/me` | S5-47, S5-48 |
| `GET` | `/api/v1/ratings/me/comments` | S5-47 |

## 4. Chi tiết task

### S5-47 Điểm tổng và bình luận

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Điểm tổng (số rồi 5 sao), phân bố 5★ → 1★; bình luận lọc sao, sắp xếp, 5/trang |
| ⚙️ Backend | Tính theo `providerId` trong security context; bình luận trả dạng text, FE không render HTML |
| 🔍 Kiểm | Điểm trên màn khớp tính tay từ seed |

### S5-48 Ba hạng mục

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Service, Friendliness, Room: số lượt và % mỗi lựa chọn soạn sẵn |
| 🔍 Kiểm | % mỗi hạng mục cộng lại 100 |

### S5-49 Hỏi CP qua Kafka

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Reload gửi request kèm correlation ID; nhận response thì cập nhật và ghi "giờ lấy"; không có response thì gửi lại theo D06 |
| 🔍 Kiểm | Response mẫu đúng correlation ID thì màn cập nhật giờ lấy |

### S5-50 Rating summary

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Có rating mới thì tính lại summary của provider, phát event theo catalog |
| 🔍 Kiểm | Thêm rating, Search cập nhật điểm |

### S5-51, S5-52 Event Notification

| Task | Nội dung | Kiểm |
|---|---|---|
| S5-51 | Consumer `rs.event.favorite`: `ADDED` tạo lịch, `REMOVED` xóa lịch chưa publish (rationale tích hợp 05); idempotent theo `messageId` | Message mẫu ghi, xóa đúng `event_favorite_schedule` |
| S5-52 | Hỏi Search top 2 provider của thành phố (giá/đêm, logo, loại, tên, rating) | Seed 3 provider cùng thành phố, trả đúng 2 điểm cao nhất |

### S5-53 Infra + seed

Topic rating request, response, summary, event favorite, top providers qua PR `pps-deploy`; seed rating cho `owner.vn`, `owner.th`.

## 5. Phụ thuộc

| Hướng | Domain | Cái gì |
|---|---|---|
| ⬅ Cần | I01 | Route, security filter, `ProviderChanged` |
| ⬅ Cần | I03 | Search read model cho top 2 (S5-52) |
| ➡ Cho | I02 | Điểm, phân bố, đánh giá mới |
| ➡ Cho | I03 | Rating summary cho Search (S5-34) |

## 6. Xong khi

- [ ] Ratings hiện dữ liệu thật; reload hỏi CP và cập nhật giờ lấy
- [ ] Message favorite mẫu tạo lịch; top 2 trả đúng
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD]]; màn 7 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] · [[design-rationales/integration-design-rationales/05-event-favorite-withdrawal-reschedule-rationale|Rationale tích hợp 05]]
