---
tags: [technical-documents, git-flow, branching, pps]
aliases: [Branching Model]
created: 2026-12-12
updated: 2026-12-15
---
# 🌿 Branching Model

> [!abstract] TL;DR
> Một nhánh dài duy nhất là `main`. Checkout nhánh ngắn từ `main`, mở PR vào `main`; **merge là deploy** lên môi trường duy nhất (PQ-122). Bỏ `develop` ngày 2026-12-15 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/02-closed-history|PLAN-M2-07 PQ-817]]), thay quyết định hai nhánh của Sprint 3 Planning 09/12.

**Điều hướng:** [[technical-documents/git-flow/00-index|🏠 Git Flow]] · Next → [[technical-documents/git-flow/02-environments-and-promotion|Environments]]

## 1. Sơ đồ

```mermaid
flowchart TB
    M0["main"] -->|"1. checkout"| F["feature/owner/s#-nn-slug<br/>fix/owner/s#-nn-slug"]
    F -->|"2. code, commit, push"| PR["3. PR vào main<br/>1 review + CI xanh (R2)"]
    PR -->|"4. tác giả merge"| M["main"]
    M -->|"5. CI build image, dispatch"| D["deploy lên VM<br/>(pps-deploy, rolling)"]
    style M0 fill:#1F618D,stroke:#154360,color:#ffffff
    style M fill:#1F618D,stroke:#154360,color:#ffffff
    style F fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style PR fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style D fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 2. Nhánh

| Nhánh | Checkout từ | Merge vào | Ai merge |
|---|---|---|---|
| `feature/<owner>/<s#-nn>-<slug>` | `main` | `main` | Tác giả, sau 1 review và CI xanh (R2) |
| `fix/<owner>/<s#-nn>-<slug>` | `main` | `main` | Tác giả, sau 1 review và CI xanh; lỗi gấp trên VM cũng đi đường này |
| `main` | - | - | Nhánh duy nhất chạy trên VM |

Ví dụ tên nhánh: `feature/minh/s4-03-booking-quote`. Không dùng `develop`, `release/*`, `hotfix/*`.

## 3. Quy ước

| Mục | Quy tắc |
|---|---|
| Commit | `feat(booking): S4-03 add quote endpoint` (Conventional Commits + mã task), không em-dash, không secret |
| Cách merge | Chỉ merge commit (giữ commit từng người cho thống kê GitHub) |
| Nhánh mặc định | `main` (đổi từ `develop` ngày 2026-12-15, PQ-817) |
| Merge vào `main` | **Merge là deploy**: CI xanh mới merge (R2); merge xong báo kênh squad (R7). Nhánh ngắn, PR nhỏ, merge trong ngày |
| Thay đổi chưa xong | Không merge vào `main`; để trên nhánh, hoặc merge phần không ảnh hưởng luồng đang chạy |
| Bảo vệ `main` | **Chặn push thẳng**, chặn force push và xóa nhánh. Chưa bật được: repo private gói Free ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-branch-protection\|Branch Protection]]); tạm là quy ước |
| PR template | Task, `Closes #issue`, requirement ID, cách test |
| Shared PMS (`pms-master`) | Deploy theo tag `pms-v*`, không theo merge `main` (R6) |

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/02-environments-and-promotion|Environments & Promotion]]
- [[design-rationales/architecture-design-rationales/16-git-flow-and-environment-promotion-rationale|Rationale 16]]
- [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning|Sprint 3 Planning 09/12]] (quyết định hai nhánh ban đầu)
