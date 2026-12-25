---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: In Progress
created: 2026-12-21
updated: 2026-12-25
---
# PLAN-M2-11 - I01 Technical Debt

> [!abstract] TL;DR
> Chỗ chưa làm, chưa kiểm (TD-M2-I1-01 đến TD-M2-I1-06, TD-M2-I1-08, TD-M2-I1-09, TD-M2-I1-10, TD-M2-I1-11), và việc của I01 trễ sang Sprint 6 (TD-M2-I1-07).
> Mã nợ của plan này là **TD-M2-I1-NN**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/00-index|PLAN-M2-11]]

## Chỗ làm tắt và rủi ro

| ID | Chỗ | Bằng chứng | Rủi ro | Trả khi |
|---|---|---|---|---|
| TD-M2-I1-01 | Gateway chưa có circuit breaker và health check theo từng instance | PR [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) | Instance lỗi vẫn có thể nhận request cho tới khi bị loại khỏi Discovery | Đã làm trong PR [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5), chưa merge (Sprint 6, M2-01.5) |
| TD-M2-I1-02 | Chưa kiểm tay: loại instance chết trên Eureka, thông báo lỗi trên form, stack local đầy đủ | Ô chưa tick ở PR [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4), [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8), [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) | Lỗi chỉ lộ ra trên `main` | S5-24 |
| TD-M2-I1-03 | `build-env.sh` dựng lại toàn bộ file env | PR [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) | Chạy khi thiếu `.secrets/` sẽ ghi đè secret đang chạy | Lúc cập nhật `ENV_M*`: chỉ người có đủ `.secrets/` chạy |
| TD-M2-I1-04 | Chưa có hạn thời gian cho cả một request: lưu hồ sơ kèm đổi quốc gia khi database im lặng giữa chừng trả `503` sau khoảng 15 giây, lâu hơn timeout của Gateway | `pps-account-service` | Người dùng thấy lỗi của Gateway thay vì lỗi của Account | Đã làm cho PR [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) (chưa commit): request trả `503` trong 4 s, việc chuyển chạy nền |
| TD-M2-I1-05 | Đổi định dạng payload `ProviderChanged` có thể làm dừng phát sự kiện của vài tài khoản (mốc version thấy cùng version khác nội dung) | `OutboxRelay` | Người vận hành phải xóa `stopped_at` bằng tay; thiết kế không nói ai làm và làm sao | Trước lần đổi payload kế tiếp |
| TD-M2-I1-06 | `account_global` khôi phục về đúng lúc một lần chuyển đang `STARTED` thì bản cũ ở shard nguồn ghi đè bản mới hơn (theo đúng D05 §5.2 bước 3) | `ShardMover` | Mất thay đổi mới nhất của tài khoản đó, chỉ sau khi khôi phục database | Khi D05 có quy tắc cho trường hợp này |
| TD-M2-I1-08 | Gateway gọi service bằng HTTP, chưa service nào phục vụ TLS (bundle `pp-internal` chỉ là truststore). Lệch D15 V5 và nhãn `[HTTPS]` của D08 | `application-prod.yaml` của các service; không có `server.ssl` | Request và token giữa các VM chỉ được mã hóa bởi Tailscale | [CẦN ĐIỀN] |
| TD-M2-I1-09 | Service và Gateway đăng ký, đọc Eureka bằng `http://`, mật khẩu Eureka không có TLS. Lệch SDD Edge §7 và D15 V5 | `EUREKA_URLS` trong `machines/m1`, `m2`, `m4` `compose.yaml` của `pps-deploy` | Mật khẩu Eureka chỉ được mã hóa bởi Tailscale giữa các VM | Code đã chuẩn bị trên nhánh `feature/minh/eureka-tls` (`pps-discovery-service`, `pps-deploy`), chưa commit. Còn nợ tới khi PR merge, người giữ khóa CA (Luong Chi Bach) cấp chứng chỉ và cả ba công tắc `EUREKA_SERVER_TLS`, `EUREKA_TLS`, `EUREKA_PLAIN_OFF` đã bật |
| TD-M2-I1-10 | Gateway không trả lời và không có timeout cho client gửi dở body request rồi không gửi tiếp | Quan sát khi kiểm PR #5: kết nối vẫn mở sau 12 giây, code trước PR #5 cũng vậy; `application.yaml` của Gateway không đặt timeout đọc request hay idle | Client treo giữ kết nối và phần body đã nhận ở Gateway (1 instance) không giới hạn thời gian. Không ảnh hưởng breaker vì body được đọc hết trước khi chọn instance | [CẦN ĐIỀN] (sprint, người làm) |
| TD-M2-I1-11 | Đổi quốc gia kèm đổi số điện thoại mà shard nguồn hỏng đúng giữa lúc đổi số ở `account_global` và lúc commit: lần chuyển bị hủy nhưng số mới vẫn giữ (D05 §5.1), các trường khác phải nhập lại | `ProfileService.save`, `changePhone` (đọc code, chưa tái hiện) | Người dùng thấy chỉ số điện thoại đổi, lưu lại phải tải dữ liệu hiện tại rồi nhập lại | Tran Nhat Minh chấp nhận 2026-12-25; chỉ trả khi team đổi thứ tự ở D05 §5.1 |

## Việc trễ sang Sprint 6

✅ **Luong Chi Bach đồng ý 2026-12-24** dời sang Sprint 6, làm cùng lúc với TD-06.

| ID | Việc | Hiện trạng | Lý do | Rủi ro | Xong khi | Ai |
|---|---|---|---|---|---|---|
| TD-M2-I1-07 | S5-23: mỗi service một Kafka principal, ACL theo topic | Mọi service còn dùng user chung `pp` (`machines/m1`, `m2` `compose.yaml` của `pps-deploy`) | Mức 🟡 được trễ sang Sprint 6 theo PLAN-M2-08; phải đụng broker Máy 4 dùng chung với CP | Một service bị lộ hoặc lỗi ghi được vào mọi topic của PP | Kiểm của S5-23 ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile\|PLAN-M2-08 I01]]: principal của Rating ghi vào topic booking bị từ chối | Tran Nhat Minh |

Ghi song song ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|PLAN-M2-07 Technical Debt]] (TD-M2-I1-07). ACL chỉ có hiệu lực khi broker đã bật authorizer (TD-06).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|07 Status Tracking]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|PLAN-M2-07 Technical Debt]]
