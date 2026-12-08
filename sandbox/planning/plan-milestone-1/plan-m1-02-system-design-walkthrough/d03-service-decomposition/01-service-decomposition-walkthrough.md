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
> Đề xuất chia backend Provider Portal thành **7 microservice nghiệp vụ** (Account, Catalogue, Search, Booking, Rating, Event Notification, PMS Integration) cộng hạ tầng API Gateway, Discovery Service x 2, 1 Kafka broker dùng chung CP, 4 Redis (revocation, routing tài khoản, search cache, routing booking), Elasticsearch 1 node cho FTS `ANY` 🎁 (D05 Q7) và kho ảnh Cloudflare R2 (external). Mỗi service sở hữu database riêng (BE-U03), giao tiếp với nhau chỉ qua Kafka (BE-U02), frontend và 2 API REST của CP đi qua Gateway. Note này chốt hướng xử lý G03 (gộp IAM + Profile), G04 (Event hỏi Search), G05 + ARCH-D02 (escrow nằm trong Booking, phí gói PMS nằm trong PMS Integration), A11 (PP-ROOM-M02 thuộc Booking) và đưa ra outline topic nội bộ `pp.*` cho D06. Trạng thái: **đề xuất v0.4, chờ team review** (S1-06, issue #10). v0.4 (2026-11-24) sửa theo lượt rà requirement: thêm R2 cho ảnh (R9), định tuyến `bookingId` → shard và search không có city (R10, R11), Redis cache cho search (R12), xử lý điểm lỗi đơn ở hạ tầng (R13: Discovery 2 peer; Kafka giữ 1 broker có trade-off), idempotency cho PayPal (R14), dữ liệu đối tác qua PMS (R15), cách gộp hai view vào D08 (§9). **Sửa 2026-11-25 theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05]]** (15 PostgreSQL, ghi directory trước, Elasticsearch, cache theo phiên bản); hai hình Excalidraw **chưa** vẽ lại, chỗ khác thì D05 thắng. Sơ đồ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw|Sync View]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw|Async + Data View]].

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
| 7 | [[#7. Năm luồng chính qua các service]] |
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

| #   | Tiêu chí                                                                                                                          | Vì sao                                                                                        |
| --- | --------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| T1  | Mỗi ràng buộc nghiệp vụ kiểm tra được trong **một** service, **một** transaction                                                  | BE-U01, BE-U03; tránh giao dịch phân tán cho việc cốt lõi (giữ phòng, chuyển shard tài khoản) |
| T2  | Mỗi topic `rs.*` của contract có đúng **một** service PP sở hữu                                                                   | Contract §8.4: bên consume tạo topic; dễ trace và giải trình                                  |
| T3  | Yêu cầu vận hành đặc thù nằm gọn trong một service: dự phòng booking, circuit breaker login, shard tài khoản, shard search        | PP-BOOK-U01, PP-LOGIN-U06, PP-REG-U03, PP-SEARCH-U01                                          |
| T4  | Hệ thống ngoài có ít service gọi nhất có thể (Google/Email → Account; PayPal → Booking và PMS Integration; PMS → PMS Integration) | Ít chỗ giữ credential, retry và circuit breaker                                               |
| T5  | Có ≥ 2 service vừa nói chuyện nội bộ, vừa với CP, vừa với hệ thống ngoài để vẽ 2 BE component diagram                             | ARCH-D02 (D10, D11)                                                                           |
| T6  | Ba người, mỗi người sở hữu trọn vài service giải thích được khi phỏng vấn                                                         | TW-S07, rubric Presentation                                                                   |

## 3. Danh mục service

| id | Service | Bounded context | Trách nhiệm | ID `PP-*` chính | REST qua Gateway | Instance | Database |
|---|---|---|---|---|---|---|---|
| `account_service` | Account Service | Provider Identity & Profile | Đăng ký, kích hoạt, login email/phone, khóa tài khoản, SSO Google, JWE access + refresh, thu hồi token, hồ sơ công khai, logo (resize 256 x 256 + nén WebP trong service rồi upload R2 - PP-PROFILE-M01), `payee` PayPal của provider, chuyển shard khi đổi quốc gia cư trú | PP-REG-*, PP-LOGIN-*, PP-PROFILE-* | ✅ `/auth`, `/providers` | **2** (PP-LOGIN-U06 cần đích khỏe để chuyển sang) | Account DB (PostgreSQL, shard theo `countryOfResidence`) + Routing Cache (Redis) + Token Revocation Store (Redis riêng) + bucket R2 `pp-provider-logos` |
| `catalogue_service` | Catalogue Service | Room Catalogue | Branch (city/country trong sub-region), listing phòng + số lượng, ảnh (resize 1600 px + thumbnail 400 px, nén WebP, upload R2), tiện nghi (enum 7 giá trị), archive phòng sang bảng riêng, gói giảm giá + chính sách cho từng phòng, danh sách city (PP-API-01, cache trong bộ nhớ 24 h) | PP-ROOM-S01 → S06, PP-ROOM-M01, PP-DISCOUNT-S01 | ✅ `/branches`, `/rooms`, `/discounts`, `/locations` | 1 | Catalogue DB (PostgreSQL, shard theo country của branch) + bucket R2 `pp-room-images` |
| `search_service` | Search Service | Search (read model) | Read model FTS của provider/phòng cho CP; lọc city, `providerCategory`, tiện nghi; keyset pagination; rating snapshot; trả top 2 provider theo city cho Event | PP-SEARCH-*, PP-ROOM-U02, PP-SEARCH-U01 | ❌ (chỉ Kafka) | **2** (contract §8.4: request topic có ≥ 2 instance phản hồi) | Search DB (PostgreSQL, shard theo country; `ALL` bằng `pg_trgm`) + Elasticsearch 1 node (`ANY` 🎁, lỗi thì lùi FTS PostgreSQL - D05 §7) + Search Cache (Redis: trang kết quả theo phiên bản city TTL 60 s, map `provider:{providerId}:shards` - BE-M08, contract) |
| `booking_service` | Booking Service (Reservation - D01 `RES` + escrow của `PAY`) | Reservation & Escrow (Primary Resource) | Quote (giá + giảm giá + `payee`), tạo booking, giữ phòng không tự hết hạn, duyệt (chỉ provider sở hữu), hủy, danh sách quy trình + archive quy trình, review eligibility, outcome qua outbox, nhận booking PMS chuyển về; escrow với PayPal: release (payout tới `payee`), payout sandbox, refund khoản đang giữ | PP-BOOK-*, PP-MONEY-S01, M03, U01, PP-ROOM-M02, PP-DISCOUNT-S02 | ✅ `/bookings` (PP FE + PP-API-09 của CP) | **2** (PP-BOOK-U01, contract "Redundancy of the booking service") | Booking DB (PostgreSQL, shard theo country của branch, kèm bảng directory không shard `bookingId → shard`) + Booking Routing Cache (Redis `booking:{bookingId}:shard`) |
| `rating_service` | Rating Service | Rating Statistics (dữ liệu của CP) | Gửi `rs.rating.statistics/summaries/reviews.request`, ghép response theo `correlationId`, resend 10 s + 2/4/8 s, cache kết quả, đẩy rating summary mỗi 10 phút cho Search | PP-RATING-*, (snapshot cho PP-SEARCH-S02) | ✅ `/ratings` | 1 | Rating DB (PostgreSQL) |
| `event_notification_service` | Event Notification Service | Regional Event Notification | Consume `rs.event.favorite`, lưu lịch (ngay / mốc 60 ngày), hỏi Search top 2 provider, publish `rs.event.notification` đúng một lần mỗi `favoriteId`, DLT `rs.event.favorite.dlt` | PP-EVENT-* | ❌ (chỉ Kafka) | 1 | Event DB (PostgreSQL) |
| `pms_integration_service` | PMS Integration Service | Cross-ecosystem PMS | Gói PMS (thu phí 200 USD qua PayPal, trạng thái, thời hạn, quyền lợi), publish/gỡ phòng chia sẻ khi gói còn/hết hạn, chặn thao tác liên nền tảng khi hết gói, nhận booking PMS chuyển về và đưa sang Booking | PP-PMS-S01, PP-PMS-S02, BE-U09 | ✅ `/pms` | 1 | PMS Integration DB (PostgreSQL) |

**Số instance (2026-11-25):** Account, Catalogue, Search, Booking mỗi service 3 instance PostgreSQL (`vn`, `th`, `global`), ba service còn lại mỗi service 1, tổng **15**, tất cả ở Máy 6, không standby (PQ-44, [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Rationale 04]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#2. Kiểm kê kho dữ liệu|D05 §2]]). "Directory không shard" trong bảng trên nằm ở instance `global`.

Hạ tầng (không phải service nghiệp vụ):

| id | Thành phần | Vai trò | Requirement | Instance |
|---|---|---|---|---|
| `api_gateway` | API Gateway (Spring Cloud Gateway) | Định tuyến REST theo Discovery, kiểm JWE + revocation, rate limit REST theo user, IP login và partner key, circuit breaker cho đích login, trả `503` có kiểm soát khi hết instance | BE-U04, BE-U05, BE-U07, BE-U08, PP-LOGIN-U06 | 1 (Máy 4) - stateless, Docker tự khởi động lại; trade-off ở R13 |
| `discovery_service` | Discovery Service (Eureka, bắt buộc credential) | Mọi service đăng ký + heartbeat; Gateway resolve instance; 2 peer sao chép registry cho nhau | BE-U06, check L2 | **2** (Máy 4) |
| `kafka_broker` | Kafka Broker (KRaft) | Topic `rs.*` với CP, topic PMS, topic nội bộ `pp.*`; dữ liệu topic trên Docker volume; quota cho principal SASL của CP | BE-U02, BE-U04, BE-U09, INT-U01 → U03 | 1 (Máy 4, dùng chung CP) - trade-off ở R13 |
| `object_storage` | Cloudflare R2 (External System, S3 API) | Hai bucket riêng: `pp-room-images` (Catalogue), `pp-provider-logos` (Account); mỗi service một access key chỉ có quyền trên bucket của mình; bucket **public-read** qua domain công khai: trình duyệt và CP tải ảnh bằng URL không hết hạn (đổi 2026-11-24 theo CP P1; bản cũ dùng URL có chữ ký 1 h) | PP-ROOM-S05, PP-PROFILE-M01, G07 | Managed (không tính instance) |
| `provider_web_app` | Provider Web App (React SPA) | Màn hình provider/lễ tân; chỉ gọi Gateway | FE-L01 → L05, FE-U01 | 1 (Máy 3) - chi tiết ở D09 |

## 4. Quyền sở hữu dữ liệu

Mỗi dữ liệu có **một** service sở hữu authoritative; service khác chỉ giữ **bản sao đọc** cập nhật qua event Kafka (không đọc database của nhau - BE-U03).

| Dữ liệu (entity ứng viên D01 §2.2) | Service sở hữu | Bản sao ở đâu | Cập nhật bản sao qua |
|---|---|---|---|
| `ProviderAccount`, `ActivationToken`, `SsoIdentity`, `LoginAttempt`, `RefreshToken`, `AccountDirectory`, `ProviderProfile` (gồm `providerCategory`, logo, `payee`) | Account | Search (tên, loại, logo), Booking (tên, `payee` cho Quote), PMS Integration (hồ sơ công khai để đăng phòng, D18-7) | `pp.account.provider-changed` |
| `Branch`, `RoomListing`, `RoomImage`, `RoomAmenity`, `ArchivedRoomListing`, `DiscountPackage`, `RoomDiscountPolicy` | Catalogue | Search (document FTS), Booking (giá, tổng số lượng, chính sách giảm giá), PMS Integration (branch và phòng được chia sẻ, D18-7) | `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed` |
| Số phòng đang giữ / đã xác nhận (tồn kho thực) | **Booking** | Search (số trống cho PP-SEARCH-S03), Catalogue (chặn archive phòng có booking active - PP-ROOM-S04) | `pp.booking.inventory-changed` |
| `Reservation`, `ReservationGuest`, `AppliedDiscountSnapshot`, `WorkflowArchive`, `OutboxMessage` | Booking | - | - |
| `EscrowTransaction`, `PaymentOperation` | Booking | - (trạng thái tiền đi kèm `rs.booking.outcome`) | - |
| `PmsSubscriptionPayment` | PMS Integration | - | - |
| File ảnh phòng (object trong bucket `pp-room-images`); `RoomImage` giữ object key, kích thước, thứ tự | Catalogue | Search (URL thumbnail trong document) | `pp.catalogue.listing-changed` |
| File logo (bucket `pp-provider-logos`); `ProviderProfile.logoKey` | Account | Search, Event Notification (URL logo cho PP-EVENT-U01), PMS Integration (URL logo khi đăng phòng) | `pp.account.provider-changed` |
| `BookingDirectory` (`bookingId` → shard, không shard) | Booking | Booking Routing Cache (Redis) | Ghi **trước** transaction của shard, có bù trừ (D05 §5.3); sửa 2026-11-25 |
| `RatingStatsRequest`, `RatingStatsResult`, rating summary | Rating (bản sao của CP - CP là authoritative) | Search (`RatingSummarySnapshot`) | `pp.rating.summary-updated` |
| `EventNotificationSchedule` | Event Notification | - | - |
| `PmsSubscription`, `SharedRoomPublication` | PMS Integration | - (FE đọc trạng thái gói trực tiếp từ PMS Integration để hiện trên trang hồ sơ) | - |

## 5. Các đường ranh đã cân nhắc

### R1 - G03: Account và Profile một service hay hai

| Phương án | Ưu | Nhược |
|---|---|---|
| R1-A. **Một Account Service** (gộp IAM + PRF) | PP-PROFILE-U02 "di chuyển toàn bộ bản ghi tài khoản" khi đổi shard key nằm trong **một** service → migrate trong một service + cập nhật `AccountDirectory` (PQ-22, PQ-44: hai shard và `global` là ba instance nên chạy theo bước SM-04, không còn là một transaction); login và hồ sơ cùng đọc một shard | Service lớn nhất cụm A; scale login thì scale cả hồ sơ |
| R1-B. Hai service IAM và Provider Profile | Mỗi service nhỏ; hồ sơ lỗi không ảnh hưởng login | Đổi quốc gia cư trú phải chuyển bản ghi ở **hai** DB → saga, trong lúc chuyển login có thể tìm sai shard (vi phạm PP-LOGIN-U03) |

**Đề xuất: R1-A.** Shard key đề xuất là `countryOfResidence` (trường sửa được ở PP-PROFILE-S01) để demo được việc chuyển shard; CP cũng chọn cách này cho account (CP B8). Bảng `AccountDirectory` (email, phone → shard) giải G08, G09; chi tiết ở D05. Vì quốc gia cư trú là mọi nước (PP-REG-S04) mà chỉ có 2 shard, `countryOfResidence` đi qua bảng ánh xạ cố định `country_shard_map` (VN → `vn`, TH → `th`, nước khác → shard ghi trong bảng) theo [[design-rationales/geography-design-rationales/01-country-selection-rationale|Geo Rationale G1-G8]] G8.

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

**Đề xuất: R5-A.** Catalogue kiểm bản sao `activeBookingCount = 0` và Booking từ chối giữ phòng khi đã nhận trạng thái archived. Hai kiểm tra bất đồng bộ vẫn có thể đua với create đang commit. Để bảo đảm PP-ROOM-S04, đề xuất D11/D14 chốt cơ chế Booking chặn giữ mới và kiểm số booking active có thẩm quyền trước khi Catalogue commit archive (PQ-52).

**Giải trình eventual consistency (chuẩn bị phỏng vấn).** Số phòng trống mà Search trả cho CP được ghép từ hai event: tổng số lượng (Catalogue, `listing-changed`) trừ số đang giữ và đã xác nhận (Booking, `inventory-changed`), nên có thể lệch trong vài giây, cộng tối đa 60 s của Search Cache (contract §Limitation 1). Điều này chấp nhận được vì Search chỉ là read model để hiển thị: **nguồn chặn overbooking duy nhất là Booking**, nơi việc giữ phòng kiểm tra `quantity - held - confirmed >= requested` trong một transaction cục bộ trên **một shard** của Booking DB (khóa hàng theo `roomId` và đêm ở). Nếu khách thấy phòng "còn" mà thực tế đã hết, request quote hoặc create bị từ chối với lỗi rõ ràng, không có booking sai nào được tạo. Đây là đánh đổi chuẩn của CQRS: đọc nhanh, chịu lệch ngắn; ghi luôn đúng.

### R6 - Rating snapshot cho search

**Đề xuất:** Rating Service gọi `rs.rating.summaries.request` mỗi 10 phút (contract D3 của rationale API contract) và publish `pp.rating.summary-updated`; Search lưu snapshot cạnh provider trong cùng shard. Một service duy nhất nói chuyện với CP về rating (T4), Search không phải gọi CP khi trả kết quả (A03, PP-SEARCH-U01).

### R7 - Gateway đọc Token Revocation Store

Token Revocation Store (Redis riêng, PP-LOGIN-M04) do Account sở hữu và ghi; Gateway **chỉ đọc** để từ chối token đã thu hồi trước khi định tuyến (PP-LOGIN-M03). Đây là ngoại lệ có chủ đích của "không dùng chung kho" vì Gateway là hạ tầng, không phải microservice; từng service vẫn tự giải mã JWE và kiểm claim (giống CP K32). Phương án thay thế (Gateway gọi Account mỗi request) làm Account thành điểm nghẽn. **D07 (2026-11-25): Redis lỗi thì Gateway từ chối, trả `503` (chốt); chi tiết ở [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]] E1, E4.** Từ 2026-11-24, instance này giữ thêm bộ đếm login sai `login:fail:{providerId}` của Account ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2a. R11 - Bộ đếm login sai bằng Redis|D04 Rationale R11]]); Gateway không đọc được key này vì ACL chỉ cho `revoked:*`. Số instance Redis không đổi.

