---
id: PLAN-M1-02
design: D08
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D08, Backend Container Diagram]
---
# D08 - Backend Container Diagram - Mục lục

> [!abstract] Phạm vi
> Gộp D03 → D07 thành đúng một backend container diagram, thể hiện multi-instance và trace được luồng tính năng.
>
> **Requirement:** ARCH-D01, ARCH-D05, ARCH-D06, M1-P02, BE-U01 → BE-U09 · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D08.

| # | Note | Nội dung |
|---|---|---|

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D05 | 15 PostgreSQL (cylinder theo shard + `global`), 4 Redis, **Elasticsearch là container riêng** nối Search; relay, indexer, applier, `SearchTermParser` (ICU4J) là component ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#2. Kiểm kê kho dữ liệu\|D05 §2]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#12. Tác động tới các design sau\|D05 §12]]) | ✅ Kho và số instance chốt 2026-11-25 (PQ-44, PQ-119) · 📝 giao thức chờ PQ-48 |
| D06 | một broker, bảy service, group tách shard và đường CP/PMS ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#3. Topic và group PP\|D06]]) | 📝 Đề xuất, xem PQ-52 |
| D07 | Gateway x 1, `Discovery Service` x 2 có credential, mũi tên Gateway → Token Revocation Store **chỉ đọc**, không thêm Redis cho rate limit ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#12. Tác động tới các design sau\|D07]]) | ✅ E1, E2 chốt 2026-11-25 · 📝 phần còn lại chờ PQ-61 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[c4-rules/00-index|C4 Rules]]
