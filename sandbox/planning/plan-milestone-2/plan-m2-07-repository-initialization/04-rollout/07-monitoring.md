---
id: PLAN-M2-07-04-07
tags: [planning, milestone-2, deployment, monitoring, runbook, pps]
aliases: [Theo dõi deploy M2, Rollout Monitoring]
created: 2026-12-15
updated: 2026-12-15
---
# 📈 Theo dõi: kiểm đầu cuối, kiểm hằng ngày, xử lý sự cố

> [!abstract] TL;DR
> Ba việc: (1) S6, kiểm một request đi hết FE → Gateway → service → Kafka làm bằng chứng GĐ3; (2) mỗi ngày chạy `scripts/status.sh` từ laptop để xem container, RAM, đĩa của 6 máy; (3) bảng xử lý sự cố hay gặp. Giám sát bằng OCI Monitoring chờ PQ-124 (PLAN-M2-01).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/06-guide-s5-m5-pms|06 Máy 5]]

## 1. S6 - Kiểm đầu cuối

| # | Kiểm | Lệnh hoặc cách | Đúng khi |
|---|---|---|---|
| 1 | Frontend | Mở `https://app-pp.roomscanner.me` | Trang tải, không cảnh báo chứng chỉ |
| 2 | Gateway | `curl -sS https://api-pp.roomscanner.me/actuator/health` | `{"status":"UP"}` |
| 3 | Gateway → service | Gọi một route qua Gateway (ví dụ health của Account qua route Gateway) | 200 |
| 4 | Eureka | Bảng Eureka (Guide S3 bước 5) | 7 service, Account, Booking, Search có 2 instance |
| 5 | Kafka | `scripts/check-kafka.sh m2` | `OK produce`, `OK consume` |
| 6 | Database | `scripts/check-m6.sh m1` | 20 dòng `OK` |
| 7 | Rolling | Deploy lại `account`, gọi liên tục mục 3 trong lúc chạy | Không có request lỗi |
| 8 | Shared PMS | `curl https://pms.roomscanner.me/api/v1/status` vài lần, từ laptop và từ container `pms-integration-service` Máy 2 (`docker exec ... wget -qO-`) | Health `UP`, `instance` đổi giữa `pms-1`, `pms-2` |

Ghi kết quả (ảnh, output đã bỏ IP) vào GitHub issue, link vào nhật ký [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#5. Nhật ký giai đoạn|Roadmap §5]] làm bằng chứng GĐ3; đổi S6-1 → S6-8 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]].

## 2. Kiểm hằng ngày (5 phút)

Sau S7: mở dashboard Datadog `PPS Main - Overview` trước; email từ monitor thay phần lớn việc dò tay ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/09-guide-s7-datadog\|Guide S7]]). `status.sh` dùng khi cần chi tiết hoặc Datadog chưa có máy đó.

```bash
cd codebase/pps-deploy
scripts/status.sh            # mỗi máy m1 → m6: container không healthy, RAM trống, đĩa còn, lần restart gần nhất
gh run list -R RMIT-Squad-9-System-Architecture/pps-deploy -L 5     # deploy gần đây
```

| Ngưỡng | Làm gì |
|---|---|
| Container `unhealthy` hoặc `Restarting` | Xem `docker logs --tail 100`, báo owner service |
| RAM trống dưới 500 MB (Máy 1, 2) hoặc 1 GB (Máy 6) | `docker stats --no-stream`, hạ `mem_limit` service ít dùng, báo Claude |
| Đĩa còn dưới 20% | `docker image prune -f`; Máy 6 xem dung lượng volume |
| Deploy đỏ 2 lần liền | Dừng merge `main` của service đó, xem log run |

## 3. Sự cố hay gặp

| Triệu chứng | Nguyên nhân thường gặp | Xử lý |
|---|---|---|
| Service không lên, log `password authentication failed` | `ENV_Mx` lệch với `.secrets/m6.env` | Ghép lại env (Guide S4 bước 2), deploy lại |
| `UnknownHostException` hoặc gọi `localhost` | Thiếu biến host, đang chạy profile `local` | Kiểm `SPRING_PROFILES_ACTIVE=prod` trong compose |
| Eureka thấy instance địa chỉ `172.x` | Service đăng ký bằng IP Docker | Kiểm `HOST_TS_IP` trong `ENV_Mx` |
| Kafka `SaslAuthenticationException` | User SCRAM chưa tạo hoặc sai mật khẩu | Chạy lại `create-users.sh` (Guide S3 bước 4) |
| Kafka `SSL handshake failed` | Client chưa tin CA nội bộ | Kiểm `PP_INTERNAL_CA_CERT` |
| `api-pp` lỗi chứng chỉ | Caddy chưa lấy được chứng chỉ (DNS sai, 443 bị chặn) | `docker logs caddy-api`, kiểm DNS (S0 bước 3) |
| Máy 1 hoặc 2 hết RAM, service bị kill (`OOMKilled=true`) | 5 service JVM trên 6 GB | Hạ `mem_limit`, báo Claude cân lại |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet|Cheatsheet lệnh]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills|PLAN-M2-01 Risks & Drills]]
