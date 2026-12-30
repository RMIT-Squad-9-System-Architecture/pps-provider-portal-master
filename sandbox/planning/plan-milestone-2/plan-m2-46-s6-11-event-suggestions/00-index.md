---
id: PLAN-M2-46
tags: [moc, planning, milestone-2, sprint-6, pps]
aliases: [PLAN-M2-46, S6-11]
domain: I06
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🎁 PLAN-M2-46 - S6-11 Bật gợi ý sự kiện cho CP (Mục lục)

> [!abstract] Phạm vi
> Bật việc hỏi Search và gửi `rs.event.notification` cho CP khi khách yêu thích một sự kiện. Đây là phần điểm cộng PP-EVENT-U01 (M2-09.3).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn:** 02/01 23:59 · **Ước tính trên board:** 1 h · **Issue:** [#319](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/319), task M2-09.3 [#212](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/212)

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/01-design\|Design]] | Tính năng chạy thế nào, còn thiếu gì để bật |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/03-rollout/00-index\|Rollout (Mục lục)]] | Bật, kiểm trên `main`, tắt lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/04-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu chờ chốt |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/05-communicate/00-index\|Communicate (Mục lục)]] | Tin nhắn, hình và form gửi Bach Nguyen (PQ-4601) |

## 🧭 Design Source

Theo [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]] SM-13 và [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]], không đổi design, contract và ERD.

## 📊 Trạng thái

⬜ Chưa làm. Dòng truyền biến ở `pps-deploy` làm theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]]. Chờ script trả TD-I06-08 ([[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/04-pending-questions/02-closed-history|PQ-4502]] chốt A2) lên `main`, và PQ-4601 (CP sẵn sàng nhận).

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/00-index|HO-M2-46 Handoff]]
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16 I06]]
- [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/00-index|PLAN-M2-45 I06-TD]]
