---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, overview]
aliases: [PLAN-M2-07 Overview, Repository Initialization Overview]
created: 2026-12-12
updated: 2026-12-12
---
# 🧱 PLAN-M2-07 - Tổng quan: phạm vi, căn cứ, danh sách repo, DoD

> [!abstract] Tóm tắt
> Phần dùng chung cho mọi task: phạm vi tuần này (§0), căn cứ đã chốt (§1), danh sách repo và port (§2), Definition of Done (§8), việc cập nhật repo master (§9).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|PLAN-M2-07]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 0. Phạm vi tuần này: chạy trên local

> [!important] Người dùng chốt 2026-12-12
> Tuần này chỉ cần **mọi repo build và chạy được trên máy local** (bằng Maven/npm và bằng Docker Compose). Phần môi trường deploy để mở sang task khác, người dùng soạn sau vì **deployment strategy chưa chốt**.

| Trong phạm vi tuần này | Chuyển sang task deploy (§10) |
|---|---|
| Tạo repo, git flow, bảo vệ nhánh, PR template | Push image lên GHCR, quy ước tag `sha-<7>` / `develop` / `vX.Y.Z` |
| Init code backend (Initializr, OpenFeign) và frontend (branding) | Môi trường `dev` / `prod`, domain, Edge Proxy, TLS |
| `Dockerfile`, `.dockerignore` cho từng repo, build được image local | Compose theo máy (Máy 1 → 6), phân bổ service lên VM |
| Docker Compose **local** trong `pps-deploy` chạy hạ tầng + service | Kafka `SASL_SSL`, TLS Eureka, truststore, CA nội bộ (D15 V5) |
| CI trên PR: build và test (điều kiện CI xanh của git flow) | Workflow build-push-deploy, giám sát (Ops Agent) |
| Ba profile Spring `local`, `dev`, `prod` (§6.8); chỉ `local` có giá trị chạy được | Runtime config đa môi trường cho frontend, giá trị và secret của `dev`, `prod` |

## 1. Căn cứ đã chốt

