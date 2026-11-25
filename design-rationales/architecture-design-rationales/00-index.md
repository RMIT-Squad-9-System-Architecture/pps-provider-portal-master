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
| 04 | [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Physical Shard and Booking Standby Rationale]] | PQ-22, PQ-27: 2 instance PostgreSQL mỗi service có shard, standby Booking promote thủ công (chốt 2026-11-25) |
| 05 | [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Deployment Hosting Rationale]] | Hosting và phân bổ máy M2: 10 VM trên 3 tài khoản GCP (phương án A, **chốt 2026-11-25**), Compose trước k3s |

## 🔗 Liên kết kiến thức
- [[AGENTS|Project Rules]]
- [[sandbox/handoffs/handoffs-milestone-1/00-index|Milestone 1 Handoffs]]
