---
tags: [technical-documents, git-flow, environments, devops, pps]
aliases: [Environments and Promotion, Nhánh và môi trường]
created: 2026-12-12
updated: 2026-12-12
---
# 🚦 Environments & Promotion

> [!abstract] TL;DR
> `develop` → môi trường `dev`, `main` → môi trường `prod`, mỗi môi trường một domain. Image build một lần ở `develop`, test xong thì đưa chính image đó lên `prod`. `dev` chạy trên 1 VM ở tài khoản C (PQ-120, duyệt 2026-12-12).

**Điều hướng:** [[technical-documents/git-flow/00-index|🏠 Git Flow]] · ← Prev [[technical-documents/git-flow/01-branching-model|Branching]] · Next → [[technical-documents/git-flow/03-release-and-freeze|Release]]

## 1. Nhánh và môi trường

| Nhánh | Môi trường | Chạy ở đâu | Deploy khi | Test |
|---|---|---|---|---|
| `feature/*`, `fix/*` | `local`, `ci` | Laptop (Compose), runner GitHub Actions | Mở PR | Build, unit, contract, secret scan |
| `develop` | `dev` | 1 VM tài khoản C (2 vCPU, 16 GB), chỉ bật giờ làm | Merge vào `develop` | Integration, acceptance, load (load: hằng đêm + trước PR release) |
| `main` | `prod` | 10 VM GCP ([[technical-documents/c4/08-deployment-provider-portal\|D15]]) | SA merge PR release | Regression |

```mermaid
flowchart LR
    F["feature/*"] -->|"PR"| C["ci"]
    C --> D["develop"] -->|"auto"| DEV["dev"]
    DEV -->|"PR release"| M["main"] -->|"tag vX.Y.Z"| P["prod"]
    style C fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style D fill:#1F618D,stroke:#154360,color:#ffffff
    style DEV fill:#1F618D,stroke:#154360,color:#ffffff
    style M fill:#1E8449,stroke:#145A32,color:#ffffff
    style P fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 2. Image và tag

| Sự kiện | Tag trên GHCR |
|---|---|
| Merge `develop` | `sha-<7>`, `develop` |
| Merge `main` | Gắn thêm `vX.Y.Z` cho cùng image, không build lại |
| Hotfix | Build mới, tăng PATCH |

Không dùng `latest`. Rollback = deploy lại tag trước.

## 3. Domain

| Môi trường | Domain |
|---|---|
| `dev` | `[CẦN ĐIỀN: S3-18]` |
| `prod` | `[CẦN ĐIỀN: S3-18]`, Gateway `api-pp` (D15) |

Biến khác nhau theo môi trường ghi ở [[technical-documents/devops/00-index|DevOps registry]]. Compose và tag image theo môi trường giữ ở repo `pps-deploy`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/01-git-flow-research#3. Nơi chạy dev|PLAN-M2-06 §3: phương án chạy dev]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/02-pp-team|PLAN-M2-01 PQ-120]]
