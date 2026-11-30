---
id: PLAN-M1-04
tags: [planning, milestone-1, report, traceability, pps]
aliases: [PLAN-M1-04 Chapter Source Map, Bảng chương và nguồn report M1]
---
# 🗺️ PLAN-M1-04 - Bảng chương, nguồn và sổ hình

> [!abstract] Tóm tắt
> Ánh xạ từng file `.tex` của report M1 tới note walkthrough nguồn trong PLAN-M1-02, người viết theo backlog Sprint 2, trạng thái và mốc đồng bộ (R7). Sổ hình F01 → F16 ghi hình nào xuất từ file nào. Trạng thái ghi tại 2026-11-29: bộ LaTeX mới dựng, chưa chương nào được viết.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index|🏠 PLAN-M1-04]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|Source Sync Rules]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/04-build-and-export|Build & Export]]

## 1. Trạng thái

⚪ Chưa viết · 🟡 Đang viết · 🔴 Bị chặn (nguồn chưa có) · 🟢 Đã đồng bộ · 🟠 Lệch nguồn (nguồn có commit mới hơn mốc)

Đường dẫn nguồn viết tắt: `M1-02/` = `sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/`.

## 2. Bảng chương

| # | File `.tex` | Nguồn trong PLAN-M1-02 | Hình | Task · người viết | Trạng thái | Đồng bộ tại |
|---|---|---|---|---|---|---|
| 00 | `frontmatter/abstract.tex` | Viết cuối, chỉ từ các chương đã 🟢 | - | S2-16 · Luong Chi Bach | ⚪ | - |
| 01 | `chapters/01-interpretation.tex` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline\|D01 Baseline]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling\|D01 Anomalies]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough\|D02]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|PQ đã chốt]] | - | S2-16 · Luong Chi Bach | ⚪ (D01 còn bản nháp chờ review) | - |
| 02 | `chapters/02-assumptions.tex` | D01 Anomalies, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions\|PQ hỏi thầy]] (PQ-02, PQ-04 theo Forum D04) | - | S2-16 · Luong Chi Bach | ⚪ | - |
| 03 | `chapters/03-system-overview.tex` | D02, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03]] | F01 | S2-16 · Luong Chi Bach | ⚪ | - |
| 04 | `chapters/04-data-model.tex` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough\|D04]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained\|D04 Sharding]], `d04/erd-per-service/*-field-guide`, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d16-squad-design-data-model/00-index\|D16]] | F02, F03 | S2-17 · Tran Nhat Minh | 🔴 mục 4.4 (D16 trống); 4.1 → 4.3 ⚪ | - |
| 05 | `chapters/05-backend-architecture.tex` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough\|D08]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough\|D14]] | F04 → F12 | S2-16 · Luong Chi Bach | ⚪ | - |
| 06 | `chapters/06-frontend-architecture.tex` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough\|D09]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough\|D12]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough\|D13]] | F13 → F15 | S2-18 · Tran Dinh Hai | 🔴 F15 (sơ đồ headless chính thức S2-08 chưa có); phần còn lại ⚪ | - |
| 07 | `chapters/07-integration-pms.tex` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]], [[technical-documents/external-systems/01-pp-kafka-message-catalog\|Kafka catalog]], D11, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index\|D18]] | - | [CẦN ĐIỀN] (PQ-203) | 🔴 mục 7.1 PMS (D18 trống); phần Kafka ⚪ | - |
| 08 | `chapters/08-deployment.tex` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough\|D15]] | F16 | [CẦN ĐIỀN] (PQ-203) | ⚪ | - |
| 09 | `chapters/09-quality-attributes.tex` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/00-index\|D17]] | - | [CẦN ĐIỀN] (PQ-203) | 🔴 (D17 trống) | - |
| 10 | `chapters/10-teamwork.tex` | Không lấy từ PLAN-M1-02 (R1 ngoại lệ): GitHub Project, `meeting-minutes/`, `communications-chanel/`, Forum D02, D06 | - | S2-18 · Tran Dinh Hai | ⚪ | - |
| 11 | `backmatter/rubric-checklist.tex` | Rubric ở [[assignment-requirements/milestone-1/01-milestone-1-overview\|M1 Overview]]; điền cuối | - | S2-19 · Tran Dinh Hai | ⚪ | - |
| 12 | `backmatter/appendix.tex` | Thread ✅ ở `forum-qna/`, `clarifications/`; contract ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index\|HO-M1-01]] | - | S2-19 · Tran Dinh Hai | ⚪ | - |
| 13 | `metadata.tex`, `frontmatter/titlepage.tex` | Thông tin nhóm đã xác nhận | - | S2-15 · Luong Chi Bach | ⚪ chờ PQ-201, PQ-202 | - |

