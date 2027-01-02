---
id: PLAN-M2-32
tags: [git, planning, milestone-2, sprint-6, code-review, pps]
status: Done
created: 2027-01-02
updated: 2027-01-02
---
# 🔀 INF-TD-04 - Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> Merge pps-deploy#38 trước. pps-search-service#11 chỉ merge khi Datadog agent ở các máy đã bật xong, vì merge là Search tự deploy.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/02-summary|Tóm tắt review]]

## 1. Danh sách

| # | PR | Commit | CI | Đứng trên |
|---|---|---|---|---|
| 1 | [pps-deploy#38](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/38) | `8ff71df` | Xanh (`compose`, `scripts`) | `main` |
| 2 | [pps-search-service#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/11) | `a02c1bb` | Xanh, 79/79 test | `main` |
| 3 | [pps-deploy#39](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/39) | `2a8b771` | Xanh (`compose`, `scripts`) | `main` |

PR 1 và 2 dùng nhánh `feature/bach/inf-td-04-datadog`, PR 3 dùng `feature/bach/inf-td-04-dashboard`. Cả ba đã merge 02/01; PR 3 chỉ sửa file biểu đồ cho khớp với Datadog, không deploy gì.

## 2. Thứ tự merge

| Bước | Việc | Điều kiện trước khi làm |
|---|---|---|
| 1 | Merge pps-deploy#38 | Không còn 🔴, CI xanh, đã được approve |
| 2 | Bật agent ở Máy 6, 4, 1, 2 | Theo [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/02-deploy\|Deploy]]; trước Máy 4 phải nhắn CP |
| 3 | Merge pps-search-service#11 | Không còn 🔴, CI xanh, đã được approve, agent Máy 1 và Máy 2 sẵn sàng |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/02-deploy|Deploy]]
- [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/04-rollback|Rollback]]
