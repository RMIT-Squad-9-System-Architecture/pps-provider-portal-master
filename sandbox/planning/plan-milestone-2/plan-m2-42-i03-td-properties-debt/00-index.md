---
id: PLAN-M2-42
tags: [moc, planning, milestone-2, sprint-6, technical-debt, pps]
aliases: [PLAN-M2-42, I03-TD]
domain: I03
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 🧾 PLAN-M2-42 - I03-TD Nợ của Properties & Search (Mục lục)

> [!abstract] Phạm vi
> Trả 6 nợ của I03 ở Catalogue, Search và web, không đổi contract và ERD. TD-I03-12 để lại trong sổ nợ (PQ-4202).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn đang ghi trên board:** 30/12 23:59 · **Ước tính:** 11.5 h · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#312](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/312)

**Nhánh chung của cả đợt:** `feature/bach/s6-debt-batch` · **Thứ tự merge:** [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design\|Design]] | Hiện trạng trong code, cách trả từng nợ, test |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/00-index\|PR Review (Mục lục)]] | Review nháp của PR Catalogue, Search, web |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/00-index\|Rollout (Mục lục)]] | Deploy, kiểm trên `main`, quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/04-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu chờ chốt |

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]] §5.4, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] §5.3 đến §5.5, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]] §7 và §10, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]] §2 và §5, [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]] SM-05. Chỗ cần viết rõ thêm trong design ghi ở [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design|Design]] §3 và §5.

## 📊 Trạng thái

🟡 Code xong 30/12, CI xanh, PR đang mở: Catalogue#9, Search#10, web#11. Bản review nháp không còn 🔴; xem [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/02-summary|Tóm tắt review]]. Còn chờ Tran Dinh Hai hoặc Tran Nhat Minh duyệt, rồi merge theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Sổ nợ I03]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/00-index|HO-M2-42 Handoff]]
- [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/00-index|PLAN-M2-44 I05-TD]]
