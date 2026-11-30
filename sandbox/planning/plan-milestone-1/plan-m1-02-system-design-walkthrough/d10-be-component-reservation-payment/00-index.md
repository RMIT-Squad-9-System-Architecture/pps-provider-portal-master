---
id: PLAN-M1-02
design: D10
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D10, BE Component 1 - Reservation & Payment-Escrow]
---
# D10 - BE Component 1 - Reservation & Payment-Escrow - Mục lục

> [!abstract] Phạm vi
> Component diagram của service Reservation và Payment/Escrow: component nội bộ, đường đi tới Customer Portal và payment gateway.
>
> **Requirement:** ARCH-D02, ARCH-D04, ARCH-D05, PP-BOOK-*, PP-MONEY-* · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|Booking Service Walkthrough]] | Tám luồng: tạo, báo giá, duyệt và release escrow, hủy và hoàn tiền, ba cặp PMS, failover, khi hỏng, độ phủ requirement |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/04-component-booking-service.excalidraw\|Sơ đồ đầy đủ]] ([SVG](04-component-booking-service.excalidraw.svg)) | Đủ mọi component và quan hệ. Bản tham chiếu, không nộp; chuyển từ `technical-documents/c4/` ngày 2026-11-30 |
| 04-0 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/04-booking-service-view-0-overview.excalidraw\|View 0 - Tổng quan]] ([SVG](04-booking-service-view-0-overview.excalidraw.svg)) | đường chính của ba phần. Duyệt 2026-11-30, bản chính ở `technical-documents/c4/` |
| 04-1 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/04-booking-service-view-1-lifecycle.excalidraw\|View 1 - Vòng đời booking]] ([SVG](04-booking-service-view-1-lifecycle.excalidraw.svg)) | REST, đối tác, Kafka request, ba repository. Duyệt 2026-11-30, bản chính ở `technical-documents/c4/` |
| 04-2 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/04-booking-service-view-2-escrow.excalidraw\|View 2 - Escrow và thanh toán]] ([SVG](04-booking-service-view-2-escrow.excalidraw.svg)) | giữ, release, hoàn tiền qua PayPal. Duyệt 2026-11-30, bản chính ở `technical-documents/c4/` |
| 04-3 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/04-booking-service-view-3-sync.excalidraw\|View 3 - Đồng bộ bản sao và outbox]] ([SVG](04-booking-service-view-3-sync.excalidraw.svg)) | replica event, outbox relay, room directory. Duyệt 2026-11-30, bản chính ở `technical-documents/c4/` |

Đầu ra chính thức: [[technical-documents/c4/04-component-booking-service|C4 L3 - Booking Service]] (sơ đồ, element, spec, design discussion) · [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale 08]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/00-index|HO-M1-07]].

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D05 | Repository theo shard, ghi `booking_directory` trước, `request_response`, relay và reconciler ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại\|D05 §5.3]]) | 📝 Đề xuất D05, chờ PQ-48 |
| D06 | Booking business key, request_response, late response và failover ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency\|D06]]) | 📝 Đề xuất, xem PQ-52/53 |
| D07 | Readiness không gồm DB, timeout SQL 1 s, duyệt / hủy lặp lại an toàn, `504 OUTCOME_UNKNOWN` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover\|D07]]) | ✅ Duyệt 2026-11-28 (PQ-61) |
| D12 | API REST cho PP FE: đường dẫn, `allowedActions`, `If-Match`, `unavailableCountries`, mã `409` - **D10 xác nhận hoặc sửa** ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#5. API đề xuất cho frontend\|D12]]) | ✅ Tran Nhat Minh xác nhận ở D10, 2026-11-26 (PQ-60) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[c4-rules/00-index|C4 Rules]]
