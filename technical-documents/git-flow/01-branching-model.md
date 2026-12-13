---
tags: [technical-documents, git-flow, branching, pps]
aliases: [Branching Model]
created: 2026-12-12
updated: 2026-12-12
---
# 🌿 Branching Model

> [!abstract] TL;DR
> Checkout nhánh ngắn từ `develop`, code xong merge vào `develop` (lên `dev`). Chỉ **SA** được merge `develop` lên `main` (lên `prod`). Đã chốt: hai nhánh (team 09/12), phần còn lại người dùng duyệt 2026-12-12.

**Điều hướng:** [[technical-documents/git-flow/00-index|🏠 Git Flow]] · Next → [[technical-documents/git-flow/02-environments-and-promotion|Environments]]

## 1. Sơ đồ

```mermaid
flowchart TB
    D0["develop"] -->|"1. checkout"| F["feature/owner/s#-nn-slug"]
    F -->|"2. code, commit, push"| PR1["3. PR vào develop<br/>1 review + CI xanh"]
    PR1 -->|"4. tác giả merge"| D["develop<br/>môi trường dev"]
    D -->|"5. PR release khi dev xanh"| PR2["PR develop → main"]
    PR2 -->|"6. chỉ SA merge"| M["main<br/>môi trường prod, tag vX.Y.Z"]
    M -->|"hotfix: checkout"| H["hotfix/owner/slug"]
    H -->|"PR, chỉ SA merge"| M
    M -.->|"back-merge cùng ngày"| D
    style D0 fill:#1F618D,stroke:#154360,color:#ffffff
    style D fill:#1F618D,stroke:#154360,color:#ffffff
    style F fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style PR1 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style PR2 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style H fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style M fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 2. Nhánh

| Nhánh | Checkout từ | Merge vào | Ai merge |
|---|---|---|---|
| `feature/<owner>/<s#-nn>-<slug>` | `develop` | `develop` | Tác giả (sau 1 review + CI) |
| `fix/<owner>/<s#-nn>-<slug>` | `develop` | `develop` | Tác giả (sau 1 review + CI) |
| `develop` | - | `main` | **Chỉ SA** |
| `hotfix/<owner>/<slug>` | `main` | `main`, rồi back-merge `develop` | **Chỉ SA** |

SA: `[CẦN ĐIỀN: họ tên + GitHub username]`. Ví dụ tên nhánh: `feature/minh/s4-03-booking-quote`. Không dùng `release/*`.

## 3. Quy ước

| Mục | Quy tắc |
|---|---|
| Commit | `feat(booking): S4-03 add quote endpoint` (Conventional Commits + mã task), không em-dash, không secret |
| Cách merge | Chỉ merge commit (giữ commit từng người cho thống kê GitHub) |
| Nhánh mặc định | `develop` |
| Bảo vệ `develop`, `main` | **Chặn push thẳng**: mọi thay đổi vào hai nhánh phải qua PR; chặn force push và xóa nhánh. Không bắt buộc số review, không bắt buộc CI xanh: CI chạy trên PR để **tham khảo** (người dùng chốt 2026-12-12, thay bản cũ "PR + 1 review + CI xanh"). Cách bật: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/02-branch-protection\|Branch Protection]] |
| Merge vào `main` | Quy ước: chỉ SA merge, nguồn là `develop` hoặc `hotfix/*`. Không cài thành rule chặn (2026-12-12) |
| PR template | Task, `Closes #issue`, requirement ID, cách test |
| Repo private | Kiểm gói GitHub khi tạo repo; không bảo vệ được thì xin GitHub Team qua Education, lùi về quy ước + workflow cảnh báo push thẳng |

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/02-environments-and-promotion|Environments & Promotion]]
- [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning|Sprint 3 Planning 09/12]]
