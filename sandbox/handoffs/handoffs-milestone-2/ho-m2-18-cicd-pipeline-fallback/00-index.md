---
id: HO-M2-18
tags: [moc, handoffs, milestone-2, cicd, github-actions, self-hosted-runner, devops, pps]
aliases: [HO-M2-18, CI/CD Pipeline Fallback Handoff, Handoff PLAN-M2-18]
created: 2026-12-24
updated: 2026-12-24
---
# 🏃 HO-M2-18 - CI/CD chạy trên runner tự host (PLAN-M2-18) - Mục lục

> [!abstract] Phạm vi
> Handoff đi kèm [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index|PLAN-M2-18]]. Ngày 2026-12-23 org dùng hết 2.000 phút GitHub Actions của gói Free, CI và deploy dừng. Từ tối cùng ngày, 13 repo PP chạy CI và deploy trên runner `pp-m3-runner` ở Máy 3. Trên board: [#306](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/306) `S5-58` (Sprint 5, Done). Plan giữ guide từng bước và số liệu; folder này tóm tắt cho người sau và cho report.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/00-index|Milestone 2 Handoffs]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-18-cicd-pipeline-fallback/01-runner-summary\|Tóm tắt runner Máy 3]] | Vì sao đổi, đang chạy ở đâu, số liệu tốc độ, cách đổi runner, việc thường ngày, rủi ro còn lại, ý cho report |

## 🧭 Quan hệ với plan

```mermaid
flowchart LR
    Q["Hết quota<br/>2026-12-23"] --> P["PLAN-M2-18<br/>guide, tracker"]
    P -->|"tóm tắt"| H["HO-M2-18"]
    H --> R["Report M2"]
    M["PLAN-M2-07<br/>pipeline gốc"] -->|"giữ luồng, đổi runner"| P
    style P fill:#1F618D,stroke:#154360,color:#ffffff
    style H fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style R fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/09-runbook-switch-runner|Runbook đổi runner]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/00-index|HO-M2-07]] (pipeline gốc)
- [[technical-documents/devops/00-index|DevOps registry]] (`PP_RUNNER`, service, script dọn)
