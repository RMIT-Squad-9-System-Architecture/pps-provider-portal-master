---
id: PLAN-M2-06
tags: [planning, milestone-2, git-flow, devops, pps]
aliases: [PLAN-M2-06 Research]
status: In Progress
created: 2026-12-12
updated: 2026-12-12
---
# 🔬 PLAN-M2-06 - Git Flow Research

> [!abstract] TL;DR
> Khuyến nghị **git flow rút gọn**: `develop` + `main`, nhánh ngắn, không `release/*`; `develop` → `dev`, `main` → `prod`. Khớp quyết định 09/12, đủ nhẹ cho 3 người, khoảng 10 repo, sprint 1 tuần. **Người dùng duyệt 2026-12-12** (gồm H2 cho `dev`); thêm quy tắc chỉ SA merge lên `main`.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/00-index|🏠 PLAN-M2-06]] · Output [[technical-documents/git-flow/00-index|Git Flow]]

> [!warning] Đã thay 2026-12-15
> PQ-122 bỏ môi trường `dev`, PQ-817 bỏ nhánh `develop`: chỉ còn `main`, merge là deploy. Bản hiện hành: [[technical-documents/git-flow/01-branching-model|Branching Model]]. Nội dung dưới giữ làm lịch sử.

## 1. Ràng buộc

| Ràng buộc | Nguồn |
|---|---|
| `develop` → `main`, chặn merge thẳng `main` | Sprint 3 Planning, quyết định 4, 5 |
| `dev` và `main` mỗi bên một domain | Sprint 3 Planning (S3-18) |
| 3 người, mỗi service một repo | Quyết định 6, D03 |
| Sprint 1 tuần, cổng G1 → G5 | PLAN-M2-04 §2 |
| Thống kê đóng góp GitHub được chấm | M2 overview (trừ tới 10 điểm) |
| 10 VM đã sát RAM | PLAN-M2-01 04 §2 |
| Repo private tới 24 giờ trước hạn | TW-E02 |

## 2. Phương án branching

| Phương án | Ưu | Nhược | Chọn |
|---|---|---|---|
| GitHub Flow (`feature` → `main`) | Đơn giản nhất | Không có tầng `dev`, trái quyết định 09/12 | ❌ |
| Git Flow đầy đủ (+ `release/*`) | Quen thuộc | Gấp đôi nhánh phải đồng bộ trên 10 repo, nặng cho sprint 1 tuần | ❌ |
| Trunk-based + feature flag | Tích hợp nhanh nhất | Cần hạ tầng flag, kỷ luật cao | ❌ |
| **Git flow rút gọn** (`develop` + `main` + nhánh ngắn) | Khớp quyết định, một tầng test trước prod, ít nhánh | Cần chỗ chạy `dev` | ✅ |

## 3. Nơi chạy dev

| Phương án | Mô tả | Khuyến nghị |
|---|---|---|
| H1 | Không có `dev` trên cloud, chỉ CI + Compose laptop | ❌ trái quyết định domain riêng, không có chỗ load test |
| H2 | 1 VM `dev` ở tài khoản C (2 vCPU, 16 GB), stack PP tự chứa, chỉ bật giờ làm | ✅ Chọn (2026-12-12) |
| H3 | 10 VM chạy `develop` tới G3, sau đó chuyển sang `main` | Phương án lùi |

Chốt ở PLAN-M2-01: PQ-120.

## 4. Checklist áp dụng

| # | Việc | Sprint | Task |
|---|---|---|---|
| 1 | ✅ Chốt PQ-701 → PQ-705, PQ-120 (2026-12-12); điền tên SA | 3 | S3-06 |
| 2 | Tạo repo có `develop`, `main`, PR template | 3 | S3-02, S3-04 |
| 3 | Bảo vệ nhánh, chỉ SA merge `main`, theo [[technical-documents/git-flow/01-branching-model#3. Quy ước\|Branching §3]] | 3 | S3-06 |
| 4 | CI trên PR, deploy `dev` và `prod` | 3 → 5 | S3-17, S3-19, GĐ4 |
| 5 | Release theo [[technical-documents/git-flow/03-release-and-freeze\|Release]] | 3 → 7 | - |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/02-pending-questions/00-index|Pending Questions]]
- [[design-rationales/architecture-design-rationales/16-git-flow-and-environment-promotion-rationale|Rationale 16]]