| Mục | Giá trị | Nguồn |
|---|---|---|
| Tên repo | Backend `pps-<domain>-service`, frontend `pps-<name>-client` | Quyết định 6, [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning\|Sprint 3 Planning 09/12]] |
| Mỗi service một repo | 3 người, khoảng 10 repo | [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/01-git-flow-research\|PLAN-M2-06]] |
| Account pool cho mock account | Tạo trong repo | Quyết định 7, Sprint 3 Planning |
| Git flow | `develop` (mặc định) + `main`, chỉ SA merge `main`, chỉ merge commit, PR template | [[technical-documents/git-flow/01-branching-model\|Branching Model]], PQ-702, PQ-703 |
| Image | GHCR, tag `sha-<7>`, `develop`, `vX.Y.Z`, không dùng `latest`. **Không làm tuần này** (§10); image local tag `<repo>:local` | [[technical-documents/git-flow/02-environments-and-promotion\|Environments & Promotion]] |
| Compose | Repo `pps-deploy`; tuần này chỉ có Compose **local** (§6.6) | PQ-704 |
| Stack backend | Spring Boot, PostgreSQL, Redis, Kafka, Spring Cloud Gateway, Eureka có credential, Resilience4j | D03, D08 |
| Stack frontend | Vite, React, TypeScript, React Router, Redux Toolkit, Axios; headless Radix / Base UI / shadcn | D09 F3 (PQ-58), Forum D08 |
| 7 service + kho dữ liệu | Account, Catalogue, Search, Booking, Rating, Event Notification, PMS Integration | [[technical-documents/c4/02-container-provider-portal\|C4 Container D08]] |
| PMS | Code đặt trong repo chung `pms-master`; squad khác cùng truy cập và đóng góp; **PP là bên init**; structure/design **chờ PQ-804** (mở lại 2026-12-12): Tran Nhat Minh làm design PMS integration trong tuần, cập nhật ở Sprint Planning tuần này.[[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|PMS Shared Design Rationale]] |
| Gọi đồng bộ giữa service | **Spring Cloud OpenFeign** (người dùng yêu cầu 2026-12-12) | §4.2 |
| Group, package | `com.roomscanner`, `com.roomscanner.pps.<domain>`, PMS `com.roomscanner.pms` | PQ-801 |
| Task liên quan | S3-02 (#229), S3-04, S3-06 (#233), S3-17, S3-19 | [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog\|Sprint 3 Backlog]] |

## 2. Danh sách repo

| # | Repo | Loại | Port local đề xuất | Máy khi deploy (tham khảo D15, dùng ở §10) | Nguồn design |
|---|---|---|---|---|---|
| 1 | `pps-provider-client` (PQ-802) | Frontend | 5173 (Vite dev), 3000 (container) | Máy 3 | D09, D12, D13 |
| 2 | `pps-discovery-service` | Eureka Server **riêng của PP**, 2 peer (PQ-803 ✅) | 8761 | Máy 4 | D08, PQ-803 |
| 3 | `pps-gateway-service` | Spring Cloud Gateway | 8080 | Máy 4 | D07, D08 |
| 4 | `pps-account-service` | Nghiệp vụ | 8081 | Máy 1, 2 | D08 |
| 5 | `pps-catalogue-service` | Nghiệp vụ | 8082 | Máy 1 hoặc 2 | D20 |
| 6 | `pps-search-service` | Nghiệp vụ | 8083 | Máy 1, 2 | D08 |
| 7 | `pps-booking-service` | Nghiệp vụ | 8084 | Máy 1, 2 | D10 |
| 8 | `pps-rating-service` | Nghiệp vụ | 8085 | Máy 1 hoặc 2 | D08 |
| 9 | `pps-event-notification-service` | Nghiệp vụ | 8086 | Máy 1 hoặc 2 | D08 |
| 10 | `pps-pms-integration-service` | Nghiệp vụ | 8087 | Máy 1 hoặc 2 | D11 |
| 11 | `pps-deploy` | Tuần này: Compose local. Sau: Compose và tag theo môi trường | - | - | PQ-704 |
| 12 | `pms-master` (đã có) | Shared PMS: PP init skeleton, squad khác cùng đóng góp | 9000 | Máy 5 | PMS Shared Rationale, PQ-804 |

Port là đề xuất cho local, ghi vào [[technical-documents/devops/00-index|DevOps registry]] khi dùng. Gateway và Discovery khi deploy nằm trên Máy 4 (máy chung với CP) nhưng **mỗi team một bản riêng**: Gateway riêng theo K76, Eureka riêng theo PQ-803 (người dùng chốt 2026-12-12, để mỗi team tự thiết kế Discovery). Vì vậy cả hai repo là repo riêng của PP. Tên app trong Eureka PP không cần tiền tố `pp-`; Gateway PP định tuyến mọi app trong Eureka của mình.

```mermaid
flowchart LR
    G0["0. Tạo repo,<br/>git flow"] --> F["1. pps-provider-client"]
    G0 --> D["2. discovery"] --> GW["3. gateway"] --> A["4. account"]
    A --> B["5. catalogue, search, booking,<br/>rating, event-notification,<br/>pms-integration"]
    B --> P["6. pms-master<br/>(sau PQ-804)"]
    F & B & P --> DP["7. pps-deploy<br/>Compose local"]
    style G0 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style F fill:#1F618D,stroke:#154360,color:#ffffff
    style D fill:#1F618D,stroke:#154360,color:#ffffff
    style GW fill:#1F618D,stroke:#154360,color:#ffffff
    style A fill:#1F618D,stroke:#154360,color:#ffffff
    style B fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style P fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style DP fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

Discovery và Gateway làm trước để các service sau có chỗ đăng ký và gọi thử ngay.

## 8. Definition of Done cho mỗi repo

- [ ] Tên repo đúng quyết định 6, private, `develop` là nhánh mặc định, đã chặn push thẳng vào `develop` và `main`
- [ ] PR template có mặt
- [ ] Build xanh (`./mvnw verify` hoặc `npm run build`)
- [ ] Service nghiệp vụ: Feign bật, có interceptor token và circuit breaker
- [ ] Frontend: token branding là biến theme light/dark, logo lấy từ `logo-assets/`
- [ ] `docker build` thành công, container chạy bằng user không phải root, healthcheck `healthy`
- [ ] Cấu hình đọc từ biến môi trường, có `.env.example`, `docker history` không lộ secret
- [ ] Có `application-local.yaml`, `application-dev.yaml`, `application-prod.yaml`; `dev`, `prod` không có giá trị mặc định cho host và credential (§6.8)
- [ ] Chạy được trong Compose local của `pps-deploy`: service đăng ký Eureka, gọi được qua Gateway (`/actuator/health`)
- [ ] CI chạy trên PR (để tham khảo, không bắt buộc xanh mới merge)
- [ ] README có lệnh chạy local, port; biến mới đã ghi vào DevOps registry
- [ ] Đã thêm link repo vào AGENTS.md §1 dòng "Repository ứng dụng"

## 9. Cập nhật repo master khi xong

- AGENTS.md §1: dòng "Repository ứng dụng" ghi danh sách repo kèm link.
- Rationale mới cho quyết định stack (bản Boot, Java 21, Maven, OpenFeign, cấu trúc Dockerfile).
- DevOps registry: port và tên biến.
- Dòng PLAN-M2-07 trong [[sandbox/status-tracking|Status Tracking]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-06-git-flow-research/00-index|PLAN-M2-06 Git Flow Research]]
- [[technical-documents/c4/02-container-provider-portal|C4 Container Provider Portal]]
- [[technical-documents/devops/00-index|DevOps registry]]
