---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🔑 INF-TD-02 - Cấu hình và secret

> [!abstract] TL;DR
> Tám mật khẩu mới do script tạo. Tài khoản phải có trên broker trước khi service nào đổi sang dùng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Deploy cả đợt]]

Script và biến dưới đây **chưa có trong repo**, sẽ viết ở bước S4. Không ghi giá trị vào vault, PR hay issue.

## 1. Secret mới (chỉ ghi tên)

| Biến | Đặt ở đâu |
|---|---|
| `PP_KAFKA_ACCOUNT_PASSWORD`, `PP_KAFKA_BOOKING_PASSWORD`, `PP_KAFKA_SEARCH_PASSWORD` | `.env` Máy 4, `ENV_M1`, `ENV_M2` |
| `PP_KAFKA_CATALOGUE_PASSWORD`, `PP_KAFKA_RATING_PASSWORD` | `.env` Máy 4, `ENV_M1` |
| `PP_KAFKA_EVENT_PASSWORD`, `PP_KAFKA_PMS_PASSWORD` | `.env` Máy 4, `ENV_M2` |
| `PP_KAFKA_MONITOR_PASSWORD` | `.env` Máy 4; INF-TD-04 dùng sau |
| `M5_TS_IP` | `.env` Máy 4, để giới hạn `pms` |

`PP_KAFKA_PP_PASSWORD` giữ tới hết bước S8. Compose khai báo mật khẩu mới là bắt buộc: thiếu thì deploy dừng ngay, không chạy với mật khẩu rỗng.

## 2. Sửa gì trong `pps-deploy`

| File | Sửa |
|---|---|
| `machines/m1/compose.yaml`, `machines/m2/compose.yaml` | Mỗi service dùng tài khoản và mật khẩu riêng |
| `machines/m4-shared/kafka/start-kafka.sh`, `create-users.sh` | Tạo thêm 8 tài khoản |
| `machines/m4-shared/kafka/server.properties` | Bật bộ kiểm quyền theo hai nấc |
| `machines/m4-shared/kafka/` (file mới) | Danh sách quyền và script cấp quyền, chạy lại nhiều lần không hỏng |
| `scripts/check-kafka.sh` | Kiểm được từng tài khoản, gồm cả việc bị từ chối ở topic của service khác |

## 3. Việc chạy tay

Claude chạy khi Luong Chi Bach đã cho phép (AGENTS §3f.11). Mật khẩu đi thẳng từ env pool sang `.env` và GitHub secret, không hiện ra màn hình. Riêng file env pool dùng chung của team thì Luong Chi Bach cập nhật.

- [ ] Tạo mật khẩu bằng `scripts/gen-secrets.sh m4`, rồi ghi vào env pool
- [ ] Tạo lại env của Máy 1, Máy 2, Máy 4 bằng `scripts/build-env.sh`
- [ ] Cập nhật secret `ENV_M1`, `ENV_M2` của `pps-deploy`
- [ ] Chép `machines/m4-shared/` và `.env` lên `/opt/pps/m4-shared` ở Máy 4, giữ lại bản `server.properties` cũ

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]]
