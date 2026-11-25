---
id: D08
tags: [c4, container, architecture, backend, pps]
aliases: [Provider Portal Backend Container, D08 C4 Container]
status: in-progress
---
# 🧩 D08 — Provider Portal Backend Container

> [!abstract] Tóm tắt
> Một sơ đồ C4 Container cho topology D03, kho dữ liệu D05 và tích hợp D06. Sơ đồ thể hiện bảy service, quyền sở hữu kho dữ liệu và các đường REST/Kafka. D07 sẽ bổ sung chính sách và cấu hình bảo mật, khả năng chịu lỗi khi có đầu ra.

**Điều hướng:** ⬆ [[technical-documents/c4/00-index|C4 Architecture]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough|D08 Walkthrough]] · ← [[technical-documents/c4/01-context-provider-portal|D02 Context]]

## 1. Sơ đồ

![[technical-documents/c4/02-container-provider-portal.excalidraw]]

[[technical-documents/c4/02-container-provider-portal.excalidraw|Mở bản Excalidraw chỉnh sửa được]] · [[technical-documents/c4/02-container-provider-portal.excalidraw.svg|Mở bản SVG]]

Provider Web App là điểm vào ở cấp ứng dụng của sơ đồ backend. D09 sẽ mô tả thiết kế frontend. Customer Portal và Shared PMS đứng ngoài ranh giới PP. Kafka nằm trong sơ đồ vì PP sử dụng nó làm hạ tầng tích hợp. Đây là một broker dùng chung với CP. Guest và squad đối tác được mô tả trong D02, phía ngoài các đường gọi trực tiếp vào PP.

Đường liền thể hiện lời gọi đồng bộ. Mũi tên đứt thể hiện phụ thuộc producer/consumer vào Kafka. Hướng dữ liệu của từng luồng được ghi ở §2. Các giao cắt không có nút nối. Mỗi PostgreSQL là một hình trụ riêng; ba kho `vn`, `th`, `global` khác vai trò và cùng thuộc service của cột đó. Các box chồng lệch 10 px đánh dấu nhiều instance của **cùng** container. Sơ đồ giữ màu nền và viền của bộ quy tắc C4. Theo yêu cầu tương phản của Obsidian Skills, nền xanh và xám dùng chữ tối `#1a1a1a`, còn nền xanh đậm của actor dùng chữ trắng.

## 2. Truy vết qua các container

