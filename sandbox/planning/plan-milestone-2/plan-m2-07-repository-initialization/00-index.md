---
id: PLAN-M2-07
tags: [moc, planning, milestone-2, repository, devops, pps]
aliases: [PLAN-M2-07, Repository Initialization]
status: In Progress
created: 2026-12-12
updated: 2026-12-12
---
# 🧱 PLAN-M2-07 - Repository Initialization (Mục lục)

> [!abstract] Phạm vi
> Kế hoạch khởi tạo repo ứng dụng PPS và phần Spring của PMS: tạo repo GitHub, clone về `codebase/`, điền Spring Initializr cho từng repo backend, dựng frontend Vite, containerize từng repo. **Phạm vi tuần này: chạy được trên local** (Compose local trong `pps-deploy`); môi trường deploy (GHCR, `dev`/`prod`, VM) tách sang task khác người dùng soạn sau khi chốt deployment strategy. Phục vụ S3-02 (#229), S3-04, S3-17. Bám git flow đã chốt ở PLAN-M2-06. Backend dùng OpenFeign cho gọi đồng bộ; Claude init frontend theo system-branding. PQ-801, 802, 805, 806 chốt 2026-12-12; PQ-803, PQ-804 ⏸ Pending (PQ-804 mở lại, chờ design PMS).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

> [!info] Cấu trúc (tách 2026-12-12)
> Plan gốc một file được chia theo task. Số mục §0 → §10 **giữ nguyên** làm mã cố định vì code (`PLAN-M2-07 4.2`), `pps-deploy` và DevOps registry trích theo số này. Tra số mục ở bảng cuối trang.

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/01-overview\|Overview]] | Phạm vi tuần này, căn cứ đã chốt, danh sách repo và port, DoD, việc cập nhật repo master |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/00-index\|📁 Pending Questions]] | PQ-801 trở đi (2 Pending, 4 đã chốt) |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/00-index\|📁 Task 1 - GitHub Setup]] | Tạo repo, git flow, bảo vệ nhánh, PR template, CI |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/00-index\|📁 Task 2 - Backend Init]] | Initializr, dependency, OpenFeign, việc sau generate, tiến độ 9 repo Spring |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-frontend-init/00-index\|📁 Task 3 - Frontend Init]] | Vite theo D09, branding, tiến độ `pps-provider-client` |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/00-index\|📁 Task 4 - Containerize & CI]] | Bước chung, mẫu Dockerfile, biến môi trường, CI trên PR, profile `local`/`dev`/`prod` |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/07-local-compose/00-index\|📁 Task 5 - Local Compose]] | Compose local trong `pps-deploy` |
| 08 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/08-deploy-handover/00-index\|📁 Task 6 - Deploy Handover]] | Phần chuyển sang task deploy (chưa làm) |

## 📊 Trạng thái theo task (2026-12-12)

