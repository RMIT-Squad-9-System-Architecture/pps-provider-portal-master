---
id: PLAN-M1-02
design: D14
tags: [moc, planning, milestone-1, design-walkthrough, sequence, pps]
aliases: [PLAN-M1-02 D14, Feature Flow Traces]
---
# D14 - Feature Flow Traces - Mục lục

> [!abstract] Phạm vi
> Chọn các luồng tính năng tiêu biểu và trace qua container, component, kho dữ liệu, partner và hệ thống ngoài phục vụ report và phỏng vấn.
>
> **Requirement:** M1-P02, rubric Presentation · **Đầu ra:** [[technical-documents/c4/09-sequence-feature-flows|C4 Note 09 và sáu sequence]] · **Trạng thái:** 🟡 Có v1, chờ review

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough\|Feature Flow Traces Walkthrough]] | Sáu sequence, các luồng mô tả theo bước, nhánh lỗi và độ phủ requirement |

## 📦 Output

- [[technical-documents/c4/00-index|Mục lục C4]] và [[technical-documents/c4/09-sequence-feature-flows|Note 09]]
- [[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw|S1]] · [[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw|S2]] · [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw|S3]] · [[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw|S4]] · [[technical-documents/c4/09-5-sequence-pms-create.excalidraw|S5]] · [[technical-documents/c4/09-6-sequence-pms-publish.excalidraw|S6]]
- [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale|Rationale 10]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]]

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D05 | [[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw\|S4]] vẽ ES → B1 → ES và [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3 bước 10–12]] vẽ CP gửi lại booking. [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|Walkthrough §7]] ghi login cache miss (WT-02), đổi shard SM-04 (WT-03), mất Máy 6 (WT-04) và chi tiết booking gửi lại (WT-11). Nguồn [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#12. Tác động tới các design sau\|D05 §12]] | ✅ Giao thức PQ-48 · ✅ Ngưỡng ES và Máy 6 PQ-62 (số đo ở GĐ2) |
| D05 §7.8 | [[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw\|S4]] đi qua B1 tạm, cờ `SLOW` và điều kiện quay lại ES. Walkthrough ghi thêm ca `STALE` và `MANUAL` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1\|D05 §7.8]]) | ✅ Team PP duyệt 2026-11-30 (PQ-62) |
| D06 | Request/resend và commit sát timeout truy qua [[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw\|S1]], [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3]], [[technical-documents/c4/09-5-sequence-pms-create.excalidraw\|S5]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|walkthrough §7]]. Offset, DLT và đối soát nằm trong bảng lỗi ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency\|D06]]) | ✅ PQ-52 · 📝 PQ-53/55 |
| D07 | [[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|S2]] minh họa login, refresh, logout và breaker theo instance. [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3]] minh họa hai cơ chế failover Booking ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover\|D07]]) | ✅ E1, E2 chốt 2026-11-25 · ✅ phần còn lại duyệt 2026-11-28 (PQ-61) |
| D09 | Page → gói → HttpUtil → Gateway ở [[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw\|S1]] (duyệt và đọc lại trạng thái), [[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|S2]] (login/refresh/logout) và [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3]] (cửa FE) ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#9. Màn hình, gói và API\|D09]]) | ✅ Duyệt 2026-11-28 (PQ-58) |
| D12 | [[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw\|S1 bước 6–12]] đi qua luồng duyệt booking và đọc lại khi `504` ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#6. Duyệt và hủy từng bước\|D12]]) | ✅ Duyệt 2026-11-28 (PQ-59) |
| D10 | Lifeline và luồng tạo, duyệt, escrow ở [[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw\|S1]], failover ở [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3]], hủy và đối soát ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|walkthrough §7]] ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10 Walkthrough]] §1 → §7) | 🟡 D10 v1 chờ review; tên component cố định ở HO-M1-07 |
| D11 | Lifeline PMS Integration ở [[technical-documents/c4/09-5-sequence-pms-create.excalidraw\|S5]] (create) và [[technical-documents/c4/09-6-sequence-pms-publish.excalidraw\|S6]] (publish). Mua gói, quote, cancel/outcome, hết hạn và rating ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|walkthrough §7]] ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11 Walkthrough]] §1 → §8; bảng chuyển trạng thái ở [[technical-documents/c4/05-component-pms-integration-service#3. Quan hệ, traceability và chuyển trạng thái\|đặc tả §3]]) | 🟡 D11 v1 chờ review; tên component cố định ở HO-M1-09; giao thức với Shared PMS PP đề xuất (PQ-42) |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/03-administrative-division-model#5. Quy tắc chọn shard|Geo Model §5]] - đầu vào S1-02: luồng tạo branch kiểm tra policy, luồng đổi cư trú chuyển shard
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[c4-rules/00-index|C4 Rules]]
