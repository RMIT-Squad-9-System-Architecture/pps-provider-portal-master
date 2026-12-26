---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: In Progress
created: 2026-12-21
updated: 2026-12-25
---
# PLAN-M2-11 - I01 Kiểm trên main

> [!abstract] TL;DR
> Việc kiểm sau deploy (S5-24). Chưa làm mục nào.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/00-index|06-rollout]]

## Kiểm thật

- [ ] Đăng ký, kích hoạt qua email, đăng nhập bằng email và bằng số điện thoại
- [ ] Đăng nhập Google: tài khoản mới điền form, tài khoản cũ vào thẳng
- [ ] Quên mật khẩu: nhận mail, đặt lại, đăng nhập lại
- [ ] Đổi quốc gia VN sang TH: hồ sơ và đăng nhập vẫn chạy
- [ ] Upload logo, xem ảnh trên trang hồ sơ
- [ ] Sai mật khẩu 5 lần trong 60 giây thì khóa 15 phút
- [ ] Đăng xuất một tab, tab khác cũng thoát
- [ ] Giết một bản service bằng `docker kill` (dừng êm bằng `docker stop` thì service tự hủy đăng ký, không phải phép thử này): Gateway thôi thấy bản đó sau khoảng 33 đến 43 giây, trung bình 38 giây (số đo cục bộ ở mục dưới)

## Thời gian Eureka loại một bản chết

Đo cục bộ ngày 2026-12-25 bằng Docker Desktop, 10 lần chạy. Discovery build từ nhánh `feature/minh/i01-discovery` (một instance); client là `rating-service` thật (heartbeat 5 giây, lease 15 giây) bị `docker kill`; đọc REST và Gateway mỗi 1 giây. Chưa đo trên máy thật (hai peer Eureka) và chưa đo khi mất cả máy.

| Nơi quan sát (thời gian tính từ lúc kill) | Nhỏ nhất | Trung bình | Lớn nhất |
|---|---|---|---|
| Registry của Discovery (dòng log `expired lease`) | 26,0 giây | 30,1 giây | 34,5 giây |
| Đọc REST `/eureka/apps` (qua response cache của server) | 31,1 giây | 35,3 giây | 40,1 giây |
| Danh sách registry trong Gateway (`/actuator/health`) | 33,0 giây | 38,1 giây | 43,0 giây |

- **Định tuyến phụ thuộc dòng Gateway:** Gateway còn giữ bản đã chết thì còn có thể gửi request vào nó. Cache của load balancer trong Gateway (TTL 5 giây) có thể cộng thêm tới 5 giây; phần này suy ra từ cấu hình, chưa đo.
- Con số "khoảng 20 giây" ghi trước đây là sai: Eureka 2.0.6 chỉ coi lease hết hạn sau **hai lần** `duration` kể từ heartbeat cuối (30 giây, không phải 15 giây), sau đó mới đến chu kỳ evict 5 giây và các tầng cache.

## Theo dõi

Cần cảnh báo trên các dòng log `ALERT SHARD_MIGRATION`, `ALERT OUTBOX_MESSAGE`, `ALERT ACCOUNT_DIRECTORY`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/02-deploy-and-migrate|Runbook]]
