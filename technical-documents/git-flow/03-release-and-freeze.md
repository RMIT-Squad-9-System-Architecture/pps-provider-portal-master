---
tags: [technical-documents, git-flow, release, pps]
aliases: [Release and Freeze]
created: 2026-12-12
updated: 2026-12-12
---
# 🚀 Release & Freeze

> [!abstract] TL;DR
> Release theo cổng sprint (duyệt 2026-12-12), chỉ SA merge lên `main`, mọi repo cùng số phiên bản. Hotfix từ `main`, back-merge `develop` cùng ngày. Từ G5 chỉ hotfix.

**Điều hướng:** [[technical-documents/git-flow/00-index|🏠 Git Flow]] · ← Prev [[technical-documents/git-flow/02-environments-and-promotion|Environments]] · Next → [[technical-documents/git-flow/04-ci-and-branch-health|CI & Branch Health]]

## 1. Lịch theo sprint

Theo [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview#2. Tuần và sprint|PLAN-M2-04 §2]]; lịch đổi thì sửa bảng này cùng đợt.

| Sprint | Cổng | Git flow | Release `main` |
|---|---|---|---|
| 3 | G1 15/12 | Repo, bảo vệ nhánh, CI trên PR | `v0.1.0` (walking skeleton) |
| 4 | G2 22/12 | Tính năng vào `develop` | `v0.2.0` nếu GĐ4 sẵn |
| 5 | G3 29/12 | Load test, regression | **`v1.0.0`** |
| 6 | G4 05/01 | PMS v1.1 | **`v1.1.0`** |
| 7 | G5 09/01 | Đóng băng | Chỉ hotfix |

## 2. Quy tắc

| Việc | Quy tắc |
|---|---|
| Release | PR `develop` → `main` khi `dev` xanh, **SA merge**; deploy Máy 2 rồi Máy 1 (D15) |
| Hotfix | `hotfix/*` từ `main`, SA merge, tăng PATCH, back-merge `develop` cùng ngày |
| Rollback | Deploy lại tag trước; migration luôn tương thích ngược một phiên bản |
| Đóng băng | Sau G5 chỉ hotfix lỗi chặn demo; cuối cùng `develop` = `main` |
| Public | Quét secret toàn lịch sử, đổi repo public trong 24 giờ trước 13/01 18:00 (TW-E02) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
