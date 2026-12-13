---
tags: [design-rationale, git-flow, devops, pps]
aliases: [Rationale 16, Git Flow Rationale]
status: Approved
created: 2026-12-12
---
# 🌿 Rationale 16 - Git Flow và môi trường

> [!abstract] TL;DR
> ✅ Đã chốt (Sprint 3 Planning 09/12): `develop` → `main`, `main` = production. Người dùng duyệt 2026-12-12: không `release/*`, merge commit, build image một lần rồi promote, chỉ SA merge lên `main`.

**Điều hướng:** ⬆ [[design-rationales/architecture-design-rationales/00-index|Architecture Rationales]] · [[technical-documents/git-flow/00-index|Git Flow]]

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
| Quyết định | Một profile cho mỗi môi trường: `application-local.yaml`, `application-dev.yaml`, `application-prod.yaml`, phần chung ở `application.yaml`. Host và credential không có mặc định ngoài `local`. Profile `docker` gộp vào `local`, Compose ghi đè host bằng biến |
| Đã loại | Một file nhiều khối (khó thấy cấu hình theo môi trường); giữ `docker` làm profile thứ tư (hai profile cho cùng laptop); đặt tên `main` theo nhánh (lệch tên môi trường `prod`) |
| Trade-off | Thêm ba file mỗi repo, chín repo phải giữ cùng cấu trúc; giá trị `dev`, `prod` vẫn ở biến môi trường nên image vẫn build một lần rồi promote |
| Quality attribute | Deployability (đổi môi trường bằng `SPRING_PROFILES_ACTIVE`), security (không có secret trong file, thiếu biến thì dừng thay vì trỏ nhầm host), maintainability |
| Phê duyệt | ✅ Người dùng 2026-12-12 (ba profile, tên `prod`, gộp `docker`). 📝 Cơ chế Kafka `SCRAM-SHA-512` trong `prod` là PP đề xuất, chờ CP. Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/06-config-profiles\|PLAN-M2-07 §6.8]] |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/01-git-flow-research|PLAN-M2-06 Research]]
- [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning|Sprint 3 Planning 09/12]]
