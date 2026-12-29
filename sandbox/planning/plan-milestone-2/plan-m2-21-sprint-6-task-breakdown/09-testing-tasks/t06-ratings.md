---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, testing, pps]
aliases: [T06 Ratings & Event, Testing Ratings & Event]
domain: I06
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 🧪 T06 Test Ratings & Event

> [!abstract] TL;DR
> 7 bước thử trên web thật.
> **2.5 h · PIC Luong Chi Bach · 07/01**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index|🧪 Testing Tasks]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t05-bookings|T05]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t07-pms|T07]]

## 1. Bắt đầu khi

- [ ] Đã trả hết nợ của Sprint 6, gồm INF-TD-11 (chốt 29/12)
- [ ] I06 và I06-TD xong

## 2. Setup

- [ ] Đánh giá mẫu của CP: 24 cho `owner.vn`, 8 cho `owner.th`
- [ ] Đã bật gửi gợi ý sự kiện (S6-11)
- [ ] Script `pps-smoke.sh`; báo CP trước khi gửi tin

## 3. Thử

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Mở Ratings bằng `owner.vn` và `owner.th` | 24 và 8 bình luận, điểm khớp CP |
| 2 | Lọc theo sao, sắp xếp, chuyển trang | Danh sách đúng |
| 3 | Bấm tải lại | Giờ lấy dữ liệu đổi |
| 4 | Nhờ CP tắt service Rating, bấm tải lại | Vẫn hiện số cũ, có dòng báo, không quá 12 giây |
| 5 | Yêu thích một sự kiện gần ngày: `smoke favorite` ([[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test\|Kiểm Kafka]]) | CP nhận 2 provider điểm cao nhất |
| 6 | Bỏ yêu thích | Lịch của sự kiện đó biến mất |
| 7 | Yêu thích sự kiện cách hơn 60 ngày, khởi động lại service | Lịch vẫn còn, đúng ngày báo |

Ghi kết quả ở [[sandbox/planning/plan-milestone-2/plan-m2-27-t06-test-ratings/04-test-run|Kết quả chạy]], lỗi ở [[sandbox/planning/plan-milestone-2/plan-m2-27-t06-test-ratings/05-defects|Lỗi và bản fix]].

## 4. Done khi

- [ ] Mọi bước ✅, có ảnh hoặc log
- [ ] Mọi lỗi đã sửa, merge, deploy; thử lại không còn defect

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/06-ratings|I06 ở Sprint 6]] · [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/03-verify-on-main|Kiểm trên main của I06]]
