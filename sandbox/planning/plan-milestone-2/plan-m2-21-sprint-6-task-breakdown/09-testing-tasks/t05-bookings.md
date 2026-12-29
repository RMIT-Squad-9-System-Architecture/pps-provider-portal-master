---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, testing, pps]
aliases: [T05 Bookings, Testing Bookings]
domain: I05
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 🧪 T05 Test Bookings

> [!abstract] TL;DR
> 10 bước thử trên web thật.
> **5 h · PIC Luong Chi Bach · 07/01**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index|🧪 Testing Tasks]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t04-discounts|T04]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t06-ratings|T06]]

## 1. Bắt đầu khi

- [ ] Đã trả hết nợ của Sprint 6, gồm INF-TD-11 (chốt 29/12)
- [ ] I05 và I05-TD xong
- [x] INF-TD-01 xong

## 2. Setup

- [ ] PayPal Sandbox có tiền
- [ ] Một khách Premium, một khách thường của CP
- [ ] Partner key của CP
- [ ] SSH vào Máy 1; báo CP và team trước khi tắt máy
- [ ] CP chưa nối thật thì dùng `pps-smoke.sh`; nối rồi thì đặt từ web của CP

## 3. Thử

| # | Làm | Phải thấy |
|---|---|---|
| 1 | CP đặt phòng, gửi lại cùng đơn | Có đúng một booking Chờ duyệt |
| 2 | Duyệt booking | CP nhận kết quả; số phòng trống giảm |
| 3 | Từ chối một booking khác | CP nhận kết quả; phòng được trả lại |
| 4 | Mở hai tab, cùng duyệt một booking | Chỉ duyệt một lần |
| 5 | Khách hủy; lễ tân hủy | Trạng thái đúng; tiền hoàn thấy trong PayPal Sandbox |
| 6 | Khách Premium và khách thường cùng hỏi giá | Premium được giảm, khách thường không |
| 7 | Tới ngày nhận phòng | Tiền chuyển cho provider trong PayPal Sandbox |
| 8 | CP hỏi trạng thái booking bằng key đúng, rồi key sai | Đúng thì trả trạng thái; sai thì `401` |
| 9 | `owner.th` mở booking của `owner.vn` | Bị chặn `403` |
| 10 | Gửi nhiều booking liên tục, giữa chừng tắt Booking ở Máy 1 | Máy 2 chạy tiếp; không mất, không trùng booking |

Ghi kết quả ở [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/04-test-run|Kết quả chạy]], lỗi ở [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/05-defects|Lỗi và bản fix]].

## 4. Done khi

- [ ] Mọi bước ✅, có ảnh hoặc log
- [ ] Mọi lỗi đã sửa, merge, deploy; thử lại không còn defect

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/05-bookings|I05 ở Sprint 6]] · [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/03-verify-on-main|Kiểm trên main của I05]]
