---
id: PLAN-M2-45
tags: [moc, planning, milestone-2, sprint-6, technical-debt, pps]
aliases: [PLAN-M2-45, I06-TD]
domain: I06
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 🧾 PLAN-M2-45 - I06-TD Nợ của Ratings & Event (Mục lục)

> [!abstract] Phạm vi
> Trả TD-I06-08 bằng một script, không đổi ERD (PQ-4502). TD-I06-04 và TD-I06-06 **để lại trong sổ nợ** vì phải đổi ERD (PQ-4202). Đợt này cũng sửa mẫu tin lỗi của Event.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn đang ghi trên board:** 31/12 23:59 · **Ước tính:** 5 h · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#315](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/315)

**Nhánh chung của cả đợt:** `feature/bach/s6-debt-batch` · **Thứ tự merge:** [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design\|Design]] | Nợ để lại, phần làm trong đợt này, đối chiếu spec |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/00-index\|PR Review (Mục lục)]] | Review nháp của PR Event Notification và script chạy lại |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/03-rollout/00-index\|Rollout (Mục lục)]] | Deploy, kiểm trên `main`, quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/04-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu chờ chốt |

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] §5.3, §5.5 và [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]] mục DeadLetter. SM-13 thêm một dòng T11 cho việc chạy lại; contract và ERD không đổi.

## 📊 Trạng thái

🟡 Code xong 30/12, CI xanh, PR đang mở: Event#10, Rating#10, deploy#33. Bản review nháp không còn 🔴; xem [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/02-summary|Tóm tắt review]]. Còn chờ Tran Dinh Hai hoặc Tran Nhat Minh duyệt, rồi merge theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Sổ nợ I06]]
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/04-pending-questions/02-closed-history|PQ-4202]]
