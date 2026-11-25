---
tags: [sandbox, status-tracking, planning, handoffs, pps]
aliases: [Status Tracking, Sandbox Status Tracking, Plan and Handoff Tracker]
---
# 📊 Sandbox - Status Tracking

> [!abstract] Tóm tắt
> Bảng duy nhất theo dõi trạng thái mọi plan (`PLAN-*`) và handoff (`HO-*`) trong `sandbox/`. Mỗi khi tạo, đổi trạng thái, đổi owner hoặc đóng một plan/handoff thì phải cập nhật dòng tương ứng tại đây cùng đợt (AGENTS.md §3c).

**Điều hướng:** ⬆ [[sandbox/00-index|Sandbox]] · [[sandbox/planning/00-index|Planning]] · [[sandbox/handoffs/00-index|Handoffs]]

## 1. Bảng trạng thái

| ID | Loại | Tiêu đề | Milestone | Owner | Trạng thái | Liên kết liên quan | Cập nhật | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| PLAN-M1-01 | Plan | [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index\|Sprint 1 & 2 Task Breakdown]] | M1 | [CẦN ĐIỀN] | ⚪ Draft | [[meeting-minutes/sprint-1-22-11-2026/01-2026-11-22-sprint-planning\|Sprint 1 Planning]] · PLAN-M1-02 · HO-M1-01 · HO-M1-02 · PLAN-M2-01 (S1-03 → S1-05) | 2026-11-24 | Phân công đề xuất cho 3 thành viên; 66 issue đã log lên GitHub Project 2026-11-23 (#5-#70; S1 → Sprint Backlog, S2 → Product Backlog); thêm S1-24 (#71) và S1-25 branding squad (#72, chưa có owner) ngày 2026-11-24; S1-02 có bản đề xuất VN + TH ([[design-rationales/geography-design-rationales/01-country-selection-rationale\|Geo Rationale]]), còn báo CP; chờ team xác nhận phân công; 2026-11-24 theo [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up\|Stand-up 24/11]]: thêm S1-26 → S1-31 (design batch D05 → D18 trừ D16, link PLAN-M1-02) + S1-32 clear pending questions (issue #75 → #81), S1-09 đổi owner sang Bach, biên bản đăng #82 |
| PLAN-M1-02 | Plan | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index\|System Design Walkthrough]] | M1 | [CẦN ĐIỀN] | 🟡 In Progress | PLAN-M1-01 · HO-M1-01 · HO-M1-02 · [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale\|Rationale D02/D03]] · HO-M1-03 · HO-M1-04 | 2026-11-25 | D01 bản nháp chờ review; **D02 v0.3 đã duyệt 2026-11-24** (HO-M1-04, còn N3, N4); **D02** v0.3 và **D03** v0.4 đã sửa theo lượt rà requirement 2026-11-24 (thêm Cloudflare R2 cho ảnh, routing `bookingId`, Search Cache, Discovery x 2, Kafka giữ 1 broker có trade-off, idempotency PayPal; contract PMS sửa thành draft 0.2.1 chưa commit), chờ team review; **D04** v0.1 ERD per service + HO-M1-03 (2026-11-24, chờ review); D04 Pending Decisions: D1, D2 (cấm hủy sau release escrow + circuit breaker PayPal), D4 người dùng chốt 2026-11-24, D3 còn mở; thêm note giải thích sharding; thêm **D18 PMS shared design** (placeholder, chưa design, chờ PMS contract S1-16); D06 → D17 chưa bắt đầu; 2026-11-24 cập nhật D01, D03, Overview, Dependency Matrix theo đề xuất quốc gia S1-02 (VN + TH, shard `vn`/`th`, `country_shard_map`; phương án 3 nước đã bỏ); 2026-11-24 Dependency Matrix cập nhật trạng thái từng design (D04 → 🟡) và cột trạng thái F01 → F09 (F01 → F08 chưa áp dụng); 2026-11-24 gom mọi câu hỏi mở về folder `03-pending-questions/` (10 note, 34 mở / 23 đóng; D04 Pending Decisions chuyển vào, D3 đã chốt PQ-13; D18 P2, P4 → P8 thành PQ-31 → PQ-36); 2026-11-24 Stand-up giao design: Minh D05, D06 (25/11) · D08, D10, D11, D14 (26/11) · D17 (27/11); Hai D07, D09, D12, D13 (25/11) · D15 (26/11) · D18 (27/11); D16 chưa giao; task PLAN-M1-01 S1-26 → S1-32; 2026-11-25 đóng PQ-01, PQ-03 theo CP (thread lưu ở [[assignment-requirements/forum-qna/discussion-03/00-index\|Forum D03]], thầy chưa trả lời), thêm [[assignment-requirements/forum-qna/discussion-04/00-index\|Forum D04]] cho PQ-02, PQ-04 (đã đăng 2026-11-25, chờ thầy), đóng PQ-05; 2026-11-25 Hải rà từng câu S1-32: đóng 11 PQ (22, 27, 28, 29, 31 → 36, 39), còn PQ-16, 30, 38, 42 chờ xác nhận/gửi; đóng thêm PQ-43, PQ-11; nhóm CP còn PQ-09, 40, 41; rationale mới [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|shard + standby]], [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|PMS]]; 2026-11-25 **D05** có [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|walkthrough]] + [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|rationale 06]] (đã push nhánh `feature/minh/d05-S1-26`, chưa mở PR; AGENTS §6.3 #4 → #4c, §6.4); PQ-44 đóng (sửa PS1, PS2: 15 PostgreSQL ở Máy 6, không standby), thêm PQ-46 → PQ-50; PQ-51 đóng (tên chữ Latin hoặc Thái, ICU4J trong Search Service; thêm G11); SDD và ERD v03 làm sau |
| HO-M1-01 | Handoff | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index\|API Contract PP Side]] | M1 | [CẦN ĐIỀN] | 🟡 In Progress | [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale\|Rationale]] | 2026-11-24 | Contract đã merge (PR #1, 2026-11-20); draft 0.2.1 (PMS theo Forum D02, cache city) ở working tree, chờ PR + CP review; còn bằng chứng review TW-M02, task board, chốt city/payment gateway, C4 container; 2026-11-25 thêm việc gửi CP [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PMS]] (PQ-42) và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|tin soạn sẵn]] (chưa gửi) |
| HO-M1-02 | Handoff | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/00-index\|Ultimo Target Tier]] | M1 | [CẦN ĐIỀN] | 🟡 In Progress | [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale\|Rationale]] · PLAN-M2-01 | 2026-11-24 | Quyết định Ultimo 2026-11-21 đã ghi; còn rà C4, data model, API contract và ước lượng M2; thêm link rationale hosting M2 (phương án A chốt 2026-11-25) |
| HO-M1-03 | Handoff | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index\|D04 Data Model & ERD Conventions]] | M1 | [CẦN ĐIỀN] | 🟡 In Progress | PLAN-M1-02 (D04) · HO-M1-01 · [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|Rationale D04]] | 2026-11-25 | ERD v0.1 (Excalidraw), ERD conventions + legend cho CP, 18 state machine; chờ team review (S1-17 → S1-19) và CP đồng ý ký hiệu (S1-14); 2026-11-24 cập nhật SM-02, SM-08, SM-09, SM-10, ERD Conventions B10 theo D1, D2, D4 đã chốt; cần báo CP lỗi cancel mới (handoff mục 5); 2026-11-25 sửa SM-01, 04, 05, 06, 08, 18 theo D05 (ghi qua nhiều instance, đề xuất PQ-48), thêm rationale 06, phạm vi ERD v03 ở PQ-46 |
| HO-M1-04 | Handoff | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-04-d02-system-context-decisions/00-index\|D02 System Context Decisions]] | M1 | [CẦN ĐIỀN] | 🟡 In Progress | PLAN-M1-02 (D02, D03) · HO-M1-01 · [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale\|Rationale D02/D03]] | 2026-11-24 | Người dùng chốt N1 (duyệt C2, C3, C5, C7), N2 (PayPal dùng chung), N5, N6 (CP làm cả 3 bonus); G02, G11 đóng; còn N3 (PR contract PMS), N4 (Q3), bỏ dấu `*` trên sơ đồ L1, gửi xác nhận cho CP |
| PLAN-M2-01 | Plan | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index\|Deployment Research]] | M2 | [CẦN ĐIỀN] | 🟡 In Progress | [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Rationale Hosting]] · PLAN-M1-01 (S1-03 → S1-05) · PLAN-M1-02 (D15) · HO-M1-02 | 2026-11-25 | Tạo từ tài liệu VM 23/11; **phương án A (thuần GCP, 3 tài khoản, 10 VM) chốt 2026-11-25**, B không chọn; giai đoạn hiện tại GĐ0 (🟡); 24 điểm đối chiếu DR-01 → DR-24 (DR-24 đã xử lý); PQ-101 → PQ-119: 16 mở, 3 đóng, 4 chặn GĐ1 (PQ-105, 106, 110, 111); **PQ-119 chốt 2026-11-25**: phương án (d), 15 PostgreSQL + 4 Redis + Elasticsearch ở Máy 6 |

