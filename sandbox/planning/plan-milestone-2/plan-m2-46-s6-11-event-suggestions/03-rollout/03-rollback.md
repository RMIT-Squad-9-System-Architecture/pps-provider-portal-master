---
id: PLAN-M2-46
tags: [planning, milestone-2, sprint-6, pps]
domain: I06
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# ↩️ S6-11 - Rollback

> [!abstract] TL;DR
> Tắt công tắc rồi deploy lại Event. Tin đã gửi cho CP thì không rút lại được.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/03-rollout/00-index|Rollout]]

- [ ] Đặt `PPS_EVENT_SUGGESTIONS_ENABLED=false` trong `ENV_M2`
- [ ] Chạy lại deploy Event Notification với tag đang chạy
- [ ] Báo Lam là PP tạm dừng gửi gợi ý

| Tình huống | Điều xảy ra |
|---|---|
| Yêu thích mới tới khi đã tắt | Vẫn được lưu và chờ, như trước khi bật |
| Yêu thích đang chờ Search trả lời | Giữ nguyên trong database; bật lại thì Event xử lý tiếp |
| Yêu thích đã bị dừng hẳn vì Search hỏng | Search chạy lại và công tắc bật thì chạy script của TD-I06-08 |
