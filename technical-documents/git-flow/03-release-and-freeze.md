---
tags: [technical-documents, git-flow, release, pps]
aliases: [Release and Freeze]
created: 2026-12-12
updated: 2026-12-15
---
# 🚀 Release & Freeze

> [!abstract] TL;DR
> Không có bước release riêng: **merge `main` là deploy** (PQ-817, 2026-12-15). Mốc sprint gắn tag `vX.Y.Z` lên commit `main` đang chạy. Sửa lỗi gấp đi nhánh `fix/*` vào `main`. Đóng băng code từ 10/01/2027 (R8).

**Điều hướng:** [[technical-documents/git-flow/00-index|🏠 Git Flow]] · ← Prev [[technical-documents/git-flow/02-environments-and-promotion|Environments]] · Next → [[technical-documents/git-flow/04-ci-and-branch-health|CI & Branch Health]]

## 1. Lịch theo sprint

Theo [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview#2. Tuần và sprint|PLAN-M2-04 §2]]; lịch đổi thì sửa bảng này cùng đợt.

| Sprint | Cổng | Git flow | Tag mốc trên `main` |
|---|---|---|---|
| 3 | G1 15/12 | Repo, CI trên PR, pipeline deploy (Rollout S1) | `v0.1.0` (walking skeleton) |
| 4 | G2 22/12 | Tính năng merge vào `main`, deploy dần | `v0.2.0` |
| 5 | G3 29/12 | Load test, regression trên VM | **`v1.0.0`** |
| 6 | G4 05/01 | PMS v1.1 (`pms-v1.1.0`) | **`v1.1.0`** |
| 7 | G5 09/01 | Đóng băng từ 10/01 (R8) | Chỉ sửa lỗi |

## 2. Quy tắc

| Việc | Quy tắc |
|---|---|
| Deploy | Mỗi merge `main`: rolling Máy 1 rồi Máy 2, health check (R3, R4); báo kênh squad (R7) |
| Sửa lỗi gấp | `fix/*` từ `main`, PR, CI xanh, merge; không có `hotfix/*`, không back-merge |
| Rollback | Deploy lại tag `sha-<7>` trước, hoặc nút **Revert** trên PR gây lỗi; migration chỉ thêm (R5) |
| Shared PMS, Kafka, Edge Proxy | PMS theo tag `pms-v*`; Kafka, Edge Proxy đổi bằng tay, báo trước 30 phút (R6) |
| Đóng băng | Từ 10/01/2027 chỉ sửa lỗi chặn demo (R8) |
| Public | Quét secret toàn lịch sử, đổi repo public trong 24 giờ trước 13/01 18:00 (TW-E02) |

Quy tắc R1 → R9: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#4.1. Quy tắc deploy (Luong Chi Bach chốt 2026-12-13, review PR #249)|HO-M2-01 §4.1]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/02-closed-history|PLAN-M2-07 PQ-817]]