## 2. Quy ước

| Cột | Quy tắc |
|---|---|
| ID | `PLAN-M<n>-<NN>` hoặc `HO-M<n>-<NN>`; `NN` tăng dần trong từng milestone, không tái sử dụng kể cả khi đã hủy |
| Loại | `Plan` hoặc `Handoff` |
| Tiêu đề | Wikilink tới `00-index.md` của folder plan/handoff |
| Owner | Chỉ ghi khi có xác nhận; chưa có thì `[CẦN ĐIỀN]` |
| Trạng thái | ⚪ Draft · 🟡 In Progress · 🔴 Blocked · 🟢 Done · ⚫ Cancelled |
| Liên kết liên quan | Rationale, plan ↔ handoff, clarification hoặc tài liệu kỹ thuật liên quan |
| Cập nhật | Ngày cập nhật dòng gần nhất (`YYYY-MM-DD`) |
| Ghi chú | Việc còn lại hoặc lý do Blocked/Cancelled — ngắn gọn, có căn cứ |

- Thứ tự dòng: theo milestone, rồi Plan trước Handoff, rồi theo `NN`.
- Không xóa dòng: plan/handoff đã xong hoặc hủy thì đổi trạng thái, giữ lại để làm teamwork evidence.

## 🔗 Liên kết kiến thức
- [[AGENTS|Project Rules and State]]
- [[sandbox/planning/00-index|Planning]]
- [[sandbox/handoffs/00-index|Handoffs]]
- [[design-rationales/00-index|Design Rationales]]
