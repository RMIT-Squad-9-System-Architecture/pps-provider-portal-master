---
id: PLAN-M2-13
tags: [moc, planning, milestone-2, domain, pps]
aliases: [PLAN-M2-13, I03 Properties & Search]
domain: I03
status: In Progress
created: 2026-12-20
updated: 2026-12-26
---
# 🏨 PLAN-M2-13 - I03 Properties & Search (Mục lục)

> [!abstract] Phạm vi
> Plan của domain màn I03: chi nhánh, phòng, ảnh trên Room Catalogue Service, và Search trả kết quả cho CP. Cả hai phần đã code xong.

**PIC:** Tran Dinh Hai · **Deadline:** 23/12 23:59 · **Reviewer:** Luong Chi Bach

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/01-scope-and-trace\|Phạm vi và truy vết]] | Phạm vi, truy vết US → AC → task → API → màn |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/02-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu hỏi mở và đã chốt |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/00-index\|Design (Mục lục)]] | Luồng, API và sự kiện, dữ liệu, bảo mật, frontend |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/04-implementation\|Triển khai]] | Việc theo lớp, branch, PR, phụ thuộc |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/05-test-and-dod\|Kiểm và DoD]] | Test case, kiểm local và thật, DoD |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index\|Rollout (Mục lục)]] | Cấu hình, deploy, kiểm trên main, rollback |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-status-tracking\|Status Tracking]] | Trạng thái từng task, PR, bằng chứng |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/00-index\|PR Review (Mục lục)]] | Danh sách PR I03 đến I06, thứ tự merge, trạng thái review |
| 08 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt\|Technical Debt]] | Việc trễ, chỗ làm tắt, rủi ro |

## 📊 Trạng thái

🟡 In Progress (2026-12-23). Xong backend 11/11 task, chờ review. Merge, deploy và tự kiểm cả I03 đến I06: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-status-tracking|Status Tracking]].

> [!note] Thứ tự làm
> Plan này được viết **sau** khi code Catalogue, và cập nhật theo từng phần khi ảnh, Search xong.

## 🧭 Design Source

Design lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]; chỗ code khác design ghi ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/02-pending-questions/01-open-questions|Câu hỏi mở]] và [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Technical Debt]].

## 📖 Đọc theo thứ tự nào

Muốn hiểu phần này mà không mở PR, đọc 4 note:

1. [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-status-tracking|Status Tracking]]: từng task đã làm gì, chạy ra sao, còn thiếu gì
2. [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/01-flows|Luồng]] và [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/02-api-and-events|API và sự kiện]]: sơ đồ, endpoint, dữ liệu gửi nhận thật
3. [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/04-implementation|Triển khai]]: file nào làm việc gì
4. [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/02-pending-questions/01-open-questions|Câu hỏi mở]]: chỗ cần chốt, kèm phương án và đề xuất

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties|PLAN-M2-08 I03]] (task, API, kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
