---
tags: [technical-documents, git-flow, environments, devops, pps]
aliases: [Environments and Promotion, Nhánh và môi trường]
created: 2026-12-12
updated: 2026-12-15
---
# 🚦 Environments & Promotion

> [!abstract] TL;DR
> **Một môi trường** chạy nhánh `main` trên các VM Oracle (PQ-122, 2026-12-13); không có môi trường `dev` (thay PQ-120). Phát triển và test trên laptop bằng Docker Compose. Mỗi lần merge `main`, CI build image `arm64` tag `sha-<7>` rồi deploy (PQ-817, 2026-12-15).

**Điều hướng:** [[technical-documents/git-flow/00-index|🏠 Git Flow]] · ← Prev [[technical-documents/git-flow/01-branching-model|Branching]] · Next → [[technical-documents/git-flow/03-release-and-freeze|Release]]

## 1. Nhánh và nơi chạy

| Nhánh | Nơi chạy | Khi nào | Test |
|---|---|---|---|
| `feature/*`, `fix/*` | Laptop (Compose, profile `local`), runner GitHub Actions | Mở hoặc cập nhật PR | Build, unit, contract, `docker build` |
| `main` | VM Oracle (profile `prod`), theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design\|Thiết kế CI/CD]] | Mỗi lần merge PR | Health check sau deploy; lỗi thì tự về bản trước (R3) |

```mermaid
flowchart LR
    F["feature/*"] -->|"PR, CI"| M["main"]
    M -->|"build arm64<br/>GHCR sha-7"| G["GHCR"]
    G -->|"dispatch pps-deploy<br/>rolling Máy 1 → Máy 2"| P["VM Oracle"]
    style F fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style M fill:#1F618D,stroke:#154360,color:#ffffff
    style G fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style P fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 2. Image và tag

| Sự kiện | Tag trên GHCR |
|---|---|
| Merge `main` | `sha-<7>`, deploy chính tag này |
| Mốc sprint | Gắn thêm `vX.Y.Z` cho commit `main` đang chạy, không build lại |
| Shared PMS | Tag git `pms-v*` mới build và deploy (R6) |

Không dùng `latest`. Rollback = deploy lại tag `sha-<7>` trước.

## 3. Domain

Theo [[technical-documents/devops/02-domain-strategy|Domain strategy]]: `app-pp.roomscanner.me` (frontend), `api-pp.roomscanner.me` (Gateway). Biến ghi ở [[technical-documents/devops/00-index|DevOps registry]]; Compose từng máy giữ ở repo `pps-deploy`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/05-closed-history|PLAN-M2-01 PQ-122]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/02-closed-history|PLAN-M2-07 PQ-817]]
