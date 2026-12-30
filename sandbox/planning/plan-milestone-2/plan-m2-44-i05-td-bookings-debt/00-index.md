---
id: PLAN-M2-44
tags: [moc, planning, milestone-2, sprint-6, technical-debt, pps]
aliases: [PLAN-M2-44, I05-TD]
domain: I05
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 🧾 PLAN-M2-44 - I05-TD Nợ của Bookings (Mục lục)

> [!abstract] Phạm vi
> Trả 3 nợ của Booking Service: báo giá gửi lại, dọn dữ liệu cũ và báo phòng đã lưu trữ. TD-I05-09 để lại trong sổ nợ (PQ-4202).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

**PIC:** Luong Chi Bach · **Hạn đang ghi trên board:** 31/12 23:59 · **Ước tính:** 4 h · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#314](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/314)

**Nhánh chung của cả đợt:** `feature/bach/s6-debt-batch` · **Thứ tự merge:** [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/01-design\|Design]] | Hiện trạng trong code, cách trả từng nợ, test |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/00-index\|PR Review (Mục lục)]] | Review nháp của PR Booking |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/00-index\|Rollout (Mục lục)]] | Deploy, kiểm trên `main`, quay lại |

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] §4.6, §5.3, §5.4, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]] SM-05, SM-07 và contract CP §8.3.

## 📊 Trạng thái

🟡 Code xong 30/12, CI xanh, PR đang mở: Booking#14. Bản review nháp không còn 🔴; xem [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/02-summary|Tóm tắt review]]. Còn chờ Tran Dinh Hai hoặc Tran Nhat Minh duyệt, rồi merge theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Sổ nợ I05]]
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/00-index|PLAN-M2-42 I03-TD]]
