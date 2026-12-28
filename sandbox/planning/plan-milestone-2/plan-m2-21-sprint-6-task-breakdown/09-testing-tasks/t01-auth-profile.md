---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, testing, pps]
aliases: [T01 Auth & Profile, Testing Auth & Profile]
domain: I01
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 🧪 T01 Test Auth & Profile

> [!abstract] TL;DR
> 9 bước thử trên web thật.
> **3 h · PIC Luong Chi Bach · 06/01**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index|🧪 Testing Tasks]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t02-dashboard-notifications|T02]]

## 1. Bắt đầu khi

- [ ] Đã trả hết nợ của Sprint 6, gồm INF-TD-11 (chốt 29/12)
- [ ] I01-TD xong, INF-TD-02 đã bật

## 2. Setup

- [ ] Hai email chưa từng đăng ký, một tài khoản Google
- [ ] Tài khoản mẫu `owner.vn`, `owner.th`
- [ ] SSH vào Máy 1, Máy 2; báo team trước khi tắt service

## 3. Thử

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Đăng ký, bấm link kích hoạt trong email, đăng nhập bằng email rồi bằng số điện thoại | Vào được app cả hai cách |
| 2 | Đăng nhập Google bằng tài khoản mới, rồi bằng tài khoản cũ | Mới thì điền form, cũ thì vào thẳng |
| 3 | Quên mật khẩu, đặt lại | Nhận email, đăng nhập được bằng mật khẩu mới |
| 4 | Nhập sai mật khẩu 5 lần trong 60 giây | Bị khóa 15 phút |
| 5 | Đổi quốc gia VN sang TH, đổi logo | Hồ sơ còn đủ, vẫn đăng nhập được, logo hiện |
| 6 | Mở hai tab, đăng xuất một tab | Tab kia cũng thoát |
| 7 | Chạy checklist bảo mật SEC1 → SEC10 của DoD Sprint 5 | Đúng cột "Kết quả đúng" |
| 8 | `docker kill` một bản Booking, mở màn Bookings | Vẫn chạy bằng bản còn lại |
| 9 | `docker kill` cả hai bản, mở màn Bookings, rồi bật lại | Báo lỗi `503` ngay, không treo; bật lại thì chạy bình thường |

Ghi kết quả ở [[sandbox/planning/plan-milestone-2/plan-m2-22-t01-test-auth-profile/04-test-run|Kết quả chạy]], lỗi ở [[sandbox/planning/plan-milestone-2/plan-m2-22-t01-test-auth-profile/05-defects|Lỗi và bản fix]].

## 4. Done khi

- [ ] Mọi bước ✅, có ảnh hoặc log
- [ ] Mọi lỗi đã sửa, merge, deploy; thử lại không còn defect

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/01-auth-profile|I01 ở Sprint 6]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/03-verify-on-main|Kiểm trên main của I01]]
