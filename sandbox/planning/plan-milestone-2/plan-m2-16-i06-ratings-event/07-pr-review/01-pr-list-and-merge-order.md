---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: Draft
created: 2026-12-26
updated: 2026-12-26
---
# 🔍 PLAN-M2-16 - I06 Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> 2 PR của I06, chỉ merge sau `pps-deploy`#26. Thứ tự chung của cả 8 PR ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/01-pr-list-and-merge-order|danh sách I03]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/02-summary|Tóm tắt review]] (trạng thái review)

**Nguồn:** `bach-review-i03-i06.md`, người dùng cung cấp 2026-12-26, và [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Bảng PR đối chiếu với GitHub ngày 2026-12-26; cột Local so branch và commit đang checkout với head của PR.

## 1. Trước khi merge

- [ ] `pps-deploy`#26 đã merge, topic đã tạo.
- [x] CP có dữ liệu mẫu cho Rating: team CP báo ngày 2026-12-23 [trên PR](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6). Hai server chưa thử trao đổi qua Kafka.

## 2. Danh sách

| Thứ tự | PR | Nội dung | Quy mô | Branch | Commit | Local | Đi sau |
|---|---|---|---|---|---|---|---|
| 4 | [pps-event-notification-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) | Nhận favorite của CP, lấy 2 provider điểm cao nhất | 30 file, +1540 -2 | `feature/hai/s5-51-event-favorites` | `1faefda` | ✅ Khớp | #26 |
| 6 | [pps-rating-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) | Điểm và bình luận lấy từ CP qua Kafka | 46 file, +2693 -2 | `feature/hai/s5-47-ratings` | `4506ef9` | ✅ Khớp | #26 |

Cột Thứ tự lấy theo danh sách chung ở I03.

## 3. Trạng thái trên GitHub

Kiểm ngày 2026-12-26: cả 2 PR đang mở, không conflict, đã có đủ commit của `main`, chưa có review. CI xanh, job `publish` hiện `skipping`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings|PLAN-M2-08 I06]] (task, API, kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/00-index|Rollout]]
