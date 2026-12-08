---
id: PLAN-M1-05
tags: [planning, milestone-1, presentation, interview, slides, mock, pps]
aliases: [Design Interview Slide Mock, Slide Content Mock]
---
# 🧪 PLAN-M1-05 - Mock nội dung slide

> [!abstract] TL;DR
> Mock nội dung cho 15 slide chính và 4 slide backup. Mỗi slide ghi: **thông điệp chính**, chữ hiện trên slide (tiếng Anh), hình dùng lại, ý nói (tiếng Việt) và nguồn. Cuối note là **ngân hàng câu hỏi vấn đáp** theo từng phần. Đây là bản nháp để duyệt, **chưa phải slide**.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/00-index|🏠 PLAN-M1-05]] · ← [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/01-design-interview-slides-plan|Plan]] · → [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/03-pending-questions/00-index|Pending Questions]]

> [!info] Cách đọc mỗi slide
> **🎯 Thông điệp** = câu duy nhất thầy cần nhớ · **🖥️ Trên slide** = chữ hiện ra · **🖼️ Hình** = file dùng lại · **🗣️ Ý nói** = người nói nói gì · **📎 Nguồn** = để trả lời khi bị hỏi sâu.

## 0. Bản đồ deck

```mermaid
flowchart TB
    S00["S00 Title"] --> S01["S01 Agenda + rubric map"]
    S01 --> A["A · S02 → S06<br/>Architecture"]
    A --> B["B · S07 → S09<br/>Feature support"]
    B --> C["C · S10 → S11<br/>Data model"]
    C --> D["D · S12 → S13<br/>Quality"]
    D --> S14["S14 Summary + Q&A"]
    S14 -.-> BK["Backup B1 → B4"]
    style A fill:#1F618D,stroke:#154360,color:#ffffff
    style B fill:#1E8449,stroke:#145A32,color:#ffffff
    style C fill:#935116,stroke:#6E3B0E,color:#ffffff
    style D fill:#6C3483,stroke:#4A235A,color:#ffffff
    style BK fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
```

---

## 1. Mở đầu

### S00 - Title
- 🖥️ **RoomScanner - Provider Portal: Architecture Design** · Squad 9 · Team PP · Milestone 1 Architecture Interview · tên thành viên (PQ-202 của PLAN-M1-04)
- 🗣️ Một câu: "Provider Portal là phía nhà cung cấp chỗ ở của RoomScanner; tụi em thiết kế ở cấp Ultimo cho mọi mảng."

### S01 - Agenda và rubric map
- 🎯 Deck đi theo đúng 4 điều thầy chấm.
- 🖥️ 4 ô: **A. Architecture justification** · **B. Feature support** · **C. Data model justification** · **D. Quality trade-offs** - mỗi ô ghi tên người phụ trách (PQ-502).
- 🖥️ Dòng phụ: *Target tier: Ultimo for all areas · 🎁 = bonus feature*
- 🗣️ Giải thích nhãn 🎁 và nói rõ cái nào là đề xuất sẽ được nói thẳng.
- 📎 [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Rationale 01 Ultimo]]

---

## 2. Phần A - System Architecture Justification

### S02 - System Context
- 🎯 PP là một hệ thống có ranh giới rõ, nói chuyện với 6 hệ thống ngoài.
- 🖥️ Hình context + 3 dòng:
  - Actors: Provider staff (manager, receptionist…)
  - External: **Customer Portal · Shared PMS · Partner Squad · Google Identity · SMTP Email · PayPal Sandbox**
  - Rule: CP ↔ PP via **Kafka `rs.*`** + 2 REST APIs (PP-API-01, PP-API-09)
- 🖼️ `technical-documents/c4/01-context-provider-portal` (bản SVG/PNG)
- 🗣️ Vì sao có PayPal ở PP: escrow nằm phía PP; vì sao Google Identity: PP-LOGIN-U01.
- 📎 [[technical-documents/c4/01-context-provider-portal|C4 L1]] · Rationale 02 SD2, SD10