| Luồng | Đường đi trên sơ đồ | Requirement và nguồn |
|---|---|---|
| Tài khoản, xác thực, hồ sơ | Provider → Web App → Gateway → Account. Account dùng PostgreSQL, hai Redis riêng, SMTP gửi kích hoạt, Google OIDC và bucket `pp-provider-logos`. Account phát snapshot provider qua Kafka cho Search, Booking và Event Notification. Gateway đọc trạng thái thu hồi từ Redis theo D03 R7. | PP-REG-S01/S03/U01/U03, PP-LOGIN-M03/M04/U04, PP-PROFILE-M01 · D03 §3/R7/R9, D05 §2 |
| Tạo và tìm phòng | Web App → Gateway → Catalogue → DB sở hữu và bucket `pp-room-images`. Catalogue → Kafka → Search/Booking (branch/listing) và PMS Integration (listing). CP gọi Gateway → Catalogue cho PP-API-01, gửi search qua Kafka tới Search. Search dùng PostgreSQL, Redis và Elasticsearch cho `ANY` 🎁. | PP-ROOM-S02/S05/U02, PP-SEARCH-U01/U02, PP-SEARCH-M01 🎁 · D03 §6/§8, D05 §7, D06 §2–3 |
| Booking, tồn kho và escrow | CP gửi quote/create/cancel/eligibility qua Kafka → Booking. Web App duyệt qua Gateway → Booking. CP tra trạng thái qua REST PP-API-09. Booking giữ phòng ở PostgreSQL của đúng shard, trả phản hồi/outcome qua Kafka, phát snapshot tồn kho cho Search/Catalogue và gọi PayPal để release/refund escrow 🎁. | PP-BOOK-S01/S02/U01, PP-ROOM-S04, PP-MONEY-S01/U01 🎁 · D03 R3/R5, D05 §5.3, D06 §2–4 |
| Rating và thông báo | Web App → Gateway → Rating; Rating trao đổi request/response với CP qua Kafka và phát rating summary cho Search. Event Notification đọc favorite từ CP, nhận snapshot provider từ Account, hỏi Search top providers rồi gửi notification về CP. | PP-RATING-U01/U02, PP-EVENT-U01/U02 🎁 · D03 §6, D06 §2–3 |
| Chia sẻ phòng và booking PMS | Web App → Gateway → PMS Integration cho gói PMS, thanh toán qua PayPal. PMS Integration nhận listing, phát publish/withdraw lên Shared PMS qua Kafka, rồi chuyển quote/create/cancel của PMS tới Booking qua ba cặp request/response nội bộ. Booking → Kafka → PMS Integration → Kafka → Shared PMS cho outcome. Status, rating và nhánh đối soát ngoài PP theo contract đề xuất. | BE-U09, PP-PMS-S01/S02, INT-U01/U02 · D03 R8, D06 §3/§7, Forum D02 |
| Định tuyến và chịu lỗi cấp instance | Gateway định tuyến tới Account, Catalogue, Booking, Rating, PMS Integration. Search và Event Notification nhận Kafka. Bảy service đăng ký/heartbeat tới Discovery, Gateway tra instance qua Discovery. Cặp Booking dùng chung request group và cùng bộ kho. | BE-U05/U06, PP-BOOK-U01 · D03 §3/§6/R13, D06 §3 |
| Độc lập dữ liệu | Mỗi service dùng JDBC với PostgreSQL do chính nó sở hữu. Chia sẻ trạng thái qua Kafka. Search giữ index riêng, dựng lại được từ PostgreSQL. | BE-U01/U02/U03 · D03 §4, D05 §2/§6/§7, D06 §3/§6 |

**Phần mở ở D07.** D07 sẽ xác nhận chính sách JWE/thu hồi và phản hồi khi kho lỗi (PP-LOGIN-M01/M03/U06), cấu hình credential bắt buộc của Discovery (BE-U06), ACL Redis/Kafka, cách tính rate limit/quota (BE-U04), cách trả lỗi khi hết instance (BE-U07), circuit breaker cho login (BE-U08) và failover. Sơ đồ đã có Gateway, hai peer Discovery và liên kết Redis theo D03/D05 để gắn các kết quả này. Các giao thức ghi và phục hồi theo đề xuất PQ-48/52. Hành vi CP/PMS khi kết quả đến muộn vẫn chờ PQ-53/55. Các mục được theo dõi tại [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]].

## 3. Đặc tả sơ đồ

Mã container thống nhất với D03 và D02; mã kho PostgreSQL theo datasource D05. Thuộc tính `covers` ghi các requirement mà từng element hoặc đường nối hỗ trợ. Với yêu cầu còn chờ D07, trạng thái độ phủ theo §2.

