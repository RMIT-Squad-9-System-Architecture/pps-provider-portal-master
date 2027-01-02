---
id: PLAN-M2-32
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-31
updated: 2027-01-02
---
# ↩️ PLAN-M2-32 - Rollback

> [!abstract] TL;DR
> Mỗi số đo tắt riêng được. Tắt số đo không làm mất dữ liệu và không ảnh hưởng khách.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/03-verify-on-main|Kiểm trên main]]

| Tình huống | Làm |
|---|---|
| Kafka tăng RAM hoặc CP báo lạ | Máy 4: bỏ folder `conf.d/kafka_consumer.d`, rồi chạy `docker compose up -d --force-recreate` trong `/opt/pps/datadog`. **Không** khởi động lại Kafka |
| Database Máy 6 chậm | Máy 6: bỏ folder `conf.d/postgres.d`, rồi chạy `docker compose up -d --force-recreate` trong `/opt/pps/datadog` |
| Agent không chạy lại được | Bản sao lưu đã xóa 02/01. Lấy `compose.yaml` cũ từ Git của `pps-deploy` (commit ngay trước `df61bcb`, folder `monitoring/datadog`), giữ nguyên `.env`, chạy `docker compose up -d --force-recreate` |
| Search bản mới lỗi | GitHub Actions của `pps-deploy` → deploy → Run workflow, chọn Search và tag cũ `sha-5033b93`; kiểm lại tag này ngay trước R5 |
| Số đo vượt mức của gói Datadog | Máy 1, 2: đặt `PP_STATSD_ENABLED=false` trong `.env` của máy, tạo lại container Search. Lần deploy sau ghi đè `.env`, nên muốn tắt lâu dài thì thêm biến này vào secret `ENV_M1`, `ENV_M2` |

Không dùng `docker restart` để tắt số đo: agent giữ bản cấu hình cũ bên trong container, nên số đo vẫn chạy.
