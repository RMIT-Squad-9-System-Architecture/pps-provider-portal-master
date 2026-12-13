---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, spring-boot]
aliases: [Initializr Common]
created: 2026-12-12
updated: 2026-12-12
---
# ☕ Initializr: phần chung (§4.1)

> [!abstract] Tóm tắt
> Các ô Spring Initializr giống nhau cho cả 9 repo: Maven, Java 21, Boot 4.2.0 (PQ-805), group `com.roomscanner`, package `com.roomscanner.pps.<domain>` (PQ-801).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/00-index|Task 2 Backend]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 4.1. Phần chung cho mọi repo

| Ô | Giá trị |
|---|---|
| Project | **Maven** |
| Language | **Java** |
| Spring Boot | Bản ổn định (không SNAPSHOT) mới nhất mà **Eureka, Gateway, OpenFeign, Resilience4J không bị xám** khi thêm dependency. Thử 4.2.0, nếu xám thì lùi 4.1.x rồi 4.0.x. **Mọi repo dùng cùng một bản** (PQ-805 ✅) |
| Group | `com.roomscanner` (PQ-801 ✅) |
| Artifact | Tên repo bỏ tiền tố `pps-`, ví dụ `account-service` |
| Name | Giống Artifact |
| Description | Một dòng mô tả trách nhiệm service lấy từ D08 |
| Package name | **Sửa tay** thành `com.roomscanner.pps.<domain>` (Initializr tự bỏ dấu gạch, sẽ ra `accountservice`) |
| Packaging | **Jar** |
| Configuration | **YAML** |
| Java | **21** (LTS) |

Cách làm: bấm GENERATE, giải nén **nội dung** zip (không lấy thư mục bọc ngoài) vào thư mục repo đã clone, rồi chạy `./mvnw verify`.
