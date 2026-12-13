---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, github, git-flow]
aliases: [GitHub Setup]
created: 2026-12-12
updated: 2026-12-12
---
# 🐙 Thiết lập GitHub (§3)

> [!abstract] Tóm tắt
> Sáu bước cho mỗi repo. Trạng thái 2026-12-12: 11 repo đã tạo, `develop` mặc định, PR template và CI ở PR #1; bảo vệ nhánh (§3.4) người dùng làm sau.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/00-index|Task 1 GitHub]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 3. Thiết lập GitHub (giống nhau cho mọi repo)

1. Tạo repo trong organization squad, **private** (TW-E02: đổi public trong 24 giờ trước hạn). Không tick README, `.gitignore`, license để tránh xung đột với file do Vite / Initializr sinh ra.
2. Clone về `pps-provider-portal-master/codebase/` (thư mục bị Git ignore ở repo master).
3. Commit khởi tạo lên `main`, tạo nhánh `develop` từ `main`, đặt `develop` làm nhánh mặc định (PQ-702).
4. Chặn push thẳng vào `develop` và `main` (mọi thay đổi qua PR, không bắt buộc review hay CI xanh; người dùng chốt 2026-12-12). Cách làm: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/02-branch-protection|Branch Protection]]. Org gói Free nên repo private cần gói Team hoặc chuyển public mới bật được (PQ-701).
5. Thêm `.github/pull_request_template.md` (Task, `Closes #issue`, requirement ID, cách test).
6. Thêm workflow CI trên PR (§6.5). GHCR chưa cần bật (§10).

## Trạng thái (2026-12-12)

| Bước                               | Frontend             | 9 repo Spring, `pps-deploy` |
| ---------------------------------- | -------------------- | --------------------------- |
| §3.1 → 3.2 Tạo repo private, clone | ✅ Người dùng         | ✅ Claude tạo bằng `gh`      |
| §3.3 `main`, `develop` mặc định    | ✅                    | ✅                           |
| §3.4 Bảo vệ nhánh | ⬜ Người dùng làm sau theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/02-branch-protection\|Branch Protection]]; org gói Free nên repo private chưa bật được ruleset | ⬜ Như bên trái |
| §3.5 PR template                   | ✅                    | ✅ PR #1                     |
| §3.6 CI trên PR                    | ✅                    | ✅ PR #1, xanh               |

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/01-branching-model|Branching Model]]
