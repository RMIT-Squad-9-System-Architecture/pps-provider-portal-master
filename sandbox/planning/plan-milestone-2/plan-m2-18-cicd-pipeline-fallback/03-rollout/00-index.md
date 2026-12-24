---
id: PLAN-M2-18-03
tags: [moc, planning, milestone-2, cicd, rollout, self-hosted-runner, pps]
aliases: [PLAN-M2-18 Rollout, Rollout runner dự phòng]
created: 2026-12-23
updated: 2026-12-24
---
# 🚀 Rollout runner dự phòng - Mục lục

> [!abstract] Phạm vi
> Tám bước R0 → R7 và một runbook. **Luong Chi Bach** (owner org) làm các bước trên GitHub và Máy 3. **Claude** viết code, mở PR, ghi tracking. Mỗi bước có lệnh **Kiểm**: đúng kết quả mới đi tiếp, và chờ bạn đồng ý mới sang bước sau. Lệnh laptop chạy bằng Git Bash ở gốc repo master; lệnh VM chạy sau `ssh m3`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index|PLAN-M2-18]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/01-guide-r0-owner-prepare|01 Guide R0]]

![[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/assets/02-rollout-steps.excalidraw.md]]

## 📚 Danh sách

| Bước | Note | Việc | Ai | Thời gian ước |
|---|---|---|---|---|
| R0 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/01-guide-r0-owner-prepare\|01 Guide R0]] | Kiểm quyền owner, quota, runner group (PQ-1805 đã đặt xong) | Luong Chi Bach | 15 phút |
| R1 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/02-guide-r1-m3-install\|02 Guide R1]] | Cài `git`, tạo user `ghrunner`, tải runner ARM64 có kiểm SHA-256 | Luong Chi Bach | 20 phút |
| R2 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/03-guide-r2-register\|03 Guide R2]] | Đăng ký runner vào org, chạy service systemd, giới hạn RAM và CPU | Luong Chi Bach | 20 phút |
| R3 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/04-guide-r3-pps-deploy\|04 Guide R3]] | `pps-deploy` chạy trên runner, deploy thử một lần | Claude PR, bạn merge | 30 phút |
| R4 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/05-guide-r4-service-repos\|05 Guide R4]] | 12 repo còn lại: `pps-account-service` trước, rồi các repo khác | Claude PR, bạn merge | 1 → 2 giờ (job xếp hàng) |
| R5 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/06-guide-r5-disk-alert\|06 Guide R5]] | Cron dọn ổ đĩa, monitor đĩa Máy 3 | Luong Chi Bach | 15 phút |
| R6 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/07-guide-r6-end-to-end\|07 Guide R6]] | Kiểm đầu cuối: merge, GHCR, deploy, rollback, runner tắt rồi bật | Luong Chi Bach, Claude ghi | 45 phút |
| R7 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/08-guide-r7-docs-handoff\|08 Guide R7]] | Cập nhật C4 D15, DevOps registry, cheatsheet, tạo HO-M2-18 | Claude | 30 phút |
| - | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/09-runbook-switch-runner\|09 Runbook]] | Đổi runner, Máy 3 hỏng, chạy lại run bị chặn, gỡ runner | Ai trực | Khi cần |

Trạng thái từng mục: [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/04-plan-status-tracking|Plan Status Tracking]].

## Biến dùng chung trong mọi guide

```bash
ORG=RMIT-Squad-9-System-Architecture
REPOS="pps-deploy pps-account-service pps-provider-client pps-discovery-service pps-gateway-service \
pps-catalogue-service pps-search-service pps-booking-service pps-rating-service \
pps-event-notification-service pps-pms-integration-service pps-security-lib pms-service"
RUNNER_M3='["self-hosted","Linux","ARM64","pp-m3"]'
```

> [!warning] Quy tắc chung
> - Không dán token, IP, mật khẩu vào chat, commit, tracking. Tracking chỉ ghi link PR, run.
> - Đổi gì trên Máy 3 thì Máy 3 vẫn phải phục vụ `https://app-pp.roomscanner.me`. Sau mỗi bước, mở trang này một lần.
> - Trong lúc rollout, **tạm ngưng merge vào `main`** ở các repo chưa chuyển runner: merge lúc này không được test, không deploy.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design|Vấn đề và thiết kế]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|PLAN-M2-07 Rollout]]
