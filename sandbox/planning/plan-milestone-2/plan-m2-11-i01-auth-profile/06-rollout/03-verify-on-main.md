---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: In Progress
created: 2026-12-21
updated: 2026-12-22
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
- [ ] Tắt một bản service: Eureka loại nó trong khoảng 20 giây

## Theo dõi

Cần cảnh báo trên các dòng log `ALERT SHARD_MIGRATION`, `ALERT OUTBOX_MESSAGE`, `ALERT ACCOUNT_DIRECTORY`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/02-deploy-and-migrate|Runbook]]
