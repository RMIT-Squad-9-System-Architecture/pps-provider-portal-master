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

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained|Sharding Strategy Explained]] - giải thích sharding hiện tại + điểm mở O1 → O6 cần chốt ở D05
- [[design-rationales/geography-design-rationales/03-administrative-division-model#5. Quy tắc chọn shard|Geo Model §5]] - đầu vào S1-02: 2 shard `vn`, `th`; account shard qua `country_shard_map`
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
