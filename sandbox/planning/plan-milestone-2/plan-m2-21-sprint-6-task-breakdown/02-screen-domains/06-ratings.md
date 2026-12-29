---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, domain, pps]
aliases: [I06 Sprint 6, Sprint 6 Ratings & Event]
domain: I06
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# ⭐ I06 Ratings & Event - Sprint 6

> [!abstract] TL;DR
> Code đã lên `main`. Phần gửi sự kiện cho CP đã có code nhưng công tắc đang tắt: trả nợ 08 rồi mới bật.
> **6 h · PIC Luong Chi Bach · Deadline 02/01 23:59**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/05-bookings|I05]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/07-pms|I07]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## 1. Từ Sprint 5

| Trạng thái (27/12) | Task |
|---|---|
| ✅ Đã lên `main` | S5-47, S5-48, S5-49, S5-50, S5-51, S5-52, S5-53 |

## 2. Việc Sprint 6

| ID | Việc | US | Mức | PIC | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S6-11 | Bật gửi gợi ý sự kiện cho CP 🎁 (code đã có, công tắc đang tắt) | M2-09.3 [#212](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/212) | 🟡 | Luong Chi Bach | 02/01 23:59 | 1 h |

| ID | Cần trước | Xong khi |
|---|---|---|
| S6-11 | I06-TD (08); S5-52 lên `main` | CP nhận đúng tin `rs.event.notification` |

## 3. Khối nợ I06-TD

🟡 · PIC Luong Chi Bach · hạn 02/01 23:59 · 5 h · nguồn: [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Technical Debt]]

**Trả ở Sprint 6**

| Mã | Nợ | Cách trả, xong khi |
|---|---|---|
| TD-I06-04 | Provider mới chưa có điểm ở Search | **Để lại 30/12** vì phải đổi ERD (PQ-4202) |
| TD-I06-06 | Số lần thử lại Kafka nằm trong bộ nhớ | **Để lại 30/12** vì phải đổi ERD (PQ-4202) |
| TD-I06-08 | Chưa chạy lại được yêu thích nằm trong `.dlt` | Script chạy lại, không đổi ERD (PQ-4502 chốt A2 ngày 30/12). Xong khi yêu thích bị dừng vì Search hỏng nhận được đúng một gợi ý |

**Đã trả:** TD-I06-02 token giả ở local (Xong 26/12) · TD-I06-05 dữ liệu mẫu bên CP (Đóng 23/12) · TD-I06-07 relay outbox, dạng lỗi trả về (Xong 27/12)

**Giữ lại:** TD-I06-01 chỉ giữ 200 bình luận (Trả khi có provider vượt 200) · TD-I06-03 bình luận CP đã xóa còn tới lần reload sau (Mỗi lần reload thay cả danh sách)

## 4. Phụ thuộc

- ⬅ **Cần I03:** không còn (PQ-4202)
- ⬌ **Trong domain:** TD-I06-08 → S6-11 · plan riêng: [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/00-index|PLAN-M2-46]]

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings|I06 ở Sprint 5]] (chi tiết task S5)
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]
