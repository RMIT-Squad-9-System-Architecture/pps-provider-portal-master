---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, rating, pps]
aliases: [D06 Ratings, Sprint 5 Ratings]
domain: D06
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# ⭐ D06 Ratings

> [!abstract] TL;DR
> Màn Ratings: điểm tổng, phân bố sao, 3 hạng mục, bình luận. Phần ẩn: bấm reload thì hỏi CP qua Kafka, lỗi thì gửi lại.
> **4 task · 9.5 h · PIC `[CẦN ĐIỀN]`**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings|D05 Bookings]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms|D07 PMS]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-16-domain-ratings/00-index|PLAN-M2-16]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    UI["🖥️ Ratings"] --> GW["Gateway"] --> RT["Rating Service<br/>S5-38, S5-39"]
    RT -- "request + correlation ID<br/>S5-40" --> CP["CP qua Kafka"]
    CP -- "response" --> RT
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style CP fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 2. Việc

| ID | Việc | US | Loại | Deadline | Giờ |
|---|---|---|---|---|---|
| S5-38 | Điểm tổng, phân bố sao, bình luận | M2-08.1 | Màn | 27/12 | 3 h |
| S5-39 | 3 hạng mục: số, % mỗi lựa chọn | M2-08.2 | Màn | 27/12 | 3 h |
| S5-40 | Hỏi CP qua Kafka khi reload, gửi lại khi lỗi | M2-08.3 | Ẩn | 29/12 12:00 | 3 h |
| S5-41 | Infra + seed rating | M2-13.1 | Infra | 27/12 | 0.5 h |
| | **Tổng** | | | | **9.5 h** |

## 3. API màn đang gọi

| Method | Path | Task |
|---|---|---|
| `GET` | `/ratings/me` | S5-38, S5-39 |
| `GET` | `/ratings/me/comments` | S5-38 |

Nguồn: `ratingService.ts`.

## 4. Chi tiết task

### S5-38 Điểm tổng và bình luận

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Điểm tổng (số rồi 5 sao), phân bố 5★ → 1★; bình luận lọc sao, sắp xếp, 5/trang |
| ⚙️ Backend | Tính trung bình, phân bố theo provider từ Gateway |
| 🔍 Kiểm | Điểm trên màn khớp tính tay từ seed |

### S5-39 Ba hạng mục

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Service, Friendliness, Room: số lượt và % mỗi lựa chọn soạn sẵn |
| 🔍 Kiểm | % mỗi hạng mục cộng lại 100 |

### S5-40 Hỏi CP qua Kafka

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Reload gửi request kèm correlation ID; nhận response thì cập nhật bảng và "giờ lấy"; không có response thì gửi lại theo D06 |
| 🔍 Kiểm | Gửi response mẫu đúng correlation ID thì màn cập nhật giờ lấy |

### S5-41 Infra + seed

Topic rating request, response theo D06; seed rating cho `owner.vn`, `owner.th`.

## 5. Phụ thuộc

| Hướng | Domain | Cái gì |
|---|---|---|
| ⬅ Cần | D01; CP | Route bảo vệ; response thống kê (dùng message mẫu) |
| ➡ Cho | D02 | Điểm, phân bố, đánh giá mới |
| ➡ Cho | Backlog không màn | Dữ liệu cho rating summary (M2-08.4) |

## 6. Xong khi

- [ ] Ratings hiện dữ liệu thật; reload hỏi CP và cập nhật giờ lấy
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-definition-of-done|DoD]]; màn 7 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]]
