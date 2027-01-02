---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, testing, pps]
aliases: [T02 Tổng quan & chuông, Testing Tổng quan & chuông]
domain: I02
status: In Progress
created: 2026-12-27
updated: 2026-12-31
---
# 🧪 T02 Test Tổng quan & chuông

> [!abstract] TL;DR
> 5 bước thử trên web thật.
> **1.5 h · PIC Luong Chi Bach · 06/01**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index|🧪 Testing Tasks]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t01-auth-profile|T01]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t03-properties|T03]]

## 1. Bắt đầu khi

- [ ] Đã trả hết nợ của Sprint 6, gồm INF-TD-11 (chốt 29/12)
- [ ] I02 xong; I07 đã có gói PMS

## 2. Setup

- [ ] `owner.vn` có booking chờ duyệt và đánh giá
- [ ] Một tài khoản có gói PMS sắp hết hạn

## 3. Thử

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Mở Tổng quan, so với màn Properties, Ratings, PMS | Công suất, điểm, gói PMS khớp nhau |
| 2 | Mở chuông | Có booking chờ, PMS sắp hết hạn, đánh giá mới |
| 3 | Có từ 2 booking chờ: duyệt một cái, chờ tối đa 30 giây. Sau đó duyệt hết | Lần đầu: số trong dòng giảm 1, chấm đỏ giữ nguyên. Khi duyệt hết: dòng mất, chấm đỏ giảm 1 (PQ-1201) |
| 4 | Bấm từng thông báo | Mở đúng màn liên quan |
| 5 | Đăng nhập tài khoản mới, chưa có dữ liệu | Hiện màn trống, không báo lỗi |

Ghi kết quả ở [[sandbox/planning/plan-milestone-2/plan-m2-23-t02-test-dashboard-notifications/04-test-run|Kết quả chạy]], lỗi ở [[sandbox/planning/plan-milestone-2/plan-m2-23-t02-test-dashboard-notifications/05-defects|Lỗi và bản fix]].

## 4. Done khi

- [ ] Mọi bước ✅, có ảnh hoặc log
- [ ] Mọi lỗi đã sửa, merge, deploy; thử lại không còn defect

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/02-dashboard-notifications|I02 ở Sprint 6]] · [[sandbox/planning/plan-milestone-2/plan-m2-12-i02-dashboard-notifications/06-rollout/03-verify-on-main|Kiểm trên main của I02]]
