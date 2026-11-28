---
id: PLAN-M1-02
design: D12
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D12, FE Component 1 - Business Component]
---
# D12 - FE Component 1 - Business Component - Mục lục

> [!abstract] Phạm vi
> Component diagram của một component nghiệp vụ frontend (đề xuất: duyệt booking) với tầng UI / hook / service / state.
>
> **Requirement:** ARCH-D03, FE-U01, FE-L01 → FE-L05 · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough\|Walkthrough]] | Component, bốn danh sách, API đề xuất, duyệt và hủy từng bước, tiền, vấn đáp |
| - | [[technical-documents/c4/06-component-booking-components.excalidraw\|Booking Components (Excalidraw)]] | Sơ đồ **chính thức** v1, nằm ở `technical-documents/c4/` (AGENTS §3a.5); đã nhúng trong walkthrough §3 |

Đầu ra chính thức: [[technical-documents/c4/06-component-booking-components|C4 L3 - Booking Components]] (sơ đồ Excalidraw v1) · [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/03-d12-d13-frontend-components-handoff|HO-M1-06 D12, D13]].

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D05, PQ-51 | Form provider, branch, phòng nhận tên chữ Latin hoặc Thái, FE kiểm cùng luật với BE, gợi ý ghi cả tên Latin ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7. Tìm kiếm\|D05 §7.1]]) | ✅ Bộ chữ (Latin, Thái) chốt 2026-11-25 · 📝 luật ký tự chi tiết và gợi ý tên Latin theo G11, chờ PQ-48 |
| D07 | `504 OUTCOME_UNKNOWN`: đọc lại trạng thái, không tự gửi lại ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover\|D07]]) | ✅ Team duyệt 2026-11-28 (PQ-61) |
| D09 | Phóng to **Booking Components**: UI, hook, service; hàng xóm giữ tên như frontend container ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#3. Các khối và quy tắc phụ thuộc\|D09]]) | ✅ Team duyệt 2026-11-28 (PQ-58) |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/03-administrative-division-model#4. Design pattern theo quốc gia|Geo Model §4]] - đầu vào S1-02: form branch đổi số ô địa chỉ theo `CountryAddressPolicy` (VN 1 cấp, TH 2 cấp)
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[c4-rules/00-index|C4 Rules]]
