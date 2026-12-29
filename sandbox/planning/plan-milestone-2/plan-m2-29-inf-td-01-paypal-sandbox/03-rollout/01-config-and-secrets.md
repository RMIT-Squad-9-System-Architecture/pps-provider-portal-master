---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-27
updated: 2026-12-29
---
# PLAN-M2-29 - INF-TD-01 - Cấu hình và secret

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]

> [!abstract] INF-TD-01 PayPal
> Cần đúng **2 secret mới**: `PAYPAL_CLIENT_ID` và `PAYPAL_CLIENT_SECRET`. Giá trị nằm trong env pool. Không ghi giá trị vào vault, PR hay issue.

## Biến môi trường

| Biến | Giá trị |
|---|---|
| `PAYPAL_BASE_URL` | Không cần đặt: mặc định là PayPal Sandbox |
| `PP_PMS_RETURN_ORIGINS_SQUAD_10` | `https://roomscanner.itsb1n.id.vn` (PQ-2901), không có dấu `/` ở cuối. **Chưa đặt trên server**, nên Booking còn từ chối báo giá cho Squad 10. S6-16 đặt khi nối: [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/06-rollout/01-config-and-secrets\|cấu hình của I07 PMS]] |

## Secret (chỉ ghi tên)

| Secret | Đặt ở đâu | Hiện trạng 28/12 |
|---|---|---|
| `PAYPAL_CLIENT_ID`, `PAYPAL_CLIENT_SECRET` | `.secrets/paypal.env` trên laptop → `ENV_M1`, `ENV_M2` | ✅ 28/12: đã có trong `.secrets/`, `ENV_M1`, `ENV_M2`. Thử đăng nhập PayPal ra `200` |
| `ENV_M1`, `ENV_M2` | GitHub secret của `pps-deploy` | ✅ 28/12 đã cập nhật, chỉ thêm biến mới, không đổi giá trị cũ. Server nhận từ lần deploy kế tiếp |
| `DEPLOY_SSH_*`, `GHCR_READ_*` | GitHub secret của `pps-deploy` | ✅ Đã có, không phải đụng |

Hai key là của app `pp-escrow`, trên tài khoản PayPal Sandbox dùng chung với CP. Máy 1 và Máy 2 dùng **cùng** giá trị; Booking và PMS Integration cũng dùng chung.

### Các bước (Git Bash, sau khi merge deploy#30 và deploy#31) - ✅ cả 5 bước xong 28/12

**1. Lấy bản mới của `pps-deploy`**

```bash
cd /d/RMIT/system-architecture/pps-provider-portal-master/codebase/pps-deploy
git switch main && git pull
```

**2. Tạo file `.secrets/paypal.env`** với hai dòng, dán giá trị sau dấu `=`, không có dấu cách hay dấu nháy. Git đã bỏ qua file này.

```
PAYPAL_CLIENT_ID=
PAYPAL_CLIENT_SECRET=
```

**3. Thử key trước khi đưa lên.** Ngày 28/12 đã thử key trong env pool và ra `200`; vẫn thử lại sau khi dán. Phải in ra `200`. Ra `401` là sai key, dừng lại hỏi Lam.

```bash
( . .secrets/paypal.env; curl -s -o /dev/null -w '%{http_code}\n' -u "$PAYPAL_CLIENT_ID:$PAYPAL_CLIENT_SECRET" -d grant_type=client_credentials https://api-m.sandbox.paypal.com/v1/oauth2/token )
```

**4. Cập nhật hai GitHub secret**

```bash
scripts/build-env.sh m1 && gh secret set ENV_M1 -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m1
scripts/build-env.sh m2 && gh secret set ENV_M2 -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m2
```

Danh sách "optional and empty" **không được** có `PAYPAL_*`. Còn `EUREKA_PASSWORD` trong đó là bình thường.

**5. Ghi 2 key vào env pool.** Đã làm 28/12.

## Topic và ACL Kafka

Có 2 topic mới: `pp.booking.payment-outcome` (3 partition, giữ 7 ngày) và `pp.booking.payment-outcome.dlt`. Tạo **trước** khi deploy Booking#10. Chạy trên Máy 4, trong `/opt/pps/m4-shared`, sau khi chép `kafka/topics.txt` mới lên:

```bash
docker compose exec -T kafka sh -c "$(cat kafka/create-topics.sh)" < kafka/topics.txt
```

Chạy lại không hỏng gì: topic đã có thì giữ nguyên.

✅ **Đã làm 28/12:** script báo `OK 26/26`, hai topic mới có đúng 3 và 1 partition.
