---
id: D11
tags: [c4, component, architecture, backend, pms, pps]
aliases: [PMS Integration Service Component Diagram, D11 C4 Component, BE Component 2]
status: in-progress
created: 2026-11-26
---
# 🔌 C4 L3 - PMS Integration Service (thiết kế tham chiếu)

> [!abstract] Tóm tắt
> Component diagram của **PMS Integration Service** (D11), thiết kế tham chiếu: từ 2026-12-02 không còn là backend component diagram thứ hai của ARCH-D02, vì [[technical-documents/c4/10-component-catalogue-service|D20 Catalogue]] thay theo Forum D07 và D10 (người dùng duyệt). Sơ đồ có 18 component theo bốn tầng L1: hàng điểm vào (Controller), Service, Domain Model, Repository, cộng hai component hạ tầng. Service nói chuyện với đối tác **Shared PMS** qua Kafka và với hệ thống ngoài **PayPal Sandbox** để thu phí gói PMS 200 USD/năm. Bản v1 ngày 2026-11-26; v2 ngày 2026-11-30 thêm domain model Listing Source Replica (D11-10, Tran Dinh Hai, chờ Tran Nhat Minh review). Cách chia component, sơ đồ gọn và cách ghi topic `pms.*` đã được Tran Nhat Minh chốt (Q1 → Q4). Giao thức với Shared PMS là **PP đề xuất**, chờ CP và Squad 10 (PQ-42). Phần lấy từ D07 đã duyệt (PQ-61, 2026-11-28); phần D05 đã duyệt (PQ-48, 2026-11-30); phần D06 đã duyệt (PQ-52, 2026-11-30); quota Kafka của PP đã chốt với CP (K75); đối soát commit muộn chờ PQ-55.

