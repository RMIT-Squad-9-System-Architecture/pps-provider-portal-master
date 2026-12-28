---
id: PLAN-M1-02
design: D05
tags: [moc, planning, milestone-1, design-walkthrough, data-storage, pps]
aliases: [PLAN-M1-02 D05, Data Storage Strategy]
---
# D05 - Data Storage Strategy - Mục lục

> [!abstract] Phạm vi
> Chọn DB engine mỗi service, cách shard Primary Resource, full-text search trên shard và Redis cache kèm invalidation. Trạng thái: ✅ walkthrough và rationale ở `main` (PR #84, PR #85); team PP duyệt giao thức (PQ-48) và CPU, ngưỡng (PQ-62) ngày 2026-11-30; SDD làm sau (PQ-49).
>
> **Requirement:** BE-U03, BE-M07, BE-M08, PP-SEARCH-*, PP-BOOK-* · **Đầu ra cuối:** `technical-documents/sdd/`, rationale

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Hình Excalidraw D03 và ERD v0.2 chưa vẽ lại theo D05; chỗ khác thì D05 thắng.

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|Data Storage Strategy Walkthrough]] | 15 PostgreSQL, 4 Redis, Elasticsearch; shard và định tuyến; ghi qua nhiều instance; tìm kiếm `ALL` / `ANY`, tên chữ Latin và Thái; cache theo phiên bản; sẵn sàng; độ phủ. Ngân sách RAM, CPU Máy 6 (§3) và ngưỡng chuyển ES → B1 (§7.8, §9.5). Bố trí đã chốt; giao thức (PQ-48), CPU và ngưỡng (PQ-62) team PP duyệt 2026-11-30, số đo ở GĐ2 |

## 📥 Đầu vào đã chốt

| PQ | Nội dung | Trạng thái |
|---|---|---|
| PQ-22 | 3 instance PostgreSQL mỗi service có shard (`vn`, `th`, `global`), tổng 15 ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale PS1]]) | ✅ Chốt 2026-11-25, sửa ở PQ-44 cùng ngày |
| PQ-27 | Không hot standby; volume + WAL + backup ngoài Máy 6 ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale PS2]]) | ✅ Chốt 2026-11-25, sửa ở PQ-44 cùng ngày |
| PQ-119 (PLAN-M2-01) | Mọi DB, Redis, Elasticsearch ở Máy 6 (phương án (d)) | ✅ Chốt 2026-11-25 |
| PQ-23, PQ-24, PQ-26 | Định tuyến `roomId`, danh sách booking lễ tân (fan-out 2 shard), đọc lại directory một lần khi cache sai ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Đã chốt]]) | ✅ Chốt 2026-11-24 |
| PQ-51 | Tên provider, branch, phòng bằng chữ Latin hoặc Thái; `q` tiếng Thái tách bằng ICU4J trong Search Service ([[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06 Q3]]) | ✅ Chốt 2026-11-25; cách khớp duyệt 2026-11-30 (PQ-48) |
| PQ-43 | `room_directory_replica` ở Booking; cột thanh toán cho `NULL` khi `OWNER_COLLECTED` (tên cũ `PARTNER_COLLECTED`) ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|Rationale R15]]) | ✅ Chốt 2026-11-25 |
| PQ-48 | Giao thức G1 → G11 ([[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]] §3) | ✅ Team PP duyệt 2026-11-30 |
| PQ-62 | Ngân sách CPU Máy 6, ngưỡng ES → B1 (G12), ngưỡng vận hành | ✅ Team PP duyệt 2026-11-30; số ước tính, đo ở GĐ2 |

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Data Storage Strategy Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained|Sharding Strategy Explained]] - giải thích sharding; điểm mở O1 → O6 đã có lời giải ở walkthrough D05
- [[design-rationales/geography-design-rationales/03-administrative-division-model#5. Quy tắc chọn shard|Geo Model §5]] - đầu vào S1-02: 2 shard `vn`, `th`; account shard qua `country_shard_map`
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
