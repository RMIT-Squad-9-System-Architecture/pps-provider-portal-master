---
id: PLAN-M1-02
design: D11
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D11, BE Component 2 - PMS Integration, D11 PMS Integration Component]
---
# D11 - BE Component 2 - PMS Integration - Mục lục

> [!abstract] Phạm vi
> **Từ 2026-12-02 D11 là thiết kế tham chiếu, không còn nộp làm backend component diagram thứ hai của ARCH-D02: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/00-index|D20]] (Catalogue) thay theo Forum D07 và D10 (người dùng duyệt). Thiết kế D11 vẫn đúng và vẫn là đầu vào của D14.**
>
> Component diagram của **PMS Integration Service** (PQ-15): gói PMS 200 USD/năm, publish và gỡ phòng lên Shared PMS, nhận quote/create/cancel từ PMS rồi chuyển cho Booking, gửi outcome, nhận rating đối tác. Trong PP: Catalogue (listing qua Kafka), Booking (ba cặp `pp.pms.*`); hệ sinh thái đối tác: Shared PMS; ngoài: PayPal.
>
> **Requirement:** ARCH-D02, ARCH-D04, ARCH-D05, PP-PMS-S01, PP-PMS-S02, BE-U09, INT-U01 → INT-U03 · **Đầu ra cuối:** `technical-documents/c4/` với số file `05` (AGENTS §6.9)
>
> Dữ liệu phòng gửi PMS lấy từ listing của Catalogue (PP-ROOM-*, A05, A06, G07); D11 chỉ chuyển tiếp, không sở hữu các ID này. Search phòng chia sẻ chạy trong PMS (module CP9 Listing Search, PM3), không qua Search của PP. Tên folder giữ `room-catalogue-pms` từ trước PQ-15 để không làm gãy link.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|PMS Integration Walkthrough]] | Chín mục: mua gói, publish, quote, create, cancel và outcome, rating, hết hạn, khi hỏng, độ phủ |
| 05 | [[technical-documents/c4/05-component-pms-integration-service.excalidraw\|Sơ đồ đầy đủ]] ([SVG](../../../../../technical-documents/c4/05-component-pms-integration-service.excalidraw.svg)) | Đủ mọi component và quan hệ. Bản tham chiếu, không nộp; file ở `technical-documents/c4/` |
| 05-0 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/05-pms-integration-view-0-overview.excalidraw\|View 0 - Tổng quan]] ([SVG](05-pms-integration-view-0-overview.excalidraw.svg)) | đường chính của ba phần. Duyệt 2026-11-30, bản chính ở `technical-documents/c4/` |
| 05-1 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/05-pms-integration-view-1-plan.excalidraw\|View 1 - Gói PMS]] ([SVG](05-pms-integration-view-1-plan.excalidraw.svg)) | mua gói, hết hạn, thanh toán PayPal. Duyệt 2026-11-30, bản chính ở `technical-documents/c4/` |
| 05-2 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/05-pms-integration-view-2-publication.excalidraw\|View 2 - Publish phòng]] ([SVG](05-pms-integration-view-2-publication.excalidraw.svg)) | listing, publish, rút phòng, rating đối tác. Duyệt 2026-11-30, bản chính ở `technical-documents/c4/` |
| 05-3 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/05-pms-integration-view-3-relay.excalidraw\|View 3 - Chuyển tiếp booking đối tác]] ([SVG](05-pms-integration-view-3-relay.excalidraw.svg)) | request PMS, reply Booking, gửi lại và đối soát. Duyệt 2026-11-30, bản chính ở `technical-documents/c4/` |

