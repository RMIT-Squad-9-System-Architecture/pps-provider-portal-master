---
id: PLAN-M2-16
tags: [moc, planning, milestone-2, domain, pps]
aliases: [PLAN-M2-16, I06 Ratings & Event]
domain: I06
status: In Progress
created: 2026-12-20
updated: 2026-12-26
---
# ⭐ PLAN-M2-16 - I06 Ratings & Event (Mục lục)

> [!abstract] Phạm vi
> Plan của domain màn I06: màn Ratings hiện điểm và bình luận do CP cung cấp; phần ẩn gửi điểm cho Search và chuẩn bị gợi ý cho sự kiện. Đã code xong, chờ review.

**PIC:** Tran Dinh Hai · **Deadline:** 23/12 23:59 · **Reviewer:** Luong Chi Bach

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/01-scope-and-trace\|Phạm vi và truy vết]] | Phạm vi, truy vết US → AC → task → API → màn |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/02-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu hỏi mở và đã chốt |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/00-index\|Design (Mục lục)]] | Luồng, API và sự kiện, dữ liệu, bảo mật, frontend |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/04-implementation\|Triển khai]] | Việc theo lớp, branch, PR, phụ thuộc |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/05-test-and-dod\|Kiểm và DoD]] | Test case, kiểm local và thật, DoD |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/00-index\|Rollout (Mục lục)]] | Cấu hình, deploy, kiểm trên main, rollback |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-status-tracking\|Status Tracking]] | Trạng thái từng task, PR, bằng chứng |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/00-index\|PR Review (Mục lục)]] | PR Event Notification#5 và Rating#6, trạng thái review |
| 08 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt\|Technical Debt]] | Việc trễ, chỗ làm tắt, rủi ro |

## 📊 Trạng thái

🟡 Merge, deploy và tự kiểm: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Rating Service đã code xong (2026-12-22): S5-47, 48, 49, 50, 53; [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) chờ review. Event (S5-51, S5-52) đã push, [Event Notification #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) chờ review. 7 câu hỏi đang làm theo đề xuất, chờ xác nhận: [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/02-pending-questions/01-open-questions|Câu hỏi mở]].

## 🧭 Design Source

Design lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]; chỗ code khác design ghi ở [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/02-pending-questions/01-open-questions|Câu hỏi mở]] và [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Technical Debt]].

## 📖 Đọc theo thứ tự nào

Đọc 4 note, bắt đầu từ câu hỏi mở vì đó là chỗ cần chốt trước:

1. [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/02-pending-questions/01-open-questions|Câu hỏi mở]]: chỗ cần chốt, kèm phương án và đề xuất
2. [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-status-tracking|Status Tracking]]: từng task đã làm gì, còn thiếu gì
3. [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/01-flows|Luồng]] và [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/02-api-and-events|API và sự kiện]]: sơ đồ, endpoint, ví dụ dữ liệu
4. [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/04-implementation|Triển khai]]: thứ tự làm, cần gì từ người khác

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings|PLAN-M2-08 I06]] (task, API, kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