**Điều hướng:** ⬆ [[technical-documents/c4/00-index|C4 Architecture]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11 Walkthrough]] · ← [[technical-documents/c4/04-component-booking-service|D10 Booking Service]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sơ đồ]] |
| 2 | [[#2. Element]] |
| 3 | [[#3. Quan hệ, traceability và chuyển trạng thái]] |
| 4 | [[#4. Topic, group và thời gian chờ]] |
| 5 | [[#5. Spec]] |
| 6 | [[#6. Design discussion]] |
| 7 | [[#7. Checklist C4]] |

## 1. Sơ đồ

![[technical-documents/c4/05-pms-integration-view-0-overview.excalidraw]]

Hình trên là View 0 (tổng quan). Bốn view ở [[#View chia theo CL-03]] là sơ đồ nộp. Sơ đồ đầy đủ là bản tham chiếu, cùng thư mục: [[technical-documents/c4/05-component-pms-integration-service.excalidraw|Excalidraw]] · [[technical-documents/c4/05-component-pms-integration-service.excalidraw.svg|SVG]]. Các đoạn dưới đây tả sơ đồ đầy đủ.

Sơ đồ đầy đủ đọc từ trên xuống theo L1. API Gateway gọi vào Security Filter và Kafka Broker giao message cho bốn listener. Điểm vào gọi Service. Service dùng Domain Model và gọi Repository để ánh xạ Domain Model và đọc ghi `pms_integration`. Khung nét đứt bao ngoài là ranh giới của một instance PMS Integration Service. `Discovery Service x 2` vẽ hai box chồng lệch theo D08 (MI-1 → MI-3).

Theo quyết định Q2, ngoài ranh giới chỉ có sáu element mà PMS Integration gọi trực tiếp hoặc gọi vào nó: API Gateway, Discovery Service, Kafka Broker, `pms_integration`, PayPal Sandbox và Shared PMS. Booking và Catalogue chỉ trao đổi với PMS Integration qua Kafka. Các topic `pp.pms.*`, `pp.booking.status-changed`, `pp.catalogue.listing-changed`, `pp.catalogue.branch-changed` và `pp.account.provider-changed` được ghi trong đặc tả quan hệ ở §5 (ARCH-D04), giống D10-4. Mã element ngoài ranh giới giữ đúng mã của D08.

Theo Q4 và quy ước trình bày đã chốt ngày 2026-11-27, mọi mũi tên dùng nét liền và nhãn động từ ngắn. Họ topic Shared PMS (`pms.listing.*`, `pms.reservation.*`, `pms.rating.snapshot`), tên đầy đủ, consumer group và thời gian chờ nằm ở §4 với nhãn PP đề xuất (PQ-42). Bảng quan hệ §3 và spec §5 ghi kênh của từng mũi tên.

Sơ đồ và SVG lấy các quan hệ từ spec §5. Bốn khung nét đứt phân nhóm Controller, Service, Domain Model và Repository. Hai component hạ tầng có box riêng trong ranh giới service. Bản Excalidraw giữ `json` thường và xuống dòng LF để plugin đọc đúng tiêu đề, ngày cập nhật và các nhãn khi lưu lại.

Màu (người dùng chọn 2026-11-30, theo D08 và D10): mọi chữ trong box có nền màu là trắng, đậm (font Lilita One); chữ ngoài box giữ màu tối. Component có nền `#1F618D`, viền `#154360`, theo cặp nền đậm - chữ trắng của [[obsidian-skills/obsidian-skills/03-mermaid-guidelines|Mermaid Guidelines]]. Cách này lệch [[c4-rules/03-excalidraw-c4-drawing#2. Ký hiệu element|C4 Rules §2]] (nền `#85BBF0`, chữ `#1a1a1a`). Spec ở §5 không chứa màu, nên sinh lại sơ đồ thì giữ các màu này.

### View chia theo CL-03

Người dùng duyệt bốn view ngày 2026-11-30 ([[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]]). Cùng ngày, người dùng quyết định bốn view là sơ đồ nộp và sơ đồ đầy đủ là bản tham chiếu. Bản tham chiếu có lúc nằm ở folder planning D11; người dùng đưa lại `technical-documents/c4/` cũng trong ngày.

| View | Nội dung |
|---|---|
| [[technical-documents/c4/05-pms-integration-view-0-overview.excalidraw\|View 0]] ([SVG](05-pms-integration-view-0-overview.excalidraw.svg)) | Tổng quan |
| [[technical-documents/c4/05-pms-integration-view-1-plan.excalidraw\|View 1]] ([SVG](05-pms-integration-view-1-plan.excalidraw.svg)) | Gói PMS |
| [[technical-documents/c4/05-pms-integration-view-2-publication.excalidraw\|View 2]] ([SVG](05-pms-integration-view-2-publication.excalidraw.svg)) | Publish phòng |
| [[technical-documents/c4/05-pms-integration-view-3-relay.excalidraw\|View 3]] ([SVG](05-pms-integration-view-3-relay.excalidraw.svg)) | Chuyển tiếp booking đối tác |

Quy ước trên view: nhãn mũi tên in đậm, gồm động từ và đối tượng; mũi tên ra ngoài process ghi thêm `[công nghệ]` ở dòng dưới, mũi tên không ghi là lời gọi trong process. Khung đứt là ranh giới container và các layer; box xếp chồng là số instance.

Mỗi view có legend ở góc dưới phải theo [[c4-rules/03-excalidraw-c4-drawing#5. Legend và trình bày|C4 Rules §5]] (thêm 2026-11-30). Còn lệch: nhãn mũi tên của view chi tiết hơn nhãn trên sơ đồ đầy đủ (bốn view dùng cùng một bộ nhãn).

## 2. Element

Cột "Trạng thái" cho biết căn cứ của trách nhiệm: ✅ là đã chốt, 📝 là đề xuất kèm mã PQ, 🤝 là chờ đối tác. State machine SM-14 → SM-18 ở HO-M1-03 vẫn là đề xuất của D04.

| Element | Tầng | Trách nhiệm | `[Kind: Technology]` | Kênh | Requirement | Trạng thái |
|---|---|---|---|---|---|---|
| Security Filter (`security_filter`) | Điểm vào (Controller) | Re-checks JWE on PMS plan requests | `[Component: Spring Security]` | HTTPS (từ Gateway) | PP-LOGIN-M01, BE-S03 | ✅ D07 E3 (PQ-61) |
| PMS Subscription Controller (`pms_subscription_controller`) | Điểm vào (Controller) | Serves plan purchase, status, shared rooms, partner ratings | `[Component: Spring MVC]` | REST | PP-PMS-S01, PP-PMS-S02 | ✅ PP-PMS-S01 (lưu và hiển thị trạng thái gói) · 📝 SM-14, SM-15 |
| PMS Scheduler (`pms_scheduler`) | Điểm vào (Controller) | Expires plans, cancels stale orders, retries, reconciles | `[Component: Spring Scheduling]` | Lịch nội bộ | PP-PMS-S02, INT-U03 | 📝 PM10, SM-15 T4, SM-16 T6, PQ-55 |
| Listing Event Listener (`listing_event_listener`) | Điểm vào (Controller) | Consumes room, branch and provider changes | `[Component: Spring Kafka]` | Kafka | BE-U02, BE-U09 | ✅ D18-7 · ✅ D06 §3 (PQ-52) |
| Partner Event Listener (`partner_event_listener`) | Điểm vào (Controller) | Consumes PMS publish results and rating snapshots | `[Component: Spring Kafka]` | Kafka | BE-U09, INT-U02 | 📝 D06 §7 (PQ-42) |
| Partner Request Listener (`partner_request_listener`) | Điểm vào (Controller) | Consumes PMS quote, create and cancel requests | `[Component: Spring Kafka]` | Kafka | BE-U09, INT-U01, INT-U02 | 📝 PM4, D06 §7 (PQ-42) · ✅ PQ-52 |
| Booking Reply Listener (`booking_reply_listener`) | Điểm vào (Controller) | Consumes Booking replies and status changes | `[Component: Spring Kafka]` | Kafka | INT-U02, BE-U02 | ✅ ba cặp `pp.pms.*` (D06 Q2) · ✅ group D06 §3 (PQ-52) |
| Subscription Service (`subscription_service`) | Service | Buys, captures and expires PMS plans | `[Component: Spring Boot]` | in-process | PP-PMS-S01, PP-PMS-S02 | 📝 SM-14, SM-15 (HO-M1-03) |
| Publication Service (`publication_service`) | Service | Publishes and withdraws rooms; stores partner ratings | `[Component: Spring Boot]` | in-process | PP-PMS-S02, BE-U09 | 📝 SM-16, PM6, PM8 (PQ-42) |
| Partner Booking Relay Service (`partner_booking_relay_service`) | Service | Relays PMS bookings to Booking; tracks correlation | `[Component: Spring Boot]` | in-process, Kafka | BE-U09, INT-U01, INT-U02, INT-U03 | ✅ `OWNER_COLLECTED` (PMS contract part 4) · 📝 SM-17, PQ-55 · ✅ D06 §4 (PQ-52) |
| PMS Subscription (`subscription_model`) | Domain Model | SM-14 plan and SM-15 PayPal payment | `[Component: Domain Model]` | in-process | PP-PMS-S01 | 📝 SM-14, SM-15 (HO-M1-03) |
| Shared Room Publication (`publication_model`) | Domain Model | SM-16 shared room and listing version | `[Component: Domain Model]` | in-process | PP-PMS-S02, BE-U09 | 📝 SM-16 (HO-M1-03) |
| Listing Source Replica (`listing_source_model`) | Domain Model | Copies of providers, branches and rooms | `[Component: Domain Model]` | in-process | PP-PMS-S02, BE-U03 | ✅ D18-7, D11-10 |
| Partner Rating Snapshot (`rating_snapshot_model`) | Domain Model | Partner rating summary received from PMS | `[Component: Domain Model]` | in-process | BE-U09 | 📝 PM8 (PQ-42) · ✅ khóa theo provider (D18-2) |
| Forwarded Booking (`forwarded_booking_model`) | Domain Model | SM-17 PMS booking linked to Booking | `[Component: Domain Model]` | in-process | BE-U09, PP-PMS-S02 | ✅ PQ-13, PQ-43 · 📝 SM-17 |
| PMS Integration Repository (`pms_repository`) | Repository | Maps domain to pms_integration tables | `[Component: Spring Data JDBC]` | JDBC | BE-U03 | ✅ một PostgreSQL không shard (PQ-22, PQ-44, PQ-119) |
| Outbox Relay (`outbox_relay`) | Hạ tầng | Publishes outbox events to Kafka | `[Component: Spring Kafka]` | Kafka, JDBC | BE-U02, INT-U03 | 📝 SM-18 · ✅ D05 relay (PQ-48) |
| PayPal Client (`paypal_client`) | Hạ tầng | Calls PayPal Orders with breaker and idempotency key | `[Component: Resilience4j + HTTP]` | HTTPS | PP-PMS-S01 | 📝 mẫu R13a |
| API Gateway (`api_gateway`) | Ngoài ranh giới | Routes /pms requests to PMS Integration | `[Container: Spring Cloud Gateway]` | HTTPS | BE-U05 | ✅ D07 (PQ-61) |
| Discovery Service x 2 (`discovery_service`) | Ngoài ranh giới | One credential per service | `[Container: Eureka]` | HTTPS | BE-U06 | ✅ D07 E9 (PQ-61) |
| Kafka Broker (`kafka_broker`) | Ngoài ranh giới | Shared with CP; topic ACLs and quotas | `[Container: Kafka KRaft]` | Kafka | BE-U02, BE-U09, INT-U01 | ✅ D03 · ✅ quota (CP K75) |
| pms_integration (`pms_integration`) | Ngoài ranh giới | Plans, publications, source copies, forwarded bookings, ratings | `[Container: PostgreSQL]` | JDBC | BE-U03, PP-PMS-S01 | ✅ PQ-44, PQ-119 |
| PayPal Sandbox (`payment_gateway`) | Ngoài ranh giới | Charges the 200 USD yearly PMS plan | `[External System: Payment gateway]` | HTTPS | PP-PMS-S01, ARCH-D02 | ✅ PP-PMS-S01 (thu phí gói) · 📝 PM9 (PQ-42) |
| Shared PMS (`shared_pms`) | Ngoài ranh giới | Shares rooms and bookings across squads | `[External System: Shared by both squads]` | Kafka, SASL_SSL | BE-U09, PP-PMS-S02, ARCH-D02 | ✅ Forum D02 §1b (PP publish phòng lên PMS) · 🤝 giao thức PQ-42 |

**Bốn việc của PMS Scheduler.** Scheduler chỉ kích hoạt, logic nằm ở Service:

| Job | Chu kỳ | Gọi | Căn cứ |
|---|---|---|---|
| Hết hạn gói | Mỗi phút | Subscription Service: `ACTIVE` → `EXPIRED` khi `valid_to` đã qua, rồi Publication Service gỡ phòng nếu provider không có gói nối tiếp đã trả tiền | ✅ D18-3 · 📝 PM10, SM-14 T4 → SM-16 T4 |
| Order PayPal còn mở | Mỗi phút | Subscription Service: hỏi PayPal mọi order `CREATED` hoặc `APPROVED`; thu tiền order đã duyệt còn trong 3 giờ, đóng order không ai trả (SM-15 T2 → T5) | ✅ code S5-54 · 📝 SM-15 |
| Thử lại publish | Theo lịch backoff | Publication Service: publication chờ quá hạn hoặc `FAILED` → gửi lại hoặc giữ cảnh báo | 📝 D06 §4.1, SM-16 T6 |
| Đối soát commit muộn | Theo lịch | Partner Booking Relay Service: request tới Booking chưa có kết quả → gửi lại cùng khóa; outcome đi qua outbox; PMS hỏi lại cùng khóa thì trả kết quả đã lưu (walkthrough §5) | 📝 D06 §4.6, §4.7, PQ-55 |

Trong code, component Subscription Service gồm hai lớp: `SubscriptionService` (mua, gia hạn, đọc gói) và `OrderSettlement` (mọi bước thu tiền hoặc đóng order, một thao tác một lúc cho mỗi order).

**Bảng gán bảng dữ liệu vào Domain Model.** Năm box Domain Model phủ đủ chín bảng nghiệp vụ của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|ERD 05]]:

| Domain Model | Bảng | Ghi chú |
|---|---|---|
| PMS Subscription | `pms_subscription`, `pms_subscription_payment`, `pms_renewal_setting` | SM-14, SM-15 (`pms_renewal_setting` chỉ lưu ý muốn gia hạn); mỗi provider tối đa một gói đang hiệu lực và một gói nối tiếp chưa tới ngày hiệu lực, cả hai là `ACTIVE` (D18-3) |
| Shared Room Publication | `shared_room_publication` | SM-16; `listing_version` là số của bản gửi, tăng ở mỗi lần gửi |
| Listing Source Replica | `provider_replica`, `branch_replica`, `listing_replica` | D18-7; mỗi bảng bỏ event cũ hơn theo `source_version`; không lưu `payee` |
| Forwarded Booking | `pms_forwarded_booking` | SM-17; khóa chính `pms_booking_id` làm create lặp lại an toàn |
| Partner Rating Snapshot | `partner_rating_snapshot` | Một dòng cho mỗi `provider_id` và `partner_squad_code`, giữ `as_of` mới nhất (D18-2, ERD v0.2.1) |
| (hạ tầng) | `outbox_message`, `processed_message`, `parked_event`, trường request chờ (`correlation_id`, attempt, deadline) | ✅ D05 §6, D06 §4.2, §5.2 (PQ-48, PQ-52); cột mới vẽ thêm vào ERD qua PQ-46, PQ-54. Không vẽ box riêng |

## 3. Quan hệ, traceability và chuyển trạng thái

| Quan hệ (`id`) | Từ → Tới | Nhãn | Kênh | Requirement |
|---|---|---|---|---|
| `gateway_filter` | API Gateway → Security Filter | Routes /pms requests | HTTPS | BE-U05, PP-PMS-S01 |
| `filter_controller` | Security Filter → PMS Subscription Controller | Delegates verified provider calls | in-process | PP-LOGIN-M01, BE-S03 |
| `controller_subscription` | PMS Subscription Controller → Subscription Service | Calls plan purchase and capture | in-process | PP-PMS-S01 |
| `controller_publication` | PMS Subscription Controller → Publication Service | Reads shared rooms and ratings | in-process | PP-PMS-S02 |
| `scheduler_subscription` | PMS Scheduler → Subscription Service | Triggers expiry and order timeout | in-process | PP-PMS-S02 |
| `scheduler_publication` | PMS Scheduler → Publication Service | Triggers publish retry | in-process | BE-U09, INT-U03 |
| `scheduler_relay` | PMS Scheduler → Partner Booking Relay Service | Triggers resend and reconcile | in-process | INT-U03 |
| `listing_publication` | Listing Event Listener → Publication Service | Applies listing changes | in-process | BE-U02, BE-U09 |
| `partner_event_publication` | Partner Event Listener → Publication Service | Applies publish results and ratings | in-process | BE-U09, INT-U02 |
| `request_relay` | Partner Request Listener → Partner Booking Relay Service | Passes PMS requests | in-process | BE-U09, INT-U01 |
| `reply_relay` | Booking Reply Listener → Partner Booking Relay Service | Passes Booking replies and status changes | in-process | INT-U02 |
| `subscription_publication` | Subscription Service → Publication Service | Triggers publish or withdraw | in-process | PP-PMS-S02 |
| `subscription_uses` | Subscription Service → PMS Subscription | Uses | in-process | PP-PMS-S01 |
| `publication_uses` | Publication Service → Shared Room Publication | Uses | in-process | PP-PMS-S02 |
| `publication_rating` | Publication Service → Partner Rating Snapshot | Uses | in-process | BE-U09 |
| `publication_source` | Publication Service → Listing Source Replica | Uses | in-process | PP-PMS-S02, BE-U03 |
| `publication_plan_check` | Publication Service → PMS Subscription | Checks plan validity | in-process | PP-PMS-S02 |
| `relay_uses` | Partner Booking Relay Service → Forwarded Booking | Uses | in-process | BE-U09 |
| `relay_plan_check` | Partner Booking Relay Service → PMS Subscription | Checks plan entitlement | in-process | PP-PMS-S02 |
| `relay_publication_check` | Partner Booking Relay Service → Shared Room Publication | Checks room is published | in-process | PP-PMS-S02 |
| `subscription_repo` | Subscription Service → PMS Integration Repository | Reads and writes plans | in-process | BE-U03 |
| `publication_repo` | Publication Service → PMS Integration Repository | Reads and writes publications, outbox | in-process | BE-U03, BE-U02 |
| `relay_repo` | Partner Booking Relay Service → PMS Integration Repository | Reads and writes bookings, pending | in-process | BE-U03, INT-U03 |
| `repo_map_subscription` | PMS Integration Repository → PMS Subscription | Maps | in-process | BE-U03 |
| `repo_map_publication` | PMS Integration Repository → Shared Room Publication | Maps | in-process | BE-U03 |
| `repo_map_rating` | PMS Integration Repository → Partner Rating Snapshot | Maps | in-process | BE-U03 |
| `repo_map_source` | PMS Integration Repository → Listing Source Replica | Maps | in-process | BE-U03 |
| `repo_map_forwarded` | PMS Integration Repository → Forwarded Booking | Maps | in-process | BE-U03 |
| `repo_db` | PMS Integration Repository → pms_integration | Reads and writes | JDBC | BE-U03 |
| `subscription_paypal` | Subscription Service → PayPal Client | Calls order create and capture | in-process | PP-PMS-S01 |
| `paypal_call` | PayPal Client → PayPal Sandbox | Creates and captures orders | HTTPS | PP-PMS-S01, ARCH-D02 |
| `relay_send` | Partner Booking Relay Service ⇢ Kafka Broker | Sends pp.pms.*.request, pms.reservation.* replies | Kafka | INT-U01, INT-U02, BE-U09 |
| `outbox_read` | Outbox Relay → PMS Integration Repository | Reads outbox rows | in-process | BE-U02 |
| `outbox_kafka` | Outbox Relay ⇢ Kafka Broker | Publishes pms.listing.* requests, pms.reservation.* outcomes | Kafka | BE-U02, BE-U09 |
| `kafka_listing` | Kafka Broker ⇢ Listing Event Listener | Delivers listing, provider and branch changes | Kafka | BE-U02 |
| `kafka_partner_events` | Kafka Broker ⇢ Partner Event Listener | Delivers pms.listing.* results, pms.rating.snapshot | Kafka | BE-U09, INT-U02 |
| `kafka_partner_requests` | Kafka Broker ⇢ Partner Request Listener | Delivers pms.reservation.* requests | Kafka | INT-U01, BE-U09 |
| `kafka_replies` | Kafka Broker ⇢ Booking Reply Listener | Delivers pp.pms.*.response, pp.booking.status-changed | Kafka | INT-U02 |
| `pms_kafka` | Shared PMS ⇢ Kafka Broker | Exchanges pms.listing.*, pms.reservation.*, pms.rating.snapshot | Kafka, SASL_SSL | BE-U09, PP-PMS-S02, ARCH-D02 |
| `boundary_discovery` | PMS Integration Service → Discovery Service x 2 | Registers / sends heartbeat | HTTPS | BE-U06 |

**Ai gửi lên Kafka.** Partner Booking Relay Service là component duy nhất **gửi thẳng**: request `pp.pms.*.request` sau khi ghi request chờ vào DB (D06 §4.2), và reply `pms.reservation.*` sau khi commit kết quả (D06 §4.6). Cách này giống D10, nơi Booking Request Listener tự gửi phản hồi (`listener_responses`). Subscription Service và Publication Service không gửi thẳng: chúng ghi `outbox_message` trong cùng giao dịch qua PMS Integration Repository, rồi Outbox Relay phát `pms.listing.*` và `pms.reservation.outcome` (SM-18). Đây là giao thức D06 đã duyệt (PQ-52, 2026-11-30).

**Chuyển trạng thái và component chịu trách nhiệm.** Mỗi chuyển trạng thái của SM-14 → SM-17 có một đường điểm vào → Service → Domain Model trên sơ đồ:

| SM | Chuyển | Điểm vào | Service | Domain Model | Ghi chú |
|---|---|---|---|---|---|
| SM-14 | T1 mua gói → `PENDING_PAYMENT`; T1b bấm mua lại khi đang chờ | PMS Subscription Controller | Subscription Service | PMS Subscription | Kèm SM-15 T1. Mỗi provider một gói chờ; bấm mua lại dùng lại order đang chờ, chỉ tạo gói mới khi order đó không còn dùng được (D18-16) |
| SM-14 | T2 `CAPTURED` → `ACTIVE` | PMS Subscription Controller | Subscription Service | PMS Subscription | `subscription_publication` kích hoạt SM-16 T1; gói nối tiếp thì SM-16 T3 cho phòng đang chia sẻ, phòng `WITHDRAWN` đi T1 (D18-3) |
| SM-14 | T3 thanh toán hủy hoặc lỗi → `CANCELLED` | Controller hoặc PMS Scheduler | Subscription Service | PMS Subscription | Theo SM-15 T4, T5 |
| SM-14 | T4 hết hạn → `EXPIRED` | PMS Scheduler | Subscription Service | PMS Subscription | Không có gói nối tiếp thì `subscription_publication` kích hoạt SM-16 T4 (D18-3); mọi thao tác liên nền tảng cũng tự kiểm `valid_to` |
| SM-14 | T5 mua lại sau khi hết hạn → bản ghi mới | PMS Subscription Controller | Subscription Service | PMS Subscription | Quay về T1. Gia hạn trước đi thẳng T1 (D18-3) |
| SM-15 | T1 tạo order → `CREATED` | PMS Subscription Controller | Subscription Service → PayPal Client | PMS Subscription | Khóa idempotency, `paypal_order_id` duy nhất |
| SM-15 | T2 sắp capture → `APPROVED` | PMS Subscription Controller hoặc PMS Scheduler | Subscription Service → PayPal Client | PMS Subscription | Provider quay về từ PayPal (D09), hoặc job thấy order đã duyệt; ghi trước khi thu; lần capture đầu không gửi được thì về `CREATED` |
| SM-15 | T3 capture → `CAPTURED` | PMS Subscription Controller hoặc PMS Scheduler | Subscription Service → PayPal Client | PMS Subscription | Kích hoạt SM-14 T2 |
| SM-15 | T4, T4b quá hạn mà chưa thu → `CANCELLED` | PMS Scheduler, hoặc PMS Subscription Controller khi provider quay về (T4, T4b) hay bấm mua lại (chỉ T4) | Subscription Service → PayPal Client | PMS Subscription | Kích hoạt SM-14 T3. Bấm hủy ở PayPal không đổi trạng thái |
| SM-15 | T5 PayPal từ chối thu → `FAILED` | PMS Subscription Controller hoặc PMS Scheduler | Subscription Service → PayPal Client | PMS Subscription | Chỉ khi PayPal cũng cho thấy chưa có tiền; capture lại bị từ chối thì giữ `APPROVED`; breaker mở thì từ chối ngay (xem §6 Resilience) |
| SM-16 | T1 → `PENDING_PUBLISH` | Listing Event Listener, hoặc Subscription Service khi gói kích hoạt | Publication Service | Listing Source Replica, Shared Room Publication, PMS Subscription | Kiểm gói đang hiệu lực, đủ ba bản sao (D18-7) và phòng có ít nhất 1 ảnh (R16), ghi outbox để gửi `pms.listing.publish.request`. Dữ liệu còn thiếu tới sau thì đăng lúc đó |
| SM-16 | T2 PMS xác nhận → `PUBLISHED` | Partner Event Listener | Publication Service | Shared Room Publication | Lưu `pms_listing_id`; chỉ áp dụng phản hồi của request mới nhất |
| SM-16 | T3 listing, provider hoặc branch đổi, hoặc gói nối tiếp được trả → `PENDING_PUBLISH` | Listing Event Listener, hoặc Subscription Service khi gói nối tiếp được trả | Publication Service | Listing Source Replica, Shared Room Publication, PMS Subscription | Event: chỉ khi mới hơn bản đã xử lý. Gói nối tiếp: gửi lại với `listingVersion` cao hơn (D18-3) |
| SM-16 | T3b đổi dữ liệu khi đang `PENDING_PUBLISH` | Như T3 | Publication Service | Listing Source Replica, Shared Room Publication, PMS Subscription | Gửi bản mới với `listingVersion` cao hơn; bỏ phản hồi của bản cũ |
| SM-16 | T4 → `PENDING_WITHDRAW` | Subscription Service (gói hết hạn, không có gói nối tiếp) hoặc Listing Event Listener (archive, bỏ chia sẻ, branch archive, provider khóa hay xóa) | Publication Service | Shared Room Publication | Ghi outbox để gửi `pms.listing.withdraw.request` |
| SM-16 | T5 PMS xác nhận gỡ → `WITHDRAWN` | Partner Event Listener | Publication Service | Shared Room Publication | |
| SM-16 | T6 từ chối hoặc hết lần thử → `FAILED` | Partner Event Listener hoặc PMS Scheduler | Publication Service | Shared Room Publication | Job thử lại đưa về `PENDING_*`. PMS từ chối publish (PMS-API-10) bằng `INVALID_LISTING` (thiếu field bắt buộc, URL ảnh hoặc logo không phải `https://`, phòng chưa có ảnh) hoặc `SUBSCRIPTION_INACTIVE`; `STALE_LISTING_VERSION` chỉ đến cho bản cũ và bị bỏ (phần 3 PMS contract §6.1, §13) |
| SM-17 | T1 create hợp lệ → `RECEIVED` | Partner Request Listener | Partner Booking Relay Service | Forwarded Booking, PMS Subscription, Shared Room Publication | Kiểm gói và phòng đã publish; gửi `pp.pms.booking-create.request` |
| SM-17 | T1b create sai điều kiện → `REJECTED` | Partner Request Listener | Partner Booking Relay Service | Forwarded Booking | Commit dòng `REJECTED` rồi mới trả lỗi cho PMS, kèm `error.details.keyClosed` = `true` (D18-20) |
| SM-17 | T2 Booking nhận → `FORWARDED` | Booking Reply Listener | Partner Booking Relay Service | Forwarded Booking | Lưu `booking_id`, trả PMS sau commit |
| SM-17 | T2b Booking từ chối → `REJECTED` | Booking Reply Listener | Partner Booking Relay Service | Forwarded Booking | Commit `REJECTED` rồi mới trả lỗi nghiệp vụ cho PMS, kèm `keyClosed` = `true` (D18-20) |
| SM-17 | T3 lễ tân duyệt → `CONFIRMED` | Booking Reply Listener (`pp.booking.status-changed`) | Partner Booking Relay Service | Forwarded Booking | Event đến trước liên kết thì park (PQ-52); outbox `pms.reservation.outcome` |
| SM-17 | T4 hủy → `CANCELLED` | Booking Reply Listener | Partner Booking Relay Service | Forwarded Booking | Như T3 |
| SM-17 | T5 quote | Partner Request Listener, rồi Booking Reply Listener | Partner Booking Relay Service | Shared Room Publication, PMS Subscription | Giữ trạng thái; gửi `pp.pms.quote.request` |
| SM-17 | T6, T6c cancel từ PMS | Partner Request Listener, rồi Booking Reply Listener | Partner Booking Relay Service | Forwarded Booking | Gửi `pp.pms.booking-cancel.request`; booking đã nhận vẫn hủy được sau khi gói hết hạn (PM11); booking đã hủy thì Booking trả kết quả đã lưu (T6c) |
| SM-17 | T7 hết thời gian hoặc phản hồi muộn | PMS Scheduler, Booking Reply Listener | Partner Booking Relay Service | Forwarded Booking | Gửi lại cùng khóa; đối soát theo PQ-55 |
| SM-17 | T6b cancel khi create đang chạy → giữ `RECEIVED` (D18-1) | Partner Request Listener | Partner Booking Relay Service | Forwarded Booking | Trả `BOOKING_IN_PROGRESS`, `retryable` true (D18-1) |
| SM-17 | T8 cancel khi chưa có dòng, T1c create quá hạn → `CANCELLED` (PQ-55, D18-14) | Partner Request Listener | Partner Booking Relay Service | Forwarded Booking | Ghi khóa đã đóng, trả `BOOKING_NOT_FOUND` kèm `error.details.keyClosed` = `true` (D18-20); create đến muộn không tạo gì (PQ-55, D18-14). Cancel cho khóa đã đóng hoặc create đã bị từ chối cũng trả `BOOKING_NOT_FOUND` có cờ (T8b). Create gửi lại cho khóa đã có dòng trả kết quả đã lưu, lời từ chối cũng có cờ (T1d) |

Các dòng về gia hạn (job hết hạn gói, domain model PMS Subscription, SM-14 T2, T4, T5, SM-16 T3, T4) sửa ngày 2026-11-30 theo D18-3 (Tran Dinh Hai sửa, chờ Tran Nhat Minh review). Cùng ngày sửa thêm theo D18-7: các dòng SM-16 T1 → T4, T3b, SM-17 T6b, T8, bảng topic §4 và ghi chú bản sao (cùng người sửa, cùng chờ review). Sơ đồ và spec thêm domain model Listing Source Replica, hai mũi tên `publication_source`, `repo_map_source` cùng ngày (D11-10).

Các dòng SM-16 T6, SM-17 T1b, T2b, T8 sửa theo D18-20 và phần 3 PMS contract ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11), commit `c8b51d9`). Sửa ngày 2026-12-01 (Tran Dinh Hai, chờ Tran Nhat Minh review). Không đổi sơ đồ.

## 4. Topic, group và thời gian chờ

Bảng này ghi các họ topic tương ứng với các quan hệ qua Kafka. Tên `pms.*` và thời gian chờ là **PP đề xuất** theo PMS rationale PM4, PM5 và D06 §7, chờ CP và Squad 10 xác nhận (PQ-42); schema JSON chốt ở D18 / S1-16. Topic `pp.*` và group theo D06 §3 (✅ PQ-52). Ba cặp request/response nội bộ đã chốt ở D06 Q2 (✅). Quyền và quota của principal PMS trên broker dùng chung đã chốt với CP (✅ PQ-53).

| Topic | Kiểu | Hướng | Component phía PP | Group phía PP | Thời gian chờ và gửi lại |
|---|---|---|---|---|---|
| `pp.catalogue.listing-changed` | Event, compact theo phòng | Catalogue → PMS Integration | Listing Event Listener | `pp-pms-main` | - |
| `pp.account.provider-changed`, `pp.catalogue.branch-changed` | Event, compact theo provider, branch | Account, Catalogue → PMS Integration | Listing Event Listener | `pp-pms-main` | - |
| `pp.pms.quote.request` / `.response` | Request/response | PMS Integration → Booking → PMS Integration | Partner Booking Relay Service gửi; Booking Reply Listener nhận | `pp-pms-responses` (Booking nghe ở `pp-booking-requests`) | Tối đa 2 s mỗi lần, trong deadline còn lại (D06 §4.1) |
| `pp.pms.booking-create.request` / `.response` | Request/response | Như trên | Như trên | Như trên | Như trên; khóa `pmsBookingId` |
| `pp.pms.booking-cancel.request` / `.response` | Request/response | Như trên | Như trên | Như trên | Như trên |
| `pp.booking.status-changed` | Event, delete | Booking → PMS Integration | Booking Reply Listener | `pp-pms-status` | - |
| `pms.listing.publish`, `pms.listing.withdraw` (`.request` / `.response`) | Request/response | PMS Integration → Shared PMS → PMS Integration | Outbox Relay gửi; Partner Event Listener nhận | `pp-pms-partner-responses` | 10 s mỗi lần, backoff 2/4/8 s, rồi đối soát theo SM-16 |
| `pms.reservation.quote`, `.create`, `.cancel` (`.request` / `.response`) | Request/response | Shared PMS → PMS Integration → Shared PMS | Partner Request Listener nhận; Partner Booking Relay Service trả | `pp-pms-partner-requests` | Phía PMS chờ 3 s mỗi lần, gửi lại một lần sau 1 s, tổng 7 s (PM5) |
| `pms.reservation.outcome` | Event | PMS Integration → Shared PMS | Outbox Relay | Bên đọc là PMS | - |
| `pms.rating.snapshot` | Event | Shared PMS → PMS Integration | Partner Event Listener | `pp-pms-partner-events` | - |

**Mã thao tác trong PMS contract.** Phần 3 ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11), commit `c8b51d9`) đặt mã cho các topic `pms.*` của bảng trên: `pms.listing.publish` là PMS-API-10, `pms.listing.withdraw` PMS-API-11, `pms.reservation.quote` PMS-API-12, `pms.reservation.create` PMS-API-13, `pms.reservation.cancel` PMS-API-14, `pms.reservation.outcome` PMS-API-15, `pms.rating.snapshot` PMS-API-16. Ba cặp `pp.pms.*` là chặng nội bộ của PMS-API-12 → PMS-API-14, không có mã riêng. Sửa ngày 2026-12-01 (Tran Dinh Hai, chờ Tran Nhat Minh review).

Envelope dùng lại envelope của contract, thêm `squadCode`, và giữ nguyên `correlationId` qua hai chặng PMS → PMS Integration → Booking (PM4). Partner Event Listener nghe hai group (`pp-pms-partner-responses`, `pp-pms-partner-events`); đó là hai consumer trong cùng một component vì cả hai đều cập nhật Shared Room Publication hoặc Partner Rating Snapshot.

## 5. Spec

Mã element ngoài ranh giới thống nhất với D08. Mỗi element và quan hệ có `covers`. Đối chiếu mũi tên với cặp `from` và `to` qua binding trong Excalidraw. Bảng §3 dùng `id` của quan hệ để truy vết. `label` và `tech` ghi mô tả đầy đủ và công nghệ của quan hệ. Script sinh sơ đồ và script kiểm đọc khối JSON này.

```json
{
 "title": "[Component Diagram] Provider Portal - PMS Integration Service",
 "elements": [
  {
   "id": "pms_integration_service",
   "kind": "boundary",
   "name": "PMS Integration Service",
   "tech": "Spring Boot",
   "desc": "Container boundary, 1 instance (D08)",
   "covers": [
    "ARCH-D02",
    "PP-PMS-S01",
    "PP-PMS-S02",
    "BE-U09"
   ]
  },
  {
   "id": "security_filter",
   "kind": "component",
   "layer": "entry",
   "parent": "pms_integration_service",
   "name": "Security Filter",
   "tech": "Spring Security",
   "desc": "Re-checks JWE on PMS plan requests",
   "covers": [
    "PP-LOGIN-M01",
    "BE-S03"
   ]
  },
  {
   "id": "pms_subscription_controller",
   "kind": "component",
   "layer": "entry",
   "parent": "pms_integration_service",
   "name": "PMS Subscription Controller",
   "tech": "Spring MVC",
   "desc": "Serves plan purchase, status, shared rooms, partner ratings",
   "covers": [
    "PP-PMS-S01",
    "PP-PMS-S02"
   ]
  },
  {
   "id": "pms_scheduler",
   "kind": "component",
   "layer": "entry",
   "parent": "pms_integration_service",
   "name": "PMS Scheduler",
   "tech": "Spring Scheduling",
   "desc": "Expires plans, cancels stale orders, retries, reconciles",
   "covers": [
    "PP-PMS-S02",
    "INT-U03"
   ]
  },
  {
   "id": "listing_event_listener",
   "kind": "component",
   "layer": "entry",
   "parent": "pms_integration_service",
   "name": "Listing Event Listener",
   "tech": "Spring Kafka",
   "desc": "Consumes room, branch and provider changes",
   "covers": [
    "BE-U02",
    "BE-U09"
   ]
  },
  {
   "id": "partner_event_listener",
   "kind": "component",
   "layer": "entry",
   "parent": "pms_integration_service",
   "name": "Partner Event Listener",
   "tech": "Spring Kafka",
   "desc": "Consumes PMS publish results and rating snapshots",
   "covers": [
    "BE-U09",
    "INT-U02"
   ]
  },
  {
   "id": "partner_request_listener",
   "kind": "component",
   "layer": "entry",
   "parent": "pms_integration_service",
   "name": "Partner Request Listener",
   "tech": "Spring Kafka",
   "desc": "Consumes PMS quote, create and cancel requests",
   "covers": [
    "BE-U09",
    "INT-U01",
    "INT-U02"
   ]
  },
  {
   "id": "booking_reply_listener",
   "kind": "component",
   "layer": "entry",
   "parent": "pms_integration_service",
   "name": "Booking Reply Listener",
   "tech": "Spring Kafka",
   "desc": "Consumes Booking replies and status changes",
   "covers": [
    "INT-U02",
    "BE-U02"
   ]
  },
  {
   "id": "subscription_service",
   "kind": "component",
   "layer": "service",
   "parent": "pms_integration_service",
   "name": "Subscription Service",
   "tech": "Spring Boot",
   "desc": "Buys, captures and expires PMS plans",
   "covers": [
    "PP-PMS-S01",
    "PP-PMS-S02"
   ]
  },
  {
   "id": "publication_service",
   "kind": "component",
   "layer": "service",
   "parent": "pms_integration_service",
   "name": "Publication Service",
   "tech": "Spring Boot",
   "desc": "Publishes and withdraws rooms; stores partner ratings",
   "covers": [
    "PP-PMS-S02",
    "BE-U09"
   ]
  },
  {
   "id": "partner_booking_relay_service",
   "kind": "component",
   "layer": "service",
   "parent": "pms_integration_service",
   "name": "Partner Booking Relay Service",
   "tech": "Spring Boot",
   "desc": "Relays PMS bookings to Booking; tracks correlation",
   "covers": [
    "BE-U09",
    "INT-U01",
    "INT-U02",
    "INT-U03"
   ]
  },
  {
   "id": "subscription_model",
   "kind": "component",
   "layer": "domain",
   "parent": "pms_integration_service",
   "name": "PMS Subscription",
   "tech": "Domain Model",
   "desc": "PMS plan and its PayPal payment",
   "covers": [
    "PP-PMS-S01"
   ]
  },
  {
   "id": "publication_model",
   "kind": "component",
   "layer": "domain",
   "parent": "pms_integration_service",
   "name": "Shared Room Publication",
   "tech": "Domain Model",
   "desc": "Shared room status and listing version",
   "covers": [
    "PP-PMS-S02",
    "BE-U09"
   ]
  },
  {
   "id": "listing_source_model",
   "kind": "component",
   "layer": "domain",
   "parent": "pms_integration_service",
   "name": "Listing Source Replica",
   "tech": "Domain Model",
   "desc": "Copies of providers, branches and rooms",
   "covers": [
    "PP-PMS-S02",
    "BE-U03"
   ]
  },
  {
   "id": "rating_snapshot_model",
   "kind": "component",
   "layer": "domain",
   "parent": "pms_integration_service",
   "name": "Partner Rating Snapshot",
   "tech": "Domain Model",
   "desc": "Partner rating summary received from PMS",
   "covers": [
    "BE-U09"
   ]
  },
  {
   "id": "forwarded_booking_model",
   "kind": "component",
   "layer": "domain",
   "parent": "pms_integration_service",
   "name": "Forwarded Booking",
   "tech": "Domain Model",
   "desc": "PMS booking linked to a portal booking",
   "covers": [
    "BE-U09",
    "PP-PMS-S02"
   ]
  },
  {
   "id": "pms_repository",
   "kind": "component",
   "layer": "repository",
   "parent": "pms_integration_service",
   "name": "PMS Integration Repository",
   "tech": "Spring Data JDBC",
   "desc": "Maps domain to pms_integration tables",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "outbox_relay",
   "kind": "component",
   "layer": "infra",
   "parent": "pms_integration_service",
   "name": "Outbox Relay",
   "tech": "Spring Kafka",
   "desc": "Publishes outbox events to Kafka",
   "covers": [
    "BE-U02",
    "INT-U03"
   ]
  },
  {
   "id": "paypal_client",
   "kind": "component",
   "layer": "infra",
   "parent": "pms_integration_service",
   "name": "PayPal Client",
   "tech": "Resilience4j + HTTP",
   "desc": "Calls PayPal Orders with breaker and idempotency key",
   "covers": [
    "PP-PMS-S01"
   ]
  },
  {
   "id": "api_gateway",
   "kind": "container",
   "name": "API Gateway",
   "tech": "Spring Cloud Gateway",
   "desc": "Routes /pms requests to PMS Integration",
   "covers": [
    "BE-U05"
   ]
  },
  {
   "id": "discovery_service",
   "kind": "container",
   "name": "Discovery Service x 2",
   "tech": "Eureka",
   "desc": "One credential per service",
   "covers": [
    "BE-U06"
   ]
  },
  {
   "id": "kafka_broker",
   "kind": "container",
   "name": "Kafka Broker",
   "tech": "Kafka KRaft",
   "desc": "Shared with CP; topic ACLs and quotas",
   "covers": [
    "BE-U02",
    "BE-U09",
    "INT-U01"
   ]
  },
  {
   "id": "pms_integration",
   "kind": "container",
   "name": "pms_integration",
   "tech": "PostgreSQL",
   "desc": "Plans, publications, source copies, forwarded bookings, ratings",
   "covers": [
    "BE-U03",
    "PP-PMS-S01"
   ]
  },
  {
   "id": "payment_gateway",
   "kind": "system",
   "name": "PayPal Sandbox",
   "tech": "Payment gateway",
   "desc": "Charges the 200 USD yearly PMS plan",
   "covers": [
    "PP-PMS-S01",
    "ARCH-D02"
   ]
  },
  {
   "id": "shared_pms",
   "kind": "system",
   "name": "Shared PMS",
   "tech": "Shared by both squads",
   "desc": "Shares rooms and bookings across squads",
   "covers": [
    "BE-U09",
    "PP-PMS-S02",
    "ARCH-D02"
   ]
  }
 ],
 "rels": [
  {
   "id": "gateway_filter",
   "from": "api_gateway",
   "to": "security_filter",
   "label": "Routes /pms requests",
   "tech": "HTTPS",
   "async": false,
   "covers": [
    "BE-U05",
    "PP-PMS-S01"
   ]
  },
  {
   "id": "filter_controller",
   "from": "security_filter",
   "to": "pms_subscription_controller",
   "label": "Delegates verified provider calls",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-LOGIN-M01",
    "BE-S03"
   ]
  },
  {
   "id": "controller_subscription",
   "from": "pms_subscription_controller",
   "to": "subscription_service",
   "label": "Calls plan purchase and capture",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S01"
   ]
  },
  {
   "id": "controller_publication",
   "from": "pms_subscription_controller",
   "to": "publication_service",
   "label": "Reads shared rooms and ratings",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S02"
   ]
  },
  {
   "id": "scheduler_subscription",
   "from": "pms_scheduler",
   "to": "subscription_service",
   "label": "Triggers expiry and order timeout",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S02"
   ]
  },
  {
   "id": "scheduler_publication",
   "from": "pms_scheduler",
   "to": "publication_service",
   "label": "Triggers publish retry",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U09",
    "INT-U03"
   ]
  },
  {
   "id": "scheduler_relay",
   "from": "pms_scheduler",
   "to": "partner_booking_relay_service",
   "label": "Triggers resend and reconcile",
   "tech": "in-process",
   "async": false,
   "covers": [
    "INT-U03"
   ]
  },
  {
   "id": "listing_publication",
   "from": "listing_event_listener",
   "to": "publication_service",
   "label": "Applies listing changes",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U02",
    "BE-U09"
   ]
  },
  {
   "id": "partner_event_publication",
   "from": "partner_event_listener",
   "to": "publication_service",
   "label": "Applies publish results and ratings",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U09",
    "INT-U02"
   ]
  },
  {
   "id": "request_relay",
   "from": "partner_request_listener",
   "to": "partner_booking_relay_service",
   "label": "Passes PMS requests",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U09",
    "INT-U01"
   ]
  },
  {
   "id": "reply_relay",
   "from": "booking_reply_listener",
   "to": "partner_booking_relay_service",
   "label": "Passes Booking replies and status changes",
   "tech": "in-process",
   "async": false,
   "covers": [
    "INT-U02"
   ]
  },
  {
   "id": "subscription_publication",
   "from": "subscription_service",
   "to": "publication_service",
   "label": "Triggers publish or withdraw",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S02"
   ]
  },
  {
   "id": "subscription_uses",
   "from": "subscription_service",
   "to": "subscription_model",
   "label": "Uses",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S01"
   ]
  },
  {
   "id": "publication_uses",
   "from": "publication_service",
   "to": "publication_model",
   "label": "Uses",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S02"
   ]
  },
  {
   "id": "publication_rating",
   "from": "publication_service",
   "to": "rating_snapshot_model",
   "label": "Uses",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U09"
   ]
  },
  {
   "id": "publication_source",
   "from": "publication_service",
   "to": "listing_source_model",
   "label": "Uses",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S02",
    "BE-U03"
   ]
  },
  {
   "id": "publication_plan_check",
   "from": "publication_service",
   "to": "subscription_model",
   "label": "Checks plan validity",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S02"
   ]
  },
  {
   "id": "relay_uses",
   "from": "partner_booking_relay_service",
   "to": "forwarded_booking_model",
   "label": "Uses",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U09"
   ]
  },
  {
   "id": "relay_plan_check",
   "from": "partner_booking_relay_service",
   "to": "subscription_model",
   "label": "Checks plan entitlement",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S02"
   ]
  },
  {
   "id": "relay_publication_check",
   "from": "partner_booking_relay_service",
   "to": "publication_model",
   "label": "Checks room is published",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S02"
   ]
  },
  {
   "id": "subscription_repo",
   "from": "subscription_service",
   "to": "pms_repository",
   "label": "Reads and writes plans",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "publication_repo",
   "from": "publication_service",
   "to": "pms_repository",
   "label": "Reads and writes publications, outbox",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03",
    "BE-U02"
   ]
  },
  {
   "id": "relay_repo",
   "from": "partner_booking_relay_service",
   "to": "pms_repository",
   "label": "Reads and writes bookings, pending",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03",
    "INT-U03"
   ]
  },
  {
   "id": "repo_map_subscription",
   "from": "pms_repository",
   "to": "subscription_model",
   "label": "Maps",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "repo_map_publication",
   "from": "pms_repository",
   "to": "publication_model",
   "label": "Maps",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "repo_map_rating",
   "from": "pms_repository",
   "to": "rating_snapshot_model",
   "label": "Maps",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "repo_map_source",
   "from": "pms_repository",
   "to": "listing_source_model",
   "label": "Maps",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "repo_map_forwarded",
   "from": "pms_repository",
   "to": "forwarded_booking_model",
   "label": "Maps",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "repo_db",
   "from": "pms_repository",
   "to": "pms_integration",
   "label": "Reads and writes",
   "tech": "JDBC",
   "async": false,
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "subscription_paypal",
   "from": "subscription_service",
   "to": "paypal_client",
   "label": "Calls order create and capture",
   "tech": "in-process",
   "async": false,
   "covers": [
    "PP-PMS-S01"
   ]
  },
  {
   "id": "paypal_call",
   "from": "paypal_client",
   "to": "payment_gateway",
   "label": "Creates and captures orders",
   "tech": "HTTPS",
   "async": false,
   "covers": [
    "PP-PMS-S01",
    "ARCH-D02"
   ]
  },
  {
   "id": "relay_send",
   "from": "partner_booking_relay_service",
   "to": "kafka_broker",
   "label": "Sends pp.pms.*.request, pms.reservation.* replies",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "INT-U01",
    "INT-U02",
    "BE-U09"
   ]
  },
  {
   "id": "outbox_read",
   "from": "outbox_relay",
   "to": "pms_repository",
   "label": "Reads outbox rows",
   "tech": "in-process",
   "async": false,
   "covers": [
    "BE-U02"
   ]
  },
  {
   "id": "outbox_kafka",
   "from": "outbox_relay",
   "to": "kafka_broker",
   "label": "Publishes pms.listing.* requests, pms.reservation.* outcomes",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "BE-U02",
    "BE-U09"
   ]
  },
  {
   "id": "kafka_listing",
   "from": "kafka_broker",
   "to": "listing_event_listener",
   "label": "Delivers listing, provider and branch changes",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "BE-U02"
   ]
  },
  {
   "id": "kafka_partner_events",
   "from": "kafka_broker",
   "to": "partner_event_listener",
   "label": "Delivers pms.listing.* results, pms.rating.snapshot",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "BE-U09",
    "INT-U02"
   ]
  },
  {
   "id": "kafka_partner_requests",
   "from": "kafka_broker",
   "to": "partner_request_listener",
   "label": "Delivers pms.reservation.* requests",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "INT-U01",
    "BE-U09"
   ]
  },
  {
   "id": "kafka_replies",
   "from": "kafka_broker",
   "to": "booking_reply_listener",
   "label": "Delivers pp.pms.*.response, pp.booking.status-changed",
   "tech": "Kafka",
   "async": true,
   "covers": [
    "INT-U02"
   ]
  },
  {
   "id": "pms_kafka",
   "from": "shared_pms",
   "to": "kafka_broker",
   "label": "Exchanges pms.listing.*, pms.reservation.*, pms.rating.snapshot",
   "tech": "Kafka, SASL_SSL",
   "async": true,
   "covers": [
    "BE-U09",
    "PP-PMS-S02",
    "ARCH-D02"
   ]
  },
  {
   "id": "boundary_discovery",
   "from": "pms_integration_service",
   "to": "discovery_service",
   "label": "Registers / sends heartbeat",
   "tech": "HTTPS",
   "async": false,
   "covers": [
    "BE-U06"
   ]
  }
 ]
}
```

## 6. Design discussion

### 1. Cloud data migration

PostgreSQL `pms_integration` đặt ở Máy 6 theo D05 và PQ-119 (✅), cùng vùng GCP với service, nên lời gọi JDBC không đi ra internet. PayPal Sandbox là dịch vụ bên ngoài; PMS Integration chỉ gửi số tiền 200 USD, tiền tệ và khóa idempotency, không giữ thông tin thẻ vì provider duyệt thanh toán trên trang PayPal. Shared PMS chạy ở Máy 5 do Squad 9 host (PM1, PP đề xuất) và nối vào broker của squad ở Máy 4; dữ liệu đi sang PMS chỉ là thông tin phòng tĩnh và trường khách tối thiểu (PM6, PM7), không có dữ liệu thanh toán.

### 2. Deployment strategy

PMS Integration Service chạy 1 instance; `pps-deploy` đặt nó ở Máy 2 (`machines/m2/compose.yaml`), tách khỏi Catalogue ở Máy 1 để mất một máy vẫn còn luồng PMS. Mọi component trong sơ đồ nằm trong cùng một process Spring Boot nên được triển khai cùng nhau. Vì chỉ có một instance, PMS Scheduler không cần khóa giữa nhiều instance, nhưng mỗi job vẫn phải chạy lại an toàn sau khi khởi động lại. Môi trường, pipeline và cách phát hành theo D15.

### 3. Resilience

**Kafka.** Bốn listener dùng group riêng theo D06 §3, §7. Create từ PMS lặp lại an toàn nhờ khóa chính `pms_booking_id`; Booking lặp lại an toàn nhờ `bookingId = UUIDv5(pmsBookingId)` (📝 D05 §5.3, PQ-48). Request tới Booking được ghi vào DB trước khi gửi, nên PMS Integration khởi động lại vẫn biết request nào đang chờ và gửi lại bằng cùng khóa (INT-U03, 📝 D06 §4.2). Event `pp.booking.status-changed` đến trước khi có liên kết `booking_id` thì vào `parked_event` (📝 D06 §5.2). Retry và DLT theo D06 §5.

**Circuit breaker.** PayPal Client bọc lời gọi PayPal bằng Resilience4j theo cùng mẫu R13a của Booking. Khi breaker mở, lời gọi bị từ chối ngay: order chưa từng capture giữ `CREATED`, order đã gọi capture giữ `APPROVED`, provider thử lại sau. Job đóng order `CREATED` quá 3 giờ khi PayPal trả lời được; order `APPROVED` chỉ đóng khi PayPal xác nhận chưa thu, không có câu trả lời thì giữ và cần người kiểm (SM-15). Lời gọi tới Booking và Shared PMS đi qua Kafka nên không có breaker HTTP; thay vào đó là thời gian chờ và gửi lại ở §4.

**Một bản cho thanh toán gói.** Khóa chống hai thao tác cùng lúc trên một order nằm trong bộ nhớ. Đúng khi service chạy 1 instance; tăng số instance thì phải đổi sang khóa trong database trước.

**Rate limiting.** Đường REST `/pms` đi qua API Gateway, rate limit theo IP và `providerId` (✅ D07 §5, PQ-61). Đường Kafka từ Shared PMS dùng quota byte theo principal của PMS (✅ PQ-53).

**Replication.** Service có 1 instance và PostgreSQL không có standby (✅ PQ-44). Mất instance thì PMS ngừng nhận quote và create mới từ PP; message nằm lại trên Kafka và được xử lý khi instance lên lại, trong giới hạn thời gian chờ của PMS. Readiness không gồm DB (✅ D07 §7, PQ-61).

### 4. Observability

Theo dõi consumer lag của sáu group PMS, số request tới Booking đang chờ và request quá deadline, số publication `FAILED`, số bản ghi outbox `PENDING`, trạng thái breaker PayPal, và số booking cần đối soát theo PQ-55 (📝 D06 §5). `correlationId` được ghi vào log ở cả hai chặng để nối một booking từ PMS tới Booking.

Công cụ giám sát là Cloud Monitoring, Cloud Logging và Ops Agent (✅ [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]]):

- **Số đo và dashboard.** PMS Integration xuất số đo ứng dụng qua OpenTelemetry; Ops Agent trên Máy 2 gửi vào Cloud Monitoring. Consumer lag lấy từ phép đo offset Kafka theo group và partition.
- **Cảnh báo và SLO.** D11 chưa đặt SLO riêng. Message mới vào DLT của PMS phát log có cấu trúc để tạo cảnh báo theo log; cảnh báo outbox dựa trên tuổi bản ghi chưa publish lâu nhất. Ngưỡng đo ở GĐ2.
- **Tra log.** Trong Cloud Logging, lọc theo `correlationId` cho Kafka.
- **Giới hạn trace.** M2 lần theo luồng giữa các service bằng log tương quan, chưa có distributed tracing. Phía Shared PMS nằm ngoài phạm vi log của PP.

### 5. Multi-tenancy

Not needed: Provider Portal phục vụ các provider trong cùng một sản phẩm, không bán cho nhiều tổ chức có dữ liệu cô lập. Gói PMS là quyền của từng provider và được kiểm ở Service; `squadCode` phân biệt squad đối tác trong message, không phải tenant.

### 6. Security service

(Lịch sử: trước 2026-12-02 sơ đồ này nộp cho ARCH-D02; Forum D07 xếp PMS là hệ thống ngoài nên D20 thay.) Đối tác của ARCH-D02 trong sơ đồ này là **Shared PMS** (D08 `shared_pms`, "Shared by both squads"), không phải Customer Portal. Danh tính provider do Account Service phát dưới dạng JWE (✅ D07 E2 về nơi giữ token). Gateway kiểm token; Security Filter của PMS Integration **kiểm lại** JWE và role trước khi cho mua gói hay xem phòng chia sẻ (✅ D07 E3, PQ-61). Shared PMS không gọi REST vào PP; nó chỉ nói chuyện qua Kafka bằng principal SASL riêng, với ACL chỉ trên `pms.*` (✅ D06 §8; ✅ PQ-53). Secret PayPal là biến môi trường, khai báo ở DevOps registry trước GĐ3.

### 7. Instances and scaling

Container PMS Integration Service chạy **1 instance** cố định (D03, D08). Component không có số instance riêng (MI-8). Các container ngoài ranh giới giữ số instance của D08: API Gateway x 1, Discovery Service x 2, Kafka Broker x 1, `pms_integration` x 1. Trên sơ đồ, `Discovery Service x 2` vẽ hai box chồng lệch (MI-1 → MI-3, MI-9); các element ngoài ranh giới khác có 1 instance hoặc là hệ thống ngoài.

## 7. Checklist C4

| Kiểm | Kết quả |
|---|---|
| Đúng level | Component diagram của một container; container khác chỉ là box trừu tượng, không mở bên trong (ARCH-D04) |
| L1 | Mọi điểm vào (trừ Security Filter) gọi ít nhất một Service; Security Filter chỉ chuyển cho PMS Subscription Controller; mọi Service dùng Domain Model và gọi Repository; Repository ánh xạ năm Domain Model và đọc ghi `pms_integration`; không điểm vào nào gọi thẳng Repository hay Domain Model; Domain Model không gọi ra ngoài |
| Lệch L1 chấp nhận | Outbox Relay là poller chủ động, đọc outbox thẳng qua Repository rồi phát lên Kafka, theo mẫu relay của D05 và D10. PayPal Client chỉ được Subscription Service gọi |
| Mũi tên bắt buộc | `subscription_publication`, `publication_plan_check`, `relay_plan_check`, `relay_publication_check`, `publication_source`, `repo_map_source` có mặt; mỗi chuyển trạng thái SM-14 → SM-17 có component chịu trách nhiệm (§3) |
| L2 | PMS Integration Service → Discovery Service "Registers / sends heartbeat [HTTPS]". Gateway → Discovery "Resolves service instances" là quan hệ giữa hai container, đã có ở D08 |
| Multi-instance | `Discovery Service x 2` hai box chồng lệch; boundary và component không vẽ chồng (MI-8) |
| ARCH-D02 | Component nói chuyện với nhau, với đối tác Shared PMS (Kafka) và với hệ thống ngoài PayPal Sandbox |
| ARCH-D05 | Mỗi box có tên, `[Kind: Technology]` và trách nhiệm dưới 12 từ. Mũi tên có nhãn động từ ngắn. Công nghệ của từng quan hệ ghi ở §5. |
| Q4 | Ba họ topic `pms.*` và tên topic đầy đủ ghi ở §4. |
| Kết nối | Đồ thị liên thông khi tính quan hệ chứa component. Cả 38 mũi tên bind đúng hai đầu theo spec ở §5. |
| Trình bày | Bản Excalidraw và SVG có tiêu đề, ngày cập nhật và 38 mũi tên nét liền với nhãn phía trên đường nối. Bốn khung có khoảng đệm quanh các component. |

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11 Walkthrough]]
- [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|Rationale 12 - PMS Integration Component]]
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[technical-documents/c4/02-container-provider-portal|D08 Backend Container]] · [[technical-documents/c4/04-component-booking-service|D10 Booking Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất|D06 §7]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency|D06 §4]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-14 PMS subscription|SM-14 → SM-17]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|ERD 05 Field Guide]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Catalog]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]] · [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]