Câu trả lời chuẩn bị sẵn khi bị hỏi "vì sao Gateway dùng chung Redis với Account, có vi phạm BE-U03 không": *"BE-U03 is about microservices owning their databases. The API Gateway is infrastructure, not a business microservice, and it never writes: Account Service is the only writer and owns the schema. The gateway gets a read-only Redis user limited to the `revoked:*` keys. The alternative, calling Account Service on every request, would put the identity service on the hot path of every API call and turn it into a bottleneck and a single point of failure for the whole portal."*

### R8 - PMS Integration là adapter riêng

PMS Integration giữ vai trò adapter (T4), kiểm quyền lợi gói (PP-PMS-S02) theo nghiệp vụ, consume `provider-changed`, `branch-changed`, `listing-changed`, giữ ba bản sao rồi publish/gỡ phòng (D18-7). Theo D06 Q2, adapter gọi Booking qua ba cặp `pp.pms.quote`, `pp.pms.booking-create`, `pp.pms.booking-cancel` với hậu tố `.request` và `.response`; Booking sở hữu tồn kho và hiệu ứng đặt/hủy. Timeout nội bộ ≤ 2 s theo deadline còn lại (✅ PQ-52). Topic ngoài `pms.*` do PP đề xuất (PQ-32, [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|Rationale PMS]]), chờ PMS contract hai squad.

