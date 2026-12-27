---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-27
---
# PLAN-M2-29 - INF-TD-01 - Cấu hình và secret

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]

> [!abstract] INF-TD-01 PayPal
> Cần đúng **2 secret mới**: `PAYPAL_CLIENT_ID` và `PAYPAL_CLIENT_SECRET`. Giá trị nằm trong tin nhắn của Lam ở nhóm chat. Không ghi giá trị vào vault, PR hay issue.

## Biến môi trường

`PAYPAL_BASE_URL` không cần đặt: mặc định là PayPal Sandbox.

## Secret (chỉ ghi tên)

| Secret                        | Đặt ở đâu                                              | Hiện trạng 27/12                   |
| ----------------------------- | ------------------------------------------------------ | ---------------------------------- |
| `PAYPAL_CLIENT_ID`            | `.secrets/paypal.env` trên laptop → `ENV_M1`, `ENV_M2` | ⬜ Chưa có                          |
| `PAYPAL_CLIENT_SECRET`        | Như trên                                               | ⬜ Chưa có                          |
| `ENV_M1`, `ENV_M2`            | GitHub secret của `pps-deploy`                         | 🟡 Đã có, phải cập nhật thêm 2 key |
| `DEPLOY_SSH_*`, `GHCR_READ_*` | GitHub secret của `pps-deploy`                         | ✅ Đã có, không phải đụng           |

Hai key là của app `pp-escrow`, trên tài khoản PayPal Sandbox dùng chung với CP. Máy 1 và Máy 2 dùng **cùng** giá trị.

### Các bước (Git Bash, sau khi merge deploy#30)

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

**3. Thử key trước khi đưa lên.** Phải in ra `200`. Ra `401` là sai key, dừng lại hỏi Lam.

```bash
( . .secrets/paypal.env; curl -s -o /dev/null -w '%{http_code}\n' -u "$PAYPAL_CLIENT_ID:$PAYPAL_CLIENT_SECRET" -d grant_type=client_credentials https://api-m.sandbox.paypal.com/v1/oauth2/token )
```

**4. Cập nhật hai GitHub secret**

```bash
scripts/build-env.sh m1 && gh secret set ENV_M1 -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m1
scripts/build-env.sh m2 && gh secret set ENV_M2 -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m2
```

Danh sách "optional and empty" **không được** có `PAYPAL_*`. Còn `EUREKA_PASSWORD` trong đó là bình thường.

**5. Ghi 2 key vào env pool.**

## Topic và ACL Kafka
