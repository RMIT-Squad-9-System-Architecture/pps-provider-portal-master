---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, testing, pps]
aliases: [T04 Discounts, Testing Discounts]
domain: I04
status: In Progress
created: 2026-12-27
updated: 2027-01-02
---
# 🧪 T04 Test Discounts

> [!abstract] TL;DR
> 6 bước thử trên web thật.
> **1.5 h · PIC Luong Chi Bach · 06/01**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index|🧪 Testing Tasks]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t03-properties|T03]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t05-bookings|T05]]

## 1. Bắt đầu khi

- [ ] Đã trả hết nợ của Sprint 6, gồm INF-TD-11 (chốt 29/12)
- [x] I04-TD xong, web đã tắt mock

## 2. Setup

- [ ] `owner.vn` có một phòng ở VN và một phòng ở TH. Phòng TH phải tạo trước, xem [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/03-test-design/01-setup-and-data|Setup và dữ liệu]]

## 3. Thử

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Tạo gói giảm giá 10%, tải lại | Gói vẫn còn |
| 2 | Tạo gói 0%, 12.5% và 100% | Bị từ chối |
| 3 | Gán gói cho phòng VN và phòng TH | Cả hai phòng hiện gói |
| 4 | Đổi thành 20%, xem trên web CP (không chạy `smoke room` trên server) | CP thấy đúng 20% |
| 5 | Hủy gói | Cả hai phòng về giá gốc |
| 6 | Gán lại gói đã hủy | Bị chặn |

Từng ca chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/03-test-design/02-test-cases|Các ca thử]]. Ghi kết quả ở [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/04-test-run|Kết quả chạy]], lỗi ở [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/05-defects|Lỗi và bản fix]].

## 4. Done khi

- [ ] Mọi bước ✅, có ảnh hoặc log
- [ ] Mọi lỗi đã sửa, merge, deploy; thử lại không còn defect

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/04-discounts|I04 ở Sprint 6]] · [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/06-rollout/03-verify-on-main|Kiểm trên main của I04]]
