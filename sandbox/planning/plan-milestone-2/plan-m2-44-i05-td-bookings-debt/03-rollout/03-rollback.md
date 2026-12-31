---
id: PLAN-M2-44
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I05
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# ↩️ I05-TD - Rollback

> [!abstract] TL;DR
> Deploy lại `sha-a8f4039`. Nếu Catalogue bản mới đã lên thì phải quay lại Catalogue trước.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/00-index|Rollout]]

| Tình huống | Làm |
|---|---|
| Booking lỗi, Catalogue còn bản cũ | Deploy lại Booking tag `sha-a8f4039` |
| Booking lỗi, Catalogue đã lên bản mới | Quay lại Catalogue trước ([[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/03-rollback\|I03-TD Rollback]]), rồi mới tới Booking. Booking bản cũ không trả lời việc đóng phòng, nên provider không lưu trữ được phòng nào |
| Dọn nhầm dữ liệu | Quay lại tag cũ để dừng job. Lấy dữ liệu từ bản backup của Máy 6 |