### S03 - Service decomposition: vì sao 7 microservice
- 🎯 Chia theo bounded context, mỗi dữ liệu đúng một service sở hữu.
- 🖥️ Bảng 7 ô: **Account · Catalogue · Search · Booking · Rating · Event Notification · PMS Integration**
- 🖥️ Khối "Alternatives rejected":
  - IAM ≠ Profile → bị loại: đổi nước cư trú thành saga 2 DB
  - Separate Payment Service → bị loại: escrow thành saga 3 bước
  - Catalogue holds inventory → bị loại: mỗi booking là saga 2 service
- 🖼️ Có thể vẽ lại dạng bảng (không phải C4) hoặc lấy hình F-xx của report
- 🗣️ Nhấn mạnh "loại phương án nào, vì sao" - đây là phần *justification* thầy chấm.
- 📎 [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|Rationale 02]] SD4 → SD6

### S04 - Backend Container
- 🎯 Ultimo backend: Gateway + Discovery + Kafka + DB riêng mỗi service.
- 🖥️ Hình container + legend ngắn:
  - **API Gateway** (JWE check, rate limit, circuit breaker) · **Discovery Service × 2** (Eureka, có credential)
  - **Kafka** dùng chung với CP: `rs.*` liên team, `pp.*` nội bộ
  - **15 PostgreSQL** (4 service shard `vn` / `th` / `global`) · **4 Redis** · **Elasticsearch 🎁** cho FTS
- 🖼️ `technical-documents/c4/02-container-provider-portal.excalidraw.svg` (có thể dùng view 0 overview để chiếu, bản đầy đủ để backup)
- 🗣️ Đi một request: FE → Gateway → service → DB / Kafka.
- 📎 [[technical-documents/c4/02-container-provider-portal|C4 L2 Backend]] · BE-U01 → BE-U09

### S05 - Edge, Security & Resilience
- 🎯 Bảo mật ở cửa vào, fail-closed khi không chắc.
- 🖥️ 5 dòng:
  - Access **JWE 15 min in memory** · refresh **7 days in HttpOnly cookie** (E2)
  - Token revocation store down → **reject with `503`** (E1, fail-closed)
  - Only **Account** issues tokens (signed inside, encrypted outside)
  - Rate limit + circuit breaker per instance at Gateway
  - Lockout: **5 failed logins / 60 s → 15 min**
- 🖼️ Sequence S2 login/refresh/logout (`09-2`) nhỏ bên phải
- 🗣️ Vì sao JWE hai lớp: client không đọc được nội dung, chỉ Account phát được token.
- 📎 [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]] E1 → E13 (PQ-61) · Data model R11, R12

### S06 - Frontend Architecture
- 🎯 Headless + tách UI / hook / service để dùng lại và test độc lập.
- 🖥️
  - Vite + React + TypeScript · React Router · Redux Toolkit · Axios
  - Feature packages: **UI → hook → service** (+ state)
  - **Headless layer**: action button, form field, table, confirm - không import service/state
  - One refresh per browser (`navigator.locks`) · i18n `en` / `vi` / `th`
- 🖼️ `03-container-frontend-for-report.png` (+ backup: `07-component-headless-for-report.png`)
- 📎 [[technical-documents/c4/03-container-frontend|C4 L2 Frontend]] · [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|FE Rationale 02]] F1 → F11 · FE-U01, FE-U02

---

## 3. Phần B - Feature Support Explanation

### S07 - Booking Service component
- 🎯 Booking giữ cả giữ phòng và escrow trong một transaction cục bộ.
- 🖥️
  - 18 components in 4 layers (Controller → Service → Domain ← Repository)
  - Local `room_replica`, `provider_replica`, nightly inventory → no cross-service saga
  - **Escrow 🎁**: money `HELD` → released on **check-in day** (branch timezone)
  - Outbox → Kafka, idempotent consumer
- 🖼️ `04-component-booking-service` SVG
- 🗣️ Đi qua một booking từ CP tới khi tiền được release.
- 📎 [[technical-documents/c4/04-component-booking-service|C4 L3 Booking]] · [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale 08]] · R13 · PP-MONEY-U01

### S08 - Catalogue Service component
- 🎯 Catalogue là service PP nói chuyện trực tiếp với CP về phòng.
- 🖥️
  - 22 components, 4 views (theo CL-03)
  - Owns rooms, branches, images (1-10 images per room, first = cover)
  - Publishes full-state room events for read replicas (Search, Booking)
  - *Why this one, not PMS Integration:* Forum D07 → component diagram must show direct CP communication
