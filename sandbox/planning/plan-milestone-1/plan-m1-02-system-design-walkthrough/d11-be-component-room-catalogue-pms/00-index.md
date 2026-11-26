---
id: PLAN-M1-02
design: D11
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D11, BE Component 2 - PMS Integration, BE Component 2 - Room Catalogue & PMS Publish]
---
# D11 - BE Component 2 - PMS Integration - Mục lục

> [!abstract] Phạm vi
> Component diagram của **PMS Integration Service** (PQ-15): gói PMS, publish/gỡ phòng, nhận booking từ PMS, rating đối tác. Nội bộ: Catalogue, Booking; hệ sinh thái đối tác: Shared PMS; ngoài: PayPal.
>
> **Requirement:** ARCH-D02, ARCH-D04, ARCH-D05, PP-ROOM-*, PP-SEARCH-*, PP-PMS-*, BE-U09 · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D11.

| # | Note | Nội dung |
|---|---|---|

## 📥 Đầu vào đã chốt

| PQ | Nội dung | Trạng thái |
|---|---|---|
| PQ-15, PQ-35 | D11 là component **PMS Integration**; D14 chỉ vẽ luồng | ✅ Chốt |
| PQ-32 → PQ-34 | Topic, dữ liệu, gói PMS ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PMS]]) | 🟡 PP đề xuất, chờ CP + Squad 10 |
| D05 | PMS Integration một PostgreSQL không shard; `bookingId = UUIDv5(pmsBookingId)` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại\|D05 §5.3]]) | ✅ Kho chốt · 📝 UUIDv5 chờ PQ-48 |
| D06 | ba cặp quote/create/cancel, listing/outcome và mapping ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất\|D06]]) | 📝 Đề xuất, xem PQ-52/55 |
| D07 | Readiness không gồm DB, `503` do phụ thuộc không tính vào breaker ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#7. Login và circuit breaker\|D07]]) | 📝 Đề xuất, chờ PQ-61 |
| D10 | Booking Request Listener nhận ba cặp `pp.pms.*`, booking `PARTNER_COLLECTED` không escrow, `pp.booking.status-changed` từ Outbox Relay & Applier ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#5. Ba cặp request/response với PMS Integration\|D10 §5]]) | 🟡 D10 v1 chờ review; tên component cố định ở HO-M1-07 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]] - đầu vào: phần PMS (publish phòng, booking forward, PMS Integration Service) (P7 đã chốt ở PQ-35: vẽ trong D11)
- [[design-rationales/geography-design-rationales/03-administrative-division-model#4. Design pattern theo quốc gia|Geo Model §4]] - đầu vào S1-02: `CountryAddressPolicy` (Strategy) + `CountryPolicyRegistry` trong Catalogue
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[c4-rules/00-index|C4 Rules]]
