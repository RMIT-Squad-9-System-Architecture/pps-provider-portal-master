---
id: PLAN-M2-18
tags: [moc, planning, milestone-2, cicd, github-actions, self-hosted-runner, devops, pps]
aliases: [PLAN-M2-18, CI/CD Pipeline Fallback, Runner dự phòng Máy 3]
status: Done
created: 2026-12-23
updated: 2026-12-24
---
# 🛟 PLAN-M2-18 - CI/CD dự phòng bằng self-hosted runner trên Máy 3 (Mục lục)

> [!abstract] Phạm vi
> Ngày 2026-12-23 org dùng hết 2.009/2.000 phút GitHub Actions của gói Free tháng 12. Mọi job bị chặn trước khi chạy, nên merge vào `main` không còn tự deploy. Plan này dựng **self-hosted runner trên Máy 3** (`pp-m3-frontend`, ARM64, còn trống 4,2 GB RAM) cho **13 repo của PP**. Thêm biến repo `PP_RUNNER` để chuyển qua lại giữa runner Máy 3 và runner của GitHub mà không sửa workflow lần nữa. Pipeline sau runner (GHCR, `pps-deploy`, rolling Máy 1 rồi Máy 2) giữ nguyên như [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index|PLAN-M2-07]]. **Không đụng repo CP.** Claude viết code và PR; Luong Chi Bach (owner org) làm các bước trên GitHub và Máy 3 theo guide; mỗi bước một lần, chờ đồng ý mới sang bước sau.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design\|Vấn đề và thiết kế]] | Bằng chứng hết quota, số đo 6 máy, vì sao chọn Máy 3, thiết kế `PP_RUNNER`, các thay đổi workflow |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/02-pending-questions/00-index\|📁 Pending Questions]] | PQ-1801 trở đi |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index\|📁 Rollout]] | Guide R0 → R7 và runbook chuyển runner, mỗi bước có lệnh **Kiểm** |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/04-plan-status-tracking\|Plan Status Tracking]] | **Nơi duy nhất ghi trạng thái** từng mục |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/05-technical-debt\|Technical Debt]] | Việc cố ý hoãn (TD-1801 trở đi) |
| - | `assets/` | Hai sơ đồ Excalidraw: luồng CI/CD, các bước rollout |

## 🗺️ Bức tranh chung

![[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/assets/01-cicd-runner-flow.excalidraw.md]]

Thứ tự đọc: 01 Vấn đề và thiết kế → 02 PQ → 03 Rollout (làm từng bước) → 04 Tracking.

## 📊 Trạng thái

Theo dõi ở [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/04-plan-status-tracking|Plan Status Tracking]]. Tóm tắt 2026-12-23: plan đã viết, chưa bắt đầu R0.

## 🧭 Design Source
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/01-cicd-design|PLAN-M2-07 Thiết kế CI/CD]] (pipeline gốc, giữ nguyên sau runner)
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]] (10 VM, quy tắc R1 → R9)
- [[design-rationales/architecture-design-rationales/16-git-flow-and-environment-promotion-rationale|Rationale 16 Git flow]] (merge là deploy)
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment (D15)]]
- Handoff của plan này: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-18-cicd-pipeline-fallback/00-index|HO-M2-18]]

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet|Cheatsheet lệnh]]
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/00-index|PLAN-M2-06 Git Flow Research]]
