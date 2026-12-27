---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: Draft
created: 2026-12-26
updated: 2026-12-27
---
# 🔍 PLAN-M2-13 - I03 Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> 8 PR cho I03 đến I06. Đọc #304 trước, rồi merge `pps-deploy`#26 và lần lượt từng service. Merge vào `main` là tự deploy, nên làm xong điều kiện ở mục 1 mới merge.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/02-summary|Tóm tắt review]] (trạng thái review)

**Nguồn:** `bach-review-i03-i06.md`, người dùng cung cấp 2026-12-26, và [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Bảng PR đối chiếu với GitHub ngày 2026-12-26; cột Local so branch và commit đang checkout với head của PR.

## 1. Trước khi merge

- [x] Runbook I01 xong bước 8 (2026-12-26).
- [x] Trước #26: thêm biến database Catalogue, Booking, Search và `R2_ROOM_IMAGES_PUBLIC_URL` vào `ENV_M1`, `ENV_M2` (bước 1 của runbook).
- [x] Sau #26: tạo topic trên Máy 4, `OK 24/24` (bước 2, 2026-12-27).
- [x] Trước Search: tạo `pg_trgm` cho `search_vn`, `search_th` trên Máy 6 (bước 3).
- [x] Merge một PR, deploy xanh và kiểm xong mới sang PR tiếp theo.

## 2. Danh sách và thứ tự merge

| Thứ tự | PR | Nội dung | Quy mô | Branch | Commit | Local | Đi sau |
|---|---|---|---|---|---|---|---|
| 0 | [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) | Planning của 4 domain; thêm `branchName` vào Kafka catalog | 82 file, +2875 -246 | `docs/hai/kafka-catalog-branch-name` | `bd814a8` | ✅ Khớp | Không, chỉ có tài liệu |
| 1 | [pps-deploy#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) | Database theo quốc gia, dữ liệu mẫu, topic Kafka | 6 file, +136 -2 | `feature/hai/s5-38-catalogue-shards-topics` | `93b73f6` | ✅ Khớp | I01 bước 8, và biến `ENV_M1`, `ENV_M2` |
| 2 | [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) | I03: chi nhánh, phòng, tiện nghi, lưu trữ. I04: giảm giá | 74 file, +5339 -7 | `feature/hai/s5-28-branches-rooms-seed` | `173d75c` | ✅ Khớp | #26 |
| 3 | [pps-booking-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5) | Danh sách, quyết định của lễ tân, request của CP, giữ phòng, hoàn tiền | 78 file, +4976 -6 | `feature/hai/s5-41-bookings` | `3a61b68` | ✅ Khớp | #26, Catalogue đã chạy |
| 4 | [pps-event-notification-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) | Nhận favorite của CP, lấy 2 provider điểm cao nhất | 30 file, +1540 -2 | `feature/hai/s5-51-event-favorites` | `1faefda` | ✅ Khớp | #26 |
| 5 | [pps-search-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5) | Bản sao dữ liệu từ sự kiện, index, trả lời CP và Event Notification | 49 file, +3253 -5 | `feature/hai/s5-34-search` | `e1a11b5` | ✅ Khớp | #26, `pg_trgm` trên Máy 6 |
| 6 | [pps-rating-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) | Điểm và bình luận lấy từ CP qua Kafka | 46 file, +2693 -2 | `feature/hai/s5-47-ratings` | `4506ef9` | ✅ Khớp | #26 |
| 7 | [pps-provider-client#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9) | Màn Properties, Discounts, Bookings, Ratings; vẫn dùng mock | 36 file, +761 -280 | `fix/hai/s5-29-price-usd` | `8fb4420` | ✅ Khớp | Không, màn vẫn dùng mock |

Thứ tự 0 chỉ có tài liệu, không deploy gì. Client (7) không chờ backend nên merge lúc nào cũng được.

## 3. Trạng thái trên GitHub

Kiểm ngày 2026-12-26: cả 8 PR đang mở, không conflict, đã có đủ commit của `main`, chưa có review. 7 PR code có CI xanh; #304 không có check. Job `publish` hiện `skipping` ở 6 PR service và client.

## 4. Kết quả deploy 2026-12-27

| PR | Tag | Máy | Healthy lúc |
|---|---|---|---|
| Catalogue #4 | `sha-2f8c5f4` | M1 | 19:00 |
| Booking #5 | `sha-c61f83b` | M1, M2 | 19:13 |
| Event Notification #5 | `sha-a633cc8` | M2 | 19:23 |
| Search #5 | `sha-98c5683` | M1, M2 | 19:34 |
| Rating #6 | `sha-b693565` | M1 | 19:39 |
| Provider Client #9 | `sha-4489616` | M3 | 19:44 |

Outbox không còn tin chờ, các topic `.dlt` trống. Chưa chạy bài kiểm Kafka và `03-verify-on-main`. Tài khoản mẫu đã tạo nhưng Account không gửi `ProviderChanged` cho chúng, nên Search chưa có 3 provider mẫu tới khi lưu Profile.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties|PLAN-M2-08 I03]] (task, API, kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|Rollout]]