### R9 - G07: kho ảnh phòng và logo

| Phương án | Ưu | Nhược |
|---|---|---|
| R9-A. File trên đĩa máy BE | Không phụ thuộc bên ngoài | Hai instance Account không thấy file của nhau; ảnh đi qua ngrok làm chậm trang; mất khi đổi máy |
| R9-B. MongoDB GridFS | Nằm trong danh sách database của Common | Thêm một loại database chỉ để chứa ảnh; vẫn phải tự phục vụ ảnh qua service |
| R9-C. **Cloudflare R2** | API chuẩn S3, không phí egress, gói miễn phí 10 GB, trình duyệt tải thẳng từ R2 bằng URL công khai (bản đầu: URL có chữ ký, đổi theo CP P1) nên ảnh không đi qua máy của team | Phụ thuộc dịch vụ Internet khi demo; thêm một bộ credential |

**Đề xuất: R9-C** (người dùng chọn 2026-11-24). R2 là dịch vụ managed nên vẽ là **External System** ngoài boundary, nối với service sở hữu (c4-rules/01 "Database boundary"); R2 là object storage chứ không phải database, nên không vi phạm giới hạn MySQL/MongoDB/PostgreSQL của Common. Để giữ tinh thần BE-U03, mỗi service có **bucket và access key riêng**: Catalogue chỉ ghi `pp-room-images`, Account chỉ ghi `pp-provider-logos`. Luồng upload: FE gửi file qua Gateway → service kiểm định dạng và kích thước (tối đa 5 MB, JPEG/PNG/WebP) → resize và nén (PP-PROFILE-M01) → `PutObject` lên R2 → lưu object key trong DB → trả URL công khai `= base URL của bucket + key`. **Đổi 2026-11-24 theo CP P1 (người dùng duyệt):** bỏ URL có chữ ký hết hạn 1 h vì CP cache trang search trong Redis, giữ gợi ý event (`logoUrl`) cho khách offline và lưu snapshot phòng trong order - URL hết hạn sẽ thành ảnh hỏng; ảnh phòng và logo là nội dung công khai nên ký URL không bảo vệ thêm gì. Quyền **ghi** vẫn chỉ qua access key riêng của từng service. Object key đặt theo UUID (`rooms/{roomId}/{uuid}.webp`) nên không đoán được ảnh chưa công bố. Khi archive phòng, file ảnh được giữ lại cùng bản ghi archive (PP-ROOM-S04). Biến cấu hình ghi ở [[technical-documents/devops/00-index|DevOps registry]].

