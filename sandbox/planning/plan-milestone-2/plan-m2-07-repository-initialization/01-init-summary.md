---
id: PLAN-M2-07-01
tags: [planning, milestone-2, repository, devops, summary, pps]
aliases: [PLAN-M2-07 Init Summary, Tóm tắt khởi tạo repo]
created: 2026-12-15
updated: 2026-12-15
---
# 📦 PLAN-M2-07 - Tóm tắt phần khởi tạo repo (Task 1 → 6)

> [!abstract] Tóm tắt
> Gộp ngày 2026-12-15 từ các note Task 1 → 6 (bản chi tiết còn trong lịch sử Git của repo master). 11 repo đã tạo, scaffold Spring Boot 4.2.0 / Java 21 và frontend Vite đã merge vào `develop`, CI chạy trên PR và khi merge, Compose local chạy được cấu hình. Còn sót: merge nhánh tách profile, chặn push thẳng, chạy cả stack trên máy. Phần deploy chuyển sang [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|PLAN-M2-07]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/00-index|Pending Questions]]

## 1. Căn cứ đã chốt

| Mục | Giá trị |
|---|---|
| Tên repo, group | `pps-<domain>-service`, `pps-provider-client`; group `com.roomscanner`, package `com.roomscanner.pps.<domain>` (PQ-801, PQ-802) |
| Stack | Spring Boot 4.2.0, Spring Cloud 2026.0.0, Java 21, Maven; OpenFeign cho gọi đồng bộ; Vite, React, TypeScript, Radix UI |
| Git flow | `main` mặc định và là nhánh duy nhất (PQ-817, 2026-12-15; trước đó `develop` mặc định); chỉ merge commit; PR template ([[technical-documents/git-flow/01-branching-model\|Branching Model]]) |
| Gateway, Discovery | Mỗi team một bản riêng trên Máy 4 (PQ-803) |
| PMS | Code trong repo private `pms-service` (tách khỏi `pms-master` 2026-12-17, PQ-818), PP init; cấu trúc chờ PQ-804 |

## 2. Danh sách repo và port

| # | Repo | Loại | Port | Máy |
|---|---|---|---|---|
| 1 | `pps-provider-client` | Frontend | 5173 (dev), 3000 (container) | Máy 3 |
| 2 | `pps-discovery-service` | Eureka PP, 2 peer | 8761, 8762 | Máy 4 |
| 3 | `pps-gateway-service` | Spring Cloud Gateway | 8080 | Máy 4 |
| 4 | `pps-account-service` | Nghiệp vụ | 8081 | Máy 1, 2 |
| 5 | `pps-catalogue-service` | Nghiệp vụ | 8082 | Máy 1 |
| 6 | `pps-search-service` | Nghiệp vụ | 8083 | Máy 1, 2 |
| 7 | `pps-booking-service` | Nghiệp vụ | 8084 | Máy 1, 2 |
| 8 | `pps-rating-service` | Nghiệp vụ | 8085 | Máy 1 |
| 9 | `pps-event-notification-service` | Nghiệp vụ | 8086 | Máy 2 |
| 10 | `pps-pms-integration-service` | Nghiệp vụ | 8087 | Máy 2 |
| 11 | `pps-deploy` | Compose local, Compose từng máy, workflow deploy | - | - |
| 12 | `pms-service` (private, tách từ `pms-master` 2026-12-17, PQ-818) | Shared PMS | 9000 | Máy 5 |

Máy theo [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context#2. Mười máy|Context chung §2]]. Port và biến đã ghi ở [[technical-documents/devops/00-index|DevOps registry]].

## 3. Trạng thái

| Task | Trạng thái | Còn sót |
|---|---|---|
| 1. GitHub | ✅ 11 repo private, `develop` mặc định (đổi sang `main`: S1-13, S1-14), PR template, chỉ merge commit, tự xóa nhánh | Chặn push thẳng: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/03-branch-protection\|03]] (gói Free) |
| 2. Backend | ✅ 9 repo Spring merge PR #1; L1 package, Feign (interceptor `Authorization`, circuit breaker, timeout); `/actuator/health` công khai | Code nghiệp vụ |
| 3. Frontend | ✅ Lint, build, test xanh; branding, i18n, mock account pool | `docker build` trên máy chưa kiểm |
| 4. Containerize, CI | ✅ Dockerfile multi-stage, user không root, healthcheck; CI `verify` + `docker build` trên PR và khi merge | Build `linux/arm64`, đẩy GHCR: Rollout S1 |
| 4b. Profile Spring | 🟡 Nhánh `chore/split-config-profiles` đã push ở 9 repo và `pps-deploy`, **chưa mở PR** | Merge ở Rollout S1; bỏ profile `dev` (§4 dưới) |
| 5. Compose local | 🟡 `pps-deploy/local/` hợp lệ, CI kiểm | Chạy cả stack trên máy (ổ C đầy) |
| 6. Deploy | ➡️ Chuyển sang [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index\|Rollout]] | |

## 4. Profile Spring

| File | Dùng khi | Chứa gì |
|---|---|---|
| `application.yaml` | Mọi profile | Phần chung; host, credential **không có mặc định**; `spring.profiles.default: local` |
| `application-local.yaml` | Laptop, test, Compose local | Mặc định `localhost`; R2 gọi Cloudflare thật, bucket `-local` |
| `application-prod.yaml` | VM (nhánh `main`) | Log `INFO`; Kafka `SASL_SSL`, SCRAM-SHA-512, tin CA nội bộ qua `PP_INTERNAL_CA_CERT` |
| ~~`application-dev.yaml`~~ | - | Bỏ ở Rollout S1: chỉ một môi trường (PQ-122) |

Quy tắc: thiếu biến ở `prod` thì service dừng lúc khởi động; không có secret trong file profile; test chạy `local` với Testcontainers. Lý do chọn: [[design-rationales/architecture-design-rationales/16-git-flow-and-environment-promotion-rationale#Cấu hình Spring theo môi trường|Rationale 16]].

## 5. CI hiện có

| Sự kiện | Việc chạy |
|---|---|
| PR vào `main` (trước PQ-817: `develop`, `main`) | Backend `./mvnw verify`; frontend lint, build, test; `docker build` không push |
| Merge vào `main` | Chạy lại trên nhánh đích |

Cách thành viên xem CI: [[technical-documents/git-flow/04-ci-and-branch-health|CI & Branch Health]]. Từ Rollout S1, merge vào `main` thêm bước build `arm64`, đẩy GHCR và deploy (R2: CI phải xanh mới merge).

## 6. Tra số mục cũ

Code và `pps-deploy` có comment trích `PLAN-M2-07 <số>`:

| Số cũ | Nội dung | Nay ở |
|---|---|---|
| §2 | Repo, port | §2 note này |
| §4.2, §4.3 | Dependency, OpenFeign | §1, §3 note này; chi tiết trong lịch sử Git |
| §6.2, §6.3 | Mẫu Dockerfile | Dockerfile trong từng repo |
| §6.6 | Compose local | [[technical-documents/devops/01-local-environment\|Local Environment]] |
| §6.8 | Profile Spring | §4 note này |
| §10 | Chuyển sang deploy | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index\|Rollout]] |

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/01-local-environment|Local Environment]]
- [[technical-documents/git-flow/01-branching-model|Branching Model]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout infra và CI/CD]]
