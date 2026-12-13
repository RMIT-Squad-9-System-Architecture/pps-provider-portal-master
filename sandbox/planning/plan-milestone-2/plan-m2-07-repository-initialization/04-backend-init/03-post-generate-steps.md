---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, spring-boot]
aliases: [Post Generate Steps]
created: 2026-12-12
updated: 2026-12-12
---
# ☕ Việc sau khi generate (§7)

> [!abstract] Tóm tắt
> Năm việc cho mỗi repo backend sau khi generate: tên app, package L1, Feign, Dockerfile và CI, verify, PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/00-index|Task 2 Backend]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 7. Việc sau khi generate (mỗi repo backend)

1. `spring.application.name` trùng tên service; cấu hình chia `application.yaml` (chung) và `application-local.yaml`, `application-dev.yaml`, `application-prod.yaml` (§6.8; bản init đầu dùng khối `docker` trong một file, đổi ngày 2026-12-12).
2. Tạo package rỗng theo L1: `controller`, `service`, `domain`, `repository`, thêm `client` cho Feign; `@EnableFeignClients`, interceptor truyền token, bật circuit breaker cho Feign (§4.2).
3. Thêm `Dockerfile`, `.dockerignore`, `.env.example`, workflow CI, README (§6).
4. `./mvnw verify` xanh, `docker build` chạy được, service đăng ký được vào Discovery khi chạy trong Compose local.
5. Commit `chore: init spring boot service` (Conventional Commits, không em-dash), mở PR vào `develop`.
