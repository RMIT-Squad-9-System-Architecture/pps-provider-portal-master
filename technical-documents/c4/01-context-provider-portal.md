---
tags: [c4, context, system-context, architecture, pps]
aliases: [Provider Portal System Context, C4 L1 Provider Portal, D02 System Context Diagram]
status: Draft
created: 2026-11-24
design: D02
---
# 🌐 C4 L1 - System Context của Provider Portal

> [!abstract] Tóm tắt
> Sơ đồ System Context (C4 L1) của **Provider Portal** (Team 17, Squad 9), vẽ bằng Excalidraw theo [[c4-rules/00-index|C4 Rules]]. Có đúng một hệ thống in-scope, 2 person (Accommodation Provider, Guest) và 6 hệ thống ngoài/đối tác: Customer Portal, Shared PMS, Partner Squad RoomScanner, Google Identity, Email Service, PayPal Sandbox. Ba boundary nhóm hệ sinh thái: RoomScanner Squad 9 (PP + CP), Third-party services (Google, Email, PayPal), Cross-squad PMS network (Shared PMS + squad đối tác). Trạng thái: **Draft v0.2, chờ team review** trong walkthrough [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough|D02]]. Ba điểm còn là đề xuất (đánh dấu `*` trên sơ đồ): SSO dùng Google, payment gateway là PayPal, PMS chuyển booking của squad đối tác về PP.

