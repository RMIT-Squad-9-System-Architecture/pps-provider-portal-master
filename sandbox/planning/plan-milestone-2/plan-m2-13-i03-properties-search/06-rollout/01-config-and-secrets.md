---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🔧 PLAN-M2-13 - I03 Cấu hình và secret

> [!abstract] TL;DR
> Catalogue và Search cần thêm mật khẩu cho database VN, TH. Thiếu thì service không khởi động được.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|06-rollout]]

## Biến môi trường

| Biến | Giá trị |
|---|---|
| `PP_DB_CATALOGUE_VN_URL`, `_USERNAME`, `_MIGRATION_USERNAME` (và `TH`) | Đặt sẵn trong `machines/m1/compose.yaml` |
| `PP_DB_SEARCH_VN_URL`, `_USERNAME`, `_MIGRATION_USERNAME` (và `TH`) | Đặt sẵn trong `machines/m1`, `m2/compose.yaml` |
| `R2_ROOM_IMAGES_PUBLIC_URL` trên Máy 2 | Search ghép `imageUrls`. Để trống thì Search không khởi động |
| `PPS_SEED_ENABLED` | `true` trên Máy 1 |
| `GATEWAY_SERVICE_SECRET_CATALOGUE`, `R2_ROOM_IMAGES_PUBLIC_URL` | Đã có sẵn |
| `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS` | Đã có sẵn từ I01. Thiếu thì service không khởi động |

## Secret (chỉ ghi tên)

`PP_DB_CATALOGUE_VN_APP_PASSWORD`, `PP_DB_CATALOGUE_VN_MIGRATION_PASSWORD`, `PP_DB_CATALOGUE_TH_APP_PASSWORD`, `PP_DB_CATALOGUE_TH_MIGRATION_PASSWORD`: đã sinh cho Máy 6, cần thêm vào `ENV_M1`.

Bốn tên tương tự với `SEARCH` thay cho `CATALOGUE`: cần thêm vào cả `ENV_M1` và `ENV_M2`.

## Topic và ACL Kafka

Khai báo ở `machines/m4-shared/kafka/topics.txt`: `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed` và `.dlt` của chúng; `rs.search.providers.request`, `rs.search.rooms.request` (không có `.dlt`, PQ-1501). Script chạy lại an toàn, không cần restart broker. Topic trả lời của Search do CP tạo. ACL: TD-06.

**Trước khi deploy Search:** `search_vn`, `search_th` trên Máy 6 phải có extension `pg_trgm`, do superuser tạo. Đoạn lệnh nằm sẵn trong `machines/m6/init/20-app-users.sh` của PR #26. Thiếu thì migration `V2__name_trigram.sql` lỗi và Search không khởi động. Cách chạy: bước 3 của [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/13-guide-s10-kafka-topics|Guide S10 Topic Kafka]]
