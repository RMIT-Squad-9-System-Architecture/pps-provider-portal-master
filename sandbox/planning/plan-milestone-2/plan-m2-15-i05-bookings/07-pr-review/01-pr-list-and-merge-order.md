---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: Draft
created: 2026-12-26
updated: 2026-12-26
---
# 🔍 PLAN-M2-15 - I05 Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> 1 PR của I05, chỉ merge sau `pps-deploy`#26. Thứ tự chung của cả 8 PR ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/01-pr-list-and-merge-order|danh sách I03]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-pr-review/02-summary|Tóm tắt review]] (trạng thái review)

**Nguồn:** `bach-review-i03-i06.md`, người dùng cung cấp 2026-12-26, và [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Bảng PR đối chiếu với GitHub ngày 2026-12-26; cột Local so branch và commit đang checkout với head của PR.

## 1. Trước khi merge

- [ ] `pps-deploy`#26 đã merge, topic đã tạo.
- [ ] Catalogue#4 đã chạy, vì dữ liệu mẫu của Booking cần phòng mẫu.

## 2. Danh sách

| Thứ tự | PR | Nội dung | Quy mô | Branch | Commit | Local | Đi sau |
|---|---|---|---|---|---|---|---|
| 3 | [pps-booking-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5) | Danh sách, quyết định của lễ tân, request của CP, giữ phòng, hoàn tiền | 78 file, +4976 -6 | `feature/hai/s5-41-bookings` | `3a61b68` | ✅ Khớp | #26, Catalogue đã chạy |

Cột Thứ tự lấy theo danh sách chung ở I03.

## 3. Trạng thái trên GitHub

Kiểm ngày 2026-12-26: PR đang mở, không conflict, đã có đủ commit của `main`, chưa có review. CI xanh, job `publish` hiện `skipping`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/05-bookings|PLAN-M2-08 I05]] (task, API, kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/00-index|Rollout]]
