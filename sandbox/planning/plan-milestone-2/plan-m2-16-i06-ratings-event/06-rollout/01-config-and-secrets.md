---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-26
---
# 🔧 PLAN-M2-16 - I06 Cấu hình và secret

> [!abstract] TL;DR
> Không có secret mới. Chỉ thêm cờ seed, một địa chỉ công khai có sẵn và topic.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/00-index|06-rollout]]

## Biến môi trường

| Biến | Giá trị |
|---|---|
| `PP_DB_RATING_*`, `PP_DB_EVENT_NOTIFICATION_*` | Đã có trên Máy 1, Máy 2 |
| `PPS_SEED_ENABLED` | Thêm `true` cho Rating ở Máy 1 |
| `R2_PROVIDER_LOGOS_PUBLIC_URL` | Event Notification ở Máy 2 dùng để ghép link logo; đã có trong `ENV_M2` cho Account |
| `PPS_EVENT_SUGGESTIONS_ENABLED` | Không đặt (mặc định tắt). Bật khi có M2-09.3 |
| `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS` | Đã có sẵn từ I01. Thiếu thì service không khởi động |

## Secret (chỉ ghi tên)

Không có secret mới.

## Topic và ACL Kafka

PP tạo, thêm vào `topics.txt`: `rs.rating.statistics.response`, `rs.rating.summaries.response`, `rs.rating.reviews.response`, `rs.event.favorite.dlt`, `pp.rating.summary-updated` và `.dlt`, `pp.search.top-providers.request`, `.response` và `.dlt` của chúng.

CP tạo: 3 topic `rs.rating.*.request`, `rs.event.favorite`, `rs.event.notification` (PP dùng từ M2-09.3). ACL: TD-06.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/13-guide-s10-kafka-topics|Guide S10 Topic Kafka]]
