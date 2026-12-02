---
id: PLAN-M1-02
design: D08
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D08, Backend Container Diagram]
---
# D08 - Backend Container Diagram - Mục lục

> [!abstract] Phạm vi
> Gộp D03, D05, D06 và D07 thành một sơ đồ C4 Container backend, thể hiện multi-instance và hỗ trợ truy vết luồng tính năng. Bản v2 (2026-11-26) đã đưa edge D07 vào; phần D07 khác team duyệt 2026-11-28 (PQ-61), quota E11 CP đồng ý cùng ngày (K75).
>
> **Requirement:** ARCH-D01, ARCH-D05, ARCH-D06, M1-P02, BE-U01 → BE-U09 · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough\|Backend Container Walkthrough]] | Căn cứ thiết kế, cách đưa D07 vào (v2) và bàn giao cho D10, D11, D14, D15 |

### View chia theo CL-03

Người dùng duyệt ngày 2026-11-30; file ở `technical-documents/c4/`. Các view là bản tham chiếu; sơ đồ nộp vẫn là bản đầy đủ (bỏ PQ-67, 2026-12-02). Xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough#3. Chia view|Walkthrough §3]].

| Sơ đồ | Nội dung |
|---|---|
| [[technical-documents/c4/02-container-view-0-overview.excalidraw\|View 0]] ([SVG](../../../../../technical-documents/c4/02-container-view-0-overview.excalidraw.svg)) | View: tổng quan |
| [[technical-documents/c4/02-container-view-1-identity.excalidraw\|View 1]] ([SVG](../../../../../technical-documents/c4/02-container-view-1-identity.excalidraw.svg)) | View: truy cập và danh tính |
| [[technical-documents/c4/02-container-view-2-catalogue-search.excalidraw\|View 2]] ([SVG](../../../../../technical-documents/c4/02-container-view-2-catalogue-search.excalidraw.svg)) | View: phòng và tìm kiếm |
| [[technical-documents/c4/02-container-view-3-booking-pms.excalidraw\|View 3]] ([SVG](../../../../../technical-documents/c4/02-container-view-3-booking-pms.excalidraw.svg)) | View: booking, thanh toán và PMS |
| [[technical-documents/c4/02-container-view-4-rating-notification.excalidraw\|View 4]] ([SVG](../../../../../technical-documents/c4/02-container-view-4-rating-notification.excalidraw.svg)) | View: đánh giá và thông báo |

## 📥 Đầu vào thiết kế

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D03 | Bảy service nghiệp vụ, API Gateway, Discovery Service x 2 và số instance theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#3. Danh mục service\|D03 §3]] | 📝 D03 v0.4 chờ review S1-06 |
| D05 | 15 PostgreSQL (cylinder theo shard + `global`), 4 Redis, **Elasticsearch là container riêng** nối Search; relay, indexer, applier, `SearchTermParser` (ICU4J) là component ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#2. Kiểm kê kho dữ liệu\|D05 §2]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#12. Tác động tới các design sau\|D05 §12]]) | ✅ Kho và số instance chốt 2026-11-25 (PQ-44, PQ-119) · ✅ giao thức (PQ-48, 2026-11-30) |
| D06 | Một broker dùng chung CP, Kafka nối bảy service PP, group tách shard và mang luồng CP/PMS ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]]) | Plan đã duyệt · 📝 Giao thức chờ PQ-53, PQ-55 và PMS contract (phần nội bộ ✅ PQ-52) |
| D07 | Gateway x 1, `Discovery Service` x 2 có credential, mũi tên Gateway → Token Revocation Store **chỉ đọc**, không thêm Redis cho rate limit ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#12. Tác động tới các design sau\|D07]]) | ✅ E1, E2 chốt 2026-11-25 · ✅ phần còn lại: PQ-61 (2026-11-28), quota K75 · Đã đưa vào D08 v2 ngày 2026-11-26 |

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/02-container-provider-portal|Đặc tả C4 Container backend]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[c4-rules/00-index|C4 Rules]]