```json
{
  "title": "[Container Diagram] Provider Portal",
  "elements": [
    {"id": "provider_portal", "kind": "system_boundary", "external": false, "name": "Provider Portal", "covers": ["ARCH-D01"]},
    {"id": "accommodation_provider", "kind": "person", "external": false, "name": "Accommodation Provider", "covers": ["PP-REG-S01", "PP-ROOM-S01", "PP-BOOK-S02"], "desc": "Provider and receptionist"},
    {"id": "provider_web_app", "kind": "container", "external": false, "name": "Provider Web App", "covers": ["FE-L04", "PP-BOOK-S02"], "tech": "React SPA", "desc": "Manages provider operations", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "api_gateway", "kind": "container", "external": false, "name": "API Gateway", "covers": ["BE-U05", "BE-U06"], "tech": "Spring Cloud Gateway", "desc": "Routes Provider Portal REST API calls", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "discovery_service", "kind": "container", "external": false, "name": "Discovery Service", "covers": ["BE-U06"], "tech": "Eureka", "desc": "Tracks instances with credentialed access", "variant": "standard", "parent": "provider_portal", "instances": "2", "scaling": "fixed"},
    {"id": "kafka_broker", "kind": "container", "external": false, "name": "Kafka Broker", "covers": ["BE-U02", "BE-U09", "INT-U01"], "tech": "Kafka KRaft", "desc": "One broker shared with Customer Portal", "variant": "queue", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "account_service", "kind": "container", "external": false, "name": "Account Service", "covers": ["BE-U01", "PP-REG-S01", "PP-LOGIN-S01", "PP-PROFILE-S01"], "tech": "Spring Boot", "desc": "Manages identity and provider profiles", "variant": "standard", "parent": "provider_portal", "instances": "2", "scaling": "fixed"},
    {"id": "catalogue_service", "kind": "container", "external": false, "name": "Catalogue Service", "covers": ["BE-U01", "PP-ROOM-S02", "PP-ROOM-S04", "PP-DISCOUNT-S02"], "tech": "Spring Boot", "desc": "Manages branches, rooms and discounts", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "search_service", "kind": "container", "external": false, "name": "Search Service", "covers": ["BE-U01", "PP-SEARCH-U02", "PP-ROOM-U02", "PP-SEARCH-M01"], "tech": "Spring Boot", "desc": "Reads room and provider search projections", "variant": "standard", "parent": "provider_portal", "instances": "2", "scaling": "fixed"},
    {"id": "booking_service", "kind": "container", "external": false, "name": "Booking Service", "covers": ["BE-U01", "PP-BOOK-S02", "PP-BOOK-U01", "PP-MONEY-U01"], "tech": "Spring Boot", "desc": "Holds rooms and manages reservations and escrow", "variant": "standard", "parent": "provider_portal", "instances": "2", "scaling": "fixed"},
    {"id": "rating_service", "kind": "container", "external": false, "name": "Rating Service", "covers": ["BE-U01", "PP-RATING-U01", "PP-RATING-U02"], "tech": "Spring Boot", "desc": "Requests ratings and publishes rating summaries", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "event_notification_service", "kind": "container", "external": false, "name": "Event Notification Service", "covers": ["BE-U01", "PP-EVENT-U01", "PP-EVENT-U02"], "tech": "Spring Boot", "desc": "Schedules regional event notifications", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "pms_integration_service", "kind": "container", "external": false, "name": "PMS Integration Service", "covers": ["BE-U01", "PP-PMS-S01", "PP-PMS-S02", "BE-U09"], "tech": "Spring Boot", "desc": "Manages PMS subscriptions and partner operations", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "object_storage", "kind": "system", "external": true, "name": "Cloudflare R2", "covers": ["PP-ROOM-S05", "PP-PROFILE-M01"], "tech": "S3 object storage", "desc": "Stores public room images and provider logos"},
    {"id": "google_identity", "kind": "system", "external": true, "name": "Google Identity", "covers": ["PP-REG-U01", "PP-LOGIN-U01"], "tech": "OIDC provider", "desc": "Authenticates provider sign-in"},
    {"id": "email_service", "kind": "system", "external": true, "name": "Email Service", "covers": ["PP-REG-S03"], "tech": "SMTP service", "desc": "Delivers account activation emails"},
    {"id": "customer_portal", "kind": "system", "external": true, "name": "Customer Portal", "covers": ["INT-U01", "PP-SEARCH-U02", "PP-BOOK-S01"], "tech": "RoomScanner partner", "desc": "Searches, books, pays and collects reviews"},
    {"id": "payment_gateway", "kind": "system", "external": true, "name": "PayPal Sandbox", "covers": ["PP-MONEY-U01", "PP-PMS-S01"], "tech": "Payment gateway", "desc": "Handles escrow and PMS fees"},
    {"id": "shared_pms", "kind": "system", "external": true, "name": "Shared PMS", "covers": ["BE-U09", "PP-PMS-S02"], "tech": "Cross-squad partner", "desc": "Publishes bookable rooms across squads"},
    {"id": "account_vn", "kind": "container", "external": false, "name": "account_vn", "covers": ["BE-U03", "PP-REG-U03"], "tech": "PostgreSQL", "desc": "VN account data", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "account_th", "kind": "container", "external": false, "name": "account_th", "covers": ["BE-U03", "PP-REG-U03"], "tech": "PostgreSQL", "desc": "TH account data", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "account_global", "kind": "container", "external": false, "name": "account_global", "covers": ["BE-U03", "PP-LOGIN-U04"], "tech": "PostgreSQL", "desc": "Account directory", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "account_routing_cache", "kind": "container", "external": false, "name": "Account Routing Cache", "covers": ["BE-U03", "PP-LOGIN-U04", "BE-M07"], "tech": "Redis", "desc": "Maps accounts to shards", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "token_revocation_store", "kind": "container", "external": false, "name": "Token Revocation Store", "covers": ["BE-U03", "PP-LOGIN-M04"], "tech": "Redis", "desc": "Stores token revocations", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "catalogue_vn", "kind": "container", "external": false, "name": "catalogue_vn", "covers": ["BE-U03", "PP-ROOM-S02"], "tech": "PostgreSQL", "desc": "VN branches and rooms", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "catalogue_th", "kind": "container", "external": false, "name": "catalogue_th", "covers": ["BE-U03", "PP-ROOM-S02"], "tech": "PostgreSQL", "desc": "TH branches and rooms", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "catalogue_global", "kind": "container", "external": false, "name": "catalogue_global", "covers": ["BE-U03", "PP-DISCOUNT-S02"], "tech": "PostgreSQL", "desc": "Room directory and discounts", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "search_vn", "kind": "container", "external": false, "name": "search_vn", "covers": ["BE-U03", "PP-SEARCH-U02"], "tech": "PostgreSQL", "desc": "VN search projection", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "search_th", "kind": "container", "external": false, "name": "search_th", "covers": ["BE-U03", "PP-SEARCH-U02"], "tech": "PostgreSQL", "desc": "TH search projection", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "search_global", "kind": "container", "external": false, "name": "search_global", "covers": ["BE-U03", "BE-M07"], "tech": "PostgreSQL", "desc": "Search directories", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "search_cache", "kind": "container", "external": false, "name": "Search Cache", "covers": ["BE-U03", "BE-M08"], "tech": "Redis", "desc": "Caches search results", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "elasticsearch", "kind": "container", "external": false, "name": "Elasticsearch", "covers": ["BE-U03", "PP-SEARCH-M01"], "tech": "Elasticsearch", "desc": "Derived ANY-mode index", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "booking_vn", "kind": "container", "external": false, "name": "booking_vn", "covers": ["BE-U03", "PP-BOOK-S02", "PP-MONEY-U01"], "tech": "PostgreSQL", "desc": "VN booking and escrow", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "booking_th", "kind": "container", "external": false, "name": "booking_th", "covers": ["BE-U03", "PP-BOOK-S02", "PP-MONEY-U01"], "tech": "PostgreSQL", "desc": "TH booking and escrow", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "booking_global", "kind": "container", "external": false, "name": "booking_global", "covers": ["BE-U03", "BE-M07"], "tech": "PostgreSQL", "desc": "Booking and room directories", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "booking_routing_cache", "kind": "container", "external": false, "name": "Booking Routing Cache", "covers": ["BE-U03", "BE-M07"], "tech": "Redis", "desc": "Maps bookings to shards", "variant": "standard", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "rating", "kind": "container", "external": false, "name": "rating", "covers": ["BE-U03", "PP-RATING-U01"], "tech": "PostgreSQL", "desc": "Rating results and summaries", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "event_notification", "kind": "container", "external": false, "name": "event_notification", "covers": ["BE-U03", "PP-EVENT-U01"], "tech": "PostgreSQL", "desc": "Notification schedule", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"},
    {"id": "pms_integration", "kind": "container", "external": false, "name": "pms_integration", "covers": ["BE-U03", "PP-PMS-S01", "PP-PMS-S02"], "tech": "PostgreSQL", "desc": "Subscriptions and PMS state", "variant": "db", "parent": "provider_portal", "instances": "1", "scaling": "fixed"}
  ],
  "rels": [
    {"id": "use_account_vn", "from": "account_service", "to": "account_vn", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-REG-U03"]},
    {"id": "use_account_th", "from": "account_service", "to": "account_th", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-REG-U03"]},
    {"id": "use_account_global", "from": "account_service", "to": "account_global", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-LOGIN-U04"]},
    {"id": "use_account_routing_cache", "from": "account_service", "to": "account_routing_cache", "label": "Uses", "tech": "RESP", "covers": ["BE-U03", "PP-LOGIN-U04", "BE-M07"]},
    {"id": "use_token_revocation_store", "from": "account_service", "to": "token_revocation_store", "label": "Uses", "tech": "RESP", "covers": ["BE-U03", "PP-LOGIN-M04"]},
    {"id": "use_catalogue_vn", "from": "catalogue_service", "to": "catalogue_vn", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-ROOM-S02"]},
    {"id": "use_catalogue_th", "from": "catalogue_service", "to": "catalogue_th", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-ROOM-S02"]},
    {"id": "use_catalogue_global", "from": "catalogue_service", "to": "catalogue_global", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-DISCOUNT-S02"]},
    {"id": "use_search_vn", "from": "search_service", "to": "search_vn", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-SEARCH-U02"]},
    {"id": "use_search_th", "from": "search_service", "to": "search_th", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-SEARCH-U02"]},
    {"id": "use_search_global", "from": "search_service", "to": "search_global", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "BE-M07"]},
    {"id": "use_search_cache", "from": "search_service", "to": "search_cache", "label": "Uses", "tech": "RESP", "covers": ["BE-U03", "BE-M08"]},
    {"id": "use_elasticsearch", "from": "search_service", "to": "elasticsearch", "label": "Indexes and queries", "tech": "HTTPS", "covers": ["BE-U03", "PP-SEARCH-M01"]},
    {"id": "use_booking_vn", "from": "booking_service", "to": "booking_vn", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-BOOK-S02", "PP-MONEY-U01"]},
    {"id": "use_booking_th", "from": "booking_service", "to": "booking_th", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-BOOK-S02", "PP-MONEY-U01"]},
    {"id": "use_booking_global", "from": "booking_service", "to": "booking_global", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "BE-M07"]},
    {"id": "use_booking_routing_cache", "from": "booking_service", "to": "booking_routing_cache", "label": "Uses", "tech": "RESP", "covers": ["BE-U03", "BE-M07"]},
    {"id": "use_rating", "from": "rating_service", "to": "rating", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-RATING-U01"]},
    {"id": "use_event_notification", "from": "event_notification_service", "to": "event_notification", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-EVENT-U01"]},
    {"id": "use_pms_integration", "from": "pms_integration_service", "to": "pms_integration", "label": "Uses", "tech": "JDBC", "covers": ["BE-U03", "PP-PMS-S01", "PP-PMS-S02"]},
    {"id": "gateway_account_service", "from": "api_gateway", "to": "account_service", "label": "Routes identity and profiles", "tech": "HTTP", "covers": ["BE-U05", "PP-LOGIN-S01", "PP-PROFILE-S01"]},
    {"id": "discovery_account_service", "from": "account_service", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTP", "covers": ["BE-U06"]},
    {"id": "gateway_catalogue_service", "from": "api_gateway", "to": "catalogue_service", "label": "Routes catalogue requests", "tech": "HTTP", "covers": ["BE-U05", "PP-ROOM-S02", "PP-DISCOUNT-S01"]},
    {"id": "discovery_catalogue_service", "from": "catalogue_service", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTP", "covers": ["BE-U06"]},
    {"id": "discovery_search_service", "from": "search_service", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTP", "covers": ["BE-U06"]},
    {"id": "gateway_booking_service", "from": "api_gateway", "to": "booking_service", "label": "Routes booking requests", "tech": "HTTP", "covers": ["BE-U05", "PP-BOOK-S02", "PP-BOOK-U01"]},
    {"id": "discovery_booking_service", "from": "booking_service", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTP", "covers": ["BE-U06"]},
    {"id": "gateway_rating_service", "from": "api_gateway", "to": "rating_service", "label": "Routes rating requests", "tech": "HTTP", "covers": ["BE-U05", "PP-RATING-S01"]},
    {"id": "discovery_rating_service", "from": "rating_service", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTP", "covers": ["BE-U06"]},
    {"id": "discovery_event_notification_service", "from": "event_notification_service", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTP", "covers": ["BE-U06"]},
    {"id": "gateway_pms_integration_service", "from": "api_gateway", "to": "pms_integration_service", "label": "Routes PMS subscriptions", "tech": "HTTP", "covers": ["BE-U05", "PP-PMS-S01"]},
    {"id": "discovery_pms_integration_service", "from": "pms_integration_service", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTP", "covers": ["BE-U06"]},
    {"id": "kafka_account_service", "from": "account_service", "to": "kafka_broker", "label": "Publishes provider snapshots", "tech": "Kafka", "covers": ["BE-U02", "PP-PROFILE-S01"]},
    {"id": "kafka_catalogue_service", "from": "catalogue_service", "to": "kafka_broker", "label": "Publishes catalogue, reads inventory", "tech": "Kafka", "covers": ["BE-U02", "PP-ROOM-S02", "PP-ROOM-S04"]},
    {"id": "kafka_search_service", "from": "search_service", "to": "kafka_broker", "label": "Exchanges search and projections", "tech": "Kafka", "covers": ["BE-U02", "PP-SEARCH-U02", "PP-SEARCH-U01"]},
    {"id": "kafka_booking_service", "from": "booking_service", "to": "kafka_broker", "label": "Exchanges booking and inventory", "tech": "Kafka", "covers": ["BE-U02", "PP-BOOK-U01", "PP-MONEY-S01"]},
    {"id": "kafka_rating_service", "from": "rating_service", "to": "kafka_broker", "label": "Exchanges rating messages", "tech": "Kafka", "covers": ["BE-U02", "PP-RATING-U01", "PP-RATING-U02"]},
    {"id": "kafka_event_notification_service", "from": "event_notification_service", "to": "kafka_broker", "label": "Exchanges regional event messages", "tech": "Kafka", "covers": ["BE-U02", "PP-EVENT-U01", "PP-EVENT-U02"]},
    {"id": "kafka_pms_integration_service", "from": "pms_integration_service", "to": "kafka_broker", "label": "Exchanges PMS and booking", "tech": "Kafka", "covers": ["BE-U02", "PP-PMS-S02", "BE-U09"]},
    {"id": "provider_uses_web", "from": "accommodation_provider", "to": "provider_web_app", "label": "Manages provider operations", "tech": "HTTPS", "covers": ["PP-REG-S01", "PP-ROOM-S01", "PP-BOOK-S02"]},
    {"id": "web_calls_gateway", "from": "provider_web_app", "to": "api_gateway", "label": "Calls portal API", "tech": "HTTPS", "covers": ["FE-L04", "BE-U05"]},
    {"id": "gateway_discovery", "from": "api_gateway", "to": "discovery_service", "label": "Resolves service instances", "tech": "HTTP", "covers": ["BE-U06"]},
    {"id": "cp_rest", "from": "customer_portal", "to": "api_gateway", "label": "Gets cities and booking status", "tech": "HTTPS", "covers": ["PP-API-01", "PP-API-09"]},
    {"id": "account_oidc", "from": "account_service", "to": "google_identity", "label": "Authenticates provider", "tech": "OIDC/HTTPS", "covers": ["PP-REG-U01", "PP-LOGIN-U01"]},
    {"id": "account_email", "from": "account_service", "to": "email_service", "label": "Sends activation email", "tech": "SMTP", "covers": ["PP-REG-S03"]},
    {"id": "account_r2", "from": "account_service", "to": "object_storage", "label": "Stores provider logos", "tech": "S3 API/HTTPS", "covers": ["PP-PROFILE-M01"]},
    {"id": "catalogue_r2", "from": "catalogue_service", "to": "object_storage", "label": "Stores room images", "tech": "S3 API/HTTPS", "covers": ["PP-ROOM-S05"]},
    {"id": "web_r2", "from": "provider_web_app", "to": "object_storage", "label": "Loads public images", "tech": "HTTPS", "covers": ["PP-ROOM-S05", "PP-PROFILE-M01"]},
    {"id": "cp_r2", "from": "customer_portal", "to": "object_storage", "label": "Loads public images", "tech": "HTTPS", "covers": ["PP-ROOM-S05", "PP-PROFILE-M01"]},
    {"id": "booking_paypal", "from": "booking_service", "to": "payment_gateway", "label": "Releases or refunds escrow", "tech": "HTTPS", "covers": ["PP-MONEY-U01"]},
    {"id": "pms_paypal", "from": "pms_integration_service", "to": "payment_gateway", "label": "Charges PMS subscription", "tech": "HTTPS", "covers": ["PP-PMS-S01"]},
    {"id": "cp_kafka", "from": "customer_portal", "to": "kafka_broker", "label": "Exchanges rs.* messages", "tech": "Kafka", "covers": ["INT-U01", "INT-U02", "INT-U03"]},
    {"id": "pms_kafka", "from": "shared_pms", "to": "kafka_broker", "label": "Exchanges pms.* messages", "tech": "Kafka", "covers": ["BE-U09", "PP-PMS-S02"]},
    {"id": "gateway_revocation", "from": "api_gateway", "to": "token_revocation_store", "label": "Reads revocation status", "tech": "RESP", "covers": ["PP-LOGIN-M03", "PP-LOGIN-M04"]}
  ]
}
```