Người viết lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|Sprint 2 Backlog]] S2-15 → S2-19. Chương 7, 8, 9 chưa có task viết riêng trong backlog.

## 3. Sổ hình

Tên file trong cột "File xuất" là tên cố định mà `.tex` đang gọi (đặt trong `documents/reports/m1-report/figures/`). Mã F là mã quản lý hình nội bộ của report, **không phải requirement**; xem §4 để biết requirement nào đòi hỏi từng loại sơ đồ.

| Mã | File xuất | Nguồn | Design | Trạng thái nguồn (2026-11-29) | Xuất từ commit |
|---|---|---|---|---|---|
| F01 | `c4-01-context.png` | [[technical-documents/c4/01-context-provider-portal\|C4 01 Context]] | D02 | Có, v0.3 đã duyệt; frontmatter còn `Draft` | - |
| F02 | `erd-pp-all-services.png` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw\|ERD v02 tổng]] | D04 | Có, v0.2.1 chờ Bách review | - |
| F03 | `erd-squad-merged.png` | D16 (chưa có) | D16 | 🔴 Chưa có; CP đang ghép | - |
| F04 | `c4-02-container-backend.png` | [[technical-documents/c4/02-container-provider-portal\|C4 02 Container]] | D08 | Có, v2 | - |
| F05-0 | `c4-04-component-booking-view-0.png` | [[technical-documents/c4/04-booking-service-view-0-overview.excalidraw\|View 0]] | D10 | Có, v1 | - |
| F05-1 | `c4-04-component-booking-view-1.png` | [[technical-documents/c4/04-booking-service-view-1-lifecycle.excalidraw\|View 1]] | D10 | Có, v1 | - |
| F05-2 | `c4-04-component-booking-view-2.png` | [[technical-documents/c4/04-booking-service-view-2-escrow.excalidraw\|View 2]] | D10 | Có, v1 | - |
| F05-3 | `c4-04-component-booking-view-3.png` | [[technical-documents/c4/04-booking-service-view-3-sync.excalidraw\|View 3]] | D10 | Có, v1 | - |
| F06-0 | `c4-05-component-pms-integration-view-0.png` | [[technical-documents/c4/05-pms-integration-view-0-overview.excalidraw\|View 0]] | D11 | Có, v1 (PR #92 đã merge 2026-11-29) | - |
| F06-1 | `c4-05-component-pms-integration-view-1.png` | [[technical-documents/c4/05-pms-integration-view-1-plan.excalidraw\|View 1]] | D11 | Có, v1 (PR #92 đã merge 2026-11-29) | - |
| F06-2 | `c4-05-component-pms-integration-view-2.png` | [[technical-documents/c4/05-pms-integration-view-2-publication.excalidraw\|View 2]] | D11 | Có, v1 (PR #92 đã merge 2026-11-29) | - |
| F06-3 | `c4-05-component-pms-integration-view-3.png` | [[technical-documents/c4/05-pms-integration-view-3-relay.excalidraw\|View 3]] | D11 | Có, v1 (PR #92 đã merge 2026-11-29) | - |
| F07 | `seq-09-1-booking-approval-escrow.png` | [[technical-documents/c4/09-sequence-feature-flows\|C4 09]] `09-1-*` | D14 | Có, v1 | - |
| F08 | `seq-09-2-login-refresh-logout.png` | C4 09 `09-2-*` | D14 | Có, v1 | - |
| F09 | `seq-09-3-booking-failover.png` | C4 09 `09-3-*` | D14 | Có, v1 | - |
| F10 | `seq-09-4-search-es-fallback.png` | C4 09 `09-4-*` | D14 | Có, v1 | - |
| F11 | `seq-09-5-pms-create.png` | C4 09 `09-5-*` | D14 | Có, v1 | - |
| F12 | `seq-09-6-pms-publish.png` | C4 09 `09-6-*` | D14 | Có, v1 | - |
| F13 | `c4-03-container-frontend.png` | [[technical-documents/c4/03-container-frontend\|C4 03 Frontend Container]] | D09 | Có, v1 đã duyệt | - |
| F14 | `c4-06-component-booking-components.png` | [[technical-documents/c4/06-component-booking-components\|C4 06 Booking Components]] | D12 | Có, v1 đã duyệt | - |
| F15 | `c4-07-component-headless.png` | `technical-documents/c4/07-*` (chưa có; bản làm việc ở D13 `02-headless-components-view`) | D13 | Có bản làm việc ở D13; C4 chính thức chờ S2-08 | - |
| F16 | `c4-08-deployment.png` | [[technical-documents/c4/08-deployment-provider-portal\|C4 08 Deployment]] | D15 | Có, v1 | - |

ERD theo từng service (8 file trong `d04/erd-per-service/`) chưa có chỗ trong report; chờ PQ-204.

## 4. Requirement và sơ đồ cần có trong report

Ma trận này bắt đầu từ yêu cầu chính thức, rồi ánh xạ tới thiết kế trong PLAN-M1-02 và nguồn sơ đồ. Nguồn đọc thuận tiện là [[assignment-requirements/vi/01-common-requirements-vi\|bản dịch Common Requirements]]; PDF tiếng Anh [[assignment-requirements/CommonRequirements_v1.0.pdf\|CommonRequirements_v1.0.pdf]] là nguồn chính thức. Mã F trong §3 chỉ để dò tên file ảnh trong LaTeX.

| Requirement trong assignment | Sản phẩm / sơ đồ cần nộp | Nơi thực hiện trong PLAN-M1-02 | Diagram / tình trạng nguồn |
|---|---|---|---|
<<<<<<< HEAD
| M1-D01, M1-P01: data model hoàn chỉnh; giải thích entity, quan hệ và độ phủ tính năng | Data model Provider Portal theo service, thể hiện tính năng yêu cầu | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index\|D04]]; storage rationale ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index\|D05]] | ERD all-services và ERD từng service có trong D04 (F02 là ảnh ERD tổng trong §3); ERD tổng v0.2.1 đang chờ review |
| M1-D01 + Forum D01 Q4, Forum D06: mỗi team nộp squad data model gộp CP + PP; hai team nộp bản giống nhau | Một squad ERD gộp CP + PP; nếu quá lớn, nộp ảnh/file và đặt hyperlink trong report | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d16-squad-design-data-model/00-index\|D16]] | 🔴 Chưa có bản gộp; CP đang ghép. Đây là F03 trong sổ hình §3 |
| Submission Instructions: mỗi team nộp Squad System Design và Data Model | Squad System Design cùng Squad Data Model | D16 hiện chỉ định phạm vi là Squad Data Model; các sơ đồ PP nằm ở D08–D14 | ⚠️ Có điểm chưa khớp: submission yêu cầu cả Squad System Design, nhưng D16 ghi không làm system design chung. Assignment không nêu thêm số lượng/loại diagram squad riêng; cần chốt liệu bộ C4 của team đáp ứng phần này hay cần đầu ra bổ sung |
| ARCH-D01: đúng 1 backend container diagram | Backend Container C4 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index\|D08]] | ✅ C4 02 Backend Container v2 (F04) |
| ARCH-D01: đúng 1 frontend container diagram | Frontend Container C4 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index\|D09]] | ✅ C4 03 Frontend Container v1 đã duyệt (F13) |
| ARCH-D02: đúng 2 backend component diagrams; thể hiện giao tiếp nội bộ, partner và hệ thống ngoài | Booking Service và PMS Integration component diagrams | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index\|D10]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index\|D11]] | ✅ C4 04 Booking (F05) và C4 05 PMS Integration (F06) đã có |
| ARCH-D03: đúng 2 frontend component diagrams; nếu chọn headless thì gồm component nghiệp vụ và headless của nó | Booking Components và Headless Components | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/00-index\|D12]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/00-index\|D13]] | D12: ✅ C4 06 chính thức (F14). D13: 🟡 Có Excalidraw + SVG bản làm việc (F15); C4 chính thức `07-*` còn chờ S2-08 |
| ARCH-D04 → ARCH-D06: nhất quán mức trừu tượng, trách nhiệm/công nghệ/kênh giao tiếp, nhất quán với kiến trúc | Các diagram C4 ở trên phải thể hiện đúng các thuộc tính này; không phải bộ diagram bổ sung | D08–D13; traceability tổng ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index\|D01]] | Kiểm tra ngay trên sáu diagram bắt buộc ở các dòng ARCH-D01 → D03; D01 đang là bản nháp chờ review |
| M1-P02: container diagrams cho phép trace luồng tính năng qua FE/BE, data store, partner và hệ thống ngoài | Thể hiện trace trên container diagrams; sequence diagrams hỗ trợ giải thích luồng tiêu biểu | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index\|D08]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index\|D09]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index\|D14]] | D08/D09 là diagram bắt buộc theo ARCH-D01. D14 có 6 sequence (F07–F12), là phần hỗ trợ trace; Common Requirements không quy định phải nộp riêng đúng 6 sequence |
| Rubric Functional Requirements: C4 phải bao phủ yêu cầu Simplex/Medium/Ultimo và edge cases | Độ phủ yêu cầu phải trace được trên model/diagram; không phải diagram riêng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index\|D01]] và các design D02–D14 | D01 có ma trận requirement → service/entity/diagram; hoàn thiện trace và review trước khi kết luận đủ độ phủ |
| M1-P03: 2 ưu điểm + 2 hạn chế cho mỗi 6 quality attributes | Justification bằng văn bản và ví dụ cụ thể; không bắt buộc diagram riêng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/00-index\|D17]] | 🔴 D17 chưa có nội dung; đây là deliverable giải trình, không phải hình |
| DEP-U01 → DEP-U06: Deployment view | Deployment diagram là phần chuẩn bị M2, không thuộc bộ C4 bắt buộc của M1 theo Common Requirements | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index\|D15]] | Có C4 08 Deployment (F16) nếu report muốn đưa thêm; không tính thay cho 6 diagram ARCH-D01 → D03 |
=======
| M1-D01, M1-P01 — data model hoàn chỉnh; giải thích entity, quan hệ và độ phủ tính năng | Data model Provider Portal theo service, thể hiện tính năng yêu cầu | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index\|D04]]; storage rationale ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index\|D05]] | ERD all-services và ERD từng service có trong D04 (F02 là ảnh ERD tổng trong §3); ERD tổng v0.2.1 đang chờ review |
| M1-D01 + Forum D01 Q4, Forum D06 — mỗi team nộp squad data model gộp CP + PP; hai team nộp bản giống nhau | Một squad ERD gộp CP + PP; nếu quá lớn, nộp ảnh/file và đặt hyperlink trong report | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d16-squad-design-data-model/00-index\|D16]] | 🔴 Chưa có bản gộp; CP đang ghép. Đây là F03 trong sổ hình §3 |
| Submission Instructions — mỗi team nộp Squad System Design và Data Model | Squad System Design cùng Squad Data Model | D16 hiện chỉ định phạm vi là Squad Data Model; các sơ đồ PP nằm ở D08–D14 | ⚠️ Có điểm chưa khớp: submission yêu cầu cả Squad System Design, nhưng D16 ghi không làm system design chung. Assignment không nêu thêm số lượng/loại diagram squad riêng; cần chốt liệu bộ C4 của team đáp ứng phần này hay cần đầu ra bổ sung |
| ARCH-D01 — đúng 1 backend container diagram | Backend Container C4 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index\|D08]] | ✅ C4 02 Backend Container v2 (F04) |
| ARCH-D01 — đúng 1 frontend container diagram | Frontend Container C4 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index\|D09]] | ✅ C4 03 Frontend Container v1 đã duyệt (F13) |
| ARCH-D02 — đúng 2 backend component diagrams; thể hiện giao tiếp nội bộ, partner và hệ thống ngoài | Booking Service và PMS Integration component diagrams | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index\|D10]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index\|D11]] | ✅ C4 04 Booking (F05-0 → F05-3) và C4 05 PMS Integration (F06-0 → F06-3) đã có |
| ARCH-D03 — đúng 2 frontend component diagrams; nếu chọn headless thì gồm component nghiệp vụ và headless của nó | Booking Components và Headless Components | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/00-index\|D12]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/00-index\|D13]] | D12: ✅ C4 06 chính thức (F14). D13: 🟡 Có Excalidraw + SVG bản làm việc (F15); C4 chính thức `07-*` còn chờ S2-08 |
| ARCH-D04 → ARCH-D06 — nhất quán mức trừu tượng, trách nhiệm/công nghệ/kênh giao tiếp, nhất quán với kiến trúc | Các diagram C4 ở trên phải thể hiện đúng các thuộc tính này; không phải bộ diagram bổ sung | D08–D13; traceability tổng ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index\|D01]] | Kiểm tra ngay trên sáu diagram bắt buộc ở các dòng ARCH-D01 → D03; D01 đang là bản nháp chờ review |
| M1-P02 — container diagrams cho phép trace luồng tính năng qua FE/BE, data store, partner và hệ thống ngoài | Thể hiện trace trên container diagrams; sequence diagrams hỗ trợ giải thích luồng tiêu biểu | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index\|D08]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index\|D09]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index\|D14]] | D08/D09 là diagram bắt buộc theo ARCH-D01. D14 có 6 sequence (F07–F12), là phần hỗ trợ trace; Common Requirements không quy định phải nộp riêng đúng 6 sequence |
| Rubric Functional Requirements — C4 phải bao phủ yêu cầu Simplex/Medium/Ultimo và edge cases | Độ phủ yêu cầu phải trace được trên model/diagram; không phải diagram riêng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index\|D01]] và các design D02–D14 | D01 có ma trận requirement → service/entity/diagram; hoàn thiện trace và review trước khi kết luận đủ độ phủ |
| M1-P03 — 2 ưu điểm + 2 hạn chế cho mỗi 6 quality attributes | Justification bằng văn bản và ví dụ cụ thể; không bắt buộc diagram riêng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/00-index\|D17]] | 🔴 D17 chưa có nội dung; đây là deliverable giải trình, không phải hình |
| DEP-U01 → DEP-U06 — Deployment view | Deployment diagram là phần chuẩn bị M2, không thuộc bộ C4 bắt buộc của M1 theo Common Requirements | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index\|D15]] | Có C4 08 Deployment (F16) nếu report muốn đưa thêm; không tính thay cho 6 diagram ARCH-D01 → D03 |
>>>>>>> add597c3825c104e7770613a99fa751c0fd947a9

Các view D03 (service decomposition), D07 (edge/security), D18 (PMS landscape/partner booking) là tài liệu hỗ trợ walkthrough; không cộng vào số lượng diagram bắt buộc ARCH-D01 → D03. Với C4 chính thức, export từ Excalidraw trong `technical-documents/c4/`, không dùng view làm việc trong sandbox thay thế (AGENTS §3g.4). Trạng thái rà soát ngày 2026-11-29.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|Source Sync Rules]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[technical-documents/c4/00-index|C4 Architecture]]
