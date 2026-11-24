---
id: PLAN-M1-02
design: D05
tags: [moc, planning, milestone-1, design-walkthrough, data-storage, pps]
aliases: [PLAN-M1-02 D05, Data Storage Strategy]
---
# D05 - Data Storage Strategy - Mục lục

> [!abstract] Phạm vi
> Chọn DB engine mỗi service, cách shard Primary Resource, full-text search trên shard và Redis cache kèm invalidation.
>
> **Requirement:** BE-U03, BE-M07, BE-M08, PP-SEARCH-*, PP-BOOK-* · **Đầu ra cuối:** `technical-documents/sdd/`, rationale

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D05.

| # | Note | Nội dung |
|---|---|---|

## 📥 Đầu vào đã chốt

| PQ | Nội dung | Trạng thái |
|---|---|---|
| PQ-22 | 2 instance PostgreSQL mỗi service có shard ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale PS1]]) | ✅ Chốt 2026-11-25 |
| PQ-27 | Standby bất đồng bộ cho Booking, promote thủ công ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale PS2]]); **xác nhận Máy 1 và 2 cùng mạng** | ✅ Chốt 2026-11-25 |
| PQ-43 | `room_directory_replica` ở Booking; cột thanh toán cho `NULL` khi `PARTNER_COLLECTED` ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|Rationale R15]]) | ✅ Chốt 2026-11-25 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained|Sharding Strategy Explained]] - giải thích sharding hiện tại + điểm mở O1 → O6 cần chốt ở D05
- [[design-rationales/geography-design-rationales/03-administrative-division-model#5. Quy tắc chọn shard|Geo Model §5]] - đầu vào S1-02: 2 shard `vn`, `th`; account shard qua `country_shard_map`
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
