---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# PLAN-M2-14 - I04 Kiểm trên main

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/06-rollout/00-index|06-rollout]]

## Smoke test

1. Tạo gói, gán cho một phòng.
2. Đổi phần trăm: Search và Booking nhận số mới.
3. Hủy gói: phòng về giá gốc, Search và Booking không còn gói.
4. Gán gói đã hủy: trả `409 DISCOUNT_CANCELLED`.
5. Tìm phòng đang có gói qua Kafka, bằng lệnh `smoke room` của [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test|Kiểm Kafka]]: câu trả lời có `premiumDiscount.percentOff` đúng phần trăm của gói. Phòng mẫu `Pool Access Double` là 15%.

## Log và Datadog

Tìm `Discount changes not applied` và `not applied in shard`. Có liên tục nghĩa là một shard đang lỗi.

## Bằng chứng

Laptop 22/12: bước 1 đến 4 đều đạt với PostgreSQL và Kafka thật, màn Discounts chạy với API thật. Chưa kiểm trên server.
