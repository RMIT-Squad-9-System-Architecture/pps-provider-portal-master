---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, c4, data-model, pps]
aliases: [PLAN-M1-02 Overview, System Design Walkthrough Plan]
status: Draft
created: 2026-11-24
---
# 🧭 PLAN-M1-02 - Lộ trình walkthrough thiết kế Provider Portal

> [!abstract] Tóm tắt
> Danh sách **18 hạng mục thiết kế** (D01 → D18; D18 PMS bổ sung 2026-11-24, placeholder) của Provider Portal ở cấp **Ultimo** (AGENTS §3b), xếp theo thứ tự phụ thuộc để team walkthrough lần lượt từng design. Mỗi hạng mục có một folder con riêng trong plan này để ghi thảo luận và quyết định; sản phẩm cuối chuyển sang `technical-documents/` và `design-rationales/`. Plan này là lớp **thiết kế** của các task đã có trong [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01]], không thay thế phân công ở đó.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|🏠 PLAN-M1-02]] · [[sandbox/status-tracking|Status Tracking]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Mục tiêu và căn cứ]] |
| 2 | [[#2. Thứ tự walkthrough]] |
| 3 | [[#3. Danh sách design]] |
| 4 | [[#4. Độ phủ deliverable Milestone 1]] |
| 5 | [[#5. Quy trình walkthrough một design]] |
| 6 | [[#6. Câu hỏi mở cần chốt trong walkthrough]] |

## 1. Mục tiêu và căn cứ

| Hạng mục | Nội dung |
|---|---|
| Mục tiêu | Thiết kế đủ data model + C4 FE/BE + justification cho Provider Portal ở cấp Ultimo, trace được tới mọi ID `PP-*` và ID kiến trúc, để đạt dải Excellent của rubric Functional Requirements (3.5) và Architecture Design (4) |
| Cấp độ | Ultimo cho Backend, Frontend, Tích hợp; Deployment chỉ chuẩn bị cho M2 (AGENTS §3b, Forum D02 §3b) |
| Hạn | Freeze toàn bộ sơ đồ **01/12/2026**; nộp **18:00 04/12/2026** (theo PLAN-M1-01) |
| Requirement nguồn | [[assignment-requirements/vi/03-provider-portal-srs-vi\|PP SRS]], [[assignment-requirements/vi/01-common-requirements-vi\|Common Requirements]] §2, §5 → §7, [[assignment-requirements/milestone-1/01-milestone-1-overview\|Rubric M1]] |
| Clarifications | [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]] (4 ID bonus) - [[assignment-requirements/clarifications/00-index\|Clarifications]] |
| Forum đang hiệu lực | [[assignment-requirements/forum-qna/discussion-01/03-interpretation\|Forum D01]] (ERD một ký hiệu, boundary theo service, gộp CP + PP) · [[assignment-requirements/forum-qna/discussion-02/03-interpretation\|Forum D02]] (PP publish phòng lên PMS, quốc gia = nơi chỗ ở tọa lạc, Máy 4 dùng chung) |
| Địa lý (S1-02) | Đề xuất **Đông Nam Á, Việt Nam + Thái Lan**; `cityCode` = đơn vị hành chính cấp 1; shard `vn`, `th`; Strategy `CountryAddressPolicy` theo quốc gia - [[design-rationales/geography-design-rationales/01-country-selection-rationale\|Geo Rationale G1-G8]] · [[design-rationales/geography-design-rationales/03-administrative-division-model\|Geo Model]] (chờ team + CP duyệt) |
| Quy tắc C4 | Excalidraw theo [[c4-rules/00-index\|C4 Rules]]; chạy check L1, L2 và quy tắc multi-instance MI-1 → MI-9 (AGENTS §3a) |
| Liên quan | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index\|HO-M1-01]] (API contract PP side) · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/00-index\|HO-M1-02]] (Ultimo target tier) |

## 2. Thứ tự walkthrough

Đi từ yêu cầu → ranh giới → service → dữ liệu → giao tiếp → sơ đồ container → component → luồng → tổng hợp. Mũi tên liền là phụ thuộc trước khi làm. Mũi tên đứt là tài liệu v1 dùng để chuẩn bị D18. Khi contract S1-16 được chốt, đối chiếu lại D11 và D14 S5/S6.

```mermaid
flowchart TB
    D01["D01 Requirement baseline"] --> D02["D02 System Context"]
    D02 --> D03["D03 Service decomposition"]
    D03 --> D04["D04 Data model per service"]
    D04 --> D05["D05 Data storage strategy"]
    D03 --> D06["D06 Messaging & integration"]
    D03 --> D07["D07 Edge, security, resilience"]
    D05 & D06 & D07 --> D08["D08 BE container"]
    D07 --> D09["D09 FE architecture + container"]
    D08 --> D10["D10 BE comp. Reservation & Payment"]
    D08 --> D11["D11 BE comp. PMS Integration"]
    D09 --> D12["D12 FE comp. business"]
    D12 --> D13["D13 FE comp. headless"]
    D10 --> D12
    D10 & D11 & D12 --> D14["D14 Feature flow traces"]
    D08 & D09 --> D15["D15 Deployment view (M2)"]
    D04 & D08 --> D16["D16 Squad design + data model"]
    D14 & D16 --> D17["D17 Quality attribute justification"]
    D04 & D06 --> D18["D18 PMS shared design"]
    D11 & D14 -. "đầu vào" .-> D18
    style D18 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style D01 fill:#1F618D,stroke:#154360,color:#ffffff
    style D03 fill:#1F618D,stroke:#154360,color:#ffffff
    style D08 fill:#7D3C98,stroke:#4A235A,color:#ffffff
    style D09 fill:#7D3C98,stroke:#4A235A,color:#ffffff
    style D15 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style D17 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 3. Danh sách design

Trạng thái dùng chung với [[sandbox/status-tracking|Status Tracking]]: ⚪ Draft · 🟡 In Progress · 🔴 Blocked · 🟢 Done · ⚫ Cancelled. Cột "Task" trỏ tới task trong PLAN-M1-01 (owner theo phân công đề xuất ở đó, chưa xác nhận). Mọi design D01 → D18 thuộc **Sprint 1** (người dùng chốt 2026-11-30): task S1 là batch design, task S2-04 → S2-13c gắn với design cũng chuyển sang Sprint 1 trên board; S2-01 → S2-03 và từ S2-14 trở đi giữ Sprint 2. Sprint 1 kết thúc 2026-11-30 khi chưa design nào 🟢, nên mọi task design carry-over sang Sprint 2 (cột Sprint ghi `Sprint 1 → 2`).

| ID | Design | Câu hỏi chính cần chốt | Requirement | Phụ thuộc | Task | Đầu ra cuối | Sprint | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| D01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index\|Requirement baseline & traceability]] | Danh sách đủ ID `PP-*` Ultimo **và** ID cấp dưới còn hiệu lực; cách xử lý các điểm bất thường của SRS; khung ma trận ID → service → entity → sơ đồ | AGENTS §3b.2, M1-P01, PP SRS | - | S1-22 | `technical-documents/SRS/` | Sprint 1 → 2 | 🟡 In Progress |
| D02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/00-index\|System Context (C4 L1)]] | Actor (provider, lễ tân, admin?), ranh giới PP ↔ CP ↔ PMS dùng chung ↔ squad partner, hệ thống ngoài (payment sandbox, email, ...) | ARCH-D01, M1-P02, PP SRS §1, §3 | D01 | S1-06 | `technical-documents/c4/` | Sprint 1 → 2 | 🟡 In Progress |
| D03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/00-index\|Service decomposition]] | Bounded context và danh sách microservice; service nào sở hữu dữ liệu nào; tương tác sync (gateway) vs async (Kafka) | BE-U01, BE-U02, BE-U03 | D01, D02 | S1-06 | `design-rationales/architecture-design-rationales/`, `technical-documents/sdd/` | Sprint 1 → 2 | 🟡 In Progress |
| D04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index\|Data model per service]] | Entity, quan hệ, khóa; ký hiệu ERD chung với CP; quy ước tham chiếu liên service; quốc gia gắn địa chỉ chỗ ở | M1-D01, M1-P01, BE-U03, Forum D01, Forum D02 §1a | D03 | S1-17, S1-18, S1-19, S1-06 | `technical-documents/sdd/` | Sprint 1 → 2 | 🟡 In Progress (v0.1 ERD + HO-M1-03, chờ review) |
| D05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index\|Data storage strategy]] | DB engine mỗi service; shard Primary Resource (reservation); FTS trên shard cho search; Redis cache + invalidation | BE-U03, BE-M07, BE-M08, PP-SEARCH-*, PP-BOOK-* | D04 | S1-06, S1-26 | `technical-documents/sdd/`, rationale | Sprint 1 → 2 | 🟡 In Progress (walkthrough + [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|rationale 06]], chờ review; SDD PQ-49) |
| D06 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/00-index\|Messaging & integration (Kafka)]] | CP/PP/PMS, request/response, retry, DLT, dựng bản sao và ACL | BE-U02, BE-U09, INT-M03/U01–U03, PP SRS §3 | D03, D05, PQ-32 | S1-26, S1-15, S1-16, S2-11 | Walkthrough, rationale 03, catalog pp.* | Sprint 1 → 2 | 🟡 Có nội dung; PQ-52 ✅ 2026-11-30, chờ PQ-53–55 |
| D07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/00-index\|Edge, security & resilience]] | API Gateway routing; Service Discovery có credential; rate limit (phạm vi, ngưỡng, cửa sổ, phản hồi); circuit breaker login; fallback khi hết instance; JWE; booking failover | BE-U04 → BE-U08, PP-LOGIN-*, PP-BOOK-U* | D03, D05 §8, D06 §8 | S1-20, S1-29 | `technical-documents/sdd/`, rationale | Sprint 1 → 2 | 🟡 In Progress (có nội dung, team duyệt 2026-11-28, PQ-61) |
| D08 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index\|Backend container diagram]] | Một sơ đồ backend từ D03, D05, D06, D07; multi-instance và truy vết luồng tính năng | ARCH-D01, ARCH-D05, ARCH-D06, M1-P02, BE-U01 → BE-U09 | D03, D05, D06, D07 | S1-20, S1-27, S2-09 | `technical-documents/c4/` | Sprint 1 → 2 | 🟡 v2 có D07 (2026-11-26), chờ review; D07 đã duyệt (PQ-61, quota K75) |
| D09 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index\|Frontend architecture & container diagram]] | Headless component; tầng UI / hook / service / state; FE chỉ gọi qua gateway; đúng 1 FE container | ARCH-D01, FE-U01, FE-U02, FE-L01 → FE-L05 | D07 | S1-21, S1-29, S2-10 | `technical-documents/c4/`, `design-rationales/frontend-design-rationales/` | Sprint 1 → 2 | 🟡 In Progress (có nội dung và sơ đồ v1, team duyệt 2026-11-28, PQ-58) |
| D10 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index\|BE component #1 - Reservation & Payment/Escrow]] | Component bên trong service; đường đi tới CP (partner) và payment gateway (hệ thống ngoài); check L1 | ARCH-D02, ARCH-D04, ARCH-D05, PP-BOOK-*, PP-MONEY-* | D08 | S1-27, S2-05 | `technical-documents/c4/` | Sprint 1 → 2 | 🟡 v1 (2026-11-26): component diagram, walkthrough, rationale 08; chờ review |
| D11 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index\|BE component - PMS Integration (thiết kế tham chiếu)]] | Component bên trong PMS Integration Service (chốt 2026-11-24 theo PQ-15; từ 2026-12-02 không còn là sơ đồ ARCH-D02, D20 thay theo Forum D07, D10): publish phòng lên PMS qua Kafka, nhận booking PMS chuyển về, gói PMS 200 USD/năm | ARCH-D02, ARCH-D04, ARCH-D05, PP-PMS-S01, PP-PMS-S02, BE-U09, INT-U01 → INT-U03 (dữ liệu phòng PP-ROOM-* chỉ chuyển tiếp từ Catalogue) | D08 | S1-27, S2-06 | `technical-documents/c4/` | Sprint 1 → 2 | 🟡 v1 (2026-11-26): component diagram, walkthrough, rationale 12; chờ review |
| D12 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/00-index\|FE component #1 - business component]] | Chọn component nghiệp vụ (đề xuất: duyệt booking); UI / hook / service / state bên trong | ARCH-D03, FE-U01, FE-L01 → FE-L05 | D09, D10 | S1-29, S2-07 | `technical-documents/c4/` | Sprint 1 → 2 | 🟡 In Progress (có nội dung và sơ đồ v1, team duyệt 2026-11-28, PQ-59) |
| D13 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/00-index\|FE component #2 - headless component]] | Headless component của D12; tách behavior khỏi render; ≥ 2 phần tử UI chung + 2 component nghiệp vụ dùng headless | ARCH-D03, FE-U01, FE-U02 | D12 | S1-29, S2-08 | `technical-documents/c4/` | Sprint 1 → 2 | 🟡 In Progress (có nội dung và bản vẽ làm việc, team duyệt 2026-11-28, PQ-59; sơ đồ chính thức S2-08) |
| D14 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index\|Feature flow traces]] | Sáu sequence về booking/escrow, phiên đăng nhập, failover Booking, Elasticsearch/B1, PMS create và publish phòng. Các luồng còn lại ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|walkthrough §7]] | M1-P02, rubric Presentation | D10, D11, D12 | S1-27 (#76), S2-12a → S2-12c | [[technical-documents/c4/09-sequence-feature-flows\|C4 Note 09]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough\|walkthrough D14]] · [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale\|rationale 10]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index\|HO-M1-10]] | Sprint 1 → 2 | 🟡 In Progress (v1, chờ review) |
| D15 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index\|Deployment view (chuẩn bị M2)]] | Map container lên Máy 1 → 6; Docker; Kubernetes (điểm cộng) | DEP-U01 → DEP-U06, Forum D02 §4 | D08, D09 | S1-30, S1-03 → S1-05 | `technical-documents/c4/`, `technical-documents/devops/` | Sprint 1 → 2 | 🟡 In Progress (v1 vào `main` 2026-11-28; V6 → V12 duyệt, PQ-63) |
| D16 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d16-squad-design-data-model/00-index\|Squad system design + data model (CP + PP)]] | Gộp ERD và system design với team CP; một ký hiệu; ảnh lớn thì hyperlink | M1-D01, Forum D01 Q4 | D04, D08 | S1-14, S2-04 | `technical-documents/sdd/`, report | Sprint 1 → 2 | 🟡 In Progress (ERD PP cho squad data model vào `main` 2026-11-29, PR #103; system design gộp chưa có) |
| D17 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/00-index\|Quality attribute justification]] | 2 ưu điểm + 2 hạn chế cho mỗi: maintainability, extensibility, resilience, scalability, security, performance - ví dụ cụ thể từ D03 → D16 | M1-P03, rubric Functional Requirements (3) | D14, D16 | S1-28 (#77), S2-13a → S2-13c | Report M1, `design-rationales/` | Sprint 1 → 2 | 🟡 In Progress (PR #101 chờ review) |
| D18 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index\|PMS shared design]] (bổ sung 2026-11-24, **placeholder**) | Rà trách nhiệm từng team, nơi host, dữ liệu PMS lưu hoặc chuyển tiếp, topic và thanh toán booking đối tác. D11 mô tả component theo PQ-35. D14 S5/S6 mô tả các bước tạo booking và publish phòng để đối chiếu khi chốt contract. | BE-U09, PP-PMS-S01, S02, INT-U01 → INT-U03, TW-S06, Forum D02 §1b | D04, D06 · D11, D14 S5/S6 · PMS contract S1-16 | S1-31, S1-16, S2-11 | PMS contract, `technical-documents/external-systems/`, rationale | Sprint 1 → 2 | 🟡 Walkthrough và bản nháp PMS contract 2026-11-28; chờ Squad 10 |

## 4. Độ phủ deliverable Milestone 1

| Deliverable bắt buộc | Requirement | Design |
|---|---|---|
| Đúng 1 BE container + đúng 1 FE container | ARCH-D01 | D08, D09 |
| Đúng 2 BE component (giao tiếp nội bộ + partner + hệ thống ngoài) | ARCH-D02 | D10, D20 (D11 là tham chiếu) |
| Đúng 2 FE component (business + headless của nó) | ARCH-D03, FE-U01 | D12, D13 |
| Data model hoàn chỉnh, giải thích entity / quan hệ / độ phủ tính năng | M1-D01, M1-P01 | D04, D05 |
| Squad data model + squad system design | M1-D01, Forum D01 Q4 | D16 |
| Trace luồng tính năng qua container | M1-P02 | D08, D14 |
| 2 ưu + 2 nhược × 6 thuộc tính chất lượng | M1-P03 | D17 |
| Trace mọi ID `PP-*` | AGENTS §3b.2 | D01 (cập nhật liên tục tới D17) |
| Nền tảng cho M2 (không chấm ở M1) | DEP-U* | D15 |

## 5. Quy trình walkthrough một design

```mermaid
flowchart LR
    A["1. Đọc đầu vào<br/>requirement, forum, design trước"] --> B["2. Thảo luận phương án<br/>trong folder Dxx"]
    B --> C["3. Chốt quyết định<br/>+ rationale"]
    C --> D["4. Vẽ / viết bản chính thức<br/>technical-documents/"]
    D --> E["5. Review chéo<br/>+ check C4 L1/L2"]
    E --> F["6. Cập nhật D01 traceability<br/>+ trạng thái bảng §3"]
    style C fill:#1F618D,stroke:#154360,color:#ffffff
    style F fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

| Bước | Việc làm | Nơi ghi |
|---|---|---|
| 1 | Đọc requirement, forum/clarification liên quan và đầu ra các design phụ thuộc | Folder `Dxx/` (note ghi chú đầu vào) |
| 2 | Liệt kê phương án, trade-off, câu hỏi mở | Folder `Dxx/` |
| 3 | Chốt quyết định, phân biệt **đề xuất** vs **đã duyệt** | `design-rationales/` (AGENTS §4.1) |
| 4 | Vẽ sơ đồ (Excalidraw) hoặc viết tài liệu chính thức | `technical-documents/` (AGENTS §3a.5, §4.2) |
| 5 | Review bởi người khác owner; với C4 chạy check L1, L2, MI | Comment issue/PR (TW-M02) |
| 6 | Cập nhật ma trận D01, đổi trạng thái dòng trong §3 và [[sandbox/status-tracking\|Status Tracking]] khi plan đổi trạng thái | Plan này |

## 6. Câu hỏi mở cần chốt trong walkthrough

Không ghi câu hỏi ở note này. Mọi câu hỏi mở của PLAN-M1-02 nằm ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|📋 Pending Questions]] (Q1 → Q5 cũ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|bảng tra mã gốc]]).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 Index]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/01-overview|PLAN-M1-01 Overview]]
- [[sandbox/status-tracking|Sandbox Status Tracking]]
- [[AGENTS|Project Rules and State]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]]
- [[c4-rules/00-index|C4 Rules]]