- 🖼️ `10-component-catalogue-service` SVG
- 📎 [[technical-documents/c4/10-component-catalogue-service|C4 L3 Catalogue]] · [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]]

### S09 - Feature flows (sequence)
- 🎯 Kiến trúc chạy được các luồng chính, kể cả khi lỗi.
- 🖥️ Hình chính: **S1 Booking → approval → escrow release 🎁**. Bên cạnh 5 thẻ nhỏ:
  - S2 Login / refresh / logout · S3 Booking failover (2 entry points)
  - S4 Search via Elasticsearch + PostgreSQL fallback · S5 PMS creates booking · S6 Publish room to PMS
- 🖼️ `09-1-sequence-booking-approval-escrow.excalidraw.svg`
- 🗣️ Chỉ đi S1 kỹ; S3, S4 dùng làm cầu nối sang phần Resilience.
- 📎 [[technical-documents/c4/09-sequence-feature-flows|C4 Note 09]] · [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale|Rationale 10]]

---

## 4. Phần C - Data Model Justification

### S10 - Data model per service
- 🎯 Mỗi service một ERD, tham chiếu chéo bằng ID chứ không bằng khóa ngoại.
- 🖥️ 6 quyết định, mỗi cái một dòng "decision → why":
  - Cross-service ref = `RF` column + stub (dashed) → no shared DB
  - **Outbox + processed_message** in every DB → no lost events, idempotent
  - **Directory + shard by country** (`vn`, `th`) → hot path hits one shard
  - Local replicas in Booking → holding a room is one local transaction
  - **JSONB snapshot** at decision time → policy change does not alter old bookings
  - State machine table for every `status` · soft delete vs archive table for rooms
- 🖼️ ERD tổng của report (F02) - chờ PQ-505
- 📎 [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale 03]] R1 → R16

### S11 - Storage strategy
- 🎯 Đúng kho cho đúng việc, có đường lùi.
- 🖥️
  - **15 PostgreSQL**: each shard and each `global` part is its own instance
  - **Elasticsearch 🎁** only for FTS `ANY`, falls back to PostgreSQL
  - **Redis**: search cache invalidated by **city version**, login counter (sliding window)
  - Names accept Latin + Thai script
  - Trade-off: **no hot standby** - volume + WAL + nightly backup outside the data VM
- 📎 [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Rationale 06]] · [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Rationale 04]]

---

## 5. Phần D - System Quality Justification

### S12 - Quality matrix (6 thuộc tính)
- 🎯 Mỗi thuộc tính đều có điểm mạnh **và** cái giá.
- 🖥️ Bảng 6 hàng × 2 cột (lấy từ D17, rút gọn):

| Attribute | Strength | Limitation |
|---|---|---|
| Maintainability | One owner per data; FE UI / hook / service + headless | 7 services + infra for a small team |
| Extensibility | PMS only via PMS Integration; add country / replica without touching source | Adding a country touches many parts |
| Resilience | Booking survives one instance down; Search falls back to PostgreSQL | No standby: data VM down → PP down; Kafka 1 broker |
| Scalability | Shard by country; Search scales apart from Booking | Data tier on one VM; single Gateway rate-limit counter |
| Security | Only Account issues tokens, fail-closed revocation; per-service DB credentials | Public image URLs; static partner API key |
| Performance | City-versioned search cache; route-based code splitting | Cached pages may lag; 2 crypto layers per request |

- 📎 [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/01-quality-attributes-walkthrough|D17 Walkthrough]] · [[design-rationales/architecture-design-rationales/13-quality-attribute-justification-rationale|Rationale 13]]

### S13 - Limitations và hướng xử lý
- 🎯 Tụi em biết điểm yếu nằm ở đâu và vì sao chấp nhận.
- 🖥️ 3 điểm, mỗi điểm: *why accepted → mitigation → next step (M2)*
  - Data VM is a single point of failure → free-tier VM budget → backup + snapshot before demo
  - Kafka 1 broker, RF 1 → lecturer confirmed shared broker is enough (Forum D02) → outbox keeps messages
  - Single Gateway → same as above → path to add instances described in D17 Scalability L2
