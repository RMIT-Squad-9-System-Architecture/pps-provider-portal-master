---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🔑 INF-TD-02 - Cấu hình và secret

> [!abstract] TL;DR
> Tám mật khẩu mới do script tạo. Tài khoản phải có trên broker và mật khẩu phải có trong `ENV_M1`, `ENV_M2` **trước** khi merge PR phân quyền.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Deploy cả đợt]]

Script và biến dưới đây nằm trong nhánh `feature/bach/s6-kafka-acl` của `pps-deploy`, chưa merge. Không ghi giá trị vào vault, PR hay issue.

## 1. Secret mới (chỉ ghi tên)

| Biến | Đặt ở đâu |
|---|---|
| `PP_KAFKA_ACCOUNT_PASSWORD`, `PP_KAFKA_BOOKING_PASSWORD`, `PP_KAFKA_SEARCH_PASSWORD` | `.env` Máy 4, `ENV_M1`, `ENV_M2` |
| `PP_KAFKA_CATALOGUE_PASSWORD`, `PP_KAFKA_RATING_PASSWORD` | `.env` Máy 4, `ENV_M1` |
| `PP_KAFKA_EVENT_PASSWORD`, `PP_KAFKA_PMS_PASSWORD` | `.env` Máy 4, `ENV_M2` |
| `PP_KAFKA_MONITOR_PASSWORD` | `.env` Máy 4; INF-TD-04 dùng sau |
| `M5_TS_IP` | `.env` Máy 4, để giới hạn `pms`. Để trống là cho mọi địa chỉ |
| `KAFKA_ALLOW_UNLISTED` | `.env` Máy 4: `true` ở nấc 1, `false` ở nấc 2. Không có mặc định; thiếu thì Kafka không khởi động |

`PP_KAFKA_PP_PASSWORD` giữ tới hết bước S8, ở cả Máy 4, `ENV_M1` và `ENV_M2`, vì bản cũ của compose còn cần nó. Compose khai báo mật khẩu mới là bắt buộc: thiếu thì deploy dừng ngay, không chạy với mật khẩu rỗng.

## 2. Sửa gì trong `pps-deploy`

| File | Sửa |
|---|---|
| `machines/m1/compose.yaml`, `machines/m2/compose.yaml` | Mỗi service dùng tài khoản và mật khẩu riêng |
| `machines/m4-shared/kafka/start-kafka.sh`, `create-users.sh` | Tạo thêm 8 tài khoản |
| `machines/m4-shared/kafka/server.properties` | Bật bộ kiểm quyền theo hai nấc |
| `machines/m4-shared/kafka/access.txt` (mới) | Danh sách quyền và quota, là bản đang áp dụng |
| `machines/m4-shared/kafka/access.sh` (mới) | `open`, `grant`, `check`, `watch`, `audit`, `close`, `prune`; chạy lại nhiều lần không hỏng |
| `scripts/check-kafka-access.sh` (mới) | Từ máy khác, thử từng tài khoản: vào được topic của mình, bị từ chối ở chỗ của service khác. Không đổi gì |
| `scripts/check-kafka.sh` | Dùng `pp-monitor` thay cho `pp` |
| `tests/kafka-access-test.sh`, `tests/KafkaAccess.java` (mới) | Thử toàn bộ các bước trên Kafka tạm |

## 3. Việc chạy tay

Claude chạy khi Luong Chi Bach đã cho phép (AGENTS §3f.11). Mật khẩu đi thẳng từ env pool sang `.env` và GitHub secret, không hiện ra màn hình. Riêng file env pool dùng chung của team thì Luong Chi Bach cập nhật.

- [x] Tạo 8 mật khẩu mới bằng `scripts/gen-secrets.sh m4`, rồi ghi vào env pool (31/12, trên laptop của Luong Chi Bach)
- [ ] Xin Tran Nhat Minh giá trị `PMS_KAFKA_SQUAD9_PASSWORD` rồi ghi vào `.secrets/m4.env`. Ngày 31/12 đã xem Máy 5: PMS đang chạy bản 17/12, chưa có biến Kafka nào, nên không lấy được ở đó. Việc này **không chặn S6**: để trống thì script không tạo lại `pms`, tài khoản đang có trên Kafka giữ nguyên. Laptop chưa có giá trị này, nên **chạy `gen-secrets.sh m4` lúc này sẽ tạo mật khẩu mới, lệch với Shared PMS**. Ngày 31/12 đã bỏ qua dòng này khi tạo
- [x] Tạo lại env của Máy 1, Máy 2 bằng `scripts/build-env.sh` (31/12). **Máy 4 không dùng script**: 6 mật khẩu CP trên server khác bản laptop, nên lấy `.env` đang chạy rồi thêm 10 biến mới
- [x] (31/12) Cập nhật secret `ENV_M1`, `ENV_M2` của `pps-deploy`
- [x] (31/12) So mã băm mật khẩu giữa ba file env, không in giá trị
- [x] (31/12: `~/kafka-acl-staging`, `~/kafka-acl-backup`) Chép file mới vào **thư mục tạm** ở Máy 4, sao lưu `compose.yaml`, `.env` và `kafka/` đang dùng. Chỉ tráo file ngay trước lệnh khởi động lại: container cũ mà khởi động với file mới thì không chạy được

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]]
