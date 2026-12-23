---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-23
---
# ⏪ PLAN-M2-13 - I03 Rollback

> [!abstract] TL;DR
> Quay về image trước; không quay ngược database.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|06-rollout]]

## Cách quay lại

Khi service không `healthy` sau deploy, hoặc bản mới làm hỏng màn đang chạy:

1. `remote-deploy.sh` tự quay về tag trước nếu service không `healthy` trong 240 giây.
2. Cần quay tay: Luong Chi Bach chạy `DEPLOY_TAG=sha-<7 ký tự cũ> bash scripts/deploy-manual.sh <service> --go`, hoặc workflow **deploy** khi GitHub Actions chạy lại được. Xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Dev không SSH vào máy.
3. Seed gây rối dữ liệu: đặt `PPS_SEED_ENABLED` về `false`. Dòng đã tạo vẫn còn, xóa thì qua màn hoặc migration mới.

## Dữ liệu cần dọn

Không phải dọn gì để bản cũ chạy lại. Migration chỉ thêm bảng và cột, nên bản cũ vẫn chạy với schema mới. Không sửa hay xóa migration đã lên `main`: lỗi schema thì viết migration mới. Event đã gửi lên Kafka không thu hồi được; sửa bằng cách phát lại trạng thái đúng với `sourceVersion` lớn hơn.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