## 4. Thảo luận thiết kế

### 1. Chuyển dữ liệu lên cloud

PostgreSQL, Redis và Elasticsearch của PP đặt tại Máy 6 theo PQ-119. Cloudflare R2 là dịch vụ managed bên ngoài, dùng hai bucket riêng cho logo Account và ảnh Catalogue. Web App và CP tải ảnh công khai trực tiếp từ R2, giảm lưu lượng tại Gateway và phụ thuộc vào kết nối tới R2. Backup riêng ngoài Máy 6 theo D05; nơi lưu và chu kỳ chờ PQ-50. Yêu cầu vùng lưu trú dữ liệu và chi phí egress cần được xác nhận trong kế hoạch M2.

### 2. Chiến lược triển khai

Topology nguồn có bảy service backend ở Máy 1–2, Web App ở Máy 3, Gateway, Discovery và Kafka ở Máy 4. Shared PMS là hệ thống đối tác ở Máy 5. D15 áp topology vào bản deployment và xác minh cách trải Search x 2 theo PQ-117. Môi trường, pipeline CI/CD, kiểu phát hành, rollback và hạ tầng triển khai theo D15/PLAN-M2-01.

### 3. Khả năng chịu lỗi (Kafka, circuit breaker, rate limiting, replication)

D06 mô tả một broker RF1, ba partition cho `rs.*`, group theo service cho request và group riêng theo shard cho projection. Retry, DLT và kiểm idempotency theo đề xuất D06. Hai Booking instance cùng request group, cùng truy cập các shard mà chúng sở hữu. Hai Eureka peer ở cùng Máy 4 nên mất Máy 4 vẫn ảnh hưởng toàn cụm. D05 không có PostgreSQL standby. Chính sách timeout, retry/circuit breaker cho lời gọi đồng bộ, rate limit và failover của Gateway thuộc D07.