### R10 - Định tuyến `bookingId` tới đúng shard (BE-M07)

Booking DB shard theo country của branch, nhưng PP-API-09 (`GET /bookings/{bookingId}`), cancel và outcome chỉ mang `bookingId` (UUID theo contract). **Đề xuất theo đúng contract** (`pp-provided/01-search-catalogue.md`, mục "Shard routing at Ultimo"): Booking Routing Cache (Redis) giữ `booking:{bookingId}:shard`; khi cache miss, Booking đọc bảng `BookingDirectory` ở instance `booking_global` (một hàng nhỏ cho mỗi booking). TX global đầu tiên cố định shard và nội dung nghiệp vụ theo `bookingId` **trước** transaction tại shard. Retry khớp dùng lại shard đó. Reconciler giữ dòng trong lúc đối soát kết quả ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại|D05 §5.3]]). Không bao giờ quét mọi shard trong đường xử lý request. Phương án nhét mã quốc gia vào `bookingId` bị loại vì contract đã chốt `bookingId` là UUID và CP đang dùng định dạng đó.

### R11 - Search không có city thì truy vấn shard nào (PP-SEARCH-U01)

| Request mang | Shard được truy vấn |
|---|---|
| `cityCode` (tìm phòng, sự kiện) | Đúng 1 shard: tiền tố quốc gia của `cityCode` (contract) |
| `providerId` | Các shard trong map `provider:{providerId}:shards` (Search Cache), miss thì đọc bảng provider directory |
| Chỉ từ khóa tên provider, không city | Shard của **mọi quốc gia mà squad phục vụ** (2 shard, song song). **Không xảy ra với CP** vì `cityCode` bắt buộc ở PP-API-02 (D05 §4.2) |
| `roomId` (PP-API-05) | Đúng 1 shard: `room:{roomId}:shard`, miss thì `room_directory_replica` của Search (đề xuất D05 §4.2) |

Dòng "chỉ từ khóa tên provider" không vi phạm PP-SEARCH-U01: yêu cầu là tránh shard **không liên quan tới tiêu chí**; khi tiêu chí không giới hạn quốc gia thì cả hai shard đều liên quan. Fan-out bị chặn ở số quốc gia squad phục vụ (2), không tăng theo số provider. Màn hình tìm kiếm của CP luôn gửi city cho tìm phòng, nên phía Search chỉ còn fan-out khi request mang `providerId` có branch ở cả hai nước. Một shard lỗi thì trả lỗi thử lại được, không trả kết quả thiếu.

### R12 - Redis cache cho search (BE-M08)

Search Cache (Redis, chỉ Search Service dùng) giữ trang kết quả theo khóa băm của tiêu chí, TTL 60 s, và map `provider:{providerId}:shards` - đúng con số contract đã công bố. Khi nhận `listing-changed`, `inventory-changed` hoặc `rating.summary-updated`, Search làm mất hiệu lực các trang của city bị ảnh hưởng (contract: "evicts the cached pages of its city") bằng cách **tăng `ver:{cityCode}`**; key trang là `search:{cityCode}:{ver}:{hash}` (Q5, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#8.2. Phiên bản theo city|D05 §8.2]]). Danh sách city (PP-API-01) là dữ liệu tham chiếu gần như không đổi nên Catalogue giữ trong bộ nhớ 24 h thay vì thêm một Redis nữa: hai instance có thể lệch nhau tối đa 24 h, nhưng danh sách chỉ đổi khi squad đổi quốc gia. Câu tương ứng trong contract đã sửa ở draft 0.2.1 (Q-D03-6).

### R13 - Điểm lỗi đơn ở hạ tầng (resilience)

| Thành phần | Trước v0.4 | Đề xuất | Lý do |
|---|---|---|---|
| Kafka | 1 broker | **Giữ 1 broker** dùng chung CP (người dùng chốt 2026-11-24) | Máy 4 dùng chung với CP; 3 broker tốn gấp ba RAM và đĩa trên máy đó mà vẫn chết cùng Máy 4. Topic trên Docker volume; broker tự khởi động lại. Outbox còn giữ outcome chưa publish khi DB lành; consumer đọc tiếp từ offset đã commit khi volume còn lành. Mất volume cần phục hồi và đối soát theo D06. REST qua Gateway còn phục vụ các thao tác không phụ thuộc Kafka |
| Discovery Service | 1 | **2 peer** | Rẻ (Eureka tự sao chép registry); Gateway vẫn resolve khi một peer chết |
| API Gateway | 1 | **Giữ 1**, stateless, Docker `restart: always` | Thêm gateway thứ 2 trên cùng Máy 4 cần thêm load balancer phía trước (lại là điểm lỗi đơn) và không giải quyết việc cả Máy 4 chết, vốn do DEP-U04 bắt đặt chung một máy. Ghi rõ là trade-off chấp nhận; Kubernetes (DEP-U06) có liveness probe |
| PostgreSQL | - | **Không standby** (PQ-27 sửa ở PQ-44, 2026-11-25) | Volume + WAL, tự khởi động lại, backup ngoài Máy 6; Máy 6 là điểm lỗi đơn cấp máy ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9. Sẵn sàng và bền dữ liệu\|D05 §9]]) |
| Elasticsearch | - | **1 node** 🎁 | Dữ liệu dẫn xuất; lỗi thì `ANY` lùi về FTS PostgreSQL (D05 §7.4) |
| Máy 4 | - | Ghi nhận là điểm lỗi đơn cấp máy | Do phân bổ máy của đề bài (DEP-U04), giảm thiểu bằng Docker volume cho dữ liệu Kafka và khởi động lại nhanh |

### R14 - Gọi PayPal và đổi trạng thái booking cho nhất quán

Lời gọi release hoặc refund tới PayPal và việc đổi trạng thái booking không nằm trong cùng một transaction. **Đề xuất:** mỗi thao tác tiền là một hàng `PaymentOperation` với state machine `REQUESTED → SUCCEEDED | FAILED | UNKNOWN`. (1) Ghi `REQUESTED` kèm khóa idempotency `{bookingId}-{operation}` trong transaction của quyết định lễ tân. (2) Gọi PayPal với header `PayPal-Request-Id` bằng khóa đó, nên gọi lại bao nhiêu lần PayPal cũng chỉ thực hiện một lần. (3) Thành công thì ghi `SUCCEEDED` cùng outbox `rs.booking.outcome` trong một transaction. (4) Timeout thì ghi `UNKNOWN`; job đối soát mỗi phút gọi lại với cùng khóa hoặc tra trạng thái trên PayPal. Kết quả: PayPal thành công nhưng DB lỗi không bao giờ dẫn tới chuyển tiền hai lần, và CP luôn nhận outcome thật (PP-MONEY-U01, PP-MONEY-M03).

### R15 - Dữ liệu từ nền tảng đối tác (PP-PMS-S02, PP SRS §1)

Gói PMS cho provider quyền "truy cập dữ liệu khách và phòng từ nền tảng đối tác". **Đề xuất:** PMS Integration nhận từ PMS (a) booking của khách squad đối tác cho phòng PP, kèm các trường khách đã thống nhất, chuyển sang Booking; (b) rating **summary** (PQ-33; review do CP và PMS trao đổi trực tiếp) mà khách squad đối tác viết cho phòng PP đã chia sẻ, lưu bản sao `PartnerRatingSnapshot` và cho FE xem qua `/pms/partner-ratings` (trang hồ sơ, chỉ khi gói còn hạn). Mọi thao tác liên nền tảng kiểm gói còn hạn trước (PP-PMS-S02). Trường dữ liệu: đề xuất ở PQ-33, chờ PMS contract hai squad.

### R16 - CL-01: thành phần nào phục vụ bonus feature

[[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]] chuyển PP-MONEY-U01, PP-EVENT-U01, PP-EVENT-U02, PP-SEARCH-M01 thành bonus. Danh mục 7 service **không đổi** (team vẫn làm cả 4, AGENTS §3b). Bảng dưới ghi phần nào của service chỉ phục vụ bonus, để nếu sau này người dùng quyết định bỏ thì biết phải gỡ gì.

| Bonus | Service | Thành phần chỉ phục vụ bonus | Nếu bỏ bonus | Đề xuất |
|---|---|---|---|---|
| PP-MONEY-U01 | Booking | `escrow_transaction`, `payment_operation`, client PayPal release/refund, job đối soát | Thay bằng luồng Medium: thanh toán trực tiếp + payout riêng (PP-MONEY-M01, M02) - Booking **vẫn** gọi PayPal nên ARCH-D02 của D10 vẫn đạt | Giữ; thêm mock CP gửi `CAPTURED_HELD` nếu CP không làm CP-MONEY-U04 |
| PP-EVENT-U01, U02 | Event Notification (cả service) | Scheduler `due_at`, `rs.event.favorite` consumer, `rs.event.notification` producer, `pp.search.top-providers.*` | Bỏ EVT thì phải làm PP-EVENT-M01 (socket) hoặc S02 (REST) trả top 2 - nằm ở Search | Giữ; mock CP producer/consumer nếu CP không làm CP-EVENT-U03 |
| PP-SEARCH-M01 | Search | Elasticsearch + indexer, cột `search_vector TSVECTOR` (đường lùi B1), parser từ khóa đa trường | Search vẫn cần cho PP-SEARCH-S01 → S03, U01, U02; `ALL` chạy bằng `pg_trgm` nên không bị ảnh hưởng | Giữ |

## 6. Giao tiếp sync và async

| Kênh | Dùng cho | Requirement |
|---|---|---|
| REST qua API Gateway | PP Web App → Account, Catalogue, Booking, Rating, PMS Integration; CP → Catalogue (PP-API-01), Booking (PP-API-09) | BE-U05, BE-U06, FE-L04, contract |
| Kafka `rs.*` (contract) | CP ↔ Search, Booking, Rating, Event | INT-U01 → U03, PP-SEARCH-U02, PP-BOOK-U01, PP-RATING-U01, PP-EVENT-U01 |
| Kafka `pp.*` (nội bộ, **đề xuất** cho D06) | Service ↔ service | BE-U02 |
| Kafka `pms.*` (PQ-32, PP đề xuất) | PMS Integration ↔ Shared PMS | BE-U09 |
| HTTPS / SMTP | Account → Google, Email; Booking → PayPal (escrow); PMS Integration → PayPal (phí gói) | PP-REG-U01, PP-REG-S03, PP-MONEY-U01, PP-PMS-S01 |
| S3 API / HTTPS | Account → R2 (logo), Catalogue → R2 (ảnh phòng); trình duyệt và CP tải ảnh bằng URL công khai (CP P1) | PP-ROOM-S05, PP-PROFILE-M01 |
| JDBC / Redis | Mỗi service → database của chính nó | BE-U03 |

Topic `rs.*` theo service PP sở hữu (từ `02-kafka-topics.md`):

| Service | Consume | Produce |
|---|---|---|
| Search | `rs.search.providers.request`, `rs.search.rooms.request` | `rs.search.providers.response`, `rs.search.rooms.response` |
| Booking | `rs.booking.quote.request`, `rs.booking.create.request`, `rs.booking.cancel.request`, `rs.booking.eligibility.request` | Các `.response` tương ứng, `rs.booking.outcome` (qua outbox) |
| Rating | `rs.rating.statistics.response`, `rs.rating.summaries.response`, `rs.rating.reviews.response` | Các `.request` tương ứng |
| Event Notification | `rs.event.favorite`, `rs.event.favorite.dlt` | `rs.event.notification`, `rs.event.favorite.dlt` |

Danh mục tóm tắt topic nội bộ theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06]]. Key giữ thứ tự theo đối tượng. Cặp request/response ghép theo `correlationId`.

| Topic | Producer | Consumer | Key | Mục đích |
|---|---|---|---|---|
| `pp.account.provider-changed` | Account | Search, Booking, Event Notification, PMS Integration | `providerId` | Snapshot provider, `compact` |
| `pp.catalogue.branch-changed` | Catalogue | Search, Booking, PMS Integration | `branchId` | Snapshot branch, `compact` |
| `pp.catalogue.listing-changed` | Catalogue | Search, Booking, PMS Integration | `roomId` | Snapshot phòng, gồm trạng thái archive và cờ chia sẻ, `compact` |
| `pp.booking.inventory-changed` | Booking | Search, Catalogue | `roomId` | Snapshot tồn kho theo đêm và `activeBookingCount` (✅ PQ-52), `compact` |
| `pp.booking.status-changed` | Booking | PMS Integration | `bookingId` | Sự kiện nghiệp vụ về trạng thái booking PMS, `delete` |
| `pp.rating.summary-updated` | Rating | Search | `providerId` | Snapshot rating summary, `compact` |
| `pp.search.top-providers.request` / `.response` | Event Notification / Search | Search / Event Notification | `cityCode` | Top 2 provider của city sự kiện |
| `pp.pms.quote.request` / `.response` | PMS Integration / Booking | Booking / PMS Integration | `roomId` | Báo giá |
| `pp.pms.booking-create.request` / `.response` | PMS Integration / Booking | Booking / PMS Integration | `pmsBookingId` | Tạo, trả `bookingId` và kết quả giữ phòng |
| `pp.pms.booking-cancel.request` / `.response` | PMS Integration / Booking | Booking / PMS Integration | `pmsBookingId` | Hủy booking |

PMS Integration nghe thêm provider và branch từ 2026-11-30 (D18-7; Tran Dinh Hai sửa, chờ Tran Nhat Minh review). Nhãn trên View 2 sửa cùng ngày (`reads listing data`).

PQ-52 (đã duyệt 2026-11-30) dùng group `pp-<service>-<shard>` cho projection ghi shard và một group chung mỗi service cho request/response. Group Booking có hai instance và định tuyến tới shard đích. CP chờ 10 s mỗi lần gửi, tổng danh nghĩa 54 s với backoff 2/4/8 s. Chặng PMS đề xuất 3 + 1 + 3 = 7 s trong ngân sách ngoài 10 s, chặng PP nội bộ tối đa 2 s mỗi lần và bị giới hạn bởi deadline còn lại. Top providers đề xuất 10 s mỗi lần.

| Loại lỗi | Xử lý theo D06 Q4 |
|---|---|
| Hạ tầng, event | Pause partition ở group shard lỗi, vẫn poll và thử lại vô hạn với backoff. Shard lành tiếp tục chạy |
| Hạ tầng, request | Trả `ERROR` retryable ngay nếu kênh trả lời hoạt động. Giữ offset chưa commit tới khi response được ack |
| Message hỏng | Đưa vào `<topic>.dlt` ngay |
| Lỗi chưa phân loại | Tối đa 3 lần xử lý tổng cộng, tính cả lần đầu, sau đó đưa vào `<topic>.dlt` |
| Cha chưa đến | Ghi bền `parked_event`, commit offset và xử lý khi cha tới |

Commit offset nguồn sau khi DLT được ack, rồi cảnh báo. Consumer projection lưu ID đã xử lý trong cùng transaction với thay đổi. Request mutation tra kết quả theo khóa nghiệp vụ có phạm vi (✅ PQ-52, semantics CP ✅ PQ-53).

## 7. Năm luồng chính qua các service

| Luồng | Các bước (rút gọn) | ID |
|---|---|---|
| CP đặt phòng + escrow | CP authorize + capture vào tài khoản platform → `rs.booking.create.request` → Booking (1 trong 2 instance cùng consumer group) giữ phòng → `rs.booking.create.response` → lễ tân duyệt qua Gateway → Booking đổi trạng thái `CONFIRMED`, escrow **vẫn giữ** → ghi outbox → `rs.booking.outcome`; **đầu ngày check-in** (giờ branch) job của Booking gọi PayPal release (payout tới `payee`) → outbox `FUNDS_UPDATED` (đổi 2026-11-24 theo CP C4 / P2, [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13 - Luật hủy booking dùng escrow\|R13]]); khách hủy trước check-in thì Booking refund khoản đang giữ | PP-BOOK-S01, S02, U01, PP-MONEY-U01, S01 |
| Tạo phòng → search + PMS | Provider tạo phòng qua Gateway → Catalogue → `pp.catalogue.listing-changed` → Search cập nhật document (PostgreSQL rồi Elasticsearch, D05 §7.6); PMS Integration kiểm gói còn hạn, ghép thông tin provider và branch từ bản sao (D18-7) rồi publish phòng chia sẻ lên PMS | PP-ROOM-S02, PP-SEARCH-S01, PP-PMS-S02, BE-U09 |
| Thống kê rating | Provider mở trang rating → Gateway → Rating gửi `rs.rating.statistics.request` (giữ `correlationId`) → CP trả trên `.response` → Rating ghép và trả; timeout thì resend | PP-RATING-S01, M01, U01, U02 |
| Thông báo sự kiện | CP publish `rs.event.favorite` → Event lưu lịch (ngay hoặc mốc 60 ngày) → đến hạn hỏi Search top 2 → publish `rs.event.notification` đúng một lần | PP-EVENT-S01, S02, U01, U02 |
| Upload ảnh phòng | Provider chọn ảnh → Gateway → Catalogue kiểm phòng còn dưới 10 ảnh (R16), kiểm định dạng, resize + nén → `PutObject` lên R2 → lưu `RoomImage` (object key) → `listing-changed` → Search cập nhật URL thumbnail; CP và FE hiển thị ảnh bằng URL công khai tải thẳng từ R2 (CP được cache, CP P1) | PP-ROOM-S05, PP-PROFILE-M01 (cùng luồng cho logo qua Account) |

## 8. Sơ đồ Service Decomposition View

**View 1/2 - đồng bộ (routing, discovery, external calls)**

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw]]

**View 2/2 - bất đồng bộ + dữ liệu (Kafka, database per service)**

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw]]

| Hạng mục | Nội dung |
|---|---|
| File | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw\|02-service-decomposition-sync-view]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw\|03-service-decomposition-async-data-view]] |
| Hình chưa cập nhật | Hai view **chưa** vẽ 15 PostgreSQL và Elasticsearch; D05 thắng. Vẽ lại ở D08 |
| Vai trò | **Bản làm việc** của D03, ký hiệu C4 level Container; là đầu vào cho BE container diagram chính thức ở D08. Không nộp như một container diagram thứ hai (ARCH-D01 chỉ cho đúng 1 BE container) nên để trong sandbox, không đặt ở `technical-documents/c4/` |
| Bố cục (v0.3, 2026-11-24) | Tách **2 view** theo hub. Mỗi service nối tới 3 hub (Gateway, Discovery, Kafka) nên một sơ đồ chung chắc chắn có đường cắt nhau (đồ thị dạng K3,3 không vẽ phẳng được). View 1: API Gateway ở giữa phía trên, Discovery Service ở giữa phía dưới, hàng 7 service ở giữa có khe để Gateway → Discovery đi thẳng; định tuyến tỏa từ trên, đăng ký tỏa từ dưới nên không cắt nhau. View 2: Kafka là trục ngang ở giữa, DB nằm ngay trên service sở hữu, CP và Shared PMS cắm vào Kafka từ dưới. Vị trí cột service giống nhau ở cả hai view. Kiểm tra: 0 mũi tên cắt box, 0 nhãn chồng nhau; còn 1 giao cắt có chủ đích ở View 1 (PMS Integration → PayPal cắt Gateway → Booking) |
| L1 (4 layer) | Không áp dụng (không có component diagram) |
| L2 (Discovery) | ✅ View 1 có `Discovery Service`; 7 service đều "Registers / sends heartbeat"; Gateway "Resolves service instances". View 2 không vẽ lại Discovery (cùng một design, chỉ khác góc nhìn) |
| Multi-instance | ✅ Account, Booking, Search, Discovery vẽ 2 box chồng lệch phải + xuống, nhãn `x 2` (MI-1 → MI-3); Kafka 1 ống; còn lại 1 box (MI-5) |
| Database | ✅ Mỗi service một cylinder, chỉ nối với service sở hữu; v0.4 thêm Search Cache và Booking Routing Cache (Redis); shard ghi trong mô tả, số shard và vị trí vẽ ở D05/D08 |
| Object storage | ✅ View 1: Cloudflare R2* là External System ngoài boundary, nối từ Account (logo) và Catalogue (ảnh phòng) |
| v0.4 | Sửa trực tiếp trên bố cục người dùng đã kéo lại trong Obsidian (không tạo lại từ script); chạy lại kiểm tra va chạm (0 lỗi) và parse `^id` 8 ký tự (0 lỗi) |
| Connectivity | ✅ Đã chạy script kiểm tra: mọi element có quan hệ, mũi tên không cắt qua box không liên quan |
| Kafka | View 2: một broker dạng ống làm trục giữa; mỗi service nối broker; CP và Shared PMS nối broker |
| Không emoji | ✅ Đã rà toàn bộ `text` |

## 9. Tác động tới các design sau

| Design | Cần làm theo D03 |
|---|---|
| D01 | Đổi cột Service trong ma trận: IAM + PRF → `Account`; RES → `Booking`; G03, G04, G05, A11 chuyển sang "có hướng xử lý" sau khi team duyệt |
| D04 | ERD chia 8 boundary theo §3; bản sao đọc ở §4 vẽ nét đứt "reference by ID" (thống nhất với CP, K39) |
| D05 | Shard key: Account theo `countryOfResidence` qua `country_shard_map`; Catalogue, Booking, Search theo country của branch (contract), 2 shard `vn`, `th` ([[design-rationales/geography-design-rationales/03-administrative-division-model\|Geo Model]] §5); `AccountDirectory`, `BookingDirectory` (R10); hai bucket R2 (R9); hot standby: ✅ **không** (PQ-27 sửa ở PQ-44). ✅ Đã viết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05 Walkthrough]] |
| D06 | Chốt tên và payload `pp.*` ở §6; partition, DLQ, retry |
| D07 | Route Gateway ở §3; R7 revocation; circuit breaker cho Account; rate limit REST theo partner key, user, IP login và quota Kafka cho principal CP (xem D02 §5.3); quyền bucket R2 theo service |
| D08 | Dựng BE container chính thức từ hai view này thành **đúng một** sơ đồ (ARCH-D01). Cách gộp để vẫn đọc được: (1) giữ hàng service ở giữa với cùng thứ tự cột; (2) DB và cache đặt ngay trên service sở hữu như View 2; (3) Gateway ở trên cùng bên trái, các mũi tên route đi vào **cạnh trái** của từng service theo một làn ngang riêng; (4) Discovery Service đặt cuối hàng service bên phải, mũi tên đăng ký gom thành một làn ngang dưới hàng service; (5) Kafka là trục ngang dưới cùng như View 2; (6) hệ thống ngoài: Google, Email, R2 bên trái, PayPal, CP, PMS bên phải. Chấp nhận một số giao cắt giữa làn đăng ký và mũi tên Kafka (đồ thị K3,3 không vẽ phẳng được), nhưng không mũi tên nào cắt qua box. Theo D05 §12: vẽ cylinder theo shard + `global`, Elasticsearch là container riêng nối Search |
| D10, D11 | D10 = Booking (nội bộ: Catalogue, PMS Integration; partner: CP; ngoài: PayPal). D11 theo plan là Catalogue + PMS, nhưng Catalogue không gọi hệ thống ngoài → đề xuất D11 tập trung vào **PMS Integration** (nội bộ: Catalogue, Booking; hệ sinh thái đối tác: Shared PMS; ngoài: PayPal) - chốt ở D08 |

## 10. Câu hỏi mở

Không ghi câu hỏi ở note này. Q-D03-1 → Q-D03-7, R1 → R16: xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|bảng tra mã gốc → PQ]] trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|📋 Pending Questions]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw|D03 Sync View]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw|D03 Async + Data View]]
- [[technical-documents/c4/01-context-provider-portal|C4 L1 - System Context]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|System Context and Service Decomposition Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|D01 - Traceability Matrix]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]]
