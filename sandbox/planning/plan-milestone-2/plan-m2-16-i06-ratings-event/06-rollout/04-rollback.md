---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# ⏪ PLAN-M2-16 - I06 Rollback

> [!abstract] TL;DR
> Quay về image trước; không quay ngược database.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/00-index|06-rollout]]

## Cách quay lại

Khi service không `healthy` sau deploy, hoặc bản mới làm hỏng màn đang chạy:

1. `remote-deploy.sh` tự quay về tag trước nếu service không `healthy` trong 240 giây.
2. Cần quay tay: báo Luong Chi Bach chạy lại workflow **deploy** của `pps-deploy` với tag `sha-<7>` trước đó. Dev không SSH vào máy.
3. CP không giữ trạng thái của PP, nên quay về bản cũ rồi bấm reload là có lại số mới.

## Dữ liệu cần dọn

Không phải dọn gì để bản cũ chạy lại. Migration chỉ thêm bảng và cột, nên bản cũ vẫn chạy với schema mới. Không sửa hay xóa migration đã lên `main`: lỗi schema thì viết migration mới. Event đã gửi lên Kafka không thu hồi được; sửa bằng cách phát lại trạng thái đúng với `sourceVersion` lớn hơn.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