Kết quả D11 v1 (2026-11-26): [[technical-documents/c4/05-component-pms-integration-service|C4 L3 - PMS Integration Service]] (18 component theo L1 từ D11-10), [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|rationale 12]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/00-index|HO-M1-09]]. Chờ review team; PQ-64 đóng theo D18-7, PQ-65 theo D18-2. Ngày 2026-11-29 cập nhật theo PQ-55 và D18-2.

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| PQ-15, PQ-35 | D11 là component **PMS Integration**; D14 chỉ vẽ luồng | ✅ Chốt |
| Forum D02 §1b | PP phải publish phòng tạo trên platform lên PMS; cả 4 team kết nối PMS ([[assignment-requirements/forum-qna/discussion-02/03-interpretation\|Forum D02]]) | ✅ Requirement |
| Forum D03 Q1 | "premium membership" của PP-PMS-S02 là gói PMS của provider ([[assignment-requirements/forum-qna/discussion-03/03-interpretation\|Forum D03]]) | ✅ Nhóm chốt 2026-11-25 · ⏳ chờ giảng viên |
| PQ-13, PQ-43 | Booking từ squad đối tác là `OWNER_COLLECTED` (contract PMS phần 4 (bản 18/12), thay `PARTNER_COLLECTED`), không escrow; `pms_forwarded_booking` có `total_amount`, `currency` | ✅ Chốt |
| PQ-31 → PQ-34, PQ-36 | PM1 → PM12: module PMS, topic `pms.<domain>.<action>`, chờ 3 s gửi lại 1 lần, dữ liệu phòng tĩnh, khách tối thiểu, rating CP trả PMS trực tiếp, PP tự thu phí gói, kiểm `valid_to` mỗi thao tác + job mỗi phút, hết hạn chỉ chặn booking mới, `cityCode` ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale#2. Quyết định đề xuất\|Rationale PMS §2]]) | 🟡 PP chốt đề xuất, chờ CP + Squad 10 (PQ-42) |
| D04 | Năm bảng `pms_subscription`, `pms_subscription_payment`, `shared_room_publication`, `pms_forwarded_booking`, `partner_rating_snapshot` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide\|Field guide 05]]) | 🟡 ERD v0.2.1 trên `main` (PR #102, #103); cột đề xuất vẽ thêm sau khi duyệt (PQ-46, PQ-54) |
| State machine | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-14 PMS subscription\|SM-14]] gói, [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-15 PMS subscription payment\|SM-15]] thanh toán gói, [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-16 Shared room publication\|SM-16]] publish phòng, [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-17 PMS forwarded booking\|SM-17]] booking chuyển tới | 📝 Đề xuất (HO-M1-03) |
| D05 | PMS Integration một PostgreSQL không shard; `bookingId = UUIDv5(pmsBookingId)` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại\|D05 §5.3]]) | ✅ Kho chốt · ✅ UUIDv5 (PQ-48) |
| D06 | Topic `pms.*`, group phía PP, ba cặp quote/create/cancel, listing/outcome, mock Squad 10 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất\|D06 §7]]) | ✅ Đã duyệt (PQ-52), PQ-55 |
| D07 | Readiness không gồm DB, `503` do phụ thuộc không tính vào breaker ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#7. Login và circuit breaker\|D07]]) | ✅ Duyệt 2026-11-28 (PQ-61) |
| D08 | Box PMS Integration Service (1 instance), DB `pms_integration`, Gateway route gói PMS, Discovery, Kafka, PayPal thu phí gói ([[technical-documents/c4/02-container-provider-portal#2. Truy vết qua các container\|D08 §2]]) | 🟡 Vào `main` qua PR #88, chờ review |
| D10 | Booking Request Listener nhận ba cặp `pp.pms.*`, booking `OWNER_COLLECTED` không escrow, `pp.booking.status-changed` từ Outbox Relay & Applier ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#5. Ba cặp request/response với PMS Integration\|D10 §5]]) | 🟡 Vào `main` qua PR #88, chờ review; tên component cố định ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/00-index\|HO-M1-07]] |

Câu hỏi còn mở của D11 (PQ-41 chiều thu tiền của CP, PQ-42 gửi đề xuất PMS, PQ-52 giao thức Kafka D06 (✅ 2026-11-30), PQ-53 quota Kafka (✅ 2026-12-03), PQ-55 kết quả chưa biết (CP đồng ý, chờ Squad 10)) ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]]. Schema `pms.*` chốt ở D18 / S1-16; tới lúc đó giao thức với partner ghi **PP đề xuất** (AGENTS §6.6). PQ-64 (nguồn dữ liệu phòng khi gói kích hoạt) đóng theo D18-7 ngày 2026-11-29; phần chữ và hình C4 05 sửa ngày 2026-11-30, chờ review.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]] - đầu vào: phần PMS (publish phòng, booking forward, PMS Integration Service) (P7 đã chốt ở PQ-35: vẽ trong D11)
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[design-rationales/integration-design-rationales/03-messaging-integration-rationale|Messaging & Integration Rationale (D06)]]
- [[technical-documents/c4/02-container-provider-portal|D08 Backend Container]]
- [[technical-documents/c4/04-component-booking-service|D10 Booking Service Component]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[assignment-requirements/forum-qna/discussion-03/03-interpretation|Forum D03 Interpretation]]
- [[c4-rules/00-index|C4 Rules]]
