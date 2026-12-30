---
id: PLAN-M2-30
tags: [moc, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [PLAN-M2-30, INF-TD-02 Quyền Kafka]
status: Draft
created: 2026-12-27
updated: 2026-12-30
---
# 🧾 PLAN-M2-30 - INF-TD-02 Quyền Kafka (Mục lục)

> [!abstract] Phạm vi
> Mỗi service một tài khoản, chỉ dùng topic của mình. Plan này cũng giữ **thứ tự rollout chung** của cả đợt I03-TD, I04-TD, I05-TD, I06-TD và INF-TD-02.
> Mô tả nợ: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn:** 02/01 23:59 · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#322](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/322)

**Nhánh chung của cả đợt:** `feature/bach/s6-debt-batch` · **Riêng phân quyền Kafka:** `feature/bach/s6-kafka-acl`

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design\|Design]] | Hiện trạng, bảng quyền, cách bật an toàn |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/02-pr-review/00-index\|PR Review (Mục lục)]] | Lỗi đã tìm, đã sửa, cách kiểm |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index\|Rollout (Mục lục)]] | Deploy, kiểm trên `main`, quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu chờ chốt |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/05-communicate/00-index\|Communicate (Mục lục)]] | Tin nhắn, hình và form gửi Lam (PQ-3003) |

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] §8, [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]] §1 và contract PMS phần 3 §4.2.

## 📊 Trạng thái

🟡 Code xong 30/12, PR [pps-deploy#35](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/35) đang mở, chờ Lam Dao Duc và một reviewer của PP duyệt. Chưa đổi gì trên broker. PQ-3003 tạm chốt 30/12 theo câu trả lời của Lam. ⏰ Trước S6 phải đọc [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy#⏰ Nhắc trước khi làm với Kafka (PQ-3003)|mục nhắc của rollout]]. Cách làm việc: [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/00-index|HO-M2-30 Handoff]]
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/00-index|PLAN-M2-42 I03-TD]]
- [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/00-index|PLAN-M2-43 I04-TD]]
- [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/00-index|PLAN-M2-44 I05-TD]]
- [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/00-index|PLAN-M2-45 I06-TD]]