- 🗣️ Câu chốt: "Số tải là **ước tính**, chưa đo; sẽ đo ở M2."
- 📎 D17 §9 Chuẩn bị vấn đáp

---

## 6. Kết

### S14 - Summary + Q&A
- 🖥️ 4 dòng tương ứng 4 phần rubric (một câu mỗi phần) + "Questions?"
- 🗣️ Mời thầy hỏi; người phụ trách từng mảng trả lời theo bảng owner.

---

## 7. Slide backup (chỉ mở khi bị hỏi)

| Slide | Nội dung | Nguồn |
|---|---|---|
| B1 Deployment (M2) | 10 VM, 3 GCP accounts, Docker Compose, k3s bonus; Cloud Monitoring / Logging | [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment]] · Rationale 05, 09, 11 |
| B2 Bonus features 🎁 | Escrow, event notification for favourites, FTS | CL-01 · Integration rationale 05 |
| B3 Integration CP / PMS | Kafka request/response, correlation, resend; PMS via `pms.*` | [[design-rationales/integration-design-rationales/03-messaging-integration-rationale\|Messaging rationale]] · PMS rationale 02, 04 |
| B4 Teamwork | Board, PR, review evidence (nếu thầy hỏi) | PLAN-M1-03 slide cũ |

---

## 8. Ngân hàng câu hỏi vấn đáp (để tập)

> [!tip] Cách tập
> Mỗi người bốc ngẫu nhiên 3 câu **ngoài** mảng mình phụ trách và trả lời trong 30 giây. Trả lời ngắn có sẵn ở D17 §9 và các rationale.

| Phần | Câu thầy có thể hỏi | Ý trả lời ngắn | Nguồn |
|---|---|---|---|
| A | Vì sao microservices mà không modular monolith? | Ultimo yêu cầu BE-U01 → U09; ranh giới theo bounded context | Rationale 01, 02 |
| A | Vì sao không có Payment Service riêng? | Escrow thành saga 3 bước; Booking cần gọi PayPal trực tiếp | Rationale 02 SD6 |
| A | Token bị đánh cắp thì sao? | Access 15 phút trong bộ nhớ, refresh HttpOnly, thu hồi theo phiên | Rationale 07 |
| A | Revocation store chết thì sao? | Fail-closed, trả `503` - chọn an toàn hơn sẵn sàng | Rationale 07 E1 |
| B | Hai khách đặt cùng phòng cùng lúc? | Tồn kho theo đêm là bản sao cục bộ trong Booking, giữ phòng là một transaction | Rationale 03 R8 |
| B | Instance Booking chết giữa chừng? | Hai cửa vào (Gateway, Kafka) đều failover - sequence S3 | C4 09-3 |
| B | Vì sao chọn Catalogue làm component #2? | Forum D07 yêu cầu thể hiện giao tiếp trực tiếp với CP | Rationale 15 |
| C | Vì sao shard theo nước? | Đường nóng chỉ đụng một shard; directory định tuyến | Rationale 03 R7, D17 Scalability S1 |
| C | Mất Kafka có mất booking không? | Không - booking đã commit ở DB, message chờ ở outbox | D17 §9 |
| C | Vì sao lưu JSONB snapshot? | Đổi chính sách không ảnh hưởng booking cũ | Rationale 03 R9 |
| D | Chịu được bao nhiêu request/s? | Chưa đo; số CPU là ước tính, đo ở M2 | D17 §9 |
| D | Elasticsearch có giảm tải máy dữ liệu không? | Không, cùng máy; nó tách phần khớp chữ khỏi PostgreSQL | D17 §9 |
| D | Vì sao chấp nhận Gateway một instance? | Forum D02 xác nhận đủ; cái giá nêu ở Scalability L2 | D17 §9 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/01-design-interview-slides-plan|PLAN-M1-05 Plan]]
- [[sandbox/planning/plan-milestone-1/plan-m1-05-design-interview-slides/03-pending-questions/00-index|PLAN-M1-05 Pending Questions]]
- [[technical-documents/c4/00-index|C4 Architecture]]
- [[design-rationales/00-index|Design Rationales]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