**Điều hướng:** [[technical-documents/c4/00-index|🏠 C4 Architecture]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/00-index|D02 Walkthrough]] · Next → D03 [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|Service Decomposition]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sơ đồ]] |
| 2 | [[#2. Element và vai trò]] |
| 3 | [[#3. Quan hệ và traceability]] |
| 4 | [[#4. Spec trước khi vẽ]] |
| 5 | [[#5. Design discussion]] |
| 6 | [[#6. Checklist C4]] |
| 7 | [[#7. Giả định và điểm mở]] |

## 1. Sơ đồ

![[technical-documents/c4/01-context-provider-portal.excalidraw]]

| Hạng mục | Nội dung |
|---|---|
| File sơ đồ | [[technical-documents/c4/01-context-provider-portal.excalidraw\|01-context-provider-portal.excalidraw]] (auto-export SVG để chèn vào report) |
| Level | C4 L1 - System Context: không có container hay component. Có 3 boundary **nhóm hệ sinh thái** (enterprise boundary của C4 chuẩn) theo yêu cầu người dùng 2026-11-24 - xem convention ở §2 |
| Ngôn ngữ | Tên, mô tả, nhãn trên sơ đồ bằng **tiếng Anh** (đề bài tiếng Anh) |
| Ký hiệu | Person `#08427B`, hệ thống in-scope `#1168BD`, hệ thống ngoài/đối tác `#999999`; nét liền = gọi đồng bộ, nét đứt = Kafka; `*` = đề xuất chưa chốt |
| Ngày | 2026-11-24 (v0.2: thêm boundary, bỏ quan hệ CP → PayPal, sửa id text cho plugin Obsidian) |

## 2. Element và vai trò

| id | Element | Loại | Vai trò trong ngữ cảnh | Vì sao có trên sơ đồ |
|---|---|---|---|---|
| `accommodation_provider` | Accommodation Provider | Person | Một tài khoản cho mỗi nhà cung cấp chỗ ở; lễ tân dùng chung tài khoản này (một role `PROVIDER`) | PP SRS 2.1, 2.6; D01 A13 đã chốt 2026-11-24 |
| `guest` | Guest | Person | Khách tìm, đặt, trả tiền và review qua CP; **không** dùng PP trực tiếp | Giúp trace luồng booking end-to-end (M1-P02); khách chỉ tới PP qua CP |
| `provider_portal` | Provider Portal | Software System (in-scope) | Quản lý branch, phòng, booking, giảm giá, gói PMS. Frontend: React SPA (headless UI, FE-U01). Backend: Spring Boot microservices (BE-U01) | ARCH-D01; rule System Context: nêu frontend/backend trong mô tả, không vẽ container |
| `customer_portal` | Customer Portal | Software System (đối tác, Team 18) | Bên trả tiền: search UI, booking, thanh toán, review, sự kiện | PP SRS §3; INT-U01 |
| `shared_pms` | Shared PMS | Software System (dùng chung hai squad, Máy 5) | Kho phòng chia sẻ liên hệ sinh thái | BE-U09, PP-PMS-S02, DEP-U05, Forum D02 §1b |
| `partner_squad` | Partner Squad RoomScanner | Software System (squad khác, sub-region khác) | CP + PP của squad đối tác, cùng nối PMS | PP SRS §1, §3; Forum D02 §1b |
| `google_identity` | Google Identity* | External System (SSO, OIDC) | Nhà cung cấp SSO duy nhất cho đăng ký và đăng nhập | PP-REG-U01, PP-LOGIN-U01; G02 |
| `email_service` | Email Service | External System (SMTP) | Gửi email kích hoạt tài khoản | PP-REG-S03; G02 |
| `payment_gateway` | PayPal Sandbox* | External System (payment gateway) | Tài khoản platform dùng chung: CP authorize + capture; PP release/payout/refund; PP thu phí gói PMS | PP-MONEY-U01, PP-PMS-S01; contract "Escrow operations at Ultimo"; CP K15 |

Boundary (khung nét đứt, không nền, nhãn góc dưới trái):

| id | Boundary | Chứa | Ý nghĩa |
|---|---|---|---|
| `squad_boundary` | RoomScanner Squad 9 [Ecosystem: Team 17 + Team 18] | Provider Portal, Customer Portal | Hệ sinh thái của squad: hai subsystem riêng của hai team (Common §1) |
| `third_party_boundary` | Third-party services [External] | Google Identity, Email Service, PayPal Sandbox | Dịch vụ bên thứ ba, không do squad nào sở hữu |
| `pms_network_boundary` | Cross-squad PMS network [Shared by two squads] | Shared PMS, Partner Squad RoomScanner | Phạm vi liên hệ sinh thái (BE-U09, DEP-U05) |

**Convention đã dùng:** [[c4-rules/02-c4-level-rules#2. Rule theo level|Level Rules]] ghi Context *"No containers, components or boundaries"*. Theo yêu cầu người dùng ngày 2026-11-24, sơ đồ thêm boundary **chỉ để nhóm các software system theo hệ sinh thái** (enterprise/group boundary của C4 chuẩn), không phải system/container boundary, nên vẫn giữ đúng level Context. Ghi rõ điều này khi trình bày (c4-rules/01 §7).

Không vẽ: quan hệ CP → PayPal (authorize + capture là việc của CP, thể hiện trong sơ đồ của CP; bỏ ở v0.2 để sơ đồ không có đường cắt nhau). Kafka, API Gateway, Discovery, Redis (là hạ tầng bên trong, thuộc level Container - D03, D08); admin hệ thống (SRS không có actor admin cho PP); ngân hàng thật (PP-MONEY-M02, PP-MONEY-U01 chỉ yêu cầu sandbox).

## 3. Quan hệ và traceability

| # | Từ → Tới | Nhãn trên sơ đồ | Kiểu | Requirement (covers) |
|---|---|---|---|---|
| 1 | Provider → Provider Portal | Manages account, rooms and bookings [HTTPS] | Đồng bộ | PP-REG-S01, PP-LOGIN-S01, PP-PROFILE-S01, PP-ROOM-S01 → S06, PP-ROOM-M02, PP-DISCOUNT-S01, PP-RATING-S01 |
| 2 | Guest → Customer Portal | Searches, books and reviews [HTTPS] | Đồng bộ | Ngữ cảnh cho PP-SEARCH-*, PP-BOOK-S01 (khách chỉ vào qua CP) |
| 3 | Customer Portal → Provider Portal | Search, quote, book, cancel requests [Kafka] | Kafka request/response | PP-SEARCH-U02, PP-ROOM-U02, PP-BOOK-S01, PP-BOOK-U01, PP-MONEY-S01, INT-U01, INT-U02; topic `rs.search.*`, `rs.booking.*` (contract `02-kafka-topics.md`) |
| 4 | Customer Portal → Provider Portal | Gets cities and booking status [REST/HTTPS] | Đồng bộ | PP-API-01, PP-API-09 là **REST only** theo contract (CP K17); PP-ROOM-S01 |
| 5 | Provider Portal → Customer Portal | Outcomes, rating requests, event notices [Kafka] | Kafka | PP-MONEY-S01, PP-MONEY-U01 (`rs.booking.outcome`), PP-RATING-U01, U02 (`rs.rating.*.request`), PP-EVENT-U01, U02 (`rs.event.notification`) |
| 6 | Provider Portal → Email Service | Sends activation email [SMTP] | Đồng bộ | PP-REG-S03 |
| 7 | Email Service → Provider | Delivers activation link [Email] | Đồng bộ | PP-REG-S03 |
| 8 | Provider Portal → Google Identity | Authenticates provider [OIDC/HTTPS] | Đồng bộ | PP-REG-U01, PP-REG-U02, PP-LOGIN-U01 |
| 9 | Provider Portal → PayPal Sandbox | Releases or refunds escrow; charges PMS fee [HTTPS] | Đồng bộ | PP-MONEY-U01 (thao tác 3, 4, 5), PP-PMS-S01 |
| 10 | ~~Customer Portal → PayPal Sandbox~~ | Bỏ ở v0.2 | - | Thao tác 1, 2 của PP-MONEY-U01 do CP làm, thể hiện ở sơ đồ CP |
| 11 | Provider Portal → Shared PMS | Publishes shared rooms [Kafka] | Kafka | PP-PMS-S02, BE-U09, Forum D02 §1b |
| 12 | Shared PMS → Provider Portal | Forwards partner bookings* [Kafka] | Kafka | PP-PMS-S02 (PMS lưu bản sao + chuyển booking về PP sở hữu phòng - lập trường CP K37, PP chưa chốt) |
| 13 | Customer Portal → Shared PMS | Reads partner-squad rooms [Kafka] | Kafka | BE-U09 phía CP; Forum D02 §1b ("CP needs to get the rooms provided by the other Squad from your PMS") |
| 14 | Partner Squad → Shared PMS | Shares rooms and bookings [Kafka] | Kafka | Forum D02 §1b (cả 4 team của 2 squad nối PMS) |

Đối chiếu ma trận ngược của D01 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#6. Ma trận ngược: sơ đồ → ID|D01 §6]]):

| ID phải thấy ở D02 | Thể hiện ở | Kết quả |
|---|---|---|
| PP-REG-S03 | Quan hệ 6, 7 | ✅ |
| PP-REG-U01, PP-LOGIN-U01 | Quan hệ 8 | ✅ (G02: chọn Google - đề xuất) |
| PP-MONEY-U01 | Quan hệ 9 | ✅ (G02: PayPal - đề xuất theo CP K15) |
| PP-PMS-S01 | Quan hệ 9 (thu phí gói PMS) | ✅ |
| PP-PMS-S02 | Quan hệ 11, 12 | ✅ |
| PP-EVENT-S01 | Quan hệ 5 (PP publish lên topic do CP tạo) | ✅ |
| CP, PMS, squad đối tác | Element `customer_portal`, `shared_pms`, `partner_squad` | ✅ |

## 4. Spec trước khi vẽ

Spec theo [[c4-rules/02-c4-level-rules#4. Spec trước khi vẽ|Level Rules §4]]; `id` trùng với element id trong file Excalidraw (U1).

```json
{ "title": "Provider Portal - System Context",
  "elements": [
    { "id": "accommodation_provider", "kind": "person", "external": false, "name": "Accommodation Provider", "desc": "One provider account, also used by the receptionist", "covers": ["PP-REG-S01", "PP-ROOM-S01", "PP-ROOM-M02"] },
    { "id": "guest", "kind": "person", "external": false, "name": "Guest", "desc": "Searches, books, pays for and reviews accommodation", "covers": ["PP-BOOK-S01"] },
    { "id": "provider_portal", "kind": "system", "external": false, "name": "Provider Portal", "desc": "Manages branches, rooms, bookings, discounts and PMS subscription; React SPA + Spring Boot microservices", "covers": ["ARCH-D01"] },
    { "id": "customer_portal", "kind": "system", "external": true, "name": "Customer Portal", "desc": "Guest search, booking, payment, reviews and events", "covers": ["INT-U01"] },
    { "id": "shared_pms", "kind": "system", "external": true, "name": "Shared PMS", "desc": "Stores rooms shared across RoomScanner ecosystems", "covers": ["BE-U09", "PP-PMS-S02"] },
    { "id": "partner_squad", "kind": "system", "external": true, "name": "Partner Squad RoomScanner", "desc": "Customer and Provider Portals of the partner squad", "covers": ["BE-U09"] },
    { "id": "google_identity", "kind": "system", "external": true, "name": "Google Identity", "desc": "Provider sign-up and sign-in with Google", "covers": ["PP-REG-U01", "PP-LOGIN-U01"] },
    { "id": "email_service", "kind": "system", "external": true, "name": "Email Service", "desc": "Delivers account activation emails", "covers": ["PP-REG-S03"] },
    { "id": "payment_gateway", "kind": "system", "external": true, "name": "PayPal Sandbox", "desc": "Escrow capture, release, refund; PMS fee payment", "covers": ["PP-MONEY-U01", "PP-PMS-S01"] } ],
  "rels": [
    { "from": "accommodation_provider", "to": "provider_portal", "label": "Manages account, rooms and bookings", "tech": "HTTPS", "dir": "D" },
    { "from": "guest", "to": "customer_portal", "label": "Searches, books and reviews", "tech": "HTTPS", "dir": "D" },
    { "from": "customer_portal", "to": "provider_portal", "label": "Search, quote, book, cancel requests", "tech": "Kafka", "covers": ["PP-SEARCH-U02", "PP-BOOK-U01"] },
    { "from": "customer_portal", "to": "provider_portal", "label": "Gets cities and booking status", "tech": "REST/HTTPS" },
    { "from": "provider_portal", "to": "customer_portal", "label": "Outcomes, rating requests, event notices", "tech": "Kafka", "covers": ["PP-MONEY-S01", "PP-RATING-U01", "PP-EVENT-U01"] },
    { "from": "provider_portal", "to": "email_service", "label": "Sends activation email", "tech": "SMTP" },
    { "from": "email_service", "to": "accommodation_provider", "label": "Delivers activation link", "tech": "Email" },
    { "from": "provider_portal", "to": "google_identity", "label": "Authenticates provider", "tech": "OIDC/HTTPS" },
    { "from": "provider_portal", "to": "payment_gateway", "label": "Releases or refunds escrow; charges PMS fee", "tech": "HTTPS" },
    { "from": "provider_portal", "to": "shared_pms", "label": "Publishes shared rooms", "tech": "Kafka", "dir": "D" },
    { "from": "shared_pms", "to": "provider_portal", "label": "Forwards partner bookings", "tech": "Kafka" },
    { "from": "customer_portal", "to": "shared_pms", "label": "Reads partner-squad rooms", "tech": "Kafka" },
    { "from": "partner_squad", "to": "shared_pms", "label": "Shares rooms and bookings", "tech": "Kafka" } ] }
```

## 5. Design discussion

Bảy mục bắt buộc theo [[c4-rules/04-c4-review-and-discussion#1. Khung design discussion|C4 Review and Discussion §1]]. Viết bằng tiếng Anh để đưa thẳng vào report M1; ở level Context chỉ nêu quyết định ở mức hệ thống, chi tiết container nằm ở D03/D08.

### 5.1. Cloud data migration

Provider Portal keeps all authoritative provider, room and booking data in its own self-hosted PostgreSQL and Redis stores on the team's backend machines (DEP-U02), so no managed cloud database appears as an external system. Only three kinds of data leave the boundary: guest-payment state in the shared PayPal sandbox platform account, identity assertions from Google, and the shared-room copies published to the Shared PMS on Machine 5. Publishing to the PMS is the main data-residency decision: only squad-agreed room fields and the CP-sourced rating summary are sent, never account or passport data, which limits the security boundary and egress. Keeping hosting on laptops or free-tier VMs (Forum D02 §4) avoids vendor lock-in; the trade-off is that latency between machines depends on tunnels such as ngrok.

### 5.2. Deployment strategy

The system is deployed as separate frontend and backend systems (Common §5): the React SPA on Machine 3, the backend microservices on Machines 1 and 2, Kafka, the API Gateway and the Discovery Service on the shared Machine 4, and the PMS on the shared Machine 5 (DEP-U01 → DEP-U05). Every service is packaged as a Docker image so a teammate can pull and run it on another machine; Docker Compose is the baseline and Kubernetes is the bonus option studied in S1-05. Environments are dev (one laptop with Compose) and a demo/staging environment across the five machines; releases are rolled out service by service, and a previous image tag is the rollback path. Deployment is not assessed at M1, so details are prepared in D15.

### 5.3. Resilience

Asynchronous messaging with Kafka decouples Provider Portal from Customer Portal and the PMS: a request stays in its topic while PP is down, the requester resends with the same `correlationId` after 10 s and backs off 2, 4 and 8 s (contract §8.3), and PP answers each `correlationId` once so resends are idempotent. Every request topic has 3 partitions and is consumed by at least two instances of the responding service in one consumer group, which gives the redundant booking service of PP-BOOK-U01 for CP traffic. Synchronous calls to Google, the email provider and PayPal are wrapped in a timeout, retry with backoff and a circuit breaker so a slow third party fails fast; the login path uses the circuit breaker required by PP-LOGIN-U06 and BE-U08. Rate limiting at the API Gateway protects PP from partner bursts (search 50 rps, booking 10 rps, event 5 rps per partner key, `429` with `Retry-After`). Replication of databases is decided in D05.

### 5.4. Observability

Each container exports metrics, logs and traces with OpenTelemetry, collected by Prometheus, Loki and Tempo and shown in Grafana; the `correlationId` of every Kafka envelope is attached to logs and traces so a CP request can be followed through PP. Proposed SLOs: 99% of search responses within 2 s, booking outcome delivered to CP within 30 s, and zero lost `rs.booking.outcome` messages (outbox lag alert). Alerts watch consumer lag on `rs.*.request` topics, open circuit breakers and failed PayPal operations.

### 5.5. Multi-tenancy

Not needed: Provider Portal serves one squad's own marketplace, and each provider is an account with role `PROVIDER` inside the same organisation, so isolation between providers is ordinary authorisation (a provider only reads and changes its own branches, rooms and bookings), not tenancy. The lecturer confirmed that the two countries are where accommodation is located and are not tenants (Forum D02 §1a).

### 5.6. Security service

Identity is handled inside Provider Portal by an Account (identity) service: local accounts log in with email or phone and password, SSO accounts log in through Google OIDC, and in both cases the backend issues an application JWE access token with a refresh token (PP-LOGIN-M01, U01, U02). The API Gateway validates the JWE and checks the dedicated Redis revocation store (PP-LOGIN-M03, M04) before routing, and each service re-checks the claims it needs. Customer Portal is a trusted partner authenticated with a partner key on REST and with SASL credentials and ACLs on Kafka (INT-M03). PayPal keys, SMTP credentials and the Google client secret are environment variables registered in `technical-documents/devops/` and never committed; traffic uses HTTPS/TLS and databases are encrypted at rest where the host supports it.

### 5.7. Instances and scaling

Not shown at Context level: the diagram has one software system and no containers, so it carries no instance counts. The minimum instance counts are fixed in the D03 service decomposition view (Account Service x 2, Booking Service x 2, Search Service x 2, other services x 1) and drawn as stacked boxes in the D08 container diagram.

## 6. Checklist C4

Theo [[c4-rules/03-excalidraw-c4-drawing#6. Checklist trước khi lưu sơ đồ|Excalidraw §6]]:

- [x] Vẽ bằng Excalidraw, file nằm trong `technical-documents/c4/` và đã cập nhật index
- [x] Đúng level: Context không có container, component; 3 boundary chỉ nhóm hệ sinh thái (convention ghi ở §2)
- [x] Mọi quan hệ có nhãn động từ và công nghệ (công nghệ ghi kèm để trace kênh REST/Kafka theo ARCH-D05)
- [x] Mọi element có ít nhất một quan hệ; sơ đồ là một đồ thị liên thông
- [ ] L1 (đủ 4 layer): không áp dụng ở level Context - kiểm tra ở D10, D11
- [ ] L2 (`Discovery Service`): không áp dụng ở level Context - đã có ở D03 view và phải có ở D08
- [x] Multi-instance MI-1 → MI-9: không áp dụng (không có container)
- [x] Có legend (gồm ký hiệu boundary), màu đủ tương phản, không dùng emoji, bật `excalidraw-autoexport: svg`
- [x] Id của text dài đúng 8 ký tự (plugin Excalidraw đọc `^id` theo đúng 8 ký tự) - v0.1 dùng id dài, có `_` làm plugin gộp sai text

## 7. Giả định và điểm mở

| # | Điểm | Trạng thái | Việc cần làm |
|---|---|---|---|
| O1 | SSO provider = **Google** (PP-REG-U01 cho chọn Google, Microsoft hoặc Facebook) | Đề xuất (G02) | Team PP chốt ở walkthrough D02; nếu đổi chỉ đổi tên element |
| O2 | Payment gateway = **PayPal Sandbox**, một tài khoản platform dùng chung, mỗi team một REST app | Lập trường CP (K15, R-03); PP chưa xác nhận | Chốt ở S1-14; ghi vào contract mục "open item: gateway choice" |
| O3 | Email Service: chưa chọn nhà cung cấp SMTP cụ thể | Đề xuất: SMTP sandbox (ví dụ Mailtrap) cho dev | Chốt khi làm devops registry |
| O4 | PMS lưu bản sao phòng và **chuyển booking** về PP sở hữu phòng (quan hệ 12) | Lập trường CP K37; Q3 chưa chốt | Chốt trong PMS contract với squad đối tác (S1-16, S2-11) |
| O5 | CP nối PMS trực tiếp (quan hệ 13) - **mâu thuẫn** với `pp-provided/04-cross-ecosystem-pms.md` của contract ("CP never connects to the PMS") | Forum D02 (23/11) mới hơn contract (20/11) → theo forum (AGENTS §3e.2) | Sửa file contract PMS trong PR tiếp theo |
| O6 | Tên squad đối tác và sub-region chưa biết | Chờ phân squad đối tác | Cập nhật tên element `partner_squad` khi có |

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/00-index|C4 Architecture]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough|D02 - System Context Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 - Service Decomposition Walkthrough]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|System Context and Service Decomposition Rationale]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]]
- [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
