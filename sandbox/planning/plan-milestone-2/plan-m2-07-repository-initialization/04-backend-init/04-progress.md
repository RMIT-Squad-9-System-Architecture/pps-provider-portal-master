---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, progress]
aliases: [Backend Progress]
created: 2026-12-12
updated: 2026-12-12
---
# ☕ Tiến độ 9 repo Spring và pps-deploy (§6.7)

> [!abstract] Tóm tắt
> 9 repo Spring và `pps-deploy` đã tạo 2026-12-12; scaffold đã merge vào `develop` qua PR #1, CI xanh; còn chạy cả stack trên máy và chặn push thẳng (chờ gói Team).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/00-index|Task 2 Backend]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 6.7. Tiến độ 9 repo Spring và `pps-deploy`

> [!success] Tạo và push 2026-12-12
> 9 repo Spring (Boot 4.2.0, Spring Cloud 2026.0.0, Java 21) tạo private trong organization, `main` có commit `chore: init spring boot service`, `develop` mặc định. Scaffold §3.5, §3.6, §6, §7 ở **PR #1** mỗi repo, CI (`verify`, `docker build`) xanh. `pps-deploy` tạo cùng ngày, Compose local ở [PR #1](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/1).

| Bước                                                                                                | Trạng thái                                                                                                                                                     |
| --------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Initializr theo §4.1 → §4.3                                                                         | ✅ Sinh lại qua API Initializr vì bản tạo tay dùng chung một bộ dependency cho cả 9 repo (Discovery, Gateway sai, thiếu dependency riêng) và package sai PQ-801 |
| Dependency thêm tay                                                                                 | ✅ `nimbus-jose-jwt` 10.3 (Account), AWS SDK `s3` qua BOM 2.46.7 (Catalogue)                                                                                    |
| §3.3 `main`, `develop` mặc định, private                                                            | ✅                                                                                                                                                              |
| §3.4 Bảo vệ nhánh                                                                                   | ⬜ Người dùng làm sau                                                                                                                                           |
| §3.5 PR template, §3.6 CI                                                                           | ✅ Merge vào `develop` (PR #1) |
| §7 L1 package, Feign (`@EnableFeignClients`, interceptor `Authorization`, circuit breaker, timeout) | ✅ PR #1, 7 service nghiệp vụ. Thread pool Resilience4j tắt để interceptor đọc được header trên luồng request                                                   |
| Security nền                                                                                        | ✅ `/actuator/health`, `/actuator/info` công khai; còn lại cần xác thực (service) hoặc cho qua (Gateway) tới task kiểm token                                    |
| `./mvnw verify` (Testcontainers)                                                                    | ✅ Local và CI                                                                                                                                                  |
| `docker build`                                                                                      | ✅ CI cả 9; local 5/9 trước khi Docker Desktop treo                                                                                                             |
| Compose local                                                                                       | 🟡 `docker compose config` hợp lệ, CI kiểm; chưa chạy cả stack trên máy                                                                                        |
| Port, biến vào DevOps registry                                                                      | ✅ 2026-12-12                                                                                                                                                   |
