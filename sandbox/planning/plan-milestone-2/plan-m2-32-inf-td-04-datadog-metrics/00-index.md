---
id: PLAN-M2-32
tags: [moc, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [PLAN-M2-32, INF-TD-04 Số đo lên Datadog]
status: Done
created: 2026-12-27
updated: 2027-01-02
---
# 🧾 PLAN-M2-32 - INF-TD-04 Số đo lên Datadog (Mục lục)

> [!abstract] Phạm vi
> Tốc độ Search, tin Kafka chờ xử lý, tin chờ gửi. Mô tả nợ: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]].

**PIC:** Luong Chi Bach · **Hạn:** 02/01 23:59 · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#324](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/324)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/01-design\|Design]] | Hiện trạng, cách làm, rủi ro |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/00-index\|PR Review]] | Hai PR, thứ tự merge, comment và trạng thái |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/00-index\|Rollout]] | 6 bước, lệnh, cách kiểm và quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/04-pending-questions/00-index\|Pending Questions]] | PQ-3201, PQ-3202 đã chốt |

## 📊 Trạng thái

🟢 Xong 02/01, issue #324 đã đóng. [deploy#38](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/38), [search-service#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/11), [deploy#39](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/39) đã merge và chạy thật; dashboard hiện đủ ba số đo. Luong Chi Bach quyết định không chờ người duyệt, không xem lại sau 24 giờ, không đo 1.000 lần tìm và không dừng thử service.
