---
id: PLAN-M1-02
design: D03
tags: [planning, milestone-1, design-walkthrough, microservices, bounded-context, pps]
aliases: [D03 Service Decomposition Walkthrough, Chia microservice Provider Portal]
status: Draft
created: 2026-11-24
---
# 🧩 D03 - Walkthrough Service Decomposition

> [!abstract] Tóm tắt
> Đề xuất chia backend Provider Portal thành **7 microservice nghiệp vụ** (Account, Catalogue, Search, Booking, Rating, Event Notification, PMS Integration) cộng hạ tầng API Gateway, Discovery Service, Kafka và 2 Redis. Mỗi service sở hữu database riêng (BE-U03), giao tiếp với nhau chỉ qua Kafka (BE-U02), frontend và 2 API REST của CP đi qua Gateway. Note này chốt hướng xử lý G03 (gộp IAM + Profile), G04 (Event hỏi Search), G05 + ARCH-D02 (escrow nằm trong Booking, phí gói PMS nằm trong PMS Integration), A11 (PP-ROOM-M02 thuộc Booking) và đưa ra outline topic nội bộ `pp.*` cho D06. Trạng thái: **đề xuất, chờ team review** (S1-06, issue #10). Sơ đồ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw|Sync View]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw|Async + Data View]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/00-index|D03 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough|D02 System Context]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào]] |
| 2 | [[#2. Tiêu chí chia service]] |
| 3 | [[#3. Danh mục service]] |
| 4 | [[#4. Quyền sở hữu dữ liệu]] |
| 5 | [[#5. Các đường ranh đã cân nhắc]] |
| 6 | [[#6. Giao tiếp sync và async]] |
| 7 | [[#7. Bốn luồng chính qua các service]] |
| 8 | [[#8. Sơ đồ Service Decomposition View]] |
| 9 | [[#9. Tác động tới các design sau]] |
| 10 | [[#10. Câu hỏi mở]] |

## 1. Đầu vào

| Đầu vào | Nội dung | Nguồn |
|---|---|---|
| Cụm service ứng viên | IAM, PRF, CAT, SRH, PMS, RES, PAY, RAT, EVT | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#2.1. Service ứng viên (từ PLAN-M1-01, chờ D03)\|D01 §2.1]] |
| Lỗ hổng phải chốt ở D03 | G03 (IAM vs PRF), G04 (dữ liệu top 2 cho sự kiện), G05 (owner thanh toán gói PMS), A11 (PP-ROOM-M02) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix#3. Bảng phụ thuộc - mỗi design cần gì trước\|Dependency Matrix §3]] |
| Ranh giới hệ thống | Actor, hệ thống ngoài, kênh với CP/PMS | [[technical-documents/c4/01-context-provider-portal\|D02 Context]] |
| API contract v0.2.0 | Topic `rs.*` và service phản hồi; booking-service ≥ 2 instance cùng consumer group; mỗi request topic 3 partition, ≥ 2 instance bên phản hồi; shard primary resource theo country của branch; `cityCode` = `{country}-{XXX}`; outbox cho outcome; event scheduler lưu due time | Repo contract: `02-kafka-topics.md`, `00-conventions.md` §8, `pp-provided/01`, `02`, `03` |
| Lập trường CP | Stack Spring Boot, PostgreSQL, Redis, Kafka, Spring Cloud Gateway, Eureka có credential, Resilience4j; gateway và từng service đều kiểm tra token (K32); topic nội bộ đặt tên theo event (K32); PayPal (K15) | Repo `cps-customer-portal-master` |
| Kiến trúc | BE-U01 → BE-U09; BE-M07, M08 vẫn thiết kế (A10) | [[assignment-requirements/vi/01-common-requirements-vi#5.3. Backend Ultimo — Microservices\|Common §5.3]] |

## 2. Tiêu chí chia service

| # | Tiêu chí | Vì sao |
|---|---|---|
| T1 | Mỗi ràng buộc nghiệp vụ kiểm tra được trong **một** service, **một** transaction | BE-U01, BE-U03; tránh giao dịch phân tán cho việc cốt lõi (giữ phòng, chuyển shard tài khoản) |
| T2 | Mỗi topic `rs.*` của contract có đúng **một** service PP sở hữu | Contract §8.4: bên consume tạo topic; dễ trace và giải trình |
| T3 | Yêu cầu vận hành đặc thù nằm gọn trong một service: dự phòng booking, circuit breaker login, shard tài khoản, shard search | PP-BOOK-U01, PP-LOGIN-U06, PP-REG-U03, PP-SEARCH-U01 |
| T4 | Hệ thống ngoài có ít service gọi nhất có thể (Google/Email → Account; PayPal → Booking và PMS Integration; PMS → PMS Integration) | Ít chỗ giữ credential, retry và circuit breaker |
| T5 | Có ≥ 2 service vừa nói chuyện nội bộ, vừa với CP, vừa với hệ thống ngoài để vẽ 2 BE component diagram | ARCH-D02 (D10, D11) |
| T6 | Ba người, mỗi người sở hữu trọn vài service giải thích được khi phỏng vấn | TW-S07, rubric Presentation |

## 3. Danh mục service

| id | Service | Bounded context | Trách nhiệm | ID `PP-*` chính | REST qua Gateway | Instance | Database |
|---|---|---|---|---|---|---|---|
| `account_service` | Account Service | Provider Identity & Profile | Đăng ký, kích hoạt, login email/phone, khóa tài khoản, SSO Google, JWE access + refresh, thu hồi token, hồ sơ công khai, logo, `payee` PayPal của provider, chuyển shard khi đổi quốc gia cư trú | PP-REG-*, PP-LOGIN-*, PP-PROFILE-* | ✅ `/auth`, `/providers` | **2** (PP-LOGIN-U06 cần đích khỏe để chuyển sang) | Account DB (PostgreSQL, shard theo `countryOfResidence`) + Routing Cache (Redis) + Token Revocation Store (Redis riêng) |
| `catalogue_service` | Catalogue Service | Room Catalogue | Branch (city/country trong sub-region), listing phòng + số lượng, ảnh, tiện nghi (enum 7 giá trị), archive phòng sang bảng riêng, gói giảm giá + chính sách cho từng phòng, danh sách city (PP-API-01) | PP-ROOM-S01 → S06, PP-ROOM-M01, PP-DISCOUNT-S01 | ✅ `/branches`, `/rooms`, `/discounts`, `/locations` | 1 | Catalogue DB (PostgreSQL, shard theo country của branch) |
| `search_service` | Search Service | Search (read model) | Read model FTS của provider/phòng cho CP; lọc city, `providerType`, tiện nghi; keyset pagination; rating snapshot; trả top 2 provider theo city cho Event | PP-SEARCH-*, PP-ROOM-U02, PP-SEARCH-U01 | ❌ (chỉ Kafka) | **2** (contract §8.4: request topic có ≥ 2 instance phản hồi) | Search DB (PostgreSQL FTS, shard theo country) |
| `booking_service` | Booking Service (Reservation - D01 `RES` + escrow của `PAY`) | Reservation & Escrow (Primary Resource) | Quote (giá + giảm giá + `payee`), tạo booking, giữ phòng không tự hết hạn, duyệt (chỉ provider sở hữu), hủy, danh sách quy trình + archive quy trình, review eligibility, outcome qua outbox, nhận booking PMS chuyển về; escrow với PayPal: release (payout tới `payee`), payout sandbox, refund khoản đang giữ | PP-BOOK-*, PP-MONEY-S01, M03, U01, PP-ROOM-M02, PP-DISCOUNT-S02 | ✅ `/bookings` (PP FE + PP-API-09 của CP) | **2** (PP-BOOK-U01, contract "Redundancy of the booking service") | Booking DB (PostgreSQL, shard theo country của branch) |
| `rating_service` | Rating Service | Rating Statistics (dữ liệu của CP) | Gửi `rs.rating.statistics/summaries/reviews.request`, ghép response theo `correlationId`, resend 10 s + 2/4/8 s, cache kết quả, đẩy rating summary mỗi 10 phút cho Search | PP-RATING-*, (snapshot cho PP-SEARCH-S02) | ✅ `/ratings` | 1 | Rating DB (PostgreSQL) |
| `event_notification_service` | Event Notification Service | Regional Event Notification | Consume `rs.event.favorite`, lưu lịch (ngay / mốc 60 ngày), hỏi Search top 2 provider, publish `rs.event.notification` đúng một lần mỗi `favoriteId`, DLT `rs.event.favorite.dlt` | PP-EVENT-* | ❌ (chỉ Kafka) | 1 | Event DB (PostgreSQL) |
| `pms_integration_service` | PMS Integration Service | Cross-ecosystem PMS | Gói PMS (thu phí 200 USD qua PayPal, trạng thái, thời hạn, quyền lợi), publish/gỡ phòng chia sẻ khi gói còn/hết hạn, chặn thao tác liên nền tảng khi hết gói, nhận booking PMS chuyển về và đưa sang Booking | PP-PMS-S01, PP-PMS-S02, BE-U09 | ✅ `/pms` | 1 | PMS Integration DB (PostgreSQL) |

Hạ tầng (không phải service nghiệp vụ):

| id | Thành phần | Vai trò | Requirement | Instance |
|---|---|---|---|---|
| `api_gateway` | API Gateway (Spring Cloud Gateway) | Định tuyến REST theo Discovery, kiểm JWE + revocation, rate limit theo user và partner key, circuit breaker cho đích login, trả `503` có kiểm soát khi hết instance | BE-U04, BE-U05, BE-U07, BE-U08, PP-LOGIN-U06 | 1 (Máy 4) |
| `discovery_service` | Discovery Service (Eureka, bắt buộc credential) | Mọi service đăng ký + heartbeat; Gateway resolve instance | BE-U06, check L2 | 1 (Máy 4) |
| `kafka_broker` | Kafka Broker | Topic `rs.*` với CP, topic PMS, topic nội bộ `pp.*` | BE-U02, BE-U09, INT-U01 → U03 | 1 (Máy 4, dùng chung CP) |
| `provider_web_app` | Provider Web App (React SPA) | Màn hình provider/lễ tân; chỉ gọi Gateway | FE-L01 → L05, FE-U01 | 1 (Máy 3) - chi tiết ở D09 |

## 4. Quyền sở hữu dữ liệu

Mỗi dữ liệu có **một** service sở hữu authoritative; service khác chỉ giữ **bản sao đọc** cập nhật qua event Kafka (không đọc database của nhau - BE-U03).

| Dữ liệu (entity ứng viên D01 §2.2) | Service sở hữu | Bản sao ở đâu | Cập nhật bản sao qua |
|---|---|---|---|
| `ProviderAccount`, `ActivationToken`, `SsoIdentity`, `LoginAttempt`, `RefreshToken`, `AccountDirectory`, `ProviderProfile` (gồm `providerType`, logo, `payee`) | Account | Search (tên, loại, logo), Booking (tên, `payee` cho Quote) | `pp.account.provider-changed` |
| `Branch`, `RoomListing`, `RoomImage`, `RoomAmenity`, `ArchivedRoomListing`, `DiscountPackage`, `RoomDiscountPolicy` | Catalogue | Search (document FTS), Booking (giá, tổng số lượng, chính sách giảm giá), PMS Integration (phòng được chia sẻ) | `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed` |
| Số phòng đang giữ / đã xác nhận (tồn kho thực) | **Booking** | Search (số trống cho PP-SEARCH-S03), Catalogue (chặn archive phòng có booking active - PP-ROOM-S04) | `pp.booking.inventory-changed` |
| `Reservation`, `ReservationGuest`, `AppliedDiscountSnapshot`, `WorkflowArchive`, `OutboxMessage` | Booking | - | - |
| `EscrowTransaction`, `PaymentOperation` | Booking | - (trạng thái tiền đi kèm `rs.booking.outcome`) | - |
| `PmsSubscriptionPayment` | PMS Integration | - | - |
| `RatingStatsRequest`, `RatingStatsResult`, rating summary | Rating (bản sao của CP - CP là authoritative) | Search (`RatingSummarySnapshot`) | `pp.rating.summary-updated` |
| `EventNotificationSchedule` | Event Notification | - | - |
| `PmsSubscription`, `SharedRoomPublication` | PMS Integration | - (FE đọc trạng thái gói trực tiếp từ PMS Integration để hiện trên trang hồ sơ) | - |

## 5. Các đường ranh đã cân nhắc

### R1 - G03: Account và Profile một service hay hai

| Phương án | Ưu | Nhược |
|---|---|---|
| R1-A. **Một Account Service** (gộp IAM + PRF) | PP-PROFILE-U02 "di chuyển toàn bộ bản ghi tài khoản" khi đổi shard key nằm trong **một** service, một DB → migrate bằng transaction cục bộ + `AccountDirectory` cập nhật cùng lúc; login và hồ sơ cùng đọc một shard | Service lớn nhất cụm A; scale login thì scale cả hồ sơ |
| R1-B. Hai service IAM và Provider Profile | Mỗi service nhỏ; hồ sơ lỗi không ảnh hưởng login | Đổi quốc gia cư trú phải chuyển bản ghi ở **hai** DB → saga, trong lúc chuyển login có thể tìm sai shard (vi phạm PP-LOGIN-U03) |

**Đề xuất: R1-A.** Shard key đề xuất là `countryOfResidence` (trường sửa được ở PP-PROFILE-S01) để demo được việc chuyển shard; CP cũng chọn cách này cho account (CP B8). Bảng `AccountDirectory` (email, phone → shard) giải G08, G09; chi tiết ở D05.

### R2 - G04: Event Notification lấy top 2 provider từ đâu

| Phương án | Ưu | Nhược |
|---|---|---|
| R2-A. **Event hỏi Search** qua `pp.search.top-providers.request/response` | Search đã có rating snapshot, giá/đêm, logo, loại, tên trong cùng shard country → một truy vấn | Thêm một vòng Kafka nội bộ |
| R2-B. Event tự giữ projection (consume catalogue + rating event) | Không phụ thuộc Search lúc publish | Lặp logic read model; hai nơi có thể lệch |
| R2-C. Gộp Event vào Search | Ít service | Trộn lịch hẹn giờ (bền vững, chạy một lần) với search (stateless, scale ngang) |

**Đề xuất: R2-A.**

### R3 - G05 và ARCH-D02: thanh toán là service riêng hay nằm trong service trả tiền

| Phương án | Ưu | Nhược |
|---|---|---|
| R3-A. Một Payment Service riêng cho mọi lời gọi PayPal | Một chỗ giữ credential và log giao dịch; dễ đổi gateway | Booking và PMS Integration **không còn gọi hệ thống ngoài nào** → không service nào thỏa ARCH-D02 theo cách đọc chặt ("vừa nội bộ, vừa partner, vừa hệ thống ngoài"); escrow thành saga 3 bước qua Kafka |
| R3-B. **Escrow nằm trong Booking, phí gói PMS nằm trong PMS Integration** | Booking giao tiếp nội bộ (Catalogue, PMS Integration), với CP (`rs.booking.*`) và với PayPal → ứng viên số 1 cho BE component D10. PMS Integration giao tiếp nội bộ, với Shared PMS và PayPal → ứng viên D11. Release/refund nằm cùng service với trạng thái booking | Hai service giữ credential PayPal (dùng chung một thư viện client và một REST app của PP trên tài khoản platform) |

**Đề xuất: R3-B** (CP chọn cùng hướng cho order-service và premium-service - CP R2-A, K06). Phương án R3-A là bản nháp đầu của note này, đã bỏ ngày 2026-11-24 vì lý do ARCH-D02. Luồng phí gói PMS: FE → Gateway → PMS Integration tạo order PayPal → provider duyệt trên PayPal → PMS Integration capture → kích hoạt 1 năm; trang hồ sơ (FE) gọi `/pms` để hiện trạng thái và hạn (PP-PMS-S01), nên Account không cần bản sao.

### R4 - A11: PP-ROOM-M02 thuộc service nào

**Đề xuất:** Booking Service. Dữ liệu là danh sách **booking** theo quy trình (pending mới nhất lên đầu) và cờ archive quy trình (`WorkflowArchive`), khác hủy booking và khác archive phòng (Catalogue). Màn hình nằm trong PP FE cạnh chỗ duyệt booking (ứng viên D12).

### R5 - Tồn kho phòng nằm ở Catalogue hay Booking

| Phương án | Ưu | Nhược |
|---|---|---|
| R5-A. **Booking giữ phần đã giữ/đã xác nhận**, Catalogue giữ tổng số lượng | Giữ phòng (PP-BOOK-S02) là transaction cục bộ trong Booking DB, không cần saga; đáp ứng T1 | Catalogue biết số booking active qua event → có độ trễ khi provider archive phòng ngay sau booking mới |
| R5-B. Catalogue giữ tồn kho, Booking hỏi qua Kafka | Một nơi giữ số lượng | Mỗi booking là saga hai service; failover của booking phụ thuộc thêm Catalogue |

**Đề xuất: R5-A.** Rủi ro độ trễ được chặn bằng cách Booking từ chối giữ phòng của listing đã nhận `listing-changed` trạng thái archived, và Catalogue chỉ archive khi bản sao `activeBookings = 0`.

### R6 - Rating snapshot cho search

**Đề xuất:** Rating Service gọi `rs.rating.summaries.request` mỗi 10 phút (contract D3 của rationale API contract) và publish `pp.rating.summary-updated`; Search lưu snapshot cạnh provider trong cùng shard. Một service duy nhất nói chuyện với CP về rating (T4), Search không phải gọi CP khi trả kết quả (A03, PP-SEARCH-U01).

### R7 - Gateway đọc Token Revocation Store

Token Revocation Store (Redis riêng, PP-LOGIN-M04) do Account sở hữu và ghi; Gateway **chỉ đọc** để từ chối token đã thu hồi trước khi định tuyến (PP-LOGIN-M03). Đây là ngoại lệ có chủ đích của "không dùng chung kho" vì Gateway là hạ tầng, không phải microservice; từng service vẫn tự giải mã JWE và kiểm claim (giống CP K32). Phương án thay thế (Gateway gọi Account mỗi request) làm Account thành điểm nghẽn. **Chốt cuối ở D07.**

### R8 - PMS Integration là adapter riêng

**Đề xuất:** một service riêng nói chuyện với PMS (T4), kiểm quyền lợi gói trước mọi thao tác liên nền tảng (PP-PMS-S02), consume `listing-changed` để publish/gỡ phòng, và chuyển booking PMS gửi về sang Booking qua `pp.pms.booking-forwarded`. Topic PMS chưa đặt tên (chờ PMS contract hai squad).

## 6. Giao tiếp sync và async

| Kênh | Dùng cho | Requirement |
|---|---|---|
| REST qua API Gateway | PP Web App → Account, Catalogue, Booking, Rating, PMS Integration; CP → Catalogue (PP-API-01), Booking (PP-API-09) | BE-U05, BE-U06, FE-L04, contract |
| Kafka `rs.*` (contract) | CP ↔ Search, Booking, Rating, Event | INT-U01 → U03, PP-SEARCH-U02, PP-BOOK-U01, PP-RATING-U01, PP-EVENT-U01 |
| Kafka `pp.*` (nội bộ, **đề xuất** cho D06) | Service ↔ service | BE-U02 |
| Kafka topic PMS (chưa đặt tên) | PMS Integration ↔ Shared PMS | BE-U09 |
| HTTPS / SMTP | Account → Google, Email; Booking → PayPal (escrow); PMS Integration → PayPal (phí gói) | PP-REG-U01, PP-REG-S03, PP-MONEY-U01, PP-PMS-S01 |
| JDBC / Redis | Mỗi service → database của chính nó | BE-U03 |

Topic `rs.*` theo service PP sở hữu (từ `02-kafka-topics.md`):

| Service | Consume | Produce |
|---|---|---|
| Search | `rs.search.providers.request`, `rs.search.rooms.request` | `rs.search.providers.response`, `rs.search.rooms.response` |
| Booking | `rs.booking.quote.request`, `rs.booking.create.request`, `rs.booking.cancel.request`, `rs.booking.eligibility.request` | Các `.response` tương ứng, `rs.booking.outcome` (qua outbox) |
| Rating | `rs.rating.statistics.response`, `rs.rating.summaries.response`, `rs.rating.reviews.response` | Các `.request` tương ứng |
| Event Notification | `rs.event.favorite`, `rs.event.favorite.dlt` | `rs.event.notification`, `rs.event.favorite.dlt` |

Outline topic nội bộ (tên theo event, CP K32 dùng cùng quy ước; key giữ thứ tự theo đối tượng):

| Topic | Producer | Consumer | Key | Mục đích |
|---|---|---|---|---|
| `pp.account.provider-changed` | Account | Search, Booking | `providerId` | Tên, loại, logo, `payee` |
| `pp.catalogue.branch-changed` | Catalogue | Search, Booking | `branchId` | Địa chỉ, `cityCode` |
| `pp.catalogue.listing-changed` | Catalogue | Search, Booking, PMS Integration | `roomId` | Tạo/sửa/archive phòng, giá, tổng số lượng, chính sách giảm giá, cờ chia sẻ |
| `pp.booking.inventory-changed` | Booking | Search, Catalogue | `roomId` | Số đang giữ/đã xác nhận |
| `pp.booking.status-changed` | Booking | PMS Integration | `bookingId` | Quyết định của lễ tân cho booking do PMS chuyển về |
| `pp.rating.summary-updated` | Rating | Search | `providerId` | Rating snapshot cho search |
| `pp.search.top-providers.request` / `.response` | Event Notification ↔ Search | `cityCode` | Top 2 provider của city sự kiện |
| `pp.pms.booking-forwarded` | PMS Integration | Booking | `pmsBookingId` | Booking của squad đối tác cho phòng của PP |

## 7. Bốn luồng chính qua các service

| Luồng | Các bước (rút gọn) | ID |
|---|---|---|
| CP đặt phòng + escrow | CP authorize + capture vào tài khoản platform → `rs.booking.create.request` → Booking (1 trong 2 instance cùng consumer group) giữ phòng → `rs.booking.create.response` → lễ tân duyệt qua Gateway → Booking gọi PayPal release (payout tới `payee`) và đổi trạng thái trong cùng service → ghi outbox → `rs.booking.outcome`; hủy thì Booking refund khoản đang giữ | PP-BOOK-S01, S02, U01, PP-MONEY-U01, S01 |
| Tạo phòng → search + PMS | Provider tạo phòng qua Gateway → Catalogue → `pp.catalogue.listing-changed` → Search cập nhật document FTS; PMS Integration kiểm gói còn hạn rồi publish phòng chia sẻ lên PMS | PP-ROOM-S02, PP-SEARCH-S01, PP-PMS-S02, BE-U09 |
| Thống kê rating | Provider mở trang rating → Gateway → Rating gửi `rs.rating.statistics.request` (giữ `correlationId`) → CP trả trên `.response` → Rating ghép và trả; timeout thì resend | PP-RATING-S01, M01, U01, U02 |
| Thông báo sự kiện | CP publish `rs.event.favorite` → Event lưu lịch (ngay hoặc mốc 60 ngày) → đến hạn hỏi Search top 2 → publish `rs.event.notification` đúng một lần | PP-EVENT-S01, S02, U01, U02 |

## 8. Sơ đồ Service Decomposition View

**View 1/2 - đồng bộ (routing, discovery, external calls)**

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw]]

**View 2/2 - bất đồng bộ + dữ liệu (Kafka, database per service)**

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw]]

| Hạng mục | Nội dung |
|---|---|
| File | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw\|02-service-decomposition-sync-view]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw\|03-service-decomposition-async-data-view]] |
| Vai trò | **Bản làm việc** của D03, ký hiệu C4 level Container; là đầu vào cho BE container diagram chính thức ở D08. Không nộp như một container diagram thứ hai (ARCH-D01 chỉ cho đúng 1 BE container) nên để trong sandbox, không đặt ở `technical-documents/c4/` |
| Bố cục (v0.3, 2026-11-24) | Tách **2 view** theo hub. Mỗi service nối tới 3 hub (Gateway, Discovery, Kafka) nên một sơ đồ chung chắc chắn có đường cắt nhau (đồ thị dạng K3,3 không vẽ phẳng được). View 1: API Gateway ở giữa phía trên, Discovery Service ở giữa phía dưới, hàng 7 service ở giữa có khe để Gateway → Discovery đi thẳng; định tuyến tỏa từ trên, đăng ký tỏa từ dưới nên không cắt nhau. View 2: Kafka là trục ngang ở giữa, DB nằm ngay trên service sở hữu, CP và Shared PMS cắm vào Kafka từ dưới. Vị trí cột service giống nhau ở cả hai view. Kiểm tra: 0 mũi tên cắt box, 0 nhãn chồng nhau; còn 1 giao cắt có chủ đích ở View 1 (PMS Integration → PayPal cắt Gateway → Booking) |
| L1 (4 layer) | Không áp dụng (không có component diagram) |
| L2 (Discovery) | ✅ View 1 có `Discovery Service`; 7 service đều "Registers / sends heartbeat"; Gateway "Resolves service instances". View 2 không vẽ lại Discovery (cùng một design, chỉ khác góc nhìn) |
| Multi-instance | ✅ Account, Booking, Search vẽ 2 box chồng lệch phải + xuống, nhãn `x 2` (MI-1 → MI-3); còn lại 1 box (MI-5) |
| Database | ✅ Mỗi service một cylinder, chỉ nối với service sở hữu; shard ghi trong mô tả, số shard và vị trí vẽ ở D05/D08 |
| Connectivity | ✅ Đã chạy script kiểm tra: mọi element có quan hệ, mũi tên không cắt qua box không liên quan |
| Kafka | View 2: một broker dạng ống làm trục giữa; mỗi service nối broker; CP và Shared PMS nối broker |
| Không emoji | ✅ Đã rà toàn bộ `text` |

## 9. Tác động tới các design sau

| Design | Cần làm theo D03 |
|---|---|
| D01 | Đổi cột Service trong ma trận: IAM + PRF → `Account`; RES → `Booking`; G03, G04, G05, A11 chuyển sang "có hướng xử lý" sau khi team duyệt |
| D04 | ERD chia 8 boundary theo §3; bản sao đọc ở §4 vẽ nét đứt "reference by ID" (thống nhất với CP, K39) |
| D05 | Shard key: Account theo `countryOfResidence`; Catalogue, Booking, Search theo country của branch (contract); kho ảnh G07; `AccountDirectory` |
| D06 | Chốt tên và payload `pp.*` ở §6; partition, DLQ, retry |
| D07 | Route Gateway ở §3; R7 revocation; circuit breaker cho Account; rate limit theo partner key |
| D08 | Dựng BE container chính thức từ view này (thêm shard cylinder nếu D05 chốt vẽ mỗi shard) |
| D10, D11 | D10 = Booking (nội bộ: Catalogue, PMS Integration; partner: CP; ngoài: PayPal). D11 theo plan là Catalogue + PMS, nhưng Catalogue không gọi hệ thống ngoài → đề xuất D11 tập trung vào **PMS Integration** (nội bộ: Catalogue, Booking; hệ sinh thái đối tác: Shared PMS; ngoài: PayPal) - chốt ở D08 |

## 10. Câu hỏi mở

| # | Câu hỏi | Đề xuất xử lý |
|---|---|---|
| Q-D03-1 | Team đồng ý 7 service hay muốn gộp Event vào Search, Rating vào Search để giảm khối lượng M2? | Giữ 7 ở thiết kế M1 (Ultimo, AGENTS §3b); nếu M2 quá tải thì hạ cấp phải hỏi người dùng (§3b.3) |
| Q-D03-2 | D11 cần một service "vừa nội bộ, vừa partner, vừa hệ thống ngoài" (ARCH-D02): Catalogue không gọi hệ thống ngoài | Đổi trọng tâm D11 sang PMS Integration (xem §9); cập nhật tên D11 trong Overview nếu team đồng ý |
| Q-D03-3 | Chia owner service cho 3 người | Gợi ý theo cụm data model của PLAN-M1-01 (S1-17 → S1-19): cụm A - Account; cụm B - Catalogue, Search, PMS Integration; cụm C - Booking, Rating, Event Notification (cần team xác nhận) |
| Q-D03-4 | Contract PMS của PP còn ghi "CP never connects to the PMS" | Sửa theo Forum D02 (xem D02 N3) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw|D03 Sync View]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw|D03 Async + Data View]]
- [[technical-documents/c4/01-context-provider-portal|C4 L1 - System Context]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|System Context and Service Decomposition Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|D01 - Traceability Matrix]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]]
