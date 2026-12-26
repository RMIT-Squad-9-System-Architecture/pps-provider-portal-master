---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# PLAN-M2-14 - I04 Deploy và migration

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/06-rollout/00-index|06-rollout]]

## Migration DB

Flyway tự chạy khi Catalogue khởi động:

- `global/V2__discount_packages.sql`: bảng gói giảm giá và outbox của `catalogue_global`.
- `shard/V5__discount_room_index.sql`: index phòng theo gói ở `catalogue_vn`, `catalogue_th`.

## Deploy service

Đi cùng Catalogue #4 trên Máy 1.

## Thứ tự bật

Database và topic của I03 (Deploy #26), rồi Catalogue. Màn Discounts bỏ mock sau khi route `/discounts/**` có ở Gateway và đăng nhập (I01) đã lên server.
