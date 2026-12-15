---
tags: [design-rationale, git-flow, devops, pps]
aliases: [Rationale 16, Git Flow Rationale]
status: Approved
created: 2026-12-12
---
# 🌿 Rationale 16 - Git Flow và môi trường

> [!abstract] TL;DR
> ✅ **Cập nhật 2026-12-15 (PQ-817, Luong Chi Bach):** bỏ `develop`, chỉ còn `main`; merge `main` là deploy lên môi trường duy nhất (PQ-122). Bản chốt cũ (Sprint 3 Planning 09/12, duyệt 2026-12-12): `develop` → `main`, chỉ SA merge lên `main`; giữ bên dưới làm lịch sử.

**Điều hướng:** ⬆ [[design-rationales/architecture-design-rationales/00-index|Architecture Rationales]] · [[technical-documents/git-flow/00-index|Git Flow]]

## Cập nhật 2026-12-15: chỉ một nhánh `main` (PQ-817)

| Mục | Nội dung |
|---|---|
| Bối cảnh | PQ-122 (2026-12-13) bỏ môi trường `dev`: chỉ một môi trường chạy `main`. Nhánh `develop` không deploy đi đâu, chỉ thêm một PR `develop` → `main` mỗi lần đưa code lên VM |
| Quyết định | Chỉ một nhánh dài `main`; nhánh ngắn `feature/*`, `fix/*` từ `main`, PR vào `main`, tác giả merge sau 1 review và CI xanh (R2). Merge `main` là deploy (rolling, health check, tự rollback: R3, R4). Không `hotfix/*`, không back-merge |
| Đã loại | Giữ `develop` làm cổng chọn giờ deploy (thêm một PR mỗi lần, `develop` không được chạy thử ở đâu); bỏ quy ước chỉ SA merge lên `main` vì mọi PR giờ vào `main` |
| Trade-off | Hệ thống chung đổi sau mỗi merge: lỗi lên thẳng VM, CP và squad khác thấy ngay. Bù bằng R2 (CI xanh mới merge), R3 (tự rollback), R7 (báo kênh squad), PR nhỏ |
| Quality attribute | Deployability (code lên VM nhanh, ít bước), simplicity; reliability dựa vào CI và rollback thay vì tầng `dev` |
| Phê duyệt | ✅ Luong Chi Bach 2026-12-15 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/02-closed-history|PLAN-M2-07 PQ-817]]) |

## Bản chốt 2026-12-12 (lịch sử)

| Mục | Nội dung |
|---|---|
| Bối cảnh | 3 người, khoảng 10 repo, sprint 1 tuần, cần một tầng test trước prod |
| Quyết định | Git flow rút gọn: `develop` (dev) + `main` (prod) + nhánh ngắn; chỉ SA merge lên `main` để một người chịu trách nhiệm release |
| Đã loại | GitHub Flow (không có tầng dev), Git Flow đầy đủ (quá nặng), trunk-based (cần feature flag) |
| Trade-off | Thêm một môi trường phải nuôi (PQ-120); release chậm hơn trunk-based một bước |
| Quality attribute | Deployability, reliability (test trước prod, rollback theo tag), traceability (commit gắn task) |
| Phê duyệt | Hai nhánh: ✅ team 09/12. Phần còn lại: ✅ người dùng 2026-12-12 (PQ-701 → PQ-705, PQ-120); PQ-706 chờ CP |

## Cấu hình Spring theo môi trường

| Mục | Nội dung |
|---|---|
| Bối cảnh | Bản init để cấu hình local trong một `application.yaml`, kèm khối `on-profile: docker` cho Compose; chưa thấy cấu hình của `dev`, `prod` |
| Quyết định | (2026-12-15: bỏ `application-dev.yaml` theo PQ-811, còn `local`, `prod`.) Một profile cho mỗi môi trường: `application-local.yaml`, `application-dev.yaml`, `application-prod.yaml`, phần chung ở `application.yaml`. Host và credential không có mặc định ngoài `local`. Profile `docker` gộp vào `local`, Compose ghi đè host bằng biến |
| Đã loại | Một file nhiều khối (khó thấy cấu hình theo môi trường); giữ `docker` làm profile thứ tư (hai profile cho cùng laptop); đặt tên `main` theo nhánh (lệch tên môi trường `prod`) |
| Trade-off | Thêm ba file mỗi repo, chín repo phải giữ cùng cấu trúc; giá trị `dev`, `prod` vẫn ở biến môi trường nên image vẫn build một lần rồi promote |
| Quality attribute | Deployability (đổi môi trường bằng `SPRING_PROFILES_ACTIVE`), security (không có secret trong file, thiếu biến thì dừng thay vì trỏ nhầm host), maintainability |
| Phê duyệt | ✅ Người dùng 2026-12-12 (ba profile, tên `prod`, gộp `docker`). 📝 Cơ chế Kafka `SCRAM-SHA-512` trong `prod` là PP đề xuất, chờ CP. Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/01-init-summary#4. Profile Spring\|PLAN-M2-07 §6.8]] |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/01-git-flow-research|PLAN-M2-06 Research]]
- [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning|Sprint 3 Planning 09/12]]
