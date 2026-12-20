---
tags: [moc, design-rationales, architecture, pps]
aliases: [Architecture Design Rationales]
---
# Architecture Design Rationales — Mục lục

> [!abstract] Phạm vi
> Các rationale về định hướng kiến trúc tổng thể của Provider Portal (cấp độ mục tiêu, kiểu kiến trúc backend/frontend, deployment).

**Điều hướng:** ⬆ [[design-rationales/00-index|Design Rationales]]

## 📚 Danh sách

| # | Tài liệu | Nội dung |
|---|---|---|
| 01 | [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale\|Ultimo Target Tier Rationale]] | Quyết định luôn nhắm cấp Ultimo cho mọi mảng, kèm trade-off và rủi ro |
| 02 | [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale\|System Context and Service Decomposition Rationale]] | Đề xuất D02 + D03: hệ thống ngoài, 7 microservice, escrow trong Booking (chưa duyệt) |
| 03 | [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|Data Model per Service Rationale]] | D04: crow's foot + stub, `ENUM(...)`, soft delete, object key, outbox, directory shard (chưa duyệt); R11 bộ đếm login sai bằng Redis (người dùng chốt 2026-11-24) |
| 04 | [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Physical Shard and Booking Standby Rationale]] | PQ-22, PQ-27, sửa ở PQ-44: 3 instance PostgreSQL mỗi service có shard (tổng 15) ở Máy 6, không standby (chốt 2026-11-25) |
| 05 | [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Deployment Hosting Rationale]] | Hosting và phân bổ máy M2: **Oracle Cloud**, 10 VM ARM trên 3 tài khoản, một môi trường main, một tài khoản Pay-As-You-Go không đóng tiền, quy tắc release (H8 → H11, 2026-12-13/14); phương án A GCP (2026-11-25) giữ làm lịch sử; Compose trước k3s |
| 06 | [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Data Storage Strategy Rationale]] | D05: bố trí 15 PostgreSQL (chốt), Elasticsearch cho `ANY`, cache theo phiên bản city, giao thức ghi nhiều instance (✅ PQ-48), ngân sách CPU Máy 6 và ngưỡng ES → B1 (✅ PQ-62, số ước tính); team duyệt 2026-11-30 |
| 07 | [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale\|Edge, Security & Resilience Rationale]] | D07: fail-closed khi Redis thu hồi lỗi và nơi giữ token (chốt 2026-11-25); JWE có chữ ký, breaker theo instance, Eureka, rate limit (team duyệt 2026-11-28, PQ-61); quota và mã `503` của PP-API-01 CP đồng ý 2026-11-28 (K74, K75) |
| 08 | [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale\|Booking Service Component Rationale]] | D10: 18 component theo L1, sơ đồ gọn, giữ PP-MONEY-M03, API frontend PQ-60 (Tran Nhat Minh chốt 2026-11-26); phần lấy từ D05, D06, D07 vẫn đề xuất |
| 09 | [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Observability Rationale (GCP → Oracle)]] | Phần GCP (Cloud Monitoring, Cloud Logging, Ops Agent, chốt 2026-11-27) giữ làm lịch sử; trên Oracle đề xuất dùng giám sát có sẵn: OCI Monitoring, custom metrics, Alarms, Logging, chờ PQ-124 (2026-12-14) |
| 10 | [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale\|Feature Flow Traces Rationale]] | D14: sáu sequence với S1 là luồng chính, quy ước vẽ Q0 → Q5, trade-off và nguồn của từng khác biệt với spec |
| 11 | [[design-rationales/architecture-design-rationales/11-deployment-view-rationale\|Deployment View Rationale]] | D15: backup R2 private, `lc_ctype`, tên biến kho, TLS mọi chặng (Tran Dinh Hai chốt 2026-11-26); V4 giám sát theo Rationale 09 GCP (Tran Dinh Hai chốt 2026-11-28); V6 → V12 phân bổ có circuit breaker, Edge Proxy, Cloud NAT, Compose, GHCR, chỉ giữ backup ngoài GCP khi mất Máy 6, k3s (team duyệt 2026-11-28, PQ-63); phần trên Máy 4, 5 dùng chung CP đồng ý 2026-11-28 (K76 → K80) |
| 12 | [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale\|PMS Integration Component Rationale]] | D11: 18 component theo L1 (D11-10), sơ đồ gọn, họ topic `pms.*` trên sơ đồ (Tran Nhat Minh chốt 2026-11-26); Relay Service gửi thẳng lên Kafka và mũi tên lấy từ state machine là đề xuất của plan; giao thức với Shared PMS chờ PQ-42 |
| 13 | [[design-rationales/architecture-design-rationales/13-quality-attribute-justification-rationale\|Quality Attribute Justification Rationale]] | D17: dạng một điểm, ràng buộc nguồn, quy tắc chọn 24 điểm, Máy 6 ở hai hạn chế (Tran Nhat Minh chốt 2026-11-29); nội dung chờ review |
| 15 | [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale\|Catalogue Component Rationale]] | D20: đề xuất Catalogue làm backend component diagram thứ hai theo Forum D07 (2026-12-01); Tran Nhat Minh duyệt 2026-12-02 |
| 16 | [[design-rationales/architecture-design-rationales/16-git-flow-and-environment-promotion-rationale\|Git Flow & Environment Promotion Rationale]] | Git flow `develop` → `main` (team chốt 2026-12-09); phần còn lại người dùng duyệt 2026-12-12, chỉ SA merge lên `main` |

## 🔗 Liên kết kiến thức
- [[AGENTS|Project Rules]]
- [[sandbox/handoffs/handoffs-milestone-1/00-index|Milestone 1 Handoffs]]
