---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# PLAN-M2-14 - I04 Cấu hình và secret

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/06-rollout/00-index|06-rollout]]

## Biến môi trường

Không có biến mới. `pps.discounts.sweep-delay` để mặc định 10 phút trong `application.yaml`.

## Secret (chỉ ghi tên)

Không có secret mới. Dùng chung mật khẩu database của Catalogue (I03).

## Topic và ACL Kafka

Không có topic mới. Phòng đổi gói thì gửi lại `pp.catalogue.listing-changed`.
