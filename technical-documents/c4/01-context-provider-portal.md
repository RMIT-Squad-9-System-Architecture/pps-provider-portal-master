---
tags: [c4, context, system-context, architecture, pps]
aliases: [Provider Portal System Context, C4 L1 Provider Portal, D02 System Context Diagram]
status: Draft
created: 2026-11-24
design: D02
---
# 🌐 C4 L1 - System Context của Provider Portal

> [!abstract] Tóm tắt
> Sơ đồ System Context (C4 L1) của **Provider Portal** (Team 17, Squad 9), vẽ bằng Excalidraw theo [[c4-rules/00-index|C4 Rules]]. Có đúng một hệ thống in-scope, 2 person (Accommodation Provider, Guest) và 7 hệ thống ngoài/đối tác: Customer Portal, Shared PMS, Partner Squad RoomScanner, Google Identity, Email Service, PayPal Sandbox, Cloudflare R2. Ba boundary nhóm hệ sinh thái: RoomScanner Squad 9 (PP + CP), Third-party services (Google, Email, PayPal, R2), Cross-squad PMS network (Shared PMS + squad đối tác). Trạng thái: **v0.3 đã duyệt 2026-11-24** (người dùng chốt, xem [[sandbox/handoffs/handoffs-milestone-1/ho-m1-04-d02-system-context-decisions/00-index|HO-M1-04]]) trong walkthrough [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough|D02]]. Dấu `*` trên sơ đồ đánh dấu 4 điểm từng là đề xuất. Sau 2026-11-24: SSO Google và PayPal **đã chốt**; PMS chuyển booking về PP đã duyệt về hướng, chi tiết chờ PMS contract (O4); Cloudflare R2 vẫn chờ team review (O3b). Bỏ dấu `*` của Google và PayPal ở lần sửa sơ đồ tới (HO-M1-04 việc tiếp theo).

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
| Ngày | 2026-11-24 (v0.2: thêm boundary, bỏ quan hệ CP → PayPal, sửa id text cho plugin Obsidian. v0.3: thêm Cloudflare R2, Provider → PayPal, PMS → squad đối tác; nhãn Kafka ghi đủ hai chiều request/response) |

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
| `payment_gateway` | PayPal Sandbox* | External System (payment gateway) | Tài khoản platform dùng chung: CP authorize + capture; PP release/payout/refund; PP thu phí gói PMS (provider tự duyệt order trên trang PayPal) | PP-MONEY-U01, PP-PMS-S01; contract "Escrow operations at Ultimo"; CP K15 |
| `object_storage` | Cloudflare R2* | External System (S3-compatible object storage, managed) | Lưu ảnh phòng và logo provider; trả ảnh cho trình duyệt và CP qua URL công khai không hết hạn (CP P1, 2026-11-24) | PP-ROOM-S05, PP-PROFILE-M01; G07; [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale#2. Quyết định đề xuất\|Rationale D02/D03 - SD11]] |

Boundary (khung nét đứt, không nền, nhãn góc dưới trái):

| id | Boundary | Chứa | Ý nghĩa |
|---|---|---|---|
| `squad_boundary` | RoomScanner Squad 9 [Ecosystem: Team 17 + Team 18] | Provider Portal, Customer Portal | Hệ sinh thái của squad: hai subsystem riêng của hai team (Common §1) |
| `third_party_boundary` | Third-party services [External] | Google Identity, Email Service, PayPal Sandbox, Cloudflare R2 | Dịch vụ bên thứ ba, không do squad nào sở hữu |
| `pms_network_boundary` | Cross-squad PMS network [Shared by two squads] | Shared PMS, Partner Squad RoomScanner | Phạm vi liên hệ sinh thái (BE-U09, DEP-U05) |

**Convention đã dùng:** [[c4-rules/02-c4-level-rules#2. Rule theo level|Level Rules]] ghi Context *"No containers, components or boundaries"*. Theo yêu cầu người dùng ngày 2026-11-24, sơ đồ thêm boundary **chỉ để nhóm các software system theo hệ sinh thái** (enterprise/group boundary của C4 chuẩn), không phải system/container boundary, nên vẫn giữ đúng level Context. Ghi rõ điều này khi trình bày (c4-rules/01 §7).

Câu trả lời chuẩn bị sẵn khi bị hỏi "Context không được có boundary": *"These are enterprise (grouping) boundaries from the standard C4 notation, not system or container boundaries. They only group software systems by ownership, so the diagram still has exactly one in-scope system and no containers. We added them so the reader sees at a glance which systems the squad builds, which ones are third-party, and which ones belong to the cross-squad PMS network."* Nếu giảng viên vẫn không chấp nhận, xóa 3 khung nét đứt là đủ, không phải đổi element hay quan hệ nào.

Không vẽ: quan hệ CP → PayPal (authorize + capture là việc của CP, thể hiện trong sơ đồ của CP; bỏ ở v0.2 để sơ đồ không có đường cắt nhau). Kafka, API Gateway, Discovery, Redis (là hạ tầng bên trong, thuộc level Container - D03, D08); admin hệ thống (SRS không có actor admin cho PP); ngân hàng thật (PP-MONEY-M02, PP-MONEY-U01 chỉ yêu cầu sandbox).

## 3. Quan hệ và traceability

| # | Từ → Tới | Nhãn trên sơ đồ | Kiểu | Requirement (covers) |
|---|---|---|---|---|
| 1 | Provider → Provider Portal | Manages account, rooms and bookings [HTTPS] | Đồng bộ | PP-REG-S01, PP-LOGIN-S01, PP-PROFILE-S01, PP-ROOM-S01 → S06, PP-ROOM-M02, PP-DISCOUNT-S01, PP-RATING-S01 |
| 2 | Guest → Customer Portal | Searches, books and reviews [HTTPS] | Đồng bộ | Ngữ cảnh cho PP-SEARCH-*, PP-BOOK-S01 (khách chỉ vào qua CP) |
| 3 | Customer Portal → Provider Portal | Requests, favorites, rating replies [Kafka] | Kafka request/response | Request: `rs.search.*.request`, `rs.booking.{quote,create,cancel,eligibility}.request` (PP-SEARCH-U02, PP-ROOM-U02, PP-BOOK-S01, PP-BOOK-U01, PP-MONEY-S01). Request quote/create mang hạng thành viên Premium của khách (PP-DISCOUNT-S02). Event: `rs.event.favorite` (PP-EVENT-U02). Response cho PP: `rs.rating.*.response` (PP-RATING-U01). INT-U01, INT-U02 (contract `02-kafka-topics.md`) |
| 4 | Customer Portal → Provider Portal | Gets cities and booking status [REST/HTTPS] | Đồng bộ | PP-API-01, PP-API-09 là **REST only** theo contract (CP K17); PP-ROOM-S01 |
| 5 | Provider Portal → Customer Portal | Replies, outcomes, rating requests, event notices [Kafka] | Kafka | Response: `rs.search.*.response`, `rs.booking.*.response` (INT-U02: kênh nhận khác kênh gửi). PP-MONEY-S01, PP-MONEY-U01 (`rs.booking.outcome`), PP-RATING-U01, U02 (`rs.rating.*.request`), PP-EVENT-U01, U02 (`rs.event.notification`) |
| 6 | Provider Portal → Email Service | Sends activation email [SMTP] | Đồng bộ | PP-REG-S03 |
| 7 | Email Service → Provider | Delivers activation link [Email] | Đồng bộ | PP-REG-S03 |
| 8 | Provider Portal → Google Identity | Authenticates provider [OIDC/HTTPS] | Đồng bộ | PP-REG-U01, PP-REG-U02, PP-LOGIN-U01 |
| 9 | Provider Portal → PayPal Sandbox | Releases or refunds escrow; charges PMS fee [HTTPS] | Đồng bộ | PP-MONEY-U01 (thao tác 3, 4, 5), PP-PMS-S01 |
| 10 | ~~Customer Portal → PayPal Sandbox~~ | Bỏ ở v0.2 | - | Thao tác 1, 2 của PP-MONEY-U01 do CP làm, thể hiện ở sơ đồ CP |
| 10b | Provider → PayPal Sandbox | Approves PMS fee payment [HTTPS] | Đồng bộ (redirect trình duyệt) | PP-PMS-S01: provider đăng nhập PayPal và duyệt order 200 USD do PMS Integration tạo; PP capture sau khi duyệt (D03 R3) |
| 11 | Provider Portal → Shared PMS | Publishes shared rooms [Kafka] | Kafka | PP-PMS-S02, BE-U09, Forum D02 §1b |
| 12 | Shared PMS → Provider Portal | Forwards partner bookings* [Kafka] | Kafka | PP-PMS-S02 (PMS lưu bản sao + chuyển booking về PP sở hữu phòng - lập trường CP K37, PP chưa chốt) |
| 13 | Customer Portal → Shared PMS | Reads partner-squad rooms [Kafka] | Kafka | BE-U09 phía CP; Forum D02 §1b ("CP needs to get the rooms provided by the other Squad from your PMS") |
| 14 | Partner Squad → Shared PMS | Shares partner rooms and bookings [Kafka] | Kafka | Forum D02 §1b (cả 4 team của 2 squad nối PMS) |
| 15 | Shared PMS → Partner Squad | Provides PP shared rooms [Kafka] | Kafka | Forum D02 §1b ("PP publishes rooms so customers of both squads can access them"); PP-PMS-S02 |
| 16 | Provider Portal → Cloudflare R2 | Stores and serves images [S3 API/HTTPS] | Đồng bộ | PP-ROOM-S05, PP-PROFILE-M01; Account và Catalogue upload, trình duyệt và CP tải ảnh bằng URL công khai không hết hạn (SD11, CP P1 2026-11-24) |

Đối chiếu ma trận ngược của D01 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#6. Ma trận ngược: sơ đồ → ID|D01 §6]]):

| ID phải thấy ở D02 | Thể hiện ở | Kết quả |
|---|---|---|
| PP-REG-S03 | Quan hệ 6, 7 | ✅ |
| PP-REG-U01, PP-LOGIN-U01 | Quan hệ 8 | ✅ (G02: Google - chốt 2026-11-24) |
| PP-MONEY-U01 | Quan hệ 9 | ✅ (G02: PayPal - chốt 2026-11-24, khớp CP K15) |
| PP-PMS-S01 | Quan hệ 9 (thu phí gói PMS), 10b (provider duyệt thanh toán) | ✅ |
| PP-ROOM-S05, PP-PROFILE-M01 | Quan hệ 16 (Cloudflare R2) | ✅ (G07 - đề xuất SD11) |
| PP-DISCOUNT-S02 | Quan hệ 3 (hạng thành viên đi kèm request quote/create) | ✅ |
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
    { "id": "payment_gateway", "kind": "system", "external": true, "name": "PayPal Sandbox", "desc": "Escrow capture, release, refund; PMS fee payment", "covers": ["PP-MONEY-U01", "PP-PMS-S01"] },
    { "id": "object_storage", "kind": "system", "external": true, "name": "Cloudflare R2", "desc": "Room images and provider logos", "covers": ["PP-ROOM-S05", "PP-PROFILE-M01"] } ],
  "rels": [
    { "from": "accommodation_provider", "to": "provider_portal", "label": "Manages account, rooms and bookings", "tech": "HTTPS", "dir": "D" },
    { "from": "guest", "to": "customer_portal", "label": "Searches, books and reviews", "tech": "HTTPS", "dir": "D" },
    { "from": "customer_portal", "to": "provider_portal", "label": "Requests, favorites, rating replies", "tech": "Kafka", "covers": ["PP-SEARCH-U02", "PP-BOOK-U01", "PP-EVENT-U02", "PP-RATING-U01", "PP-DISCOUNT-S02"] },
    { "from": "customer_portal", "to": "provider_portal", "label": "Gets cities and booking status", "tech": "REST/HTTPS" },
    { "from": "provider_portal", "to": "customer_portal", "label": "Replies, outcomes, rating requests, event notices", "tech": "Kafka", "covers": ["INT-U02", "PP-MONEY-S01", "PP-RATING-U01", "PP-EVENT-U01"] },
    { "from": "provider_portal", "to": "email_service", "label": "Sends activation email", "tech": "SMTP" },
    { "from": "email_service", "to": "accommodation_provider", "label": "Delivers activation link", "tech": "Email" },
    { "from": "provider_portal", "to": "google_identity", "label": "Authenticates provider", "tech": "OIDC/HTTPS" },
    { "from": "provider_portal", "to": "payment_gateway", "label": "Releases or refunds escrow; charges PMS fee", "tech": "HTTPS" },
    { "from": "accommodation_provider", "to": "payment_gateway", "label": "Approves PMS fee payment", "tech": "HTTPS", "covers": ["PP-PMS-S01"] },
    { "from": "provider_portal", "to": "object_storage", "label": "Stores and serves images", "tech": "S3 API/HTTPS", "covers": ["PP-ROOM-S05", "PP-PROFILE-M01"] },
    { "from": "provider_portal", "to": "shared_pms", "label": "Publishes shared rooms", "tech": "Kafka", "dir": "D" },
    { "from": "shared_pms", "to": "provider_portal", "label": "Forwards partner bookings", "tech": "Kafka" },
    { "from": "customer_portal", "to": "shared_pms", "label": "Reads partner-squad rooms", "tech": "Kafka" },
    { "from": "partner_squad", "to": "shared_pms", "label": "Shares partner rooms and bookings", "tech": "Kafka" },
    { "from": "shared_pms", "to": "partner_squad", "label": "Provides PP shared rooms", "tech": "Kafka", "covers": ["PP-PMS-S02"] } ] }
```

## 5. Design discussion

Bảy mục bắt buộc theo [[c4-rules/04-c4-review-and-discussion#1. Khung design discussion|C4 Review and Discussion §1]]. Viết bằng tiếng Anh để đưa thẳng vào report M1; ở level Context chỉ nêu quyết định ở mức hệ thống, chi tiết container nằm ở D03/D08.

### 5.1. Cloud data migration

Provider Portal keeps all authoritative provider, room and booking data in its own self-hosted PostgreSQL and Redis stores on the team's backend machines (DEP-U02), so no managed cloud database appears as an external system. Four kinds of data leave the boundary: guest-payment state in the shared PayPal sandbox platform account, identity assertions from Google, the shared-room copies published to the Shared PMS on Machine 5, and room images and provider logos, which are the one data set deliberately moved to a managed cloud store, Cloudflare R2.

Images move to R2 because binary files do not belong in the relational databases (Common Requirements only allow MySQL, MongoDB or PostgreSQL as databases, and R2 is object storage, not a database), because R2 charges no egress fees, so serving photos to Customer Portal's guests costs nothing per view, and because browsers download images straight from R2 through public, non-expiring URLs (so Customer Portal can cache search pages, event suggestions and order snapshots) instead of through the laptops and ngrok tunnels, which removes the heaviest traffic from the slowest link. Images are public listing content and carry no personal data, so data residency and compliance are not affected. Vendor lock-in is limited because the services use the standard S3 API: switching to AWS S3 or a self-hosted MinIO only changes the endpoint and credential variables. The trade-off is a dependency on an internet service during the demo; uploads fail fast through a circuit breaker, and pages still render with a placeholder when an image cannot load.

Publishing to the PMS is the main data-residency decision for business data: only squad-agreed room fields and the CP-sourced rating summary are sent, never account or passport data, which limits the security boundary and egress. Keeping compute on laptops or free-tier VMs (Forum D02 §4) avoids vendor lock-in; the trade-off is that latency between machines depends on tunnels such as ngrok.

### 5.2. Deployment strategy

The system is deployed as separate frontend and backend systems (Common §5): the React SPA on Machine 3, the backend microservices on Machines 1 and 2, Kafka (one broker, shared with CP), the API Gateway and the Discovery Service (two Eureka peers) on the shared Machine 4, and the PMS on the shared Machine 5 (DEP-U01 → DEP-U05). Cloud Monitoring and Cloud Logging are managed GCP services. Ops Agent runs on the Compute Engine hosts that need host or application telemetry, starting with Provider Portal Machines 1, 2 and 6. Machine 3 uses built-in VM metrics, with agent setup if frontend logs need collection. The owners of shared Machines 4 and 5 coordinate agent setup. Cloudflare R2 is a managed service and needs no machine; its bucket names and keys are deployment variables in `technical-documents/devops/`.

Every service is packaged as a Docker image so a teammate can pull and run it on another machine; Docker Compose is the baseline and Kubernetes is the bonus option studied in S1-05. Environments are dev (one laptop with Compose and a separate R2 bucket prefix) and a demo/staging environment across the five machines; GitHub Actions builds and tags one image per service on each merge to `main`, releases are rolled out service by service, and the previous image tag is the rollback path. Deployment is not assessed at M1, so details are prepared in D15.

### 5.3. Resilience

**Asynchronous messaging with Kafka.** Kafka decouples Provider Portal from Customer Portal and the PMS: a request stays in its topic while PP is down, the requester resends with the same `correlationId` after 10 s and backs off 2, 4 and 8 s (contract §8.3), and PP answers each `correlationId` once so resends are idempotent. Every request topic has 3 partitions and is consumed by at least two instances of the responding service in one consumer group, which gives the redundant booking service of PP-BOOK-U01 for CP traffic. A message that still fails after three local retries is moved to a dead-letter topic named `<topic>.dlt` (the contract already defines `rs.event.favorite.dlt`), an alert fires on any new DLT message, and an operator replays it after the fix. The trade-off is that at-least-once delivery forces every consumer to store the IDs it has processed.

**Circuit breaker, timeout and retry.** Every synchronous call to Google, the email provider, PayPal and Cloudflare R2 has a timeout (3 s, 10 s for PayPal), a retry with exponential backoff limited to idempotent operations, and a Resilience4j circuit breaker, so a slow third party fails fast instead of holding threads. PayPal calls carry an idempotency key (`PayPal-Request-Id`), so a retried release or refund never moves money twice. The login path uses the gateway circuit breaker required by PP-LOGIN-U06 and BE-U08 and answers `503` with `retryable` instead of a login error.

**Rate limiting.** Requests enter PP through two doors, so BE-U04 is applied at both. REST requests through the API Gateway are limited per partner key with the contract thresholds (search 50, booking 10, event 5 requests per second, sliding window, `429 RATE_LIMITED` with `Retry-After`) and per signed-in provider (20 requests per second, burst 40) plus per client IP on `/auth/login` (10 attempts per minute). Kafka requests from CP do not pass the gateway, so they are limited by Kafka client quotas on CP's SASL principal (produce 1 MB/s on `rs.*.request`), which makes the broker delay CP's producer instead of rejecting messages, and by a bounded consumer (`max.poll.records` 50, fixed worker pool), so a burst waits in the topic rather than overloading the services.

**Replication.** Account, Search and Booking Service run two instances each, and the Discovery Service runs as two Eureka peers that copy each other's registry. Kafka runs as **one broker** on Machine 4, shared with Customer Portal (Forum D02 §4), so the broker is a single point of failure; the squad chose this over three brokers because the machine is shared, three brokers would triple Kafka's memory and disk on it, and all brokers would still die together with Machine 4. The damage is contained instead of prevented: topics are stored on a Docker volume and the broker restarts automatically, every PP producer of an important message (`rs.booking.outcome`, `pp.*` events) writes it to a transactional outbox in its own database first and keeps publishing until the broker is back, and consumers resume from their committed offsets, so a broker outage delays asynchronous work but loses no booking outcome. REST traffic through the gateway keeps working during the outage. The API Gateway runs one stateless instance restarted by Docker's restart policy within seconds: a second gateway process on the same Machine 4 would not remove the machine-level single point of failure imposed by DEP-U04 and would need its own load balancer in front, so this is an accepted, documented trade-off (Kubernetes liveness probes improve it if DEP-U06 is reached). Each PostgreSQL shard runs as one primary with scheduled dumps; a hot standby for the Booking DB is decided in D05.

### 5.4. Observability

Cloud Monitoring displays VM metrics and runs alert policies. Provider Portal services emit selected application metrics through OpenTelemetry to Ops Agent, which writes them to the native Cloud Monitoring API. Ops Agent collects configured structured Docker logs for Cloud Logging. Logs carry `X-Request-Id` for HTTP requests and `correlationId` for Kafka flows so operators can follow a CP request through PP. Proposed SLOs are 99% of search responses within 2 s, booking outcome delivery to CP within 30 s, and zero lost `rs.booking.outcome` messages, with outbox age as a leading signal. Monitoring also watches consumer lag on `rs.*.request`, open circuit breakers and failed PayPal operations. See [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]].

### 5.5. Multi-tenancy

Not needed: Provider Portal serves one squad's own marketplace, and each provider is an account with role `PROVIDER` inside the same organisation, so isolation between providers is ordinary authorisation (a provider only reads and changes its own branches, rooms and bookings), not tenancy. The lecturer confirmed that the two countries are where accommodation is located and are not tenants (Forum D02 §1a).

### 5.6. Security service

Identity is handled inside Provider Portal by an Account (identity) service: local accounts log in with email or phone and password, SSO accounts log in through Google OIDC, and in both cases the backend issues an application JWE access token with a refresh token (PP-LOGIN-M01, U01, U02). The API Gateway validates the JWE and checks the dedicated Redis revocation store (PP-LOGIN-M03, M04) before routing, and each service re-checks the claims it needs. Customer Portal is a trusted partner authenticated with a partner key on REST and with SASL credentials and ACLs on Kafka (INT-M03).

Only two partner interactions stay on REST at Ultimo, both fixed in the contract: PP-API-01 (supported cities) is static reference data that CP caches for 24 hours, and PP-API-09 (booking status) is a repair path that CP calls only when it may have missed a `rs.booking.outcome` message, so it must work even when the Kafka path is the thing that failed. Every service interaction with CP still runs on Kafka request/response (INT-U01); these two are not duplicates of a Kafka interaction.

PayPal keys, SMTP credentials, the Google client secret and the R2 access keys are environment variables registered in `technical-documents/devops/` and never committed; each service has its own R2 key limited to its own bucket. Traffic uses HTTPS/TLS, R2 encrypts objects at rest, and databases are encrypted at rest where the host supports it.

### 5.7. Instances and scaling

Not shown at Context level: the diagram has one software system and no containers, so it carries no instance counts. The minimum instance counts are fixed in the D03 service decomposition view (Account Service x 2, Booking Service x 2, Search Service x 2, Discovery Service x 2, other containers x 1, including the single shared Kafka broker) and drawn as stacked boxes in the D08 container diagram.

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
- [x] v0.3 sửa trực tiếp trên bố cục người dùng đã chỉnh trong Obsidian; đã chạy lại kiểm tra va chạm (0 lỗi) và kiểm tra parse `^id` 8 ký tự (0 lỗi)
- [x] Id của text dài đúng 8 ký tự (plugin Excalidraw đọc `^id` theo đúng 8 ký tự) - v0.1 dùng id dài, có `_` làm plugin gộp sai text

## 7. Giả định và điểm mở

| # | Điểm | Trạng thái | Việc cần làm |
|---|---|---|---|
| O1 | SSO provider = **Google** (PP-REG-U01 cho chọn Google, Microsoft hoặc Facebook) | ✅ Chốt 2026-11-24 (D02 C3, N1) | Không còn việc |
| O2 | Payment gateway = **PayPal Sandbox**, một tài khoản platform dùng chung, mỗi team một REST app | ✅ PP xác nhận 2026-11-24 (D02 C4, N2), khớp CP K15, R-03 | Ghi vào contract mục "open item: gateway choice" (S1-14) |
| O3 | Email Service: chưa chọn nhà cung cấp SMTP cụ thể | ✅ Vai trò "Email Service [SMTP]" chốt 2026-11-24 (D02 C5); tên sản phẩm chọn sau, đề xuất Mailtrap cho dev | Chốt tên sản phẩm khi làm devops registry |
| O3b | Kho ảnh = **Cloudflare R2** (S3 API, 2 bucket riêng cho Catalogue và Account) | Người dùng chọn 2026-11-24; đề xuất, chờ team review (SD11) | Đăng ký tài khoản R2 khi bắt đầu M2; khai báo biến ở devops registry |
| O4 | PMS lưu bản sao phòng và **chuyển booking** về PP sở hữu phòng (quan hệ 12) | Hướng đã duyệt 2026-11-24 (D02 C7); Q3 chưa chốt | Chốt trong PMS contract với squad đối tác (S1-16, S2-11) |
| O5 | CP nối PMS trực tiếp (quan hệ 13) - từng **mâu thuẫn** với `pp-provided/04-cross-ecosystem-pms.md` của contract ("CP never connects to the PMS") | Forum D02 (23/11) mới hơn contract (20/11) → theo forum (AGENTS §3e.2). Đã sửa file contract thành draft 0.2.1 ngày 2026-11-24 (chưa commit, chờ CP review) | Mở PR ở repo contract, nhờ CP duyệt |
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
