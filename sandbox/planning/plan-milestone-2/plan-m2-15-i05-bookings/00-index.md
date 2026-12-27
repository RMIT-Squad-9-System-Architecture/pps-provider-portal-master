---
id: PLAN-M2-15
tags: [moc, planning, milestone-2, domain, pps]
aliases: [PLAN-M2-15, I05 Bookings]
domain: I05
status: In Progress
created: 2026-12-20
updated: 2026-12-26
---
# 📅 PLAN-M2-15 - I05 Bookings (Mục lục)

> [!abstract] Phạm vi
> Plan của domain màn I05: lễ tân xem và quyết định booking; Booking Service nhận booking của CP qua Kafka, giữ phòng và báo kết quả. Mô tả code đã viết.

**PIC:** Tran Dinh Hai · **Deadline:** 23/12 23:59 · **Reviewer:** Luong Chi Bach

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/01-scope-and-trace\|Phạm vi và truy vết]] | Phạm vi, truy vết US → AC → task → API → màn |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/02-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu hỏi mở và đã chốt |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/00-index\|Design (Mục lục)]] | Luồng, API và sự kiện, dữ liệu, bảo mật, frontend |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/04-implementation\|Triển khai]] | Việc theo lớp, branch, PR, phụ thuộc |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/05-test-and-dod\|Kiểm và DoD]] | Test case, kiểm local và thật, DoD |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/00-index\|Rollout (Mục lục)]] | Cấu hình, deploy, kiểm trên main, rollback |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-status-tracking\|Status Tracking]] | Trạng thái từng task, PR, bằng chứng |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-pr-review/00-index\|PR Review (Mục lục)]] | PR Booking#5, trạng thái review |
| 08 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt\|Technical Debt]] | Việc trễ, chỗ làm tắt, rủi ro |

## 📊 Trạng thái

🟡 In Progress (2026-12-23). Xong backend 6/6 task; PR #5 chờ review. Merge, deploy và tự kiểm: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-status-tracking|Status Tracking]].

> [!note] Thứ tự làm
> Plan này được viết **sau** khi code. S5-45 (hoàn tiền) đã xong, PayPal còn giả lập (TD-07).

## 🧭 Design Source

Design lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]; chỗ code khác design ghi ở [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/02-pending-questions/01-open-questions|Câu hỏi mở]] và [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Technical Debt]].

## 📖 Đọc theo thứ tự nào

Muốn hiểu phần này mà không mở PR, đọc 4 note:

1. [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-status-tracking|Status Tracking]]: từng task đã làm gì, chạy ra sao, còn thiếu gì
2. [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/01-flows|Luồng]] và [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/02-api-and-events|API và sự kiện]]: sơ đồ, endpoint, dữ liệu gửi nhận thật
3. [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/04-implementation|Triển khai]]: file nào làm việc gì
4. [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/02-pending-questions/01-open-questions|Câu hỏi mở]]: chỗ cần chốt, kèm phương án và đề xuất

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings|PLAN-M2-08 I05]] (task, API, kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
