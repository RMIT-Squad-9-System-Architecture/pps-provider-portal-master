---
id: PLAN-M2-18-03-08
tags: [planning, milestone-2, cicd, guide, documentation, handoff, pps]
aliases: [Guide R7 Tài liệu và handoff runner, Rollout R7]
created: 2026-12-23
updated: 2026-12-23
---
# 📝 Guide R7 - Tài liệu và handoff

> [!abstract] TL;DR
> Claude cập nhật mọi nơi đang mô tả "CI chạy trên runner của GitHub", tạo handoff HO-M2-18 cho người sau, rồi đóng plan. Bạn review PR của repo master. Theo PQ-1806, tài liệu ghi Máy 3 là runner mặc định lâu dài, runner GitHub là dự phòng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/07-guide-r6-end-to-end|07 Guide R6]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/09-runbook-switch-runner|09 Runbook]]

## Việc cần làm

| # | Nơi | Cập nhật |
|---|---|---|
| 1 | [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment (D15)]] | Thêm runner vào node Máy 3 (`GitHub Actions runner [ARM64]`), quan hệ tới GitHub và SSH tới các máy; ghi trong phần mô tả. Sơ đồ Excalidraw: ghi sang tên file mới theo quy trình `06-excalidraw-generation-pitfalls` của bộ obsidian-skills (id text 8 ký tự, kiểm regex plugin, không ghi đè file Obsidian đang mở) |
| 2 | [[technical-documents/devops/00-index\|DevOps registry]] | Biến repo `PP_RUNNER` (giá trị, cách đổi), user `ghrunner`, đường dẫn `/opt/actions-runner`, service, cron dọn |
| 3 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet\|Cheatsheet lệnh]] | Xem trạng thái runner, đổi runner, khởi động lại service |
| 4 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/01-cicd-design\|PLAN-M2-07 Thiết kế CI/CD]] | Một dòng callout trỏ sang PLAN-M2-18 (runner đã đổi từ 2026-12) |
| 5 | `sandbox/handoffs/handoffs-milestone-2/ho-m2-18-cicd-pipeline-fallback/` | Tạo HO-M2-18: `00-index`, tóm tắt vì sao đổi, đang chạy ở đâu, cách đổi runner, rủi ro còn lại (link TD) |
| 6 | [[sandbox/handoffs/handoffs-milestone-2/00-index\|Mục lục handoff M2]], [[sandbox/status-tracking\|Status Tracking]] | Thêm dòng HO-M2-18; PLAN-M2-18 chuyển ✅ khi R0 → R7 xong |
| 7 | [[design-rationales/architecture-design-rationales/11-deployment-view-rationale\|Rationale 11]] | Thêm một quyết định: runner tự host trên Máy 3, lý do (quota gói Free), trade-off (Máy 3 gánh thêm CI) |

**Kiểm:** PR repo master có đủ 7 mục; mọi wikilink mở được; không có IP, token trong diff (hook `pre-commit` của repo chặn).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index|PLAN-M2-18]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/00-index|HO-M2-07]] (mẫu handoff)
