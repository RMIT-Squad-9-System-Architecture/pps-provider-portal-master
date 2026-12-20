---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, epic, rating, pps]
aliases: [M2-08 Sprint 5, Rating Service Sprint 5]
epic: M2-08
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# ⭐ M2-08 Rating Service - Sprint 5

> [!abstract] TL;DR
> Provider xem rating tổng và bình luận; phát rating summary cho Search. **5.5 h.** PIC: **Tran Dinh Hai** làm trọn frontend, backend, infra của Epic này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/07-m2-07-booking|M2-07]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/09-m2-09-event-notification|M2-09]]

Plan của Epic: [[sandbox/planning/plan-milestone-2/plan-m2-16-epic-m2-08-rating/00-index|PLAN-M2-16]] · Epic: [#152](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/152)

## 1. Việc

| Việc | US | Deadline | Giờ |
|---|---|---|---|
| Hiện rating tổng và bình luận | M2-08.1 #206 | 27/12 | 3 h |
| Phát rating summary cho Search | M2-08.4 #209 | 27/12 | 2 h |
| Infra + seed: topic rating summary; seed rating mẫu | - | theo task | 0.5 h |
| **Tổng** | | | **5.5 h** |

## 2. Mô tả chi tiết

> [!note] Đường dẫn API và tên topic dưới đây là gợi ý. Tên chính thức theo API contract và Kafka message catalog (D06); lệch thì sửa contract trước.

### Hiện rating tổng và bình luận

US: M2-08.1 #206 · Deadline: 27/12 · 3 h

- **Frontend:** Trang rating: điểm tổng 1-5, danh sách bình luận của provider đang chọn.
- **Backend:** `GET /api/rating/providers/{id}`: điểm tổng, bình luận.
- **Dữ liệu, infra:** Database `rating`; seed rating giả tới khi CP gửi thật
- **Acceptance criteria:**
  - [ ] Điểm tổng 1-5 và bình luận của provider đang chọn
- **Kiểm:** Seed vài rating, mở trang thấy điểm trung bình đúng.

### Phát rating summary cho Search

US: M2-08.4 #209 · Deadline: 27/12 · 2 h

- **Backend:** Tính rating summary mỗi provider khi có rating mới, phát event theo catalog cho Search.
- **Dữ liệu, infra:** Topic rating summary
- **Acceptance criteria:**
  - [ ] Event theo Kafka message catalog
- **Kiểm:** Thêm rating, thấy event summary; Search cập nhật điểm.


## 3. Phụ thuộc

| Hướng | Epic | Cái gì |
|---|---|---|
| ⬅ Cần | M2-11 | API client |
| ⬅ Cần | CP | Dữ liệu rating (dùng seed giả) |
| ➡ Cho | M2-06 | Rating summary trong read model |

## 4. Xong khi

- [ ] Trang rating hiện điểm 1-5 và bình luận
- [ ] Event rating summary thấy trên topic
- [ ] Topic, biến môi trường, seed của Epic đã lên `main` (PIC tự mở PR `pps-deploy`)
- [ ] Đủ DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]

## 🔗 Liên kết kiến thức
- Design: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (acceptance criteria)
