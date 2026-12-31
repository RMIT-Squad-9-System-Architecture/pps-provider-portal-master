---
id: PLAN-M2-42
tags: [git, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 🔀 I03-TD - Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> Mọi PR dùng nhánh `feature/bach/s6-debt-batch` và đứng trên `main`. Cả đợt có 7 PR, merge trong một buổi theo thứ tự ở mục 2.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/02-summary|Tóm tắt review]]

## 1. Danh sách

| # | PR | Domain | Commit | Test trên CI | Đứng trên |
|---|---|---|---|---|---|
| 1 | [pps-catalogue-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/9) | I03 Properties | `f67db90` | Xanh, 118/118 | `main` |
| 2 | [pps-search-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/10) | I03 Search | `f274d62` | Xanh, 67/67 | `main` |
| 3 | [pps-provider-client#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/11) | I03 Properties | `3fd7dec` | Xanh, 213/213 (đếm ở máy) | `main` |
| 4 | [pps-deploy#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/33) | I03, phần biến `PPS_PHOTO_CLEANUP_DELETE` | `fac1546` | Xanh (`compose`, `scripts`) | `main` |

Kiểm ngày 30/12: các PR đang mở, không conflict.

## 2. Thứ tự merge của cả đợt

| Bước | Merge | Vì sao ở vị trí này |
|---|---|---|
| 1 | pps-deploy#33 | Có sẵn biến và script trước khi service cần tới |
| 2 | Booking#14 | Booking phải biết trả lời việc đóng phòng trước khi Catalogue hỏi |
| 3 | Catalogue#9 | Catalogue bắt đầu hỏi Booking khi lưu trữ phòng |
| 4 | Search#10 | Không phụ thuộc hai bản trên |
| 5 | Event Notification#10 | Không phụ thuộc bản khác |
| 6 | Rating#10 | Không phụ thuộc bản khác |
| 7 | Client#11 | Nút mới gọi API mới của Catalogue |

**Điều kiện trước mỗi bước:** PR đã được approve, CI xanh, và service ở bước trước chạy ổn.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/01-deploy|Deploy]]
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Deploy của cả đợt]]
