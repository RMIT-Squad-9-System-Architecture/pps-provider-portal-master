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
| 02 | [[technical-documents/c4/02-container-provider-portal\|C4 L2 - Backend Container]] | D08 v2 từ D03/D05/D06/D07, đặc tả, truy vết và thảo luận thiết kế. D07 đã duyệt (PQ-61, quota K75); nhãn kênh theo D15 V5. |
| 02 | [[technical-documents/c4/02-container-provider-portal.excalidraw\|02-container-provider-portal.excalidraw]] | Sơ đồ chỉnh sửa được trong Obsidian Excalidraw |
| 02 | [[technical-documents/c4/02-container-provider-portal.excalidraw.svg\|02-container-provider-portal.excalidraw.svg]] | Bản SVG nền sáng để xem và dùng trong report |
| 02-0 | [[technical-documents/c4/02-container-view-0-overview.excalidraw\|Backend Container view 0]] ([SVG](02-container-view-0-overview.excalidraw.svg)) | View theo CL-03: tổng quan (duyệt 2026-11-30; bản tham chiếu, sơ đồ nộp vẫn là bản đầy đủ; bỏ PQ-67 2026-12-02) |
| 02-1 | [[technical-documents/c4/02-container-view-1-identity.excalidraw\|Backend Container view 1]] ([SVG](02-container-view-1-identity.excalidraw.svg)) | View theo CL-03: truy cập và danh tính (duyệt 2026-11-30; bản tham chiếu, sơ đồ nộp vẫn là bản đầy đủ; bỏ PQ-67 2026-12-02) |
| 02-2 | [[technical-documents/c4/02-container-view-2-catalogue-search.excalidraw\|Backend Container view 2]] ([SVG](02-container-view-2-catalogue-search.excalidraw.svg)) | View theo CL-03: phòng và tìm kiếm (duyệt 2026-11-30; bản tham chiếu, sơ đồ nộp vẫn là bản đầy đủ; bỏ PQ-67 2026-12-02) |
| 02-3 | [[technical-documents/c4/02-container-view-3-booking-pms.excalidraw\|Backend Container view 3]] ([SVG](02-container-view-3-booking-pms.excalidraw.svg)) | View theo CL-03: booking, thanh toán và PMS (duyệt 2026-11-30; bản tham chiếu, sơ đồ nộp vẫn là bản đầy đủ; bỏ PQ-67 2026-12-02) |
| 02-4 | [[technical-documents/c4/02-container-view-4-rating-notification.excalidraw\|Backend Container view 4]] ([SVG](02-container-view-4-rating-notification.excalidraw.svg)) | View theo CL-03: đánh giá và thông báo (duyệt 2026-11-30; bản tham chiếu, sơ đồ nộp vẫn là bản đầy đủ; bỏ PQ-67 2026-12-02) |
| 03 | [[technical-documents/c4/03-container-frontend\|C4 L2 - Frontend Container]] | Frontend container diagram duy nhất (ARCH-D01): element, traceability, spec, 7 mục discussion, checklist (D09; v1 team duyệt 2026-11-28, PQ-58; v2 2026-11-30, chờ review). Số 02 dành cho backend container (D08) |
| 03 | [[technical-documents/c4/03-container-frontend-for-report.png\|03-container-frontend-for-report.png]] | Hình PNG cho report: bỏ tiêu đề, phụ đề và mã nội bộ trong chú thích; sinh từ file SVG cùng số, không sửa hộp, mũi tên hay nhãn |
| 03 | [[technical-documents/c4/03-container-frontend.excalidraw\|03-container-frontend.excalidraw]] | Sơ đồ Excalidraw frontend container (Headless) |
| 04 | [[technical-documents/c4/04-component-booking-service\|C4 L3 - Booking Service]] | Backend component 1/2 (ARCH-D02): element, quan hệ + traceability, API frontend (PQ-60), spec, 7 mục design discussion, checklist (Draft v1, D10). Sơ đồ nộp là bốn view bên dưới; [[technical-documents/c4/04-component-booking-service.excalidraw\|sơ đồ đầy đủ]] ([SVG](04-component-booking-service.excalidraw.svg)) là bản tham chiếu |
| 04-0 | [[technical-documents/c4/04-booking-service-view-0-overview.excalidraw\|Booking Service view 0]] ([SVG](04-booking-service-view-0-overview.excalidraw.svg)) | View theo CL-03: tổng quan (duyệt 2026-11-30) |
| 04-1 | [[technical-documents/c4/04-booking-service-view-1-lifecycle.excalidraw\|Booking Service view 1]] ([SVG](04-booking-service-view-1-lifecycle.excalidraw.svg)) | View theo CL-03: vòng đời booking (duyệt 2026-11-30) |
| 04-2 | [[technical-documents/c4/04-booking-service-view-2-escrow.excalidraw\|Booking Service view 2]] ([SVG](04-booking-service-view-2-escrow.excalidraw.svg)) | View theo CL-03: escrow và thanh toán (duyệt 2026-11-30) |
| 04-3 | [[technical-documents/c4/04-booking-service-view-3-sync.excalidraw\|Booking Service view 3]] ([SVG](04-booking-service-view-3-sync.excalidraw.svg)) | View theo CL-03: đồng bộ bản sao và outbox (duyệt 2026-11-30) |
| 05 | [[technical-documents/c4/05-component-pms-integration-service\|C4 L3 - PMS Integration Service]] | Thiết kế tham chiếu (trước 2026-12-02 là backend component 2/2 của ARCH-D02; D20 thay): element, quan hệ + traceability, bảng chuyển trạng thái SM-14 → SM-17, topic/group/thời gian (PP đề xuất, PQ-42), spec, 7 mục design discussion, checklist (Draft v1, D11). Sơ đồ nộp là bốn view bên dưới; [[technical-documents/c4/05-component-pms-integration-service.excalidraw\|sơ đồ đầy đủ]] ([SVG](05-component-pms-integration-service.excalidraw.svg)) là bản tham chiếu |
| 05-0 | [[technical-documents/c4/05-pms-integration-view-0-overview.excalidraw\|PMS Integration view 0]] ([SVG](05-pms-integration-view-0-overview.excalidraw.svg)) | View theo CL-03: tổng quan (duyệt 2026-11-30) |
| 05-1 | [[technical-documents/c4/05-pms-integration-view-1-plan.excalidraw\|PMS Integration view 1]] ([SVG](05-pms-integration-view-1-plan.excalidraw.svg)) | View theo CL-03: gói PMS (duyệt 2026-11-30) |
| 05-2 | [[technical-documents/c4/05-pms-integration-view-2-publication.excalidraw\|PMS Integration view 2]] ([SVG](05-pms-integration-view-2-publication.excalidraw.svg)) | View theo CL-03: publish phòng (duyệt 2026-11-30) |
| 05-3 | [[technical-documents/c4/05-pms-integration-view-3-relay.excalidraw\|PMS Integration view 3]] ([SVG](05-pms-integration-view-3-relay.excalidraw.svg)) | View theo CL-03: chuyển tiếp booking đối tác (duyệt 2026-11-30) |
| 06 | [[technical-documents/c4/06-component-booking-components\|C4 L3 - Booking Components]] | Frontend component 1/2 (ARCH-D03): element, traceability, spec, 7 mục discussion, checklist (v1, D12, team duyệt 2026-11-28, PQ-59). Số 04, 05 dành cho D10, D11; 07 cho S2-08 |
| 06 | [[technical-documents/c4/06-component-booking-components.excalidraw\|06-component-booking-components.excalidraw]] | Sơ đồ Excalidraw Booking Components |
| 06 | [[technical-documents/c4/06-component-booking-components-for-report.png\|06-component-booking-components-for-report.png]] | Hình PNG cho report: bỏ tiêu đề, phụ đề và mã nội bộ trong chú thích; sinh từ file SVG cùng số, không sửa hộp, mũi tên hay nhãn |
| 07 | [[technical-documents/c4/07-component-headless\|C4 L3 - Headless Components]] | Frontend component 2/2 (ARCH-D03): headless component của Booking Components; element, traceability, spec, 7 mục discussion, checklist (v1, D13, 2026-11-30, chờ review). Cùng ngày, sơ đồ 06 lên v2 (v1 duyệt PQ-59, v2 chờ review) |
| 07 | [[technical-documents/c4/07-component-headless.excalidraw\|07-component-headless.excalidraw]] | Sơ đồ Excalidraw Headless Components |
| 07 | [[technical-documents/c4/07-component-headless.excalidraw.svg\|07-component-headless.excalidraw.svg]] | Bản SVG nền sáng |
| 07 | [[technical-documents/c4/07-component-headless-for-report.png\|07-component-headless-for-report.png]] | Hình PNG cho report: bỏ tiêu đề, phụ đề và mã nội bộ trong chú thích; sinh từ file SVG cùng số, không sửa hộp, mũi tên hay nhãn |
| 08 | [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment - Provider Portal]] | Sơ đồ deploy chính thức cho M2 (D15, Draft v1): node, instance, traceability, spec, 7 mục discussion, checklist. V1 → V5 đã chốt, V6 → V12 duyệt 2026-11-28 (PQ-63). Số 05 dành cho D11, 07 cho S2-08 |
| 08 | [[technical-documents/c4/08-deployment-provider-portal.excalidraw\|08-deployment-provider-portal.excalidraw]] | Sơ đồ Excalidraw deployment (sinh từ spec) |
| 08 | [[technical-documents/c4/08-deployment-provider-portal.excalidraw.svg\|08-deployment-provider-portal.excalidraw.svg]] | Bản SVG nền sáng |
| 09 | [[technical-documents/c4/09-sequence-feature-flows\|C4 Sequence - Feature Flow Traces]] | D14 v1 (S1-27), sáu sequence, đặc tả JSON, truy vết từng message và checklist. S1 là luồng chính |
| 09-1 | [[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw\|S1 Excalidraw]] | Booking → duyệt → release escrow 🎁 (luồng chính) |
| 09-1 | [[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw.svg\|S1 SVG]] | Bản xuất của luồng booking và escrow |
| 09-2 | [[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|S2 Excalidraw]] | Login, refresh, logout và thu hồi token |
| 09-2 | [[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw.svg\|S2 SVG]] | Bản xuất của luồng quản lý phiên |
| 09-3 | [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3 Excalidraw]] | Hai cửa failover Booking qua Gateway và Kafka |
| 09-3 | [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw.svg\|S3 SVG]] | Bản xuất của luồng failover Booking |
| 09-4 | [[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw\|S4 Excalidraw]] | Tìm kiếm `ANY` qua Elasticsearch và đường lùi B1 |
| 09-4 | [[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw.svg\|S4 SVG]] | Bản xuất của luồng tìm kiếm và phục hồi |
| 09-5 | [[technical-documents/c4/09-5-sequence-pms-create.excalidraw\|S5 Excalidraw]] | Tạo booking từ Shared PMS |
| 09-5 | [[technical-documents/c4/09-5-sequence-pms-create.excalidraw.svg\|S5 SVG]] | Bản xuất của luồng PMS tạo booking |
| 09-6 | [[technical-documents/c4/09-6-sequence-pms-publish.excalidraw\|S6 Excalidraw]] | Publish phòng lên Shared PMS |
| 09-6 | [[technical-documents/c4/09-6-sequence-pms-publish.excalidraw.svg\|S6 SVG]] | Bản xuất của luồng publish phòng |
| 10 | [[technical-documents/c4/10-component-catalogue-service\|C4 L3 - Catalogue Service]] | D20, 2026-12-01: backend component 2/2 của ARCH-D02, thay D11 (Forum D07, D10; người dùng duyệt 2026-12-02); element, quan hệ, spec, 7 mục discussion. Chưa qua team review |
| 10 | [[technical-documents/c4/10-component-catalogue-service.excalidraw\|10-component-catalogue-service.excalidraw]] ([SVG](10-component-catalogue-service.excalidraw.svg)) | Sơ đồ Excalidraw Catalogue Service |
| 10-0 | [[technical-documents/c4/10-catalogue-service-view-0-overview.excalidraw\|Catalogue Service view 0]] ([SVG](10-catalogue-service-view-0-overview.excalidraw.svg)) | View theo CL-03: tổng quan (D20, 2026-12-01, chờ duyệt) |
| 10-1 | [[technical-documents/c4/10-catalogue-service-view-1-places.excalidraw\|Catalogue Service view 1]] ([SVG](10-catalogue-service-view-1-places.excalidraw.svg)) | View theo CL-03: thành phố và chi nhánh (D20, 2026-12-01, chờ duyệt) |
| 10-2 | [[technical-documents/c4/10-catalogue-service-view-2-rooms.excalidraw\|Catalogue Service view 2]] ([SVG](10-catalogue-service-view-2-rooms.excalidraw.svg)) | View theo CL-03: phòng và giảm giá (D20, 2026-12-01, chờ duyệt) |
| 10-3 | [[technical-documents/c4/10-catalogue-service-view-3-images.excalidraw\|Catalogue Service view 3]] ([SVG](10-catalogue-service-view-3-images.excalidraw.svg)) | View theo CL-03: ảnh phòng (D20, 2026-12-01, chờ duyệt) |

## 🔗 Liên kết kiến thức
- [[knowledge/w1/03-c4-model/00-index|C4 Model Knowledge]]
- [[design-rationales/00-index|Design Rationales]]
- [[c4-rules/00-index|C4 Rules]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 Design Walkthrough]]
