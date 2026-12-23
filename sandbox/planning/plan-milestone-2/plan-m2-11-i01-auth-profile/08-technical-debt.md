---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# PLAN-M2-11 - I01 Technical Debt

> [!abstract] TL;DR
> Việc của I01 đề xuất trễ sang Sprint 6, và chỗ chưa làm, chưa kiểm có ghi trong PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/00-index|PLAN-M2-11]]

## Việc trễ sang Sprint 6

📝 **Đề xuất**, chờ Luong Chi Bach đồng ý.

| Việc | Hiện trạng | Lý do | Rủi ro | Xong khi |
|---|---|---|---|---|
| S5-23: mỗi service một Kafka principal, ACL theo topic | Mọi service còn dùng user chung `pp` (`machines/m1`, `m2` `compose.yaml` của `pps-deploy`) | Mức 🟡 được trễ sang Sprint 6 theo PLAN-M2-08; phải đụng broker Máy 4 dùng chung với CP | Một service bị lộ hoặc lỗi ghi được vào mọi topic của PP | Kiểm của S5-23 ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile\|PLAN-M2-08 I01]]: principal của Rating ghi vào topic booking bị từ chối |

Ghi song song ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|PLAN-M2-07 Technical Debt]] (TD-09). ACL chỉ có hiệu lực khi broker đã bật authorizer (TD-06).

## Chỗ làm tắt và rủi ro

| Chỗ | Bằng chứng | Rủi ro | Trả khi |
|---|---|---|---|
| Gateway chưa có circuit breaker và health check theo từng instance | PR [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) | Instance lỗi vẫn có thể nhận request cho tới khi bị loại khỏi Discovery | Sprint 6 (M2-01.5) |
| Chưa kiểm tay: loại instance chết trên Eureka, thông báo lỗi trên form, stack local đầy đủ | Ô chưa tick ở PR [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4), [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8), [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) | Lỗi chỉ lộ ra trên `main` | S5-24 |
| `build-env.sh` dựng lại toàn bộ file env | PR [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) | Chạy khi thiếu `.secrets/` sẽ ghi đè secret đang chạy | Lúc cập nhật `ENV_M*`: chỉ người có đủ `.secrets/` chạy |
| Chưa có hạn thời gian cho cả một request: lưu hồ sơ kèm đổi quốc gia khi database im lặng giữa chừng trả `503` sau khoảng 15 giây, lâu hơn timeout của Gateway | `pps-account-service` | Người dùng thấy lỗi của Gateway thay vì lỗi của Account | Cần quyết định thiết kế (request trả `503` trong khi việc chuyển chạy nền) |
| Đổi định dạng payload `ProviderChanged` có thể làm dừng phát sự kiện của vài tài khoản (mốc version thấy cùng version khác nội dung) | `OutboxRelay` | Người vận hành phải xóa `stopped_at` bằng tay; thiết kế không nói ai làm và làm sao | Trước lần đổi payload kế tiếp |
| `account_global` khôi phục về đúng lúc một lần chuyển đang `STARTED` thì bản cũ ở shard nguồn ghi đè bản mới hơn (theo đúng D05 §5.2 bước 3) | `ShardMover` | Mất thay đổi mới nhất của tài khoản đó, chỉ sau khi khôi phục database | Khi D05 có quy tắc cho trường hợp này |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|07 Status Tracking]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|PLAN-M2-07 Technical Debt]]
