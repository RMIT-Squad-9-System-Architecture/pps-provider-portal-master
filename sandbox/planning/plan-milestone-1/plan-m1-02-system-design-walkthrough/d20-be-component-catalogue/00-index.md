---
id: PLAN-M1-02
design: D20
tags: [moc, planning, milestone-1, design-walkthrough, c4, catalogue, pps]
aliases: [PLAN-M1-02 D20, D20 Catalogue Component, BE Component Catalogue]
---
# D20 - BE Component - Catalogue Service - Mục lục

> [!abstract] Phạm vi
> Component diagram của **Catalogue Service**: chi nhánh, listing phòng và tiện nghi, archive phòng, ảnh phòng, gói giảm giá, danh sách thành phố. Đây là **đề xuất** làm backend component diagram thứ hai của ARCH-D02 thay cho [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index|D11]], vì [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]] yêu cầu giao tiếp trực tiếp với Customer Portal. Chưa review, chưa được team duyệt.
>
> **Requirement:** ARCH-D02, PP-ROOM-S01 → S06, PP-ROOM-M01, PP-DISCOUNT-S01, S02, PP-API-01, BE-U02, BE-U03 · **Đầu ra cuối:** `technical-documents/c4/` với số file `10`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough\|Catalogue Walkthrough]] | Chín mục: thành phố, chi nhánh, phòng, ảnh, archive, giảm giá, đồng bộ qua Kafka, khi hỏng, độ phủ |
| 10 | [[technical-documents/c4/10-component-catalogue-service\|C4 L3 - Catalogue Service]] | Đặc tả: ARCH-D02, element, quan hệ, spec, 7 mục thảo luận, checklist |
| 10 | [[technical-documents/c4/10-component-catalogue-service.excalidraw\|Sơ đồ đầy đủ]] ([SVG](../../../../../technical-documents/c4/10-component-catalogue-service.excalidraw.svg)) | 22 component. Bản tham chiếu |
| 10-0 | [[technical-documents/c4/10-catalogue-service-view-0-overview.excalidraw\|View 0 - Tổng quan]] ([SVG](../../../../../technical-documents/c4/10-catalogue-service-view-0-overview.excalidraw.svg)) | Ba luồng chính, thấy cả CP và R2 |
| 10-1 | [[technical-documents/c4/10-catalogue-service-view-1-places.excalidraw\|View 1 - Thành phố và chi nhánh]] ([SVG](../../../../../technical-documents/c4/10-catalogue-service-view-1-places.excalidraw.svg)) | Đường từ Customer Portal |
| 10-2 | [[technical-documents/c4/10-catalogue-service-view-2-rooms.excalidraw\|View 2 - Phòng và giảm giá]] ([SVG](../../../../../technical-documents/c4/10-catalogue-service-view-2-rooms.excalidraw.svg)) | Phòng, tồn kho, giảm giá, job nền |
| 10-3 | [[technical-documents/c4/10-catalogue-service-view-3-images.excalidraw\|View 3 - Ảnh phòng]] ([SVG](../../../../../technical-documents/c4/10-catalogue-service-view-3-images.excalidraw.svg)) | Đường tới Cloudflare R2 |

Lý do chọn Catalogue: [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]].

## 📥 Đầu vào

| Nguồn | Nội dung dùng | Trạng thái |
|---|---|---|
| ARCH-D02, Forum D07 | Đúng hai backend component diagram; ở Ultimo phải giao tiếp trực tiếp với partner và hệ thống ngoài; storage ngoài on-premise là hệ thống ngoài | ✅ Requirement |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03]] | Trách nhiệm của Catalogue, một instance, ba database, bucket `pp-room-images` | ✅ |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide\|D04 field guide Catalogue]] | Bảng `branch`, `room_listing`, `room_image`, `room_amenity`, `archived_room_listing`, `discount_package`, `city`, `country`, `room_directory` | ✅ ERD v0.2.1 |
| [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package\|SM-06]] | Vòng đời chi nhánh, phòng, ảnh, gói giảm giá | 📝 theo HO-M1-03; R16 đã chốt |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] | Thứ tự ghi global và shard, outbox, topic và group | ✅ kho · 📝 giao thức (PQ-48, PQ-52) |
| [[technical-documents/sdd/01-edge-security-resilience\|SDD Edge]] | Route, timeout, rate limit, `X-Gateway-Auth` | ✅ PQ-61 |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough\|D19]] | Luồng upload ảnh phòng | 📝 đề xuất chờ PQ-68 |

Hai điểm còn mở của D20, **chưa ghi vào [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]]**: lời gọi của Customer Portal qua API Gateway có được tính là trực tiếp không; và việc Catalogue thay PMS Integration (PQ-15).

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/10-component-catalogue-service|C4 L3 - Catalogue Service]]
- [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]]
- [[technical-documents/c4/02-container-provider-portal|D08 Backend Container]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index|D11 PMS Integration]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[c4-rules/00-index|C4 Rules]]
