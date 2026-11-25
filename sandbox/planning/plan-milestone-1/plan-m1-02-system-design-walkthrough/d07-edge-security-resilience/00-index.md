---
id: PLAN-M1-02
design: D07
tags: [moc, planning, milestone-1, design-walkthrough, security, pps]
aliases: [PLAN-M1-02 D07, Edge, Security & Resilience]
---
# D07 - Edge, Security & Resilience - Mục lục

> [!abstract] Phạm vi
> API Gateway, Service Discovery có credential, rate limit, circuit breaker cho login, xử lý khi hết instance, JWE và booking failover.
>
> **Requirement:** BE-U04 → BE-U08, PP-LOGIN-*, PP-BOOK-U* · **Đầu ra cuối:** `technical-documents/sdd/`, rationale

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D07.

| # | Note | Nội dung |
|---|---|---|

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D05 | ACL của 4 Redis, hành vi khi Token Revocation Store lỗi, TLS và user Elasticsearch, `503` khi `account_global` chết, token mang `providerId` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#8. Redis và vô hiệu hóa cache\|D05 §8]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9. Sẵn sàng và bền dữ liệu\|§9]]) | 📝 Đề xuất D05, chờ PQ-48 |
| D06 | principal/group, DLT và quota; D07 định lượng và đo ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#8. ACL và phân vùng tin cậy\|D06]]) | 📝 Đề xuất, xem PQ-52/53 |

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13a - Circuit breaker cho lời gọi PayPal (release / refund)|Rationale R13a]] - đầu vào: circuit breaker `paypal` trong Booking Service (fallback queue + idempotency key), theo [[knowledge/w8/04-circuit-breaker/00-index|W8 Circuit Breaker]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
