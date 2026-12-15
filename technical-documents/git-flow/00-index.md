---
tags: [moc, technical-documents, git-flow, devops, pps]
aliases: [Git Flow, Quy trình Git]
---
# 🌿 Git Flow - Mục lục

> [!abstract] Phạm vi
> Git flow cho các repo ứng dụng M2 (`pps-<domain>-service`, `pps-<name>-client`, `pps-deploy`). **Chỉ một nhánh dài `main`**, merge là deploy lên môi trường duy nhất (PQ-122, PQ-817 ngày 2026-12-15; thay hai nhánh `develop`, `main` chốt ở [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning|Sprint 3 Planning 09/12]] và [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/00-index|PLAN-M2-06]]). Repo master tài liệu không áp dụng.

**Điều hướng:** ⬆ [[technical-documents/00-index|Technical Documents]] · [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/00-index|PLAN-M2-06]] · [[design-rationales/architecture-design-rationales/16-git-flow-and-environment-promotion-rationale|Rationale 16]]

## 📚 Danh sách

| # | Tài liệu | Nội dung |
|---|---|---|
| 01 | [[technical-documents/git-flow/01-branching-model\|Branching Model]] | Sơ đồ checkout → merge, loại nhánh, ai được merge, quy ước |
| 02 | [[technical-documents/git-flow/02-environments-and-promotion\|Environments & Promotion]] | Nhánh nào lên môi trường nào, test ở đâu, image và tag |
| 03 | [[technical-documents/git-flow/03-release-and-freeze\|Release & Freeze]] | Release theo sprint, hotfix, rollback, đóng băng |
| 04 | [[technical-documents/git-flow/04-ci-and-branch-health\|CI & Branch Health]] | CI chạy khi nào, xem nhánh khỏe, chạy lại, xử lý `main` đỏ, xem đóng góp |

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/00-index|DevOps registry]]
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]]
