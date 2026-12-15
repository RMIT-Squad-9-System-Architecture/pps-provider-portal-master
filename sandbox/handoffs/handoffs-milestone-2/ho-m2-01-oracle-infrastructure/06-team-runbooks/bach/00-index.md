---
id: HO-M2-01-06-BACH
tags: [moc, handoffs, milestone-2, deployment, devops, runbook, pps]
aliases: [Runbook Luong Chi Bach]
created: 2026-12-15
updated: 2026-12-15
---
# 🛠️ Runbook Luong Chi Bach - Mục lục

> [!abstract] Phạm vi
> Việc hạ tầng của Luong Chi Bach ở M2: đường ống CI/CD, dựng Máy 6 PP (database), dựng phần chung Máy 4 (Edge Proxy, Kafka, Eureka), ký chứng chỉ bằng CA nội bộ PP. Đọc [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context|Context chung]] trước.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/00-index|06 Runbook]]

> [!tip] Làm theo guide từng bước
> Từ 2026-12-15 các việc ở đây làm theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|PLAN-M2-07 Rollout]] (code CI/CD, guide S0 → S6) và ghi trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]].

## 📚 Danh sách

| # | Tài liệu | Nội dung | Trạng thái |
|---|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/01-cicd-pipeline\|CI/CD pipeline]] | GitHub Secrets, quy ước trên máy, rolling deploy, thử nhanh | ⏳ |
| 02 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database\|Máy 6 PP]] | 15 PostgreSQL, 4 Redis, Elasticsearch, TLS, backup | ⏳ |
| 03 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/03-machine-4-shared\|Máy 4 phần chung]] | Kafka `SASL_SSL`, Eureka, Edge Proxy, Gateway PP (W6) | ⏳ |
| 04 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca\|CA nội bộ PP]] | Cách ký chứng chỉ cho máy; khóa CA giao riêng, không ở repo | ✅ đã giao khóa 2026-12-15 |

## 🧭 Thứ tự làm

```mermaid
flowchart LR
    S["Cấp sudo hai, minh<br/>(T8)"] --> P["01 CI/CD<br/>test bằng frontend"]
    S --> CA["04 ký chứng chỉ"]
    CA --> M6["02 Máy 6"]
    CA --> M4["03 Máy 4"]
    M6 --> BE["deploy backend thật"]
    M4 --> BE
    P --> BE
    style BE fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context|Context chung]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 §4, §5]]