### 4. Giám sát (observability: Grafana, Datadog)

D06 đề xuất quan sát consumer lag, tuổi partition bị pause, outbox, DLT và retry exhaustion. Gắn cảnh báo theo luồng Booking/PMS rồi đo ngưỡng ở GĐ2. SLO, nền tảng dashboard, logs và truy vết phân tán sẽ được mô tả khi D07/D15 có đầu ra.

### 5. Multi-tenancy

Provider Portal phục vụ các tài khoản nhà cung cấp trong cùng sản phẩm. Phân shard theo cư trú của account hoặc quốc gia của chỗ ở bảo đảm định tuyến theo D05. Quyền sở hữu dữ liệu nghiệp vụ gắn với provider. Phạm vi D08 không có yêu cầu triển khai stack riêng hay cấu hình riêng cho từng tổ chức.

### 6. Bảo mật (security service)

Account Service xử lý đăng nhập qua Google OIDC và sở hữu Redis thu hồi token. D03 R7 cho phép Gateway đọc trạng thái thu hồi. D05 giữ credential PostgreSQL riêng cho từng owner; Account và Catalogue ghi vào hai bucket R2 tách biệt. D06 đề xuất SASL/SCRAM qua TLS và principal Kafka theo service. D07 sẽ chi tiết hoá kiểm JWE, phân quyền, credential Discovery, ACL và chính sách bảo vệ secret. D15 sẽ xác nhận encryption at rest và cấu hình môi trường.