| Task | Trạng thái | Còn lại |
|---|---|---|
| 1. GitHub Setup | 🟡 11/11 repo đã tạo, `develop` mặc định, PR template, CI, chỉ merge commit, tự xóa nhánh sau merge | Chặn push thẳng: chờ gói Team ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/02-branch-protection\|§3.4]]) |
| 2. Backend Init | 🟢 9 repo Spring, scaffold đã merge vào `develop` (PR #1, 2026-12-12), `verify` xanh trên máy và CI | Bắt đầu code nghiệp vụ |
| 3. Frontend Init | 🟢 Đã push `main` + `develop`, lint, build, test xanh | Chạy trong Compose local |
| 4. Containerize & CI | 🟡 Dockerfile, CI trên `develop`; CI chạy khi mở PR và khi merge vào `develop`/`main`; build được cả 10 image trên máy. 2026-12-12: tách config thành profile `local`, `dev`, `prod` (§6.8), sửa trên máy, chưa push | Commit, PR `chore/split-config-profiles` ở 9 repo Spring và `pps-deploy`; build-push GHCR (§10) |
| 5. Local Compose | 🟡 `pps-deploy` đã merge vào `develop`, CI kiểm cấu hình | Chạy hết stack trên máy (Docker hết ổ C ngày 2026-12-12) |
| 6. Deploy Handover | ⚪ Chưa làm, chờ deployment strategy | |
| `pms-master` skeleton | 🔴 Chờ PQ-804 | |

## 📦 Output

| Đầu ra | Trạng thái |
|---|---|
| 10 repo `pps-*` và `pps-deploy` trong organization squad, clone ở `codebase/` (Git ignore) | 🟡 11/11 repo đã tạo (2026-12-12). `pps-provider-client` đã init và push ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-frontend-init/02-progress\|§5.1]]); 9 repo Spring và `pps-deploy`: scaffold, Compose local đã merge vào `develop` (2026-12-12), CI xanh ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/04-progress\|§6.7]]); chưa chạy cả stack trên máy; chặn push thẳng chờ gói Team |
| Skeleton trong `pms-master` (PP init) | 🔴 Chờ PQ-804 (structure cập nhật ở Sprint Planning tuần này) |
| [[technical-documents/devops/00-index\|DevOps registry]]: port và tên biến | ✅ 2026-12-12: code dùng tên registry; biến mới thêm vào mục "Biến từ cấu hình thực tế"; hướng dẫn [[technical-documents/devops/01-local-environment\|Local Environment]] |

## 🔢 Tra số mục

| Mục | Nội dung | Note |
|---|---|---|
| §0, §1, §2 | Phạm vi, căn cứ, danh sách repo và port | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/01-overview\|Overview]] |
| §3 | Thiết lập GitHub | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-github-setup/01-github-setup\|GitHub Setup]] |
| §4.1 | Initializr phần chung | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/01-initializr-common\|Initializr Common]] |
| §4.2, §4.3 | Dependency nền, OpenFeign, dependency riêng | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/02-dependencies-and-feign\|Dependencies & Feign]] |
| §5 | Các bước init frontend | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-frontend-init/01-init-steps\|Frontend Init Steps]] |
| §5.1 | Tiến độ frontend | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-frontend-init/02-progress\|Frontend Progress]] |
| §6, §6.1 | Mục tiêu và bước chung containerize | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/01-common-steps\|Common Steps]] |
| §6.2, §6.3 | Mẫu Dockerfile | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/02-dockerfile-templates\|Dockerfile Templates]] |
| §6.4 | Biến môi trường từng repo | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/03-env-vars\|Env Vars]] |
| §6.5 | CI trên PR | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/04-ci\|CI]] |
| §6.6 | Compose local | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/07-local-compose/01-local-compose\|Local Compose]] |
| §6.7 | Tiến độ 9 repo Spring và `pps-deploy` | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/04-progress\|Backend Progress]] |
| §6.8 | Profile Spring `local`, `dev`, `prod` | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/06-config-profiles\|Config Profiles]] |
| §7 | Việc sau khi generate | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/03-post-generate-steps\|Post Generate Steps]] |
| §8, §9 | DoD, cập nhật repo master | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/01-overview\|Overview]] |
| §10 | Chuyển sang task deploy | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/08-deploy-handover/01-deploy-handover\|Deploy Handover]] |

## 🧭 Design Source
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]] (danh sách service)
- [[technical-documents/c4/02-container-provider-portal|D08 C4 Container]] (service, kho dữ liệu, stack)
- [[documents/system-branding/00-index|System Branding]] (token, logo cho frontend)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|D15 Deployment View]] (máy, GHCR, TLS)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/00-index|PLAN-M2-06 Git Flow Research]]
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|PLAN-M2-04 Sprint 3 Backlog]] - S3-02, S3-04, S3-17, S3-19
- [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning|Sprint 3 Planning 09/12]] - quyết định 5 → 7
