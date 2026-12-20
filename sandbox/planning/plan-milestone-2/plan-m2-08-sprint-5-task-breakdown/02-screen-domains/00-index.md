---
id: PLAN-M2-08
tags: [moc, planning, milestone-2, sprint-5, domain, pps]
aliases: [Sprint 5 Screen Domains, PLAN-M2-08 Screen Domains]
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 🧩 Sprint 5 - Breakdown theo domain màn (Mục lục)

> [!abstract] Phạm vi
> 7 domain, mỗi domain là một nhóm màn của `pps-provider-client`. Một domain gồm việc nối màn **và mọi backend liên quan**, kể cả phần không nhìn thấy: outbox, consumer, replica, bảo mật, và việc phục vụ CP qua Kafka.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]]

## 📚 Danh sách

| # | Domain | Màn | Phần ẩn chính | Task | Giờ | PIC | Deadline |
|---|---|---|---|---|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile\|Auth & Profile]] | Đăng nhập, đăng ký, Profile | Discovery, Gateway, security filter, rate limit, partner key, Kafka ACL | S5-06 → S5-25 | 58.5 h | Tran Nhat Minh | 23/12 23:59 |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/02-dashboard-notifications\|Tổng quan & thông báo]] | Tổng quan, chuông | Không (dùng API của I03, I05, I06, I07) | S5-26 → S5-27 | 3.5 h | Để sau (phi chức năng) | Sau 27/12 |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties\|Properties & Search]] | Properties, Room detail | Event chi nhánh, listing; Search Service | S5-28 → S5-38 | 38 h | Tran Dinh Hai | 23/12 23:59 |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts\|Discounts]] | Discounts | Chính sách giảm giá cho Booking | S5-39 → S5-40 | 6 h | Tran Dinh Hai | 26/12 12:00 |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings\|Bookings]] | Bookings | Booking từ CP, giữ phòng, inventory | S5-41 → S5-46 | 20 h | Tran Dinh Hai | 23/12 23:59 |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings\|Ratings & Event]] | Ratings | Hỏi CP, rating summary, Event Notification | S5-47 → S5-53 | 17 h | Tran Dinh Hai | 23/12 23:59 |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms\|PMS]] | PMS | Replica, chặn khi hết hạn | S5-54 → S5-57 | 11.5 h | Tran Nhat Minh | 27/12 12:00 |
|  | **Tổng** |  |  | **52 task** | **154.5 h** |  |  |

Khung app (shell, routing, API client, i18n, `/privacy`) đã xong ở [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]].

## 📐 Quy ước một note domain

| Mục | Nội dung |
|---|---|
| Mã domain | `I01` → `I07`. Không dùng `D0x` vì trùng mã design D01 → D20 ở PLAN-M1-02; trong plan, `D0x` luôn là design |
| Màn | UI mock đã có ([[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance\|PLAN-M2-10]]). Việc FE còn lại: bỏ nhánh mock trong `components/<pkg>/service/*Service.ts`, nối API thật |
| Ẩn | Việc không thấy trên màn nhưng cần để màn, CP hoặc service khác chạy đúng |
| Mức | 🔴 bắt buộc cho nghiệm thu 29/12 · 🟡 được trễ sang Sprint 6 |
| Infra + seed | Topic, biến môi trường, seed của service đó; người làm domain tự mở PR `pps-deploy` |
| Sau Sprint 5 | Mỗi note ghi cuối §2 các US của domain chưa vào Sprint 5 |
| Đụng nhau | Hai người tự trao đổi rồi rebase nhánh của nhau |

Thứ tự làm và việc song song: [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies|04 Dependencies]].
