---
id: PLAN-M2-07
tags: [moc, planning, milestone-2, repository, devops, deployment, cicd, pps]
aliases: [PLAN-M2-07, Repository Initialization, Infra và CI/CD Rollout]
status: In Progress
created: 2026-12-12
updated: 2026-12-15
---
# 🧱 PLAN-M2-07 - Khởi tạo repo và đẩy infra, CI/CD lên VM (Mục lục)

> [!abstract] Phạm vi
> **Phần 1 (gần xong):** 11 repo `pps-*`, scaffold Spring và frontend, Dockerfile, CI trên PR, Compose local. **Phần 2 (đang làm, từ 2026-12-15):** dựng hạ tầng và CI/CD trên VM Oracle để code merge vào `main` tự lên máy. Phạm vi: phần của **PP**, phần **chung** (Máy 4: Kafka, Edge Proxy; Máy 5: PMS); **không động vào phần của CP**. Claude viết code và script qua PR; việc trên VM do người dùng làm theo guide từng bước, có điểm kiểm để theo dõi. Đây là nơi ghi chi tiết thực thi deploy; [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01]] giữ giai đoạn và trỏ sang đây (AGENTS §3f, người dùng chốt 2026-12-15).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/01-init-summary\|Tóm tắt khởi tạo repo]] | Phần 1: danh sách repo và port, trạng thái, việc còn sót, tra số mục §0 → §10 |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/00-index\|📁 Pending Questions]] | PQ-801 trở đi |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-branch-protection\|Chặn push thẳng]] | Ruleset `main` (bỏ `develop`, PQ-817); chờ gói Team |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index\|📁 Rollout infra và CI/CD]] | Phần 2: phạm vi, thiết kế pipeline, guide từng bước trên VM, theo dõi |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking\|Plan Status Tracking]] | **Trạng thái từng mục** (P1, S0 → S6, PQ): xong, đang làm, bị chặn |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-technical-debt\|Technical Debt]] | Việc cố ý hoãn (TD-NN): lý do, rủi ro, lúc phải trả |

## 📊 Trạng thái

Theo dõi từng mục ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]] (nơi duy nhất ghi trạng thái). Tóm tắt 2026-12-15: Phần 1 🟡 6/9 (còn merge tách profile, chặn push thẳng); Phần 2 ⬜ bắt đầu từ S0.

## 🧭 Design Source
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01]] (giai đoạn GĐ2 → GĐ4)
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]] (10 VM, quy tắc R1 → R9, env pool)
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/00-index|HO-M2-02]] (handoff của plan này: log high level các thay đổi hạ tầng lớn, như chuyển DNS sang Cloudflare)
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment (D15)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]] (15 PostgreSQL, Redis, ES)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/00-index|PLAN-M2-06 Git Flow Research]]
- [[technical-documents/devops/00-index|DevOps registry]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet|Cheatsheet lệnh]]
