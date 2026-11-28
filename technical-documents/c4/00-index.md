---
tags: [moc, technical-documents, c4, pps]
aliases: [C4 Architecture Documents]
---
# C4 Architecture — Mục lục

> [!abstract] Phạm vi
> Tài liệu và sơ đồ kiến trúc C4 của PPS; cập nhật đồng bộ khi có thay đổi kiến trúc hoặc phạm vi subsystem.

**Điều hướng:** ⬆ [[technical-documents/00-index|Technical Documents]]

## 📚 Danh sách

| # | Tài liệu | Nội dung |
|---|---|---|
| 01 | [[technical-documents/c4/01-context-provider-portal\|C4 L1 - System Context]] | Note giải thích: element, quan hệ + traceability, spec, 7 mục design discussion, checklist (Draft v0.1, D02) |
| 01 | [[technical-documents/c4/01-context-provider-portal.excalidraw\|01-context-provider-portal.excalidraw]] | Sơ đồ Excalidraw System Context của Provider Portal |
| 02 | [[technical-documents/c4/02-container-provider-portal\|C4 L2 - Backend Container]] | D08 v2 từ D03/D05/D06/D07, đặc tả, truy vết và thảo luận thiết kế. Phần D07 khác chờ PQ-61, E11 chờ PQ-53. |
| 02 | [[technical-documents/c4/02-container-provider-portal.excalidraw\|02-container-provider-portal.excalidraw]] | Sơ đồ chỉnh sửa được trong Obsidian Excalidraw |
| 02 | [[technical-documents/c4/02-container-provider-portal.excalidraw.svg\|02-container-provider-portal.excalidraw.svg]] | Bản SVG nền sáng để xem và dùng trong report |
| 03 | [[technical-documents/c4/03-container-frontend\|C4 L2 - Frontend Container]] | Frontend container diagram duy nhất (ARCH-D01): element, traceability, spec, 7 mục discussion, checklist (v1, D09, team duyệt 2026-11-28, PQ-58). Số 02 dành cho backend container (D08) |
| 03 | [[technical-documents/c4/03-container-frontend.excalidraw\|03-container-frontend.excalidraw]] | Sơ đồ Excalidraw frontend container (Headless) |
| 04 | [[technical-documents/c4/04-component-booking-service\|C4 L3 - Booking Service]] | Backend component 1/2 (ARCH-D02): element, quan hệ + traceability, API frontend (PQ-60), spec, 7 mục design discussion, checklist (Draft v1, D10) |
| 04 | [[technical-documents/c4/04-component-booking-service.excalidraw\|04-component-booking-service.excalidraw]] | Sơ đồ Excalidraw Booking Service (sinh từ spec, 4 tầng L1) |
| 04 | [[technical-documents/c4/04-component-booking-service.excalidraw.svg\|04-component-booking-service.excalidraw.svg]] | Bản SVG nền sáng |
| 06 | [[technical-documents/c4/06-component-booking-components\|C4 L3 - Booking Components]] | Frontend component 1/2 (ARCH-D03): element, traceability, spec, 7 mục discussion, checklist (v1, D12, team duyệt 2026-11-28, PQ-59). Số 04, 05 dành cho D10, D11; 07 cho S2-08 |
| 06 | [[technical-documents/c4/06-component-booking-components.excalidraw\|06-component-booking-components.excalidraw]] | Sơ đồ Excalidraw Booking Components |
| 08 | [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment - Provider Portal]] | Sơ đồ deploy chính thức cho M2 (D15, Draft v1): node, instance, traceability, spec, 7 mục discussion, checklist. V1 → V5 đã chốt, V6 → V12 chờ PQ-63. Số 05 dành cho D11, 07 cho S2-08 |
| 08 | [[technical-documents/c4/08-deployment-provider-portal.excalidraw\|08-deployment-provider-portal.excalidraw]] | Sơ đồ Excalidraw deployment (sinh từ spec) |
| 08 | [[technical-documents/c4/08-deployment-provider-portal.excalidraw.svg\|08-deployment-provider-portal.excalidraw.svg]] | Bản SVG nền sáng |

## 🔗 Liên kết kiến thức
- [[knowledge/w1/03-c4-model/00-index|C4 Model Knowledge]]
- [[design-rationales/00-index|Design Rationales]]
- [[c4-rules/00-index|C4 Rules]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 Design Walkthrough]]