---
id: PLAN-M2-49
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
domain: I01
status: Draft
created: 2027-01-01
updated: 2027-01-01
---
# 🔑 PLAN-M2-49 - Cấu hình và secret

> [!abstract] TL;DR
> Thêm một chứng chỉ, một khóa riêng và ba công tắc. Không ghi giá trị vào vault, PR hay issue.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/02-deploy|Deploy]]

| Biến | Đặt ở | Bí mật? | Là gì |
|---|---|---|---|
| `EUREKA_TLS_CERT` | `ENV_M4` | Không | Chứng chỉ của Eureka |
| `EUREKA_TLS_KEY` | `ENV_M4`, env pool | **Có** | Khóa riêng của chứng chỉ |
| `PP_INTERNAL_CA_TRUSTSTORE` | `ENV_M1`, `ENV_M2`, `ENV_M4` | Không | Chứng chỉ CA ở dạng client của Eureka đọc được; script tự tạo |
| `EUREKA_SERVER_TLS` | `ENV_M4` | Không | Công tắc 1 |
| `EUREKA_TLS` | `ENV_M1`, `ENV_M2`, `ENV_M4` | Không | Công tắc 2 |
| `EUREKA_PLAIN_OFF` | `ENV_M4` | Không | Công tắc 3 |

- Công tắc chỉ nhận `on` hoặc để trống.
- Ký chứng chỉ trên laptop giữ khóa CA: `scripts/sign-cert.sh pp-m4-eureka "$TS_M4" eureka-1 eureka-2`. Không chép khóa CA lên server.
- Trước khi ghi đè `ENV_M1`, `ENV_M2`, `ENV_M4`: so tên biến và mã băm với `.env` đang chạy trên máy. File trên laptop có thể cũ hơn server.
- Cập nhật env pool ngay trong bước này. Hết hạn chứng chỉ thì ký lại, thay secret, deploy lại Discovery.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca|Runbook CA nội bộ]]
