---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, spring-boot, openfeign]
aliases: [Dependencies and Feign]
created: 2026-12-12
updated: 2026-12-12
---
# ☕ Dependency và OpenFeign (§4.2, §4.3)

> [!abstract] Tóm tắt
> Bộ dependency nền của 7 service nghiệp vụ, cách cấu hình OpenFeign khi init, và phần thêm hoặc khác của từng repo (Discovery, Gateway không dùng bộ nền).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-backend-init/00-index|Task 2 Backend]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 4.2. Dependency nền cho 7 service nghiệp vụ

Spring Web · Validation · Spring Boot Actuator · Eureka Discovery Client · **OpenFeign** · Spring for Apache Kafka · Spring Data JPA · PostgreSQL Driver · Flyway Migration · Spring Security · Resilience4J · Lombok · Testcontainers

Spring Security có mặt ở mọi service vì gateway và từng service đều kiểm token (K32).

**OpenFeign khi init** (người dùng yêu cầu 2026-12-12):

| Việc | Cách làm |
|---|---|
| Bật Feign | `@EnableFeignClients` trên lớp main |
| Gọi service nội bộ | `@FeignClient(name = "account-service")`, tên trùng `spring.application.name`; Feign tìm instance qua Eureka bằng Spring Cloud LoadBalancer (có sẵn trong Eureka Client) |
| Circuit breaker | `spring.cloud.openfeign.circuitbreaker.enabled: true`, cấu hình Resilience4j theo đích, có `fallback` hoặc `fallbackFactory` (D07) |
| Timeout | `spring.cloud.openfeign.client.config.default.connect-timeout` và `read-timeout` đặt rõ, không để mặc định |
| Truyền token | `RequestInterceptor` chuyển header `Authorization` sang request đi, để service đích tự kiểm token (K32) |
| Vị trí code | Package `client/` trong mỗi service, cạnh `controller`, `service`, `domain`, `repository` |
| Đích ngoài | PayPal Sandbox (Booking) có thể dùng `@FeignClient(url = "${PAYPAL_BASE_URL}")` thay `RestClient` |
| Phạm vi | Feign chỉ cho gọi đồng bộ REST giữa service PP. Luồng với CP, PMS và giữa service theo D06 vẫn qua Kafka (Forum D12b). **Gateway không dùng Feign** (Gateway là reactive) |

Đợt init chỉ tạo cấu hình chung và interceptor; chưa viết client cụ thể khi chưa có endpoint.

## 4.3. Dependency riêng từng repo

| Repo | Package name | Thêm hoặc khác phần nền | Kho dữ liệu (D08) |
|---|---|---|---|
| discovery-service | `com.roomscanner.pps.discovery` | **Không dùng phần nền.** Chỉ Eureka Server, Spring Security (credential theo service, BE-U06), Actuator | - |
| gateway-service | `com.roomscanner.pps.gateway` | **Không dùng phần nền.** Reactive Gateway, Eureka Discovery Client, Resilience4J, Spring Data Reactive Redis (rate limit, đọc `revoked:*`), Spring Security, Actuator | Đọc Token Revocation Store |
| account-service | `com.roomscanner.pps.account` | Spring Data Redis, OAuth2 Client (Google), Java Mail Sender. Thêm tay `com.nimbusds:nimbus-jose-jwt` cho JWE (ghim 10.3: Boot 4 không quản lý version này) | `account_vn`, `account_th`, `account_global`, Account Routing Cache, Token Revocation Store |
| catalogue-service | `com.roomscanner.pps.catalogue` | Thêm tay `software.amazon.awssdk:s3` cho R2 (version qua BOM `software.amazon.awssdk:bom` 2.46.7) | `catalogue_vn`, `catalogue_th`, `catalogue_global` |
| search-service | `com.roomscanner.pps.search` | Spring Data Elasticsearch, Spring Data Redis | `search_vn`, `search_th`, `search_global`, Search Cache, Elasticsearch |
| booking-service | `com.roomscanner.pps.booking` | Spring Data Redis. PayPal Sandbox gọi bằng Feign client có `url` | `booking_vn`, `booking_th`, `booking_global`, Booking Routing Cache |
| rating-service | `com.roomscanner.pps.rating` | Phần nền | `rating` |
| event-notification-service | `com.roomscanner.pps.eventnotification` | Quartz Scheduler, Java Mail Sender | `event_notification` |
| pms-integration-service | `com.roomscanner.pps.pmsintegration` | Phần nền | `pms_integration` |
| pms-master (skeleton) | `com.roomscanner.pms` | 🔴 **Chưa init, chờ PQ-804.** Bản tạm nếu structure không đổi gì: skeleton tối thiểu Spring Web, Validation, Actuator, Lombok, Testcontainers. JPA, Kafka, Security, Spring Modulith **thêm sau** theo structure chốt ở Sprint Planning (PQ-804). **Không Eureka, không Feign** (PMS là hệ thống ngoài) | Chốt cùng kiến trúc |

Service có shard VN, TH, global cần cấu hình nhiều datasource. Phần đó làm ở task tính năng, không làm trong đợt khởi tạo.
