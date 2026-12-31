---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: In Progress
created: 2026-12-21
updated: 2026-12-31
---
# PLAN-M2-11 - I01 Status Tracking

> [!abstract] TL;DR
> Trạng thái, PR và bằng chứng của S5-06 đến S5-25; thứ tự merge.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/00-index|PLAN-M2-11]]

## Trạng thái task

Cập nhật 2026-12-22 23:00. Code đã push lên 5 PR (Account #4, client #8, Gateway #5, Discovery #4, deploy #27); chưa PR nào được review hay merge nên chưa task nào 🟢 Done.

| ID | Việc | Trạng thái | PR | Bằng chứng, ghi chú |
|---|---|---|---|---|
| S5-06 | Discovery 2 instance, loại instance chết | ✅ Done, merge và deploy 25/12 | [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4) (server); [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) (client) | Đã merge; chưa kiểm tay trên Eureka sau deploy |
| S5-07 | Gateway route, CORS | ✅ Done, merge và deploy 25/12 | [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) | Đã merge |
| S5-08 | Gateway kiểm JWE, token thu hồi | ✅ Done, merge và deploy 25/12 | [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) | Đã merge |
| S5-09 | Security filter dùng chung 7 service | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4), [pps-catalogue-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/5), [pps-booking-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/4), [pps-search-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/4), [pps-rating-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/5), [pps-event-notification-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/4), [pps-pms-integration-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/4) | Đã merge; README thư viện ở [pps-security-lib#2](https://github.com/RMIT-Squad-9-System-Architecture/pps-security-lib/pull/2) |
| S5-10 | Rate limit | ✅ Done, merge và deploy 25/12 | [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) | Đã merge |
| S5-11 | Partner key cho CP | ✅ Done, merge và deploy 25/12 | [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) | Đã merge |
| S5-12 | Đăng ký, shard, routing | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4); [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8) | Đã merge; client #8 đọc đúng lỗi theo contract |
| S5-13 | Kích hoạt email, gửi lại link | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Đã merge |
| S5-14 | Đăng nhập email hoặc số điện thoại | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4); [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8) | Đã merge |
| S5-15 | Khóa sau 5 lần sai | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Đã merge |
| S5-16 | Đăng xuất, thu hồi cả phiên | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Đã merge |
| S5-17 | Refresh token trong cookie | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Đã merge |
| S5-18 | Đăng nhập Google | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4); [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8) | Google theo D07 §7.5, D09 §7.3 (web làm PKCE); đặt lại mật khẩu (SM-02 T3). Đã chạy trên trình duyệt với Google giả lập; chưa thử Google thật |
| S5-19 | Xem, sửa profile | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Đã merge |
| S5-20 | Chuyển shard khi đổi quốc gia | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Theo D05 §5.1, §5.2, §8.1 và SM-04; hai lượt kiểm độc lập, chạy dồn hàng trăm lần chuyển không mất hay nhân đôi tài khoản |
| S5-21 | Logo WebP lên R2 | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Đã merge |
| S5-22 | `ProviderChanged` qua outbox | ✅ Done, merge và deploy 25/12 | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Đã merge |
| S5-23 | Kafka principal, ACL mỗi service | 🟢 Xong 31/12 cùng INF-TD-02 (#322) | - | Dời sang Sprint 6 (TD-M2-I1-07), Luong Chi Bach đồng ý 2026-12-24, xem [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt\|08 Technical Debt]] |
| S5-24 | Kiểm thật chuỗi đăng nhập trên `main` | ➡ Gộp vào T01 (#327) | - | Test ở T01 |
| S5-25 | Infra + seed 3 tài khoản mẫu | ✅ Done, merge và deploy 25/12 | [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27); [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | Đã merge; seed `owner.vn`, `owner.th`, `owner.global`, chỉ chạy khi có `PP_SEED_OWNER_PASSWORD` |

Quốc gia cư trú theo đúng Milestone 1 (G8: danh sách chọn mọi nước, tra `country_shard_map`). Bản chỉ còn VN và TH ngày 2026-12-22 đã bỏ trong cùng ngày (Tran Nhat Minh); note M1 không đổi.

## Cập nhật 2026-12-23

| Việc | Kết quả |
|---|---|
| Form đăng ký (web #8) | Quốc gia cư trú là ô tìm kiếm trên danh sách (PP-REG-S04); chọn nước thì mã điện thoại tự đổi theo, vẫn sửa được (không đồng nhất hai trường) |
| Mã điện thoại (Account #4) | Nhận mã của mọi nước (PP-REG-M03) |
| Trang hồ sơ (web #8) | Mở ra ở chế độ xem; bấm Sửa mới sửa được; email luôn khóa |
| Gửi lại link kích hoạt (Account #4) | Theo SM-01 T4: chỉ tạo link mới khi link cũ đã hết hạn (Tran Nhat Minh chốt 2026-12-23) |
| Kiểm tay | Người dùng đã thử đăng nhập Google thật, đọc chữ tiếng Việt và upload logo trên máy cá nhân |
| GitHub Actions | Tổ chức hết phút miễn phí tháng 12; Luong Chi Bach báo làm CI thủ công tới tháng mới. Account `23dd04d` kiểm tay: 252 test đạt, image `linux/arm64` build được |
| Deploy tay | `scripts/deploy-manual.sh` trong [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) (mới chạy thử ở chế độ in lệnh); Máy 4 cần đường đăng nhập user `deploy` |
| Review | 12 PR của I01 đang mở, chưa merge: 5 PR triển khai và 7 PR S5-09 (6 service, 1 tài liệu của `pps-security-lib`) |

## Cập nhật 2026-12-24

| Việc | Kết quả |
|---|---|
| CI/CD | Chạy lại trên runner tự host `pp-m3-runner` ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index\|PLAN-M2-18]]); merge vào `main` là tự deploy, `scripts/deploy-manual.sh` chỉ còn là dự phòng |
| Gộp `main` | 12 nhánh PR đã gộp `main`. 8 nhánh xung đột ở `.github/workflows/ci.yml`: giữ bản runner mới, thêm lại phần đăng nhập thư viện security (`PACKAGES_TOKEN`) |
| CI | 12/12 PR xanh lúc 10:42 |
| Test web | Một test trượt vì runner một lõi chạy chậm hơn 1 giây chờ mặc định; nới `asyncUtilTimeout` lên 5 giây ([pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8), `d915fde`), 171/171 đạt |
| Commit sắp deploy | deploy `c8aefa0`, Discovery `61ad72f`, Gateway `a8a3409`, Account `37b555d`, web `d915fde` |
| Review | Chưa PR nào được review hay merge |

## Thứ tự merge

Làm đúng theo [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/02-deploy-and-migrate|runbook]]: deploy #27, Discovery #4, Account #4, Gateway #5, client #8. Làm sai thứ tự thì service rớt khỏi Eureka.

Merge là tự deploy: 6 PR security filter (S5-09) và PR service của Tran Dinh Hai chỉ merge sau khi chạy xong runbook. Catalogue #4, Booking #5, Search #5 của Hải còn chờ `pps-deploy` #26.

> [!warning] Xung đột với PR của Tran Dinh Hai
> [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4), [pps-booking-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5), [pps-search-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5), [pps-rating-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6), [pps-provider-client#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9) cùng sửa file với PR tương ứng ở trên (`SecurityConfig.java`, `application*.yaml` hoặc file ngôn ngữ), nên ai merge sau phải gỡ xung đột.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile|PLAN-M2-08 I01]] (task, cách kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|08 Technical Debt]]
