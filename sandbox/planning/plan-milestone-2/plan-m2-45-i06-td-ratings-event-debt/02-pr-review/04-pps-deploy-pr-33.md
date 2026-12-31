---
id: PLAN-M2-45
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📝 I06-TD - Comment pps-deploy#33

> [!abstract] TL;DR
> Không có comment. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/03-pps-event-notification-service-pr-10|pps-event-notification-service-pr-10]]

| Mục | Nội dung |
|---|---|
| PR | [pps-deploy#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/33), commit `fac1546` |
| Domain | I06, script chạy lại yêu thích |
| Trọng tâm | K1 SM-13 T11, K3 chọn đúng yêu thích, K10 xem trước rồi mới đổi |
| Điểm ổn | Script mặc định chỉ in danh sách, có `--confirm` mới đổi dữ liệu. Script tính ngày kết thúc theo giờ của thành phố. Gõ sai tùy chọn thì không đổi gì; SQL lỗi thì báo lỗi, không in nhầm "không có" |
| Chưa kiểm | Chưa chạy script với server thật. Biến `PPS_PHOTO_CLEANUP_DELETE` được review ở PLAN-M2-42 |

## Comment

Không có comment.

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design|Design của PLAN-M2-45]]