### 7. Số instance và auto-scaling

Account, Search và Booking chạy 2 instance mỗi service; Catalogue, Rating, Event Notification và PMS Integration chạy 1 instance mỗi service. Tổng cộng có 10 instance nghiệp vụ. Discovery Service chạy 2 peer. API Gateway, Provider Web App và Kafka có 1 instance mỗi loại. Mỗi PostgreSQL, Redis và Elasticsearch biểu thị một instance riêng, tổng 20 instance kho. Sơ đồ dùng số cố định theo D03/D05, còn ngưỡng auto-scaling thuộc kế hoạch triển khai.

## 5. Kiểm sơ đồ và bàn giao

| Kiểm | Kết quả của bản D08 |
|---|---|
| C4 Container | Một ranh giới hệ thống và một sơ đồ Excalidraw. Các hộp service, kho và hạ tầng có công nghệ, mỗi quan hệ có nhãn và giao thức. Lớp nghiệp vụ nội bộ để ở D10/D11 theo L1. |
| L2 | Có `Discovery Service`, bảy mũi tên `Registers / sends heartbeat` và một mũi tên `Resolves service instances`. |
| Multi-instance | Account, Search, Booking, Discovery có đúng hai box chồng và nhãn `x 2`. Mười lăm PostgreSQL là 15 container độc lập, mỗi kho có đúng một owner. |
| Kết nối và xuất bản | Mọi node nghiệp vụ, actor, đối tác và kho đều trong cùng đồ thị liên thông. Các mũi tên bind vào box trước của chồng. Bản SVG nền sáng có cùng topology và nhãn với bản chỉnh sửa. |

D10 đi sâu vào Booking và PayPal; D11 đi sâu vào PMS Integration và kết nối Booking. D14 lấy lifeline từ sơ đồ này và chi tiết các bước sau D10/D11. D15 ánh xạ instance sang máy. Cập nhật bản Excalidraw, SVG và truy vết §2 cùng đợt khi D07 cung cấp chi tiết.

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 — Service Decomposition]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 — Data Storage Strategy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 — Messaging & Integration]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/00-index|D07 — Edge, Security & Resilience]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#6. Ma trận ngược: sơ đồ → ID|D01 — Ma trận ngược]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Danh mục message Kafka PP]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]] · [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02]] · [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]]
