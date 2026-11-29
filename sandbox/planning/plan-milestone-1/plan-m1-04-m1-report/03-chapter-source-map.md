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

Tên file trong cột "File xuất" là tên cố định mà `.tex` đang gọi (đặt trong `documents/reports/m1-report/figures/`).

| Mã | File xuất | Nguồn | Design | Trạng thái nguồn (2026-11-29) | Xuất từ commit |
|---|---|---|---|---|---|
| F01 | `c4-01-context.png` | [[technical-documents/c4/01-context-provider-portal\|C4 01 Context]] | D02 | Có, v0.3 đã duyệt; frontmatter còn `Draft` | - |
| F02 | `erd-pp-all-services.png` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw\|ERD v02 tổng]] | D04 | Có, v0.2.1 chờ Bách review | - |
| F03 | `erd-squad-merged.png` | D16 (chưa có) | D16 | 🔴 Chưa có; CP đang ghép | - |
| F04 | `c4-02-container-backend.png` | [[technical-documents/c4/02-container-provider-portal\|C4 02 Container]] | D08 | Có, v2 | - |
| F05 | `c4-04-component-booking.png` | [[technical-documents/c4/04-component-booking-service\|C4 04 Booking]] | D10 | Có, v1 | - |
| F06 | `c4-05-component-pms-integration.png` | [[technical-documents/c4/05-component-pms-integration-service\|C4 05 PMS Integration]] | D11 | Có, v1 (PR #92 đã merge 2026-11-29) | - |
| F07 | `seq-09-1-booking-approval-escrow.png` | [[technical-documents/c4/09-sequence-feature-flows\|C4 09]] `09-1-*` | D14 | Có, v1 | - |
| F08 | `seq-09-2-login-refresh-logout.png` | C4 09 `09-2-*` | D14 | Có, v1 | - |
| F09 | `seq-09-3-booking-failover.png` | C4 09 `09-3-*` | D14 | Có, v1 | - |
| F10 | `seq-09-4-search-es-fallback.png` | C4 09 `09-4-*` | D14 | Có, v1 | - |
| F11 | `seq-09-5-pms-create.png` | C4 09 `09-5-*` | D14 | Có, v1 | - |
| F12 | `seq-09-6-pms-publish.png` | C4 09 `09-6-*` | D14 | Có, v1 | - |
| F13 | `c4-03-container-frontend.png` | [[technical-documents/c4/03-container-frontend\|C4 03 Frontend Container]] | D09 | Có, v1 đã duyệt | - |
| F14 | `c4-06-component-booking-components.png` | [[technical-documents/c4/06-component-booking-components\|C4 06 Booking Components]] | D12 | Có, v1 đã duyệt | - |
| F15 | `c4-07-component-headless.png` | `technical-documents/c4/07-*` (chưa có; bản làm việc ở D13 `02-headless-components-view`) | D13 | 🔴 Chờ S2-08 | - |
| F16 | `c4-08-deployment.png` | [[technical-documents/c4/08-deployment-provider-portal\|C4 08 Deployment]] | D15 | Có, v1 | - |

ERD theo từng service (8 file trong `d04/erd-per-service/`) chưa có chỗ trong report; chờ PQ-204.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|Source Sync Rules]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[technical-documents/c4/00-index|C4 Architecture]]
