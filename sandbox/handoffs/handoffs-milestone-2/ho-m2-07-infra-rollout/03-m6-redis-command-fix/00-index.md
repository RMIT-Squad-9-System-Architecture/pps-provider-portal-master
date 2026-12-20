---
id: HO-M2-07-03
tags: [handoffs, milestone-2, redis, elasticsearch, machine-6, devops, pps]
aliases: [M6 Redis command fix, Sửa lệnh Redis Máy 6]
created: 2026-12-18
updated: 2026-12-18
---
# 🧰 HO-M2-07 03 - Sửa cấu hình Redis Máy 6, quyền xem ES

> [!abstract] TL;DR
> Khi làm PLAN-M2-07 S8-5 (Redis Insight), user `readonly` bị từ chối. Nguyên nhân sâu hơn: từ lúc dựng Máy 6 (2026-12-15), cả **4 Redis chạy thiếu nửa cấu hình**: không giới hạn bộ nhớ, không AOF, user `readonly` không mật khẩu, không quyền. Sửa bằng [pps-deploy#18](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/18) và áp tay lên Máy 6 ngày 2026-12-18. Cùng PR: thêm quyền `monitor` cho `pp_viewer` để `_cat/indices` chạy (S8-6).

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/00-index|HO-M2-07]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/02-r2-image-storage/00-index|02 Kho ảnh R2]]

## 1. Lỗi

`command` của Redis trong `machines/m6/compose.yaml` là một chuỗi. Compose tách chuỗi này như shell và **dừng ở dấu `>` không có nháy** (coi là chuyển hướng). Dòng `--user readonly on >${PP_REDIS_READONLY_PASSWORD} ...` vì thế bị cắt, mất mọi thứ sau `on`.

| Thiết lập | File ghi | Thực tế trước 2026-12-18 | Sau khi sửa |
|---|---|---|---|
| `maxmemory` | 128 MB | 0 (không giới hạn) | 128 MB |
| `maxmemory-policy` | `allkeys-lru` | `noeviction` | `allkeys-lru` |
| `appendonly` | `yes` | `no` (mất dữ liệu khi container dừng bất thường) | `yes` |
| User `readonly` | mật khẩu, `+@read` | không mật khẩu, `-@all` | đăng nhập được, chỉ đọc (`SET` bị `NOPERM`) |

Phát hiện bằng `CONFIG GET` và `ACL LIST` trong container, rồi chạy `docker compose config` bản sửa ngay trên Máy 6 để thấy dòng lệnh đủ.

## 2. Cách áp (2026-12-18)

1. Sao lưu `/opt/pps/m6/compose.yaml` → `compose.yaml.bak-20261218`, chép bản mới.
2. Bật AOF trực tiếp trên từng Redis (`CONFIG SET appendonly yes`) trước khi tạo lại, để dữ liệu có sẵn trong AOF. Lúc đó cả 4 Redis đều 0 key.
3. `docker compose up -d` 4 service Redis: healthy sau 15 giây.
4. `docker compose up es-init`: role `pp_viewer` có thêm quyền index `monitor` (vẫn chỉ đọc).
5. Kiểm: cấu hình thật như bảng trên; `readonly` qua đường hầm OK; `_cat/indices` `200`; Account, Search, Booking, Gateway healthy, `api-pp` `200`.

## 3. Còn lại, bài học

- Redis revocation đang `allkeys-lru` theo file; SDD 02 muốn `noeviction`: làm ở S11-3.
- Lệnh trong Compose có ký tự shell (`>`, `<`, `|`, `&`) phải đặt trong nháy, hoặc viết `command` dạng danh sách.
- Kiểm cấu hình bằng giá trị đang chạy (`CONFIG GET`), không chỉ đọc file.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/10-guide-db-viewer|Guide S8]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]] (S8-5, S8-6, S11-3)
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01 Hạ tầng Oracle]] (dựng Máy 6)
