---
tags: [pps, c4, sequence, d14, s1-27]
aliases: [D14 Feature Flow Traces, Provider Portal Sequence Diagrams, Trace luồng tính năng]
date: 2026-11-27
---
# 🧭 C4 Sequence — Provider Portal Feature Flows

> [!abstract] Phạm vi
> Sáu sơ đồ lần theo các luồng của Provider Portal qua frontend, Gateway, service, kho dữ liệu và các đối tác. S1 là luồng chính cho M1-P02. Bảng message đi kèm ghi đường truyền, căn cứ và trạng thái của từng bước.

**Điều hướng:** ⬆ [[technical-documents/c4/00-index|C4 Architecture]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|Walkthrough D14]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]]

## 1. Danh mục luồng

| Luồng | Truy vết chính | Vì sao chọn |
|---|---|---|
| [[technical-documents/c4/09-sequence-feature-flows#2. S1. CP tạo booking, lễ tân duyệt và release escrow 🎁\|S1]] | M1-P02, PP-BOOK-S01/S02, PP-MONEY-U01 🎁, PP-MONEY-M03 | Luồng chính xuyên từ CP sang PP, có thao tác lễ tân và chi trả PayPal theo thời điểm. |
| [[technical-documents/c4/09-sequence-feature-flows#3. S2. Đăng nhập, refresh và logout\|S2]] | PP-LOGIN-S01/M01/M03/M04/U02/U06, BE-U07 | Theo dõi cả quyết định giữ token và fail-closed khi Gateway không kiểm được thu hồi. |
| [[technical-documents/c4/09-sequence-feature-flows#4. S3. Failover booking qua Gateway và Kafka\|S3]] | PP-BOOK-U01, BE-U07, INT-U01 → U03 | Chứng minh hai cửa vào chuyển instance bằng hai cơ chế, với kiểm trùng theo từng cửa. |
| [[technical-documents/c4/09-sequence-feature-flows#5. S4. Tìm kiếm ANY qua Elasticsearch và lùi B1 🎁\|S4]] | PP-API-02, PP-SEARCH-U01/U02, PP-SEARCH-M01 🎁 | Cho thấy PostgreSQL giữ dữ liệu gốc và điều kiện chuyển qua lại giữa ES và B1. |
| [[technical-documents/c4/09-sequence-feature-flows#6. S5. Shared PMS tạo booking qua PP\|S5]] | PP-PMS-S02, BE-U09, INT-U01 → U03 | Theo dõi kiểm gói, chống tạo trùng và ngân sách request/response qua hai chặng Kafka. |
| [[technical-documents/c4/09-sequence-feature-flows#7. S6. Publish phòng lên Shared PMS\|S6]] | PP-PMS-S02, BE-U09, INT-U01 → U03 | Theo dõi đường publish bền vững từ thay đổi Catalogue đến xác nhận hoặc thử lại. |

Mỗi sơ đồ thể hiện một luồng theo thời gian (N1), với lan truyền lỗi hoặc phục hồi chính nằm trong đúng một khung `alt`. M1-P02 dùng S1 làm ví dụ xuyên suốt. Trường hợp còn lại và lý do chọn mức chi tiết ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough|walkthrough §7]]. Nhãn ✅ áp dụng cho phần quyết định nêu bên cạnh. 📝 là đề xuất hoặc đặc tả đang review. 🤝 còn cần xác nhận với partner. Từ 2026-11-30 sơ đồ không còn dòng liệt kê PQ đang mở (người dùng quyết định); trạng thái từng bước tra ở bảng message, danh sách PQ mở của mỗi sơ đồ ở trường `pending` của spec §8.

Khi đưa S1 hoặc S6 vào report, dùng SVG trên trang ngang để giữ chữ đọc được. Liên kết SVG dưới mỗi sơ đồ cho phép phóng to khi đối chiếu các bước.

Màu của sáu sơ đồ (người dùng chọn 2026-11-30, theo D08, D10, D11): mọi chữ trong box lifeline là trắng, đậm (font Lilita One); chữ ngoài box giữ màu tối. Lifeline component có nền `#1F618D`, viền `#154360`. Cách này lệch [[c4-rules/03-excalidraw-c4-drawing#2. Ký hiệu element|C4 Rules §2]] (nền `#85BBF0`, chữ `#1a1a1a`). Sinh lại sơ đồ thì giữ các màu này.

## 2. S1. CP tạo booking, lễ tân duyệt và release escrow 🎁

![[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw]]

[SVG](09-1-sequence-booking-approval-escrow.excalidraw.svg)

Ví dụ dùng shard `vn`. Mũi tên 5 dừng ở Kafka sau khi listener publish. CP nhận trên topic response ở cùng lượt trao đổi. Khi approval đến trước ngày check-in, tiền vẫn `HELD`. Nhánh timeout dẫn tới đọc lại trạng thái bằng GET.

| Lifeline | Loại và công nghệ | Nguồn tên và ID | Phạm vi trên sơ đồ |
|---|---|---|---|
| Customer Portal (`customer_portal`) | External System · RoomScanner partner | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | CP của cùng squad, dùng topic `rs.*`. |
| Kafka Broker (`kafka_broker`) | Container · Kafka KRaft | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Broker dùng chung trong D08. Đường PP ↔ CP và PP ↔ PMS chỉ vào scope khi luồng sử dụng. |
| Booking Request Listener (`booking_request_listener`) | Component · Spring Kafka | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/01-d10-booking-component-handoff\|HO-M1-07 §1]] | Booking Service, group nhận request D06. |
| Reservation Service (`reservation_service`) | Component · Spring Boot | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/01-d10-booking-component-handoff\|HO-M1-07 §1]] | Booking Service. Repository vật lý và domain model nêu trong các bước ghi DB. |
| booking_vn (`booking_vn`) | Container · PostgreSQL | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | PostgreSQL của Booking. Shard `vn` là ví dụ. |
| Escrow Service (`escrow_service`) | Component · Spring Boot | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/01-d10-booking-component-handoff\|HO-M1-07 §1]] | Booking Service. Booking Scheduler và PayPal Client của D10 xuất hiện ở bước 13–14. |
| PayPal Sandbox (`payment_gateway`) | External System · Payment gateway | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Hệ thống ngoài. PayPal Client trong S1 thuộc Booking Service. |
| Booking REST Controller (`booking_rest_controller`) | Component · Spring MVC | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/01-d10-booking-component-handoff\|HO-M1-07 §1]] | Booking Service. Security Filter ở bước 7 thuộc Booking Service theo HO-M1-07. |
| API Gateway (`api_gateway`) | Container · Spring Cloud Gateway | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Cửa HTTPS của FE và điểm định tuyến theo instance. |
| Provider Web App (`provider_web_app`) | Container · React SPA | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Page → package → HttpUtil theo D09 §7/§9 (✅ PQ-58). S1 và S3 dùng trang booking theo D12 (✅ PQ-59). |

| # | Message | Kênh hoặc topic | Requirement | Nguồn | Trạng thái | Diễn giải |
|---|---|---|---|---|---|---|
| 1 | Send create request | Kafka · `rs.booking.create.request` | PP-BOOK-S01, INT-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 bước 1, l.58 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §2 l.39 | ✅ A12 · 📝 PQ-52 | CP gửi với `orderId`. Đường Kafka đã chốt, cách giao nhận theo đề xuất D06. |
| 2 | Deliver create request | Kafka · `rs.booking.create.request` | PP-BOOK-S01, BE-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 bước 1, l.58 | 📝 PQ-52 | Listener trong group `pp-booking-requests` kiểm caller và topic phản hồi theo allowlist. |
| 3 | Create reservation | in-process | PP-BOOK-S01, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 bước 2–4, l.59–61 | ✅ PQ-43 · 📝 PQ-48, PQ-52 | Khóa `(partner, operation, orderId)` và fingerprint. Booking Directory Repository ghi `booking_directory` ở `booking_global` trước. Cache route miss thì đọc `room_directory_replica`. |
| 4 | Hold nights and escrow | JDBC | PP-BOOK-S01, PP-BOOK-S02, PP-MONEY-U01, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 bước 5, l.62 | 📝 PQ-48, PQ-52 | Qua Shard Booking Repository. Một giao dịch giữ đêm, tạo `PENDING_APPROVAL`, tạo `HELD` khi tiền `CAPTURED_HELD`, ghi `request_response` và outbox. |
| 5 | Publish create response | Kafka · `rs.booking.create.response` | PP-API-08, INT-U01, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 bước 6, l.63 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §2 l.40 | 📝 PQ-52 | Publish sau DB commit, chờ Kafka ACK rồi commit offset. CP tiêu thụ response theo `correlationId`. |
| 6 | Approve booking | HTTPS `POST /api/v1/bookings/{bookingId}/approval` | PP-BOOK-S02, BE-U05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 bước 1, l.82 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough\|D12]] §5–6 | ✅ PQ-60, PQ-58 | Trang booking của lễ tân gọi qua package và HttpUtil với `If-Match`. |
| 7 | Route approval | HTTPS | PP-BOOK-S02, BE-U05, PP-LOGIN-M01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 l.78, bước 1 l.82 | ✅ PQ-61 (E3) | Security Filter của Booking kiểm lại JWE trước controller. |
| 8 | Confirm reservation | in-process | PP-BOOK-S02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 bước 1–2, l.82–83 | ✅ PQ-60 · 📝 SM-08 T2 | Kiểm provider sở hữu booking và trạng thái/version trước khi duyệt. |
| 9 | Save confirmed booking | JDBC | PP-BOOK-S02, PP-MONEY-U01, PP-MONEY-M03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 bước 2, l.83 | ✅ R13 · 📝 SM-08 T2 | Qua Shard Booking Repository, cập nhật `CONFIRMED`, ghi outbox `rs.booking.outcome` (`BOOKING_CONFIRMED`), giữ escrow `HELD`. |
| 10 | Return confirmed booking | HTTPS `200` | PP-BOOK-S02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 bước 3, l.84 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough\|D12]] §6 l.142 | ✅ PQ-60 | Trả booking đã xác nhận. Lặp theo đúng hợp đồng approval trả trạng thái đích hiện tại. |
| 11 | Return 504 outcome unknown | HTTPS `504 OUTCOME_UNKNOWN` | PP-BOOK-S02, BE-U07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 bước 3, l.84 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.388 | ✅ PQ-61 | Có thể đã commit. Gateway không tự phát lại POST khi đã gửi mà hết thời gian chờ. |
| 12 | Re-read booking status | HTTPS `GET /api/v1/bookings/{bookingId}` | PP-BOOK-S02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 bước 3, l.84 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough\|D12]] §6 l.145 và nhánh RECHECKING | ✅ PQ-59, PQ-61 | Frontend đọc trạng thái hiện tại và dùng kết quả để cập nhật màn hình. |
| 13 | Release at check-in | in-process | PP-MONEY-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 bước 4, l.85 | ✅ R13 · 📝 SM-09/SM-10 | Booking Scheduler kích hoạt đầu ngày theo giờ branch. Duyệt từ ngày check-in thì Reservation Service kích hoạt ngay. Trong giao dịch, escrow sang `RELEASE_PENDING` và tạo `ESCROW_RELEASE`. |
| 14 | Release escrow payment | HTTPS | PP-MONEY-U01, PP-MONEY-M03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 bước 5, l.86–88 | 📝 R13a · SM-09/SM-11 | Sau commit, PayPal Client gọi bằng `PayPal-Request-Id = idempotency_key`. Thành công ghi `RELEASED` và phát `FUNDS_UPDATED` qua outbox. |

Khung `alt` — `reply in time` (10) · `timeout` (11–12).

## 3. S2. Đăng nhập, refresh và logout

![[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw]]

[SVG](09-2-sequence-login-refresh-logout.excalidraw.svg)

Sơ đồ chọn trường hợp `account-1` từ chối kết nối trước khi nhận request. Redis lỗi ở bước 12 dẫn đến `503` theo E1. Nhánh lỗi khi ghi thu hồi ở bước 10 được giải thích riêng trong bảng và walkthrough.

| Lifeline | Loại và công nghệ | Nguồn tên và ID | Phạm vi trên sơ đồ |
|---|---|---|---|
| Provider Web App (`provider_web_app`) | Container · React SPA | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Page → package → HttpUtil theo D09 §7/§9 (✅ PQ-58). S1 và S3 dùng trang booking theo D12 (✅ PQ-59). |
| API Gateway (`api_gateway`) | Container · Spring Cloud Gateway | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Cửa HTTPS của FE và điểm định tuyến theo instance. |
| Account Service (account-1) (`account_service_1`) | Container · Spring Boot | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Instance `account-1` của D08 `account_service`. |
| Account Service (account-2) (`account_service_2`) | Container · Spring Boot | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Instance `account-2` của cùng D08 `account_service`. |
| Token Revocation Store (`token_revocation_store`) | Container · Redis | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Gateway chỉ đọc. Account ghi dấu thu hồi (E4, ✅ PQ-61). |

| # | Message | Kênh hoặc topic | Requirement | Nguồn | Trạng thái | Diễn giải |
|---|---|---|---|---|---|---|
| 1 | Log in | HTTPS `POST /auth/login` | PP-LOGIN-S01, BE-U05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §7.1 l.300–307 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough\|D09]] §9 | ✅ PQ-58, PQ-61 | Page đăng nhập gửi thông tin qua package và HttpUtil. |
| 2 | Forward login | HTTPS | PP-LOGIN-S01, PP-LOGIN-U06, BE-U07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §7.1 l.286–312 | ✅ PQ-61 (E7) | Kết nối bị từ chối. Gateway ghi nhận lỗi vào breaker của riêng `account-1`. |
| 3 | Retry on account-2 | HTTPS | PP-LOGIN-S01, PP-LOGIN-U06, BE-U07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §7.1 l.312–314, §7.4 l.344–346 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §4.2, §9.1 | ✅ PQ-61 (E7/E8) · 📝 PQ-48 | Gửi lại một lần vì request chưa đến instance đầu. Account tra `account_routing_cache`, đọc shard `account_vn` theo route và kiểm mật khẩu. |
| 4 | Return token and cookie | HTTPS `200` + Set-Cookie | PP-LOGIN-S01, PP-LOGIN-M01, PP-LOGIN-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §7.1 l.310–314 · §6 (E2) | ✅ E2 | Account phát access JWE 15 phút. FE giữ access token trong bộ nhớ, refresh token 7 ngày trong cookie HttpOnly. |
| 5 | Refresh session | HTTPS `POST /auth/refresh` + HttpOnly cookie | PP-LOGIN-M01, PP-LOGIN-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.4 l.272–282 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough\|D09]] §7.2 l.167–177 | ✅ PQ-58 (F5), PQ-61 (E5) | Một tab refresh tại một thời điểm. |
| 6 | Rotate refresh token | HTTPS | PP-LOGIN-M01, PP-LOGIN-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.4 l.274–280 | ✅ PQ-61 (E5) | Account ghi token cũ `ROTATED` và token mới trong shard tài khoản. Hạn family vẫn tính từ lần login. |
| 7 | Return new access token | HTTPS `200` + Set-Cookie | PP-LOGIN-M01, PP-LOGIN-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.4 l.274–276 · §6 (E2) | ✅ E2, PQ-61 (E5) | JWE mới thay JWE trong bộ nhớ, cookie HttpOnly mang refresh token mới. |
| 8 | Log out | HTTPS `POST /auth/logout` | PP-LOGIN-M03, PP-LOGIN-M04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.3 l.239–244 | ✅ PQ-61 (E4) | Mang JWE và cookie của phiên hiện tại. |
| 9 | Revoke session | HTTPS | PP-LOGIN-M03, PP-LOGIN-M04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.3 l.245–246 | ✅ PQ-61 (E4) | Account ghi `revoked_at` cho cả family trong shard tài khoản. |
| 10 | Mark token, session revoked | RESP `SET` | PP-LOGIN-M03, PP-LOGIN-M04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.3 l.247–252, 268–270 | ✅ PQ-61 (E4) | Ghi `revoked:{jti}` và `revoked:sid:{familyId}` với TTL. Nếu ghi lỗi, logout trả `503 LOGOUT_PENDING`, xóa cookie, refresh family đã bị thu hồi và job thử ghi lại Redis. |
| 11 | Call API, old token | HTTPS + JWE | PP-LOGIN-M03, PP-LOGIN-M04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.3 l.254 | ✅ PQ-61 (E4) | Minh họa request mang JWE của family vừa logout khi JWE còn hạn. |
| 12 | Check revocation keys | RESP `MGET` | PP-LOGIN-M03, PP-LOGIN-M04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.3 l.255, 268 · §9 l.401 | ✅ E1, PQ-61 (E4) | Gateway đọc `revoked:ready`, `revoked:{jti}`, `revoked:sid:{sid}`. Thiếu `revoked:ready` được xử lý như chưa kiểm được. |
| 13 | Return 401 token revoked | HTTPS `401 TOKEN_REVOKED` | PP-LOGIN-M03, PP-LOGIN-M04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.3 l.254–256 | ✅ PQ-61 (E4) | Store đọc được và có dấu thu hồi của token hoặc family. |
| 14 | Return 503 unavailable | HTTPS `503` | PP-LOGIN-M03, PP-LOGIN-M04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §6.3 l.268 · §9 l.401 | ✅ E1 | Fail-closed với API cần đăng nhập khi không kiểm được thu hồi. |

Khung `alt` — `store readable` (13) · `store down` (14).

## 4. S3. Failover booking qua Gateway và Kafka

![[technical-documents/c4/09-3-sequence-booking-failover.excalidraw]]

[SVG](09-3-sequence-booking-failover.excalidraw.svg)

Gateway dùng danh sách instance đã cache và breaker theo instance theo D07. Hai Booking Service instance dùng cùng các shard trên Máy 6, theo PQ-44 đã chốt. D15 cần đo thời gian kết nối, rebalance và xử lý lại; các mốc dưới đây là đề xuất triển khai.

| Lifeline | Loại và công nghệ | Nguồn tên và ID | Phạm vi trên sơ đồ |
|---|---|---|---|
| Provider Web App (`provider_web_app`) | Container · React SPA | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Page → package → HttpUtil theo D09 §7/§9 (✅ PQ-58). S1 và S3 dùng trang booking theo D12 (✅ PQ-59). |
| API Gateway (`api_gateway`) | Container · Spring Cloud Gateway | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Cửa HTTPS của FE và điểm định tuyến theo instance. |
| Booking Service (booking-1) (`booking_service_1`) | Container · Spring Boot | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Instance `booking-1` của D08 `booking_service`. |
| Booking Service (booking-2) (`booking_service_2`) | Container · Spring Boot | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Instance `booking-2` của cùng D08 `booking_service` và cùng group Kafka. |
| Kafka Broker (`kafka_broker`) | Container · Kafka KRaft | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Broker dùng chung trong D08. Đường PP ↔ CP và PP ↔ PMS chỉ vào scope khi luồng sử dụng. |
| Customer Portal (`customer_portal`) | External System · RoomScanner partner | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | CP của cùng squad, dùng topic `rs.*`. |

| # | Message | Kênh hoặc topic | Requirement | Nguồn | Trạng thái | Diễn giải |
|---|---|---|---|---|---|---|
| 1 | Approve booking | HTTPS `POST /api/v1/bookings/{bookingId}/approval` | PP-BOOK-S02, PP-BOOK-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.358, 375 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 l.82 | ✅ PQ-60, PQ-58 | Lễ tân gửi `If-Match` qua Gateway. |
| 2 | Route approval | HTTPS | PP-BOOK-U01, BE-U07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.359, 374–376 | ✅ PQ-61 (E7/E8) | Lần kết nối tới `booking-1` bị từ chối trước khi nhận yêu cầu. |
| 3 | Retry on booking-2 | HTTPS | PP-BOOK-U01, BE-U07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.360–361, 377 · §7.4 l.346 | ✅ PQ-61 (E8) | Gửi sang instance khác một lần; ngưỡng kết nối 500 ms khi chọn VM chết là mặc định chưa đo. |
| 4 | Return confirmed booking | HTTPS `200 CONFIRMED` | PP-BOOK-U01, PP-BOOK-S02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.362, 378 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §3 l.83–84 | ✅ PQ-60 · 📝 SM-08 | Kiểm trạng thái và `version`; nếu đã `CONFIRMED`, trả trạng thái đã có. |
| 5 | Send create request | Kafka · `rs.booking.create.request` | PP-BOOK-U01, INT-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.354–360, 379 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §2 l.39 | ✅ A12 · 📝 PQ-52 | CP dùng Kafka với business key `orderId`. |
| 6 | Rebalance to booking-2 | Kafka group coordination (nội bộ) | PP-BOOK-U01, BE-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.359–361, 380 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §3 l.77 | ✅ A12, PQ-61 · 📝 PQ-52 | Mất heartbeat, broker gán lại partition cho `booking-2` cùng group. `session.timeout.ms = 10000` cộng thời gian rebalance, chưa đo. |
| 7 | Redeliver uncommitted request | Kafka · `rs.booking.create.request` | PP-BOOK-U01, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.381 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §3 l.77, §4.6 | 📝 PQ-52 | Instance còn sống đọc lại request chưa commit offset trong group `pp-booking-requests`. |
| 8 | Publish create response | Kafka · `rs.booking.create.response` | PP-BOOK-U01, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.382 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 l.62–63 | 📝 PQ-52 | Publish response mang `correlationId` sau khi kết quả được ghi bền vững, đợi ACK rồi commit offset. |
| 9 | Deliver create response | Kafka · `rs.booking.create.response` | PP-BOOK-U01, INT-U01, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.382–383 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §4 l.85 | 📝 PQ-52 | CP đối chiếu correlation; hệ thống giữ một booking cho business key. |
| 10 | Resend same orderId | Kafka · `rs.booking.create.request` | PP-BOOK-U01, INT-U03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.386 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 l.66 | 📝 PQ-52 | CP gửi lại khi hết lượt chờ, giữ `orderId` và correlation của lượt, cấp `messageId` mới theo D06 §4. |
| 11 | Deliver resent request | Kafka · `rs.booking.create.request` | PP-BOOK-U01, INT-U03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.386 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 l.59–66 | 📝 PQ-48, PQ-52 | Dùng directory và fingerprint để tìm cùng shard và kiểm payload. |
| 12 | Return stored result | Kafka · `rs.booking.create.response` | PP-BOOK-U01, INT-U02, INT-U03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough\|D07]] §8 l.386 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §1 l.66–68 | 📝 PQ-52 · 🤝 PQ-53/PQ-55 (kết quả muộn) | Đọc `request_response` và trả kết quả đã lưu. CP đọc topic như bước 9. Khi CP đã đóng lượt, dùng đường đối soát đang chờ duyệt. |

Khung `alt` — `CP resends same orderId` (10–12).

## 5. S4. Tìm kiếm ANY qua Elasticsearch và lùi B1 🎁

![[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw]]

[SVG](09-4-sequence-search-es-fallback.excalidraw.svg)

Kafka chỉ xuất hiện ở lượt `ANY` đầu. Các phase tiếp theo tập trung vào quyết định của Search Service ở các lượt sau. `search_vn` đại diện shard ví dụ. Khi `SLOW` được đặt hoặc gỡ, thao tác trên cờ áp dụng cho cả `search_vn` và `search_th`.

| Lifeline | Loại và công nghệ | Nguồn tên và ID | Phạm vi trên sơ đồ |
|---|---|---|---|
| Customer Portal (`customer_portal`) | External System · RoomScanner partner | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | CP của cùng squad, dùng topic `rs.*`. |
| Kafka Broker (`kafka_broker`) | Container · Kafka KRaft | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Broker dùng chung trong D08. Đường PP ↔ CP và PP ↔ PMS chỉ vào scope khi luồng sử dụng. |
| Search Service (`search_service`) | Container · Spring Boot | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Container D08, hai instance. Breaker ở từng instance và các cờ trên shard áp dụng theo D05 §7.8. |
| Search Cache (`search_cache`) | Container · Redis | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Cache kết quả theo phiên bản city. |
| Elasticsearch (`elasticsearch`) | Container · Elasticsearch | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Chỉ mục dẫn xuất của luồng ANY. |
| search_vn (`search_vn`) | Container · PostgreSQL | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Shard tìm kiếm ví dụ. Hai thao tác `SLOW` áp dụng cho cả hai shard. |

| # | Message | Kênh hoặc topic | Requirement | Nguồn | Trạng thái | Diễn giải |
|---|---|---|---|---|---|---|
| 1 | Send search request | Kafka · `rs.search.providers.request` | PP-API-02, INT-U01, PP-SEARCH-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §2 l.33 | 📝 PQ-52 | CP truy vấn `ANY` với `cityCode` làm key. |
| 2 | Deliver search request | Kafka · `rs.search.providers.request` | PP-API-02, BE-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §2 l.33 · §3 l.77 | 📝 PQ-52 | Group `pp-search-requests` giao yêu cầu cho Search. |
| 3 | Look up cached page | RESP | PP-SEARCH-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.3 l.468–469, 479 | ✅ D05 Q7 · 📝 PQ-48 | Từ `cityCode` xác định shard liên quan. Đọc phiên bản city và khóa trang. Ví dụ cache miss, với cache theo phiên bản city và hash truy vấn. |
| 4 | Match terms in city | HTTPS | PP-SEARCH-M01, PP-SEARCH-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.3 l.470–486 · AGENTS §6.4 | ✅ D05 Q5, PQ-51 · 📝 PQ-48 | ES trả `room_id` và `matched_queries`. Search tách term Latin/Thái bằng parser dùng chung cho ES/B1. CL-02 xác nhận công nghệ FTS. |
| 5 | Filter and rank providers | JDBC | PP-SEARCH-M01, PP-SEARCH-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.3 l.473–478, 487 | 📝 PQ-48 | Chỉ đọc shard liên quan đến city. PostgreSQL hợp ứng viên ES với phòng khớp bộ lọc, kiểm tồn kho, tổng hợp bit theo provider, xếp hạng và đọc trang. |
| 6 | Publish search response | Kafka · `rs.search.providers.response` | PP-API-02, INT-U01, INT-U02, PP-SEARCH-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §2 l.34 · §4 l.83–85 | 📝 PQ-52 | Publish trang với correlation gốc. |
| 7 | Deliver search response | Kafka · `rs.search.providers.response` | PP-API-02, INT-U01, INT-U02, PP-SEARCH-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §2 l.34 · §4 l.85 | 📝 PQ-52 | CP đối chiếu correlation và trả kết quả tìm kiếm. |
| 8 | Match terms (slow) | HTTPS | PP-SEARCH-M01, PP-SEARCH-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.8 l.554–555, 560 | 📝 PQ-62 | Ví dụ cửa sổ 20 lượt (tối thiểu 10) có ≥50% chậm hơn 200 ms. ≥50% lỗi cũng làm mở breaker. |
| 9 | Open breaker 30 s | Resilience4j (in-process) | PP-SEARCH-U01, PP-SEARCH-M01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.8 l.555 | 📝 PQ-62 | Mở breaker ở instance đang quan sát và chuyển các lượt `ANY` vào B1 trong 30 s. |
| 10 | Run PostgreSQL search | JDBC / PostgreSQL FTS | PP-SEARCH-M01, PP-SEARCH-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.4 l.503–505 · §7.8 l.554–555 | ✅ D05 Q5 · 📝 PQ-62 | B1 dùng cùng term, bộ lọc và shard của city. Một lượt cũng tự lùi B1 khi truy vấn ES lỗi, quá 400 ms, trả kết quả thiếu hoặc vượt ngưỡng ứng viên. |
| 11 | Resume ES queries | HTTPS | PP-SEARCH-U01, PP-SEARCH-M01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.8 l.555 | 📝 PQ-62 | Sau 30 s, breaker cho 5 lượt thử. Quay lại ES nếu dưới 3 lượt lỗi hoặc chậm. |
| 12 | Set SLOW flag | JDBC | PP-SEARCH-U01, PP-SEARCH-M01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.8 l.556, 563 | 📝 PQ-62 | Ghi `search_engine_flag` trên cả hai shard sau 3 lần mở trong 10 phút. Điều kiện tương đương để bật cờ: ≥20% chậm trong từng phút của 5 phút liên tiếp, mỗi phút ≥10 lượt. |
| 13 | Send trial queries | HTTPS | PP-SEARCH-U01, PP-SEARCH-M01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.8 l.568–573 | 📝 PQ-62 | Job lấy advisory lock, gửi truy vấn mẫu Latin/Thái mỗi 30 s. Giữ `SLOW` ít nhất 15 phút, cần 20 lượt liên tiếp <100 ms và cả hai shard không có `STALE`. |
| 14 | Clear SLOW flag | JDBC | PP-SEARCH-U01, PP-SEARCH-M01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]] §7.8 l.563, 572–576 | 📝 PQ-62 | Gỡ `SLOW` trên hai shard khi đủ điều kiện. Nếu còn cờ khác thì tiếp tục B1; lần `SLOW` thứ hai trong 60 phút thêm `MANUAL`. |

Khung `alt` — `trial window passes` (11) · `opened 3 times in 10 min` (12).

## 6. S5. Shared PMS tạo booking qua PP

![[technical-documents/c4/09-5-sequence-pms-create.excalidraw]]

[SVG](09-5-sequence-pms-create.excalidraw.svg)

Phương án PM4 giữ cùng `correlationId` qua hai chặng và phân biệt chiều, partner và operation khi đối chiếu. D11 xác định `PARTNER_COLLECTED` theo PQ-13/PQ-43. Họ topic `pms.*` còn chờ D18/PQ-42. Cách xử lý kết quả chưa biết theo PQ-55: CP đồng ý 2026-11-28 (K81 → K85), chờ Squad 10; xem walkthrough D14 và D11 §5.

Theo phần 3 PMS contract ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11), commit `c8b51d9`), bước 1–2 và 11–14 là PMS-API-13. Sơ đồ vẽ nhánh nhận và nhánh hết ngân sách. Khi PP từ chối create (SM-17 T1b, T1c, T2b, hoặc T1d trả lại lời từ chối đã lưu), câu trả lời trên `pms.reservation.create.response` kèm `error.details.keyClosed` = `true` và chỉ gửi sau khi đã commit dòng của khóa (D18-20). Lỗi tạm thời ở bước 13–14 không có cờ; PMS gửi lại cùng khóa. Sửa ngày 2026-12-01 (Tran Dinh Hai, chờ Tran Nhat Minh review).

| Lifeline | Loại và công nghệ | Nguồn tên và ID | Phạm vi trên sơ đồ |
|---|---|---|---|
| Shared PMS (`shared_pms`) | External System · Shared by both squads | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Hệ thống ngoài của hai squad. Họ topic `pms.*` do PP đề xuất (PQ-42). |
| Kafka Broker (`kafka_broker`) | Container · Kafka KRaft | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Broker dùng chung trong D08. Đường PP ↔ CP và PP ↔ PMS chỉ vào scope khi luồng sử dụng. |
| Partner Request Listener (`partner_request_listener`) | Component · Spring Kafka | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/01-d11-pms-integration-handoff\|HO-M1-09 §1]] | PMS Integration Service, nhận request từ Shared PMS. |
| Partner Booking Relay Service (`partner_booking_relay_service`) | Component · Spring Boot | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/01-d11-pms-integration-handoff\|HO-M1-09 §1]] | PMS Integration Service, ghi nhận và nối hai chặng Kafka. |
| Booking Reply Listener (`booking_reply_listener`) | Component · Spring Kafka | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/01-d11-pms-integration-handoff\|HO-M1-09 §1]] | PMS Integration Service, nhận reply từ Booking. |
| pms_integration (`pms_integration`) | Container · PostgreSQL | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | PostgreSQL do PMS Integration Service sở hữu. Ghi qua PMS Integration Repository theo D11. |
| Booking Service (`booking_service`) | Container · Spring Boot | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Container đích của chặng Kafka nội bộ. Booking Request Listener nằm bên trong. |

| # | Message | Kênh hoặc topic | Requirement | Nguồn | Trạng thái | Diễn giải |
|---|---|---|---|---|---|---|
| 1 | Send create request | Kafka · `pms.reservation.create.request` | PP-PMS-S02, BE-U09, INT-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §4 bước 1, l.106 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §7 l.269 | 📝 PQ-42 | PMS gửi định danh `pmsBookingId` của đối tác. |
| 2 | Deliver create request | Kafka · `pms.reservation.create.request` | PP-PMS-S02, BE-U09 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §3 bước 1, l.92 · §4 bước 1, l.103 | 📝 PQ-42 | Group `pp-pms-partner-requests` giao message vào PMS Integration. |
| 3 | Forward create | in-process | PP-PMS-S02, BE-U09 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §3 l.85 · §4 l.99, bước 2–4 | 📝 PQ-42 | Chuyển request tới Relay Service để đối chiếu khóa và điều kiện chuyển tiếp. |
| 4 | Look up, check, save received | JDBC | PP-PMS-S02, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §4 bước 2–4, l.104–106 | 📝 PQ-42, PQ-52 · SM-17 | Qua PMS Integration Repository, tra `pms_booking_id` trước. Chỉ chuyển booking mới khi listing `PUBLISHED`, gói `ACTIVE` và chưa qua `valid_to`. Lưu `RECEIVED` với request chờ và guest snapshot tối thiểu. |
| 5 | Send booking request | Kafka · `pp.pms.booking-create.request` | PP-PMS-S02, BE-U02, INT-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §3 bước 3, l.94 · §4 bước 4, l.106 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §3 l.72 | ✅ D06 Q2 · 📝 PQ-42, PQ-48, PQ-52 | Relay Service gửi trực tiếp chặng nội bộ, mang `pmsBookingId`, deadline và cùng `correlationId` cho Booking. |
| 6 | Deliver booking request | Kafka · `pp.pms.booking-create.request` | PP-BOOK-S01, PP-PMS-S02, BE-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §3 bước 3, l.94 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §5 l.109–114 | 📝 PQ-52 | Booking Request Listener nhận ở group `pp-booking-requests`. |
| 7 | Reply booking created | Kafka · `pp.pms.booking-create.response` | PP-BOOK-S01, PP-PMS-S02, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §4 bước 4–5, l.106–107 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] §5 l.114 | ✅ PQ-13, PQ-43 · 📝 PQ-48, PQ-52 | Giữ phòng một lần. Booking `PARTNER_COLLECTED` do đối tác thu tiền. Đề xuất khóa định danh `UUIDv5(pmsBookingId)` theo D05. |
| 8 | Deliver booking reply | Kafka · `pp.pms.booking-create.response` | PP-PMS-S02, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §3 bước 4, l.95 · §4 bước 6, l.108 | 📝 PQ-52 | Booking Reply Listener nhận ở group `pp-pms-responses`. |
| 9 | Complete forward | in-process | PP-PMS-S02, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §4 bước 6, l.111 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §4 l.85 | 📝 PQ-52 | Đối chiếu `correlationId`, topic và operation với request đang chờ. |
| 10 | Save forwarded | JDBC | PP-PMS-S02, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §4 bước 6, l.111 | 📝 PQ-52 · SM-17 T2 | Ghi `FORWARDED` và `booking_id` qua PMS Integration Repository, commit trước khi phản hồi. |
| 11 | Reply to PMS | Kafka · `pms.reservation.create.response` | PP-PMS-S02, BE-U09, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §3 bước 5, l.96 · §4 bước 6, l.108 | 📝 PQ-42, PQ-52 | Trả correlation ngoài sau commit và không chờ lễ tân duyệt. |
| 12 | Deliver create reply | Kafka · `pms.reservation.create.response` | PP-PMS-S02, BE-U09, INT-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §4 bước 6, l.111 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §7 l.275 | 📝 PQ-42 | PMS nhận định danh nội bộ và kết quả tiếp nhận. |
| 13 | Reply retryable error | Kafka · `pms.reservation.create.response` | PP-PMS-S02, BE-U09, INT-U03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §3 l.95 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §4.1 l.98 | 📝 PQ-42, PQ-52 · 🤝 PQ-55 | Chặng Booking tối đa 2 s mỗi lần trong deadline còn lại. Nếu còn đường trả, báo lỗi tạm thời. Chốt xử lý kết quả commit muộn ở D18. |
| 14 | Deliver retryable error | Kafka · `pms.reservation.create.response` | PP-PMS-S02, BE-U09, INT-U03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §3 l.95 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §4.1 l.98 | 📝 PQ-42, PQ-52 | PM5 đề xuất PMS chờ 3 s mỗi lần và gửi lại tối đa một lần sau 1 s với cùng khóa nghiệp vụ, tổng 7 s. |

Khung `alt` — `reply within budget` (7–12) · `budget spent` (13–14).

## 7. S6. Publish phòng lên Shared PMS

![[technical-documents/c4/09-6-sequence-pms-publish.excalidraw]]

[SVG](09-6-sequence-pms-publish.excalidraw.svg)

Outbox Relay ở đây thuộc PMS Integration (D11). `pms.listing.publish` là tên gốc của cặp topic publish. Topic Kafka request dùng hậu tố `.request` theo [[technical-documents/c4/05-component-pms-integration-service#4. Topic, group và thời gian chờ|đặc tả D11 §4]]. Nhánh thất bại ghi `FAILED` sau khi hết lượt, sau đó PMS Scheduler đưa về trạng thái chờ thích hợp. Ở message 4, `listing_snapshot` được ghép từ ba bản sao provider, branch và phòng của PMS Integration (✅ D18-7, đóng PQ-64). Hai đường nghe provider và branch dùng cùng listener và không vẽ trong luồng này. Sửa ngày 2026-11-30 (Tran Dinh Hai, chờ Tran Nhat Minh review).

Bước 6–9 là PMS-API-10 của phần 3 PMS contract ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11), commit `c8b51d9`). Nhánh `rejected` ở bước 12 gồm `INVALID_LISTING` (thiếu field bắt buộc, URL ảnh hoặc logo không phải `https://`, hoặc phòng chưa có ảnh) và `SUBSCRIPTION_INACTIVE`, cả hai `retryable` false. PP đã kiểm gói và ảnh (R16) trước khi gửi, nên hai lỗi này là lưới an toàn: SM-16 T6 ghi `FAILED` và cảnh báo, lần thử sau ghép lại snapshot từ ba bản sao với version mới. `STALE_LISTING_VERSION` chỉ đến cho bản cũ và bị bỏ. Sửa ngày 2026-12-01 (Tran Dinh Hai, chờ Tran Nhat Minh review).

| Lifeline | Loại và công nghệ | Nguồn tên và ID | Phạm vi trên sơ đồ |
|---|---|---|---|
| Catalogue Service (`catalogue_service`) | Container · Spring Boot | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Service nguồn của snapshot listing. |
| Kafka Broker (`kafka_broker`) | Container · Kafka KRaft | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Broker dùng chung trong D08. Đường PP ↔ CP và PP ↔ PMS chỉ vào scope khi luồng sử dụng. |
| Listing Event Listener (`listing_event_listener`) | Component · Spring Kafka | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/01-d11-pms-integration-handoff\|HO-M1-09 §1]] | PMS Integration Service, nhận snapshot phòng từ Catalogue; cũng nhận provider và branch (D18-7). |
| Publication Service (`publication_service`) | Component · Spring Boot | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/01-d11-pms-integration-handoff\|HO-M1-09 §1]] | PMS Integration Service. Nơi kiểm gói và đổi trạng thái publication. |
| Outbox Relay (`outbox_relay`) | Component · Spring Kafka | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/01-d11-pms-integration-handoff\|HO-M1-09 §1]] | Outbox Relay của PMS Integration (D11). D10 gọi component tương ứng là Outbox Relay & Applier. |
| pms_integration (`pms_integration`) | Container · PostgreSQL | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | PostgreSQL do PMS Integration Service sở hữu. Ghi qua PMS Integration Repository theo D11. |
| Partner Event Listener (`partner_event_listener`) | Component · Spring Kafka | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/01-d11-pms-integration-handoff\|HO-M1-09 §1]] | PMS Integration Service, nhận kết quả publish từ Shared PMS. |
| Shared PMS (`shared_pms`) | External System · Shared by both squads | [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ\|D08 §3]] | Hệ thống ngoài của hai squad. Họ topic `pms.*` do PP đề xuất (PQ-42). |

| # | Message | Kênh hoặc topic | Requirement | Nguồn | Trạng thái | Diễn giải |
|---|---|---|---|---|---|---|
| 1 | Publish listing change | Kafka · `pp.catalogue.listing-changed` | PP-PMS-S02, BE-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 1, l.75 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §3 l.66 | 📝 PQ-52 | Snapshot compact theo `roomId`, gồm `sharedToPms`, trạng thái và version. |
| 2 | Deliver listing change | Kafka · `pp.catalogue.listing-changed` | PP-PMS-S02, BE-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 1, l.75 | 📝 PQ-52 | PMS Integration tiêu thụ ở group `pp-pms-main`. |
| 3 | Handle listing change | in-process | PP-PMS-S02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 l.70, bước 2 l.75 | 📝 PQ-52 · SM-16 T1/T3 | Chuyển snapshot để kiểm gói, chính sách chia sẻ và version. |
| 4 | Check plan, save pending | JDBC | PP-PMS-S02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 2–3, l.75–76 | 📝 PQ-42 (PM6) · SM-16/SM-18 | Qua PMS Integration Repository. Kiểm gói còn hạn và version mới, ghi `PENDING_PUBLISH`, snapshot tĩnh và outbox trong một giao dịch. Snapshot ghép từ ba bản sao; thiếu provider hoặc branch thì chưa gửi (SM-16 T1, D18-7). |
| 5 | Read outbox | JDBC | PP-PMS-S02, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 3–4, l.76–77 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §6 | 📝 PQ-48, PQ-52 · SM-18 | Relay đọc outbox đã commit trên DB của PMS Integration. |
| 6 | Publish listing request | Kafka · `pms.listing.publish.request` | PP-PMS-S02, BE-U09, INT-U01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 3–4, l.76–77 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §7 l.268 | 📝 PQ-42, PQ-52 | Publish snapshot với `roomId`, `listingVersion`; xác nhận Kafka trước khi coi việc gửi đã hoàn tất. |
| 7 | Deliver listing request | Kafka · `pms.listing.publish.request` | PP-PMS-S02, BE-U09 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 4, l.78 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §7 l.268 | 📝 PQ-42 | Shared PMS nhận yêu cầu publish. |
| 8 | Return publish result | Kafka · `pms.listing.publish.response` | PP-PMS-S02, BE-U09, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 4, l.78 | 📝 PQ-42 | PMS trả kết quả tiếp nhận listing. |
| 9 | Deliver publish result | Kafka · `pms.listing.publish.response` | PP-PMS-S02, BE-U09, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 4, l.78 | 📝 PQ-42 | Partner Event Listener nhận ở group `pp-pms-partner-responses`. |
| 10 | Apply result | in-process | PP-PMS-S02, INT-U02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 4, l.78 | 📝 PQ-42 · SM-16 T2 | Chuyển xác nhận vào Publication Service cho đúng phòng và version. |
| 11 | Save published | JDBC | PP-PMS-S02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 4, l.78 | 📝 PQ-42 · SM-16 T2 | Lưu `PUBLISHED` và `pms_listing_id` để đối chiếu các luồng đặt phòng. |
| 12 | Mark failed for retry | JDBC | PP-PMS-S02, INT-U03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] §2 bước 6, l.80 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] §4.1 | 📝 PQ-42, PQ-52 · SM-16 T6 | PMS từ chối hoặc không trả lời thì mỗi lượt chờ 10 s, backoff 2/4/8 s. Hết lượt ghi `FAILED`. PMS Scheduler đưa về `PENDING_*` để thử lại. |

Khung `alt` — `PMS accepts` (8–11) · `rejected or no reply` (12).

## 8. Đặc tả JSON

Mỗi block tương ứng một cặp Excalidraw/SVG. Các phần tử phẳng theo thứ tự lifeline từ trái sang phải. Quan hệ xuất hiện theo thứ tự trên xuống, lần lượt qua từng operand của `alt`. Số trước nhãn là vị trí của message theo thứ tự này.

### 09-1. Booking Approval and Escrow

```json
{
  "diagram": "09-1",
  "title": "[Sequence Diagram] Provider Portal - Booking Approval and Escrow",
  "slug": "sequence-booking-approval-escrow",
  "date": "2026-11-30",
  "pending": [
    "PQ-48",
    "PQ-52"
  ],
  "elements": [
    {
      "id": "customer_portal",
      "kind": "system",
      "variant": "standard",
      "external": false,
      "name": "Customer Portal",
      "tech": "RoomScanner partner",
      "desc": "Searches and books rooms",
      "covers": [
        "PP-BOOK-S01",
        "INT-U01"
      ]
    },
    {
      "id": "kafka_broker",
      "kind": "container",
      "variant": "queue",
      "external": false,
      "name": "Kafka Broker",
      "tech": "Kafka KRaft",
      "desc": "Routes Kafka messages",
      "covers": [
        "PP-BOOK-S01",
        "INT-U01",
        "BE-U02",
        "PP-API-08",
        "INT-U02"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "booking_request_listener",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Booking Request Listener",
      "tech": "Spring Kafka",
      "desc": "Receives booking requests",
      "covers": [
        "PP-BOOK-S01",
        "BE-U02",
        "INT-U02",
        "PP-API-08",
        "INT-U01"
      ]
    },
    {
      "id": "reservation_service",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Reservation Service",
      "tech": "Spring Boot",
      "desc": "Holds and confirms rooms",
      "covers": [
        "PP-BOOK-S01",
        "INT-U02",
        "PP-BOOK-S02",
        "PP-MONEY-U01",
        "PP-MONEY-M03"
      ]
    },
    {
      "id": "booking_vn",
      "kind": "container",
      "variant": "db",
      "external": false,
      "name": "booking_vn",
      "tech": "PostgreSQL",
      "desc": "Vietnam bookings and escrow",
      "covers": [
        "PP-BOOK-S01",
        "PP-BOOK-S02",
        "PP-MONEY-U01",
        "INT-U02",
        "PP-MONEY-M03"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "escrow_service",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Escrow Service",
      "tech": "Spring Boot",
      "desc": "Schedules escrow release",
      "covers": [
        "PP-MONEY-U01",
        "PP-MONEY-M03"
      ]
    },
    {
      "id": "payment_gateway",
      "kind": "system",
      "variant": "standard",
      "external": false,
      "name": "PayPal Sandbox",
      "tech": "Payment gateway",
      "desc": "Releases escrow payments",
      "covers": [
        "PP-MONEY-U01",
        "PP-MONEY-M03"
      ]
    },
    {
      "id": "booking_rest_controller",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Booking REST Controller",
      "tech": "Spring MVC",
      "desc": "Receives approval",
      "covers": [
        "PP-BOOK-S02",
        "BE-U05",
        "PP-LOGIN-M01"
      ]
    },
    {
      "id": "api_gateway",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "API Gateway",
      "tech": "Spring Cloud Gateway",
      "desc": "Routes and checks requests",
      "covers": [
        "PP-BOOK-S02",
        "BE-U05",
        "PP-LOGIN-M01",
        "BE-U07"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "provider_web_app",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Provider Web App",
      "tech": "React SPA",
      "desc": "Page → package → HttpUtil",
      "covers": [
        "PP-BOOK-S02",
        "BE-U05",
        "BE-U07"
      ],
      "instances": "1",
      "scaling": "fixed"
    }
  ],
  "rels": [
    {
      "from": "customer_portal",
      "to": "kafka_broker",
      "label": "Send create request",
      "tech": "Kafka: rs.booking.create.request",
      "phase": "Create",
      "covers": [
        "PP-BOOK-S01",
        "INT-U01"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "booking_request_listener",
      "label": "Deliver create request",
      "tech": "Kafka: rs.booking.create.request",
      "phase": "Create",
      "covers": [
        "PP-BOOK-S01",
        "BE-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "booking_request_listener",
      "to": "reservation_service",
      "label": "Create reservation",
      "tech": "in-process",
      "phase": "Create",
      "covers": [
        "PP-BOOK-S01",
        "INT-U02"
      ],
      "style": "sync"
    },
    {
      "from": "reservation_service",
      "to": "booking_vn",
      "label": "Hold nights and escrow",
      "tech": "JDBC",
      "phase": "Create",
      "covers": [
        "PP-BOOK-S01",
        "PP-BOOK-S02",
        "PP-MONEY-U01",
        "INT-U02"
      ],
      "style": "sync"
    },
    {
      "from": "booking_request_listener",
      "to": "kafka_broker",
      "label": "Publish create response",
      "tech": "Kafka: rs.booking.create.response",
      "phase": "Create",
      "covers": [
        "PP-API-08",
        "INT-U01",
        "INT-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "provider_web_app",
      "to": "api_gateway",
      "label": "Approve booking",
      "tech": "HTTPS `POST /api/v1/bookings/{bookingId}/approval`",
      "phase": "Approve",
      "covers": [
        "PP-BOOK-S02",
        "BE-U05"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "booking_rest_controller",
      "label": "Route approval",
      "tech": "HTTPS",
      "phase": "Approve",
      "covers": [
        "PP-BOOK-S02",
        "BE-U05",
        "PP-LOGIN-M01"
      ],
      "style": "sync"
    },
    {
      "from": "booking_rest_controller",
      "to": "reservation_service",
      "label": "Confirm reservation",
      "tech": "in-process",
      "phase": "Approve",
      "covers": [
        "PP-BOOK-S02"
      ],
      "style": "sync"
    },
    {
      "from": "reservation_service",
      "to": "booking_vn",
      "label": "Save confirmed booking",
      "tech": "JDBC",
      "phase": "Approve",
      "covers": [
        "PP-BOOK-S02",
        "PP-MONEY-U01",
        "PP-MONEY-M03"
      ],
      "style": "sync"
    },
    {
      "alt": [
        {
          "cond": "reply in time",
          "rels": [
            {
              "from": "api_gateway",
              "to": "provider_web_app",
              "label": "Return confirmed booking",
              "tech": "HTTPS `200`",
              "phase": "Approve",
              "covers": [
                "PP-BOOK-S02"
              ],
              "style": "reply"
            }
          ]
        },
        {
          "cond": "timeout",
          "rels": [
            {
              "from": "api_gateway",
              "to": "provider_web_app",
              "label": "Return 504 outcome unknown",
              "tech": "HTTPS `504 OUTCOME_UNKNOWN`",
              "phase": "Approve",
              "covers": [
                "PP-BOOK-S02",
                "BE-U07"
              ],
              "style": "reply"
            },
            {
              "from": "provider_web_app",
              "to": "api_gateway",
              "label": "Re-read booking status",
              "tech": "HTTPS `GET /api/v1/bookings/{bookingId}`",
              "phase": "Approve",
              "covers": [
                "PP-BOOK-S02"
              ],
              "style": "sync"
            }
          ]
        }
      ]
    },
    {
      "from": "escrow_service",
      "to": "escrow_service",
      "label": "Release at check-in",
      "tech": "in-process",
      "phase": "Check-in day",
      "covers": [
        "PP-MONEY-U01"
      ],
      "style": "sync"
    },
    {
      "from": "escrow_service",
      "to": "payment_gateway",
      "label": "Release escrow payment",
      "tech": "HTTPS",
      "phase": "Check-in day",
      "covers": [
        "PP-MONEY-U01",
        "PP-MONEY-M03"
      ],
      "style": "sync"
    }
  ]
}
```

### 09-2. Login, Refresh and Logout

```json
{
  "diagram": "09-2",
  "title": "[Sequence Diagram] Provider Portal - Login, Refresh and Logout",
  "slug": "sequence-login-refresh-logout",
  "date": "2026-11-30",
  "pending": [
    "PQ-48"
  ],
  "phaseNotes": {
    "Login": "account-1 refuses connections"
  },
  "elements": [
    {
      "id": "provider_web_app",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Provider Web App",
      "tech": "React SPA",
      "desc": "Page → package → HttpUtil",
      "covers": [
        "PP-LOGIN-S01",
        "BE-U05",
        "PP-LOGIN-M01",
        "PP-LOGIN-U02",
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "api_gateway",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "API Gateway",
      "tech": "Spring Cloud Gateway",
      "desc": "Routes and checks requests",
      "covers": [
        "PP-LOGIN-S01",
        "BE-U05",
        "PP-LOGIN-U06",
        "BE-U07",
        "PP-LOGIN-M01",
        "PP-LOGIN-U02",
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "account_service_1",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Account Service (account-1)",
      "tech": "Spring Boot",
      "desc": "First account instance",
      "covers": [
        "PP-LOGIN-S01",
        "PP-LOGIN-U06",
        "BE-U07"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "account_service_2",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Account Service (account-2)",
      "tech": "Spring Boot",
      "desc": "Second account instance",
      "covers": [
        "PP-LOGIN-S01",
        "PP-LOGIN-U06",
        "BE-U07",
        "PP-LOGIN-M01",
        "PP-LOGIN-U02",
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "token_revocation_store",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Token Revocation Store",
      "tech": "Redis",
      "desc": "Stores session revocations",
      "covers": [
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "instances": "1",
      "scaling": "fixed"
    }
  ],
  "rels": [
    {
      "from": "provider_web_app",
      "to": "api_gateway",
      "label": "Log in",
      "tech": "HTTPS `POST /auth/login`",
      "phase": "Login",
      "covers": [
        "PP-LOGIN-S01",
        "BE-U05"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "account_service_1",
      "label": "Forward login",
      "tech": "HTTPS",
      "phase": "Login",
      "covers": [
        "PP-LOGIN-S01",
        "PP-LOGIN-U06",
        "BE-U07"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "account_service_2",
      "label": "Retry on account-2",
      "tech": "HTTPS",
      "phase": "Login",
      "covers": [
        "PP-LOGIN-S01",
        "PP-LOGIN-U06",
        "BE-U07"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "provider_web_app",
      "label": "Return token and cookie",
      "tech": "HTTPS `200` + Set-Cookie",
      "phase": "Login",
      "covers": [
        "PP-LOGIN-S01",
        "PP-LOGIN-M01",
        "PP-LOGIN-U02"
      ],
      "style": "reply"
    },
    {
      "from": "provider_web_app",
      "to": "api_gateway",
      "label": "Refresh session",
      "tech": "HTTPS `POST /auth/refresh` + HttpOnly cookie",
      "phase": "Refresh",
      "covers": [
        "PP-LOGIN-M01",
        "PP-LOGIN-U02"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "account_service_2",
      "label": "Rotate refresh token",
      "tech": "HTTPS",
      "phase": "Refresh",
      "covers": [
        "PP-LOGIN-M01",
        "PP-LOGIN-U02"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "provider_web_app",
      "label": "Return new access token",
      "tech": "HTTPS `200` + Set-Cookie",
      "phase": "Refresh",
      "covers": [
        "PP-LOGIN-M01",
        "PP-LOGIN-U02"
      ],
      "style": "reply"
    },
    {
      "from": "provider_web_app",
      "to": "api_gateway",
      "label": "Log out",
      "tech": "HTTPS `POST /auth/logout`",
      "phase": "Logout",
      "covers": [
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "account_service_2",
      "label": "Revoke session",
      "tech": "HTTPS",
      "phase": "Logout",
      "covers": [
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "style": "sync"
    },
    {
      "from": "account_service_2",
      "to": "token_revocation_store",
      "label": "Mark token, session revoked",
      "tech": "RESP `SET`",
      "phase": "Logout",
      "covers": [
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "style": "sync"
    },
    {
      "from": "provider_web_app",
      "to": "api_gateway",
      "label": "Call API, old token",
      "tech": "HTTPS + JWE",
      "phase": "Reuse old token",
      "covers": [
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "token_revocation_store",
      "label": "Check revocation keys",
      "tech": "RESP `MGET`",
      "phase": "Reuse old token",
      "covers": [
        "PP-LOGIN-M03",
        "PP-LOGIN-M04"
      ],
      "style": "sync"
    },
    {
      "alt": [
        {
          "cond": "store readable",
          "rels": [
            {
              "from": "api_gateway",
              "to": "provider_web_app",
              "label": "Return 401 token revoked",
              "tech": "HTTPS `401 TOKEN_REVOKED`",
              "phase": "Reuse old token",
              "covers": [
                "PP-LOGIN-M03",
                "PP-LOGIN-M04"
              ],
              "style": "reply"
            }
          ]
        },
        {
          "cond": "store down",
          "rels": [
            {
              "from": "api_gateway",
              "to": "provider_web_app",
              "label": "Return 503 unavailable",
              "tech": "HTTPS `503`",
              "phase": "Reuse old token",
              "covers": [
                "PP-LOGIN-M03",
                "PP-LOGIN-M04"
              ],
              "style": "reply"
            }
          ]
        }
      ]
    }
  ]
}
```

### 09-3. Booking Failover

```json
{
  "diagram": "09-3",
  "title": "[Sequence Diagram] Provider Portal - Booking Failover",
  "slug": "sequence-booking-failover",
  "date": "2026-11-30",
  "pending": [
    "PQ-48",
    "PQ-52",
    "PQ-53",
    "PQ-55"
  ],
  "phaseNotes": {
    "FE door": "booking-1 stops"
  },
  "elements": [
    {
      "id": "provider_web_app",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Provider Web App",
      "tech": "React SPA",
      "desc": "Page → package → HttpUtil",
      "covers": [
        "PP-BOOK-S02",
        "PP-BOOK-U01"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "api_gateway",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "API Gateway",
      "tech": "Spring Cloud Gateway",
      "desc": "Routes and checks requests",
      "covers": [
        "PP-BOOK-S02",
        "PP-BOOK-U01",
        "BE-U07"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "booking_service_1",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Booking Service (booking-1)",
      "tech": "Spring Boot",
      "desc": "First booking instance",
      "covers": [
        "PP-BOOK-U01",
        "BE-U07"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "booking_service_2",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Booking Service (booking-2)",
      "tech": "Spring Boot",
      "desc": "Second booking instance",
      "covers": [
        "PP-BOOK-U01",
        "BE-U07",
        "INT-U02",
        "INT-U03"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "kafka_broker",
      "kind": "container",
      "variant": "queue",
      "external": false,
      "name": "Kafka Broker",
      "tech": "Kafka KRaft",
      "desc": "Routes Kafka messages",
      "covers": [
        "PP-BOOK-U01",
        "INT-U01",
        "BE-U02",
        "INT-U02",
        "INT-U03"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "customer_portal",
      "kind": "system",
      "variant": "standard",
      "external": false,
      "name": "Customer Portal",
      "tech": "RoomScanner partner",
      "desc": "Searches and books rooms",
      "covers": [
        "PP-BOOK-U01",
        "INT-U01",
        "INT-U02",
        "INT-U03"
      ]
    }
  ],
  "rels": [
    {
      "from": "provider_web_app",
      "to": "api_gateway",
      "label": "Approve booking",
      "tech": "HTTPS `POST /api/v1/bookings/{bookingId}/approval`",
      "phase": "FE door",
      "covers": [
        "PP-BOOK-S02",
        "PP-BOOK-U01"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "booking_service_1",
      "label": "Route approval",
      "tech": "HTTPS",
      "phase": "FE door",
      "covers": [
        "PP-BOOK-U01",
        "BE-U07"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "booking_service_2",
      "label": "Retry on booking-2",
      "tech": "HTTPS",
      "phase": "FE door",
      "covers": [
        "PP-BOOK-U01",
        "BE-U07"
      ],
      "style": "sync"
    },
    {
      "from": "api_gateway",
      "to": "provider_web_app",
      "label": "Return confirmed booking",
      "tech": "HTTPS `200 CONFIRMED`",
      "phase": "FE door",
      "covers": [
        "PP-BOOK-U01",
        "PP-BOOK-S02"
      ],
      "style": "reply"
    },
    {
      "from": "customer_portal",
      "to": "kafka_broker",
      "label": "Send create request",
      "tech": "Kafka: rs.booking.create.request",
      "phase": "CP door",
      "covers": [
        "PP-BOOK-U01",
        "INT-U01"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "kafka_broker",
      "label": "Rebalance to booking-2",
      "tech": "Kafka group coordination (nội bộ)",
      "phase": "CP door",
      "covers": [
        "PP-BOOK-U01",
        "BE-U02"
      ],
      "style": "sync"
    },
    {
      "from": "kafka_broker",
      "to": "booking_service_2",
      "label": "Redeliver uncommitted request",
      "tech": "Kafka: rs.booking.create.request",
      "phase": "CP door",
      "covers": [
        "PP-BOOK-U01",
        "INT-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "booking_service_2",
      "to": "kafka_broker",
      "label": "Publish create response",
      "tech": "Kafka: rs.booking.create.response",
      "phase": "CP door",
      "covers": [
        "PP-BOOK-U01",
        "INT-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "customer_portal",
      "label": "Deliver create response",
      "tech": "Kafka: rs.booking.create.response",
      "phase": "CP door",
      "covers": [
        "PP-BOOK-U01",
        "INT-U01",
        "INT-U02"
      ],
      "style": "kafka"
    },
    {
      "alt": [
        {
          "cond": "CP resends same orderId",
          "rels": [
            {
              "from": "customer_portal",
              "to": "kafka_broker",
              "label": "Resend same orderId",
              "tech": "Kafka: rs.booking.create.request",
              "phase": "CP door",
              "covers": [
                "PP-BOOK-U01",
                "INT-U03"
              ],
              "style": "kafka"
            },
            {
              "from": "kafka_broker",
              "to": "booking_service_2",
              "label": "Deliver resent request",
              "tech": "Kafka: rs.booking.create.request",
              "phase": "CP door",
              "covers": [
                "PP-BOOK-U01",
                "INT-U03"
              ],
              "style": "kafka"
            },
            {
              "from": "booking_service_2",
              "to": "kafka_broker",
              "label": "Return stored result",
              "tech": "Kafka: rs.booking.create.response",
              "phase": "CP door",
              "covers": [
                "PP-BOOK-U01",
                "INT-U02",
                "INT-U03"
              ],
              "style": "kafka"
            }
          ]
        }
      ]
    }
  ]
}
```

### 09-4. Search with Elasticsearch Fallback

```json
{
  "diagram": "09-4",
  "title": "[Sequence Diagram] Provider Portal - Search with Elasticsearch Fallback",
  "slug": "sequence-search-es-fallback",
  "date": "2026-11-30",
  "pending": [
    "PQ-48",
    "PQ-52",
    "PQ-62"
  ],
  "phaseNotes": {
    "Back to ES (after SLOW)": "Only after the SLOW operand"
  },
  "elements": [
    {
      "id": "customer_portal",
      "kind": "system",
      "variant": "standard",
      "external": false,
      "name": "Customer Portal",
      "tech": "RoomScanner partner",
      "desc": "Searches and books rooms",
      "covers": [
        "PP-API-02",
        "INT-U01",
        "PP-SEARCH-U02",
        "INT-U02"
      ]
    },
    {
      "id": "kafka_broker",
      "kind": "container",
      "variant": "queue",
      "external": false,
      "name": "Kafka Broker",
      "tech": "Kafka KRaft",
      "desc": "Routes Kafka messages",
      "covers": [
        "PP-API-02",
        "INT-U01",
        "PP-SEARCH-U02",
        "BE-U02",
        "INT-U02"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "search_service",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Search Service",
      "tech": "Spring Boot",
      "desc": "Finds and ranks providers",
      "covers": [
        "PP-API-02",
        "BE-U02",
        "PP-SEARCH-U01",
        "PP-SEARCH-M01",
        "INT-U01",
        "INT-U02",
        "PP-SEARCH-U02"
      ],
      "instances": "2",
      "scaling": "fixed"
    },
    {
      "id": "search_cache",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Search Cache",
      "tech": "Redis",
      "desc": "Caches search result pages",
      "covers": [
        "PP-SEARCH-U01"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "elasticsearch",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Elasticsearch",
      "tech": "Elasticsearch",
      "desc": "Matches indexed terms",
      "covers": [
        "PP-SEARCH-M01",
        "PP-SEARCH-U01"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "search_vn",
      "kind": "container",
      "variant": "db",
      "external": false,
      "name": "search_vn",
      "tech": "PostgreSQL",
      "desc": "Vietnam search projection",
      "covers": [
        "PP-SEARCH-M01",
        "PP-SEARCH-U01"
      ],
      "instances": "1",
      "scaling": "fixed"
    }
  ],
  "rels": [
    {
      "from": "customer_portal",
      "to": "kafka_broker",
      "label": "Send search request",
      "tech": "Kafka: rs.search.providers.request",
      "phase": "Normal ANY",
      "covers": [
        "PP-API-02",
        "INT-U01",
        "PP-SEARCH-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "search_service",
      "label": "Deliver search request",
      "tech": "Kafka: rs.search.providers.request",
      "phase": "Normal ANY",
      "covers": [
        "PP-API-02",
        "BE-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "search_service",
      "to": "search_cache",
      "label": "Look up cached page",
      "tech": "RESP",
      "phase": "Normal ANY",
      "covers": [
        "PP-SEARCH-U01"
      ],
      "style": "sync"
    },
    {
      "from": "search_service",
      "to": "elasticsearch",
      "label": "Match terms in city",
      "tech": "HTTPS",
      "phase": "Normal ANY",
      "covers": [
        "PP-SEARCH-M01",
        "PP-SEARCH-U01"
      ],
      "style": "sync"
    },
    {
      "from": "search_service",
      "to": "search_vn",
      "label": "Filter and rank providers",
      "tech": "JDBC",
      "phase": "Normal ANY",
      "covers": [
        "PP-SEARCH-M01",
        "PP-SEARCH-U01"
      ],
      "style": "sync"
    },
    {
      "from": "search_service",
      "to": "kafka_broker",
      "label": "Publish search response",
      "tech": "Kafka: rs.search.providers.response",
      "phase": "Normal ANY",
      "covers": [
        "PP-API-02",
        "INT-U01",
        "INT-U02",
        "PP-SEARCH-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "customer_portal",
      "label": "Deliver search response",
      "tech": "Kafka: rs.search.providers.response",
      "phase": "Normal ANY",
      "covers": [
        "PP-API-02",
        "INT-U01",
        "INT-U02",
        "PP-SEARCH-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "search_service",
      "to": "elasticsearch",
      "label": "Match terms (slow)",
      "tech": "HTTPS",
      "phase": "ES slow",
      "covers": [
        "PP-SEARCH-M01",
        "PP-SEARCH-U01"
      ],
      "style": "sync"
    },
    {
      "from": "search_service",
      "to": "search_service",
      "label": "Open breaker 30 s",
      "tech": "Resilience4j (in-process)",
      "phase": "ES slow",
      "covers": [
        "PP-SEARCH-U01",
        "PP-SEARCH-M01"
      ],
      "style": "sync"
    },
    {
      "from": "search_service",
      "to": "search_vn",
      "label": "Run PostgreSQL search",
      "tech": "JDBC / PostgreSQL FTS",
      "phase": "ES slow",
      "covers": [
        "PP-SEARCH-M01",
        "PP-SEARCH-U01"
      ],
      "style": "sync"
    },
    {
      "alt": [
        {
          "cond": "trial window passes",
          "rels": [
            {
              "from": "search_service",
              "to": "elasticsearch",
              "label": "Resume ES queries",
              "tech": "HTTPS",
              "phase": "ES slow",
              "covers": [
                "PP-SEARCH-U01",
                "PP-SEARCH-M01"
              ],
              "style": "sync"
            }
          ]
        },
        {
          "cond": "opened 3 times in 10 min",
          "rels": [
            {
              "from": "search_service",
              "to": "search_vn",
              "label": "Set SLOW flag",
              "tech": "JDBC",
              "phase": "ES slow",
              "covers": [
                "PP-SEARCH-U01",
                "PP-SEARCH-M01"
              ],
              "style": "sync"
            }
          ]
        }
      ]
    },
    {
      "from": "search_service",
      "to": "elasticsearch",
      "label": "Send trial queries",
      "tech": "HTTPS",
      "phase": "Back to ES (after SLOW)",
      "covers": [
        "PP-SEARCH-U01",
        "PP-SEARCH-M01"
      ],
      "style": "sync"
    },
    {
      "from": "search_service",
      "to": "search_vn",
      "label": "Clear SLOW flag",
      "tech": "JDBC",
      "phase": "Back to ES (after SLOW)",
      "covers": [
        "PP-SEARCH-U01",
        "PP-SEARCH-M01"
      ],
      "style": "sync"
    }
  ]
}
```

### 09-5. Shared PMS Creates a Booking

```json
{
  "diagram": "09-5",
  "title": "[Sequence Diagram] Provider Portal - Shared PMS Creates a Booking",
  "slug": "sequence-pms-create",
  "date": "2026-11-30",
  "pending": [
    "PQ-42",
    "PQ-48",
    "PQ-52",
    "PQ-55"
  ],
  "elements": [
    {
      "id": "shared_pms",
      "kind": "system",
      "variant": "standard",
      "external": false,
      "name": "Shared PMS",
      "tech": "Shared by both squads",
      "desc": "Shares rooms across squads",
      "covers": [
        "PP-PMS-S02",
        "BE-U09",
        "INT-U01",
        "INT-U03"
      ]
    },
    {
      "id": "kafka_broker",
      "kind": "container",
      "variant": "queue",
      "external": false,
      "name": "Kafka Broker",
      "tech": "Kafka KRaft",
      "desc": "Routes Kafka messages",
      "covers": [
        "PP-PMS-S02",
        "BE-U09",
        "INT-U01",
        "BE-U02",
        "PP-BOOK-S01",
        "INT-U02",
        "INT-U03"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "partner_request_listener",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Partner Request Listener",
      "tech": "Spring Kafka",
      "desc": "Consumes Shared PMS requests",
      "covers": [
        "PP-PMS-S02",
        "BE-U09"
      ]
    },
    {
      "id": "partner_booking_relay_service",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Partner Booking Relay Service",
      "tech": "Spring Boot",
      "desc": "Forwards partner bookings",
      "covers": [
        "PP-PMS-S02",
        "BE-U09",
        "INT-U02",
        "BE-U02",
        "INT-U01",
        "INT-U03"
      ]
    },
    {
      "id": "booking_reply_listener",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Booking Reply Listener",
      "tech": "Spring Kafka",
      "desc": "Consumes internal booking replies",
      "covers": [
        "PP-PMS-S02",
        "INT-U02"
      ]
    },
    {
      "id": "pms_integration",
      "kind": "container",
      "variant": "db",
      "external": false,
      "name": "pms_integration",
      "tech": "PostgreSQL",
      "desc": "Stores PMS state",
      "covers": [
        "PP-PMS-S02",
        "INT-U02"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "booking_service",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Booking Service",
      "tech": "Spring Boot",
      "desc": "Records room reservations",
      "covers": [
        "PP-BOOK-S01",
        "PP-PMS-S02",
        "BE-U02",
        "INT-U02"
      ],
      "instances": "2",
      "scaling": "fixed"
    }
  ],
  "rels": [
    {
      "from": "shared_pms",
      "to": "kafka_broker",
      "label": "Send create request",
      "tech": "Kafka: pms.reservation.create.request",
      "phase": "Receive and forward",
      "covers": [
        "PP-PMS-S02",
        "BE-U09",
        "INT-U01"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "partner_request_listener",
      "label": "Deliver create request",
      "tech": "Kafka: pms.reservation.create.request",
      "phase": "Receive and forward",
      "covers": [
        "PP-PMS-S02",
        "BE-U09"
      ],
      "style": "kafka"
    },
    {
      "from": "partner_request_listener",
      "to": "partner_booking_relay_service",
      "label": "Forward create",
      "tech": "in-process",
      "phase": "Receive and forward",
      "covers": [
        "PP-PMS-S02",
        "BE-U09"
      ],
      "style": "sync"
    },
    {
      "from": "partner_booking_relay_service",
      "to": "pms_integration",
      "label": "Look up, check, save received",
      "tech": "JDBC",
      "phase": "Receive and forward",
      "covers": [
        "PP-PMS-S02",
        "INT-U02"
      ],
      "style": "sync"
    },
    {
      "from": "partner_booking_relay_service",
      "to": "kafka_broker",
      "label": "Send booking request",
      "tech": "Kafka: pp.pms.booking-create.request",
      "phase": "Receive and forward",
      "covers": [
        "PP-PMS-S02",
        "BE-U02",
        "INT-U01"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "booking_service",
      "label": "Deliver booking request",
      "tech": "Kafka: pp.pms.booking-create.request",
      "phase": "Receive and forward",
      "covers": [
        "PP-BOOK-S01",
        "PP-PMS-S02",
        "BE-U02"
      ],
      "style": "kafka"
    },
    {
      "alt": [
        {
          "cond": "reply within budget",
          "rels": [
            {
              "from": "booking_service",
              "to": "kafka_broker",
              "label": "Reply booking created",
              "tech": "Kafka: pp.pms.booking-create.response",
              "phase": "Booking result",
              "covers": [
                "PP-BOOK-S01",
                "PP-PMS-S02",
                "INT-U02"
              ],
              "style": "kafka"
            },
            {
              "from": "kafka_broker",
              "to": "booking_reply_listener",
              "label": "Deliver booking reply",
              "tech": "Kafka: pp.pms.booking-create.response",
              "phase": "Booking result",
              "covers": [
                "PP-PMS-S02",
                "INT-U02"
              ],
              "style": "kafka"
            },
            {
              "from": "booking_reply_listener",
              "to": "partner_booking_relay_service",
              "label": "Complete forward",
              "tech": "in-process",
              "phase": "Booking result",
              "covers": [
                "PP-PMS-S02",
                "INT-U02"
              ],
              "style": "sync"
            },
            {
              "from": "partner_booking_relay_service",
              "to": "pms_integration",
              "label": "Save forwarded",
              "tech": "JDBC",
              "phase": "Booking result",
              "covers": [
                "PP-PMS-S02",
                "INT-U02"
              ],
              "style": "sync"
            },
            {
              "from": "partner_booking_relay_service",
              "to": "kafka_broker",
              "label": "Reply to PMS",
              "tech": "Kafka: pms.reservation.create.response",
              "phase": "Booking result",
              "covers": [
                "PP-PMS-S02",
                "BE-U09",
                "INT-U02"
              ],
              "style": "kafka"
            },
            {
              "from": "kafka_broker",
              "to": "shared_pms",
              "label": "Deliver create reply",
              "tech": "Kafka: pms.reservation.create.response",
              "phase": "Booking result",
              "covers": [
                "PP-PMS-S02",
                "BE-U09",
                "INT-U01"
              ],
              "style": "kafka"
            }
          ]
        },
        {
          "cond": "budget spent",
          "rels": [
            {
              "from": "partner_booking_relay_service",
              "to": "kafka_broker",
              "label": "Reply retryable error",
              "tech": "Kafka: pms.reservation.create.response",
              "phase": "Booking result",
              "covers": [
                "PP-PMS-S02",
                "BE-U09",
                "INT-U03"
              ],
              "style": "kafka"
            },
            {
              "from": "kafka_broker",
              "to": "shared_pms",
              "label": "Deliver retryable error",
              "tech": "Kafka: pms.reservation.create.response",
              "phase": "Booking result",
              "covers": [
                "PP-PMS-S02",
                "BE-U09",
                "INT-U03"
              ],
              "style": "kafka"
            }
          ]
        }
      ]
    }
  ]
}
```

### 09-6. Publish Rooms to Shared PMS

```json
{
  "diagram": "09-6",
  "title": "[Sequence Diagram] Provider Portal - Publish Rooms to Shared PMS",
  "slug": "sequence-pms-publish",
  "date": "2026-11-30",
  "pending": [
    "PQ-42",
    "PQ-48",
    "PQ-52"
  ],
  "elements": [
    {
      "id": "catalogue_service",
      "kind": "container",
      "variant": "standard",
      "external": false,
      "name": "Catalogue Service",
      "tech": "Spring Boot",
      "desc": "Publishes listing changes",
      "covers": [
        "PP-PMS-S02",
        "BE-U02"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "kafka_broker",
      "kind": "container",
      "variant": "queue",
      "external": false,
      "name": "Kafka Broker",
      "tech": "Kafka KRaft",
      "desc": "Routes Kafka messages",
      "covers": [
        "PP-PMS-S02",
        "BE-U02",
        "BE-U09",
        "INT-U01",
        "INT-U02"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "listing_event_listener",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Listing Event Listener",
      "tech": "Spring Kafka",
      "desc": "Reads listing source changes",
      "covers": [
        "PP-PMS-S02",
        "BE-U02"
      ]
    },
    {
      "id": "publication_service",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Publication Service",
      "tech": "Spring Boot",
      "desc": "Manages room publication state",
      "covers": [
        "PP-PMS-S02",
        "INT-U02",
        "INT-U03"
      ]
    },
    {
      "id": "outbox_relay",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Outbox Relay",
      "tech": "Spring Kafka",
      "desc": "Publishes outbox messages",
      "covers": [
        "PP-PMS-S02",
        "INT-U02",
        "BE-U09",
        "INT-U01"
      ]
    },
    {
      "id": "pms_integration",
      "kind": "container",
      "variant": "db",
      "external": false,
      "name": "pms_integration",
      "tech": "PostgreSQL",
      "desc": "Stores PMS state",
      "covers": [
        "PP-PMS-S02",
        "INT-U02",
        "INT-U03"
      ],
      "instances": "1",
      "scaling": "fixed"
    },
    {
      "id": "partner_event_listener",
      "kind": "component",
      "variant": "standard",
      "external": false,
      "name": "Partner Event Listener",
      "tech": "Spring Kafka",
      "desc": "Reads Shared PMS results",
      "covers": [
        "PP-PMS-S02",
        "BE-U09",
        "INT-U02"
      ]
    },
    {
      "id": "shared_pms",
      "kind": "system",
      "variant": "standard",
      "external": false,
      "name": "Shared PMS",
      "tech": "Shared by both squads",
      "desc": "Shares rooms across squads",
      "covers": [
        "PP-PMS-S02",
        "BE-U09",
        "INT-U02"
      ]
    }
  ],
  "rels": [
    {
      "from": "catalogue_service",
      "to": "kafka_broker",
      "label": "Publish listing change",
      "tech": "Kafka: pp.catalogue.listing-changed",
      "phase": "Listing change",
      "covers": [
        "PP-PMS-S02",
        "BE-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "listing_event_listener",
      "label": "Deliver listing change",
      "tech": "Kafka: pp.catalogue.listing-changed",
      "phase": "Listing change",
      "covers": [
        "PP-PMS-S02",
        "BE-U02"
      ],
      "style": "kafka"
    },
    {
      "from": "listing_event_listener",
      "to": "publication_service",
      "label": "Handle listing change",
      "tech": "in-process",
      "phase": "Listing change",
      "covers": [
        "PP-PMS-S02"
      ],
      "style": "sync"
    },
    {
      "from": "publication_service",
      "to": "pms_integration",
      "label": "Check plan, save pending",
      "tech": "JDBC",
      "phase": "Listing change",
      "covers": [
        "PP-PMS-S02"
      ],
      "style": "sync"
    },
    {
      "from": "outbox_relay",
      "to": "pms_integration",
      "label": "Read outbox",
      "tech": "JDBC",
      "phase": "Listing change",
      "covers": [
        "PP-PMS-S02",
        "INT-U02"
      ],
      "style": "sync"
    },
    {
      "from": "outbox_relay",
      "to": "kafka_broker",
      "label": "Publish listing request",
      "tech": "Kafka: pms.listing.publish.request",
      "phase": "Listing change",
      "covers": [
        "PP-PMS-S02",
        "BE-U09",
        "INT-U01"
      ],
      "style": "kafka"
    },
    {
      "from": "kafka_broker",
      "to": "shared_pms",
      "label": "Deliver listing request",
      "tech": "Kafka: pms.listing.publish.request",
      "phase": "Listing change",
      "covers": [
        "PP-PMS-S02",
        "BE-U09"
      ],
      "style": "kafka"
    },
    {
      "alt": [
        {
          "cond": "PMS accepts",
          "rels": [
            {
              "from": "shared_pms",
              "to": "kafka_broker",
              "label": "Return publish result",
              "tech": "Kafka: pms.listing.publish.response",
              "phase": "Publish result",
              "covers": [
                "PP-PMS-S02",
                "BE-U09",
                "INT-U02"
              ],
              "style": "kafka"
            },
            {
              "from": "kafka_broker",
              "to": "partner_event_listener",
              "label": "Deliver publish result",
              "tech": "Kafka: pms.listing.publish.response",
              "phase": "Publish result",
              "covers": [
                "PP-PMS-S02",
                "BE-U09",
                "INT-U02"
              ],
              "style": "kafka"
            },
            {
              "from": "partner_event_listener",
              "to": "publication_service",
              "label": "Apply result",
              "tech": "in-process",
              "phase": "Publish result",
              "covers": [
                "PP-PMS-S02",
                "INT-U02"
              ],
              "style": "sync"
            },
            {
              "from": "publication_service",
              "to": "pms_integration",
              "label": "Save published",
              "tech": "JDBC",
              "phase": "Publish result",
              "covers": [
                "PP-PMS-S02"
              ],
              "style": "sync"
            }
          ]
        },
        {
          "cond": "rejected or no reply",
          "rels": [
            {
              "from": "publication_service",
              "to": "pms_integration",
              "label": "Mark failed for retry",
              "tech": "JDBC",
              "phase": "Publish result",
              "covers": [
                "PP-PMS-S02",
                "INT-U03"
              ],
              "style": "sync"
            }
          ]
        }
      ]
    }
  ]
}
```

## 9. Thảo luận thiết kế

### 1. Chuyển dữ liệu lên cloud

D05 và D08 đặt PostgreSQL, Redis và Elasticsearch của PP ở Máy 6 theo PQ-44/PQ-119. Web App chạy trên Máy 3 và access JWE ở bộ nhớ trình duyệt theo E2. S4 dùng Elasticsearch như chỉ mục dẫn xuất từ PostgreSQL. Khi dựng lại chỉ mục, Search đọc B1 theo D05 §7.6. D15 theo dõi độ trễ, egress và nơi lưu dữ liệu giữa các máy và hệ thống ngoài, dựa trên topology D08.

### 2. Chiến lược triển khai

D08 chia runtime nghiệp vụ lên Máy 1–2, Gateway, Discovery và Kafka lên Máy 4. Shared PMS là hệ thống đối tác ở Máy 5 trong phương án triển khai. S3 cho thấy tác động khi một tiến trình Booking dừng qua hai cửa vào. Phân môi trường, CI/CD, cách phát hành, rollback và hạ tầng dưới dạng mã thuộc D15 và PLAN-M2-01.

### 3. Khả năng chịu lỗi (Kafka, circuit breaker, rate limiting, replication)

S1, S3, S4, S5 và S6 dùng Kafka để xử lý bất đồng bộ. D06 đề xuất topic, partition, group, offset sau ACK, DLT và khóa idempotency. S2/S3 minh họa breaker theo instance và giới hạn retry của Gateway (✅ PQ-61). S4 minh họa breaker ES/B1 (PQ-62). S1 dùng khóa idempotency với PayPal và breaker đề xuất R13a. S5/S6 có ngân sách và backoff đề xuất. D07 định vị rate limit ở Gateway và quota ở Kafka (✅ PQ-61, CP K75). Replica tiến trình Booking chia sẻ DB trên Máy 6 theo PQ-44.

### 4. Giám sát (observability)

D07 nối log REST bằng `X-Request-Id`. D06 dùng `correlationId` và business key cho Kafka, theo dõi consumer lag, độ tuổi outbox, DLT và hết lượt retry.

Công cụ giám sát là Cloud Monitoring, Cloud Logging và Ops Agent (✅ [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]]):

- **Số đo và dashboard.** Service xuất số đo ứng dụng qua OpenTelemetry; Ops Agent trên Máy 1, 2 và 6 gửi vào Cloud Monitoring. Dashboard cần thể hiện thời gian failover của S3, độ trễ ES/B1 và độ trễ chỉ mục của S4.
- **Cảnh báo và SLO.** SLO **đề xuất**, chưa đo ([[technical-documents/c4/01-context-provider-portal#5.4. Observability|C4 Context §5.4]]): 99% lượt search trả lời trong 2 s (S4); giao kết quả booking cho CP trong 30 s và không mất message `rs.booking.outcome` (S1, S3), lấy tuổi outbox làm tín hiệu sớm. DLT của Booking/PMS cảnh báo theo log, outbox cảnh báo theo tuổi bản ghi chưa publish lâu nhất. Ngưỡng đo ở GĐ2. Quyết định ES → B1 do Search Service tự đưa ra từ số đo tại chỗ, không chờ cảnh báo.
- **Tra log.** Trong Cloud Logging, lọc theo `X-Request-Id` cho HTTP và `correlationId` cho Kafka.
- **Giới hạn trace.** M2 lần theo sáu luồng bằng log tương quan, chưa có distributed tracing.

### 5. Multi-tenancy

D08 giữ ranh giới dữ liệu theo service và shard quốc gia. Các nhà cung cấp dùng chung service và kho dữ liệu của PP theo D08. Account phát danh tính trong S2. Trong S1, Booking kiểm quyền sở hữu theo `providerId` trước khi cho duyệt. S5 kiểm quyền chia sẻ theo gói ở PMS Integration trước khi chuyển booking tới Booking. Sơ đồ dùng ranh giới quyền sở hữu hiện có của D07/D08, với chi tiết trong mục Multi-tenancy của D08.

### 6. Bảo mật (security service)

Account Service xác thực và phát JWE. Gateway kiểm JWE và trạng thái thu hồi. S2 thể hiện nơi giữ token (E2) và đường fail-closed (E1). Kiểm lại ở Security Filter và thu hồi theo family đã duyệt (PQ-61). D06 đề xuất principal riêng theo service và SASL/SCRAM qua TLS. D15 xác nhận nơi giữ secret, mã hóa dữ liệu lưu trữ và TLS nội bộ theo D08.

### 7. Số instance và auto-scaling

D08 ghi Provider Web App, Gateway, Kafka, Catalogue và PMS Integration mỗi loại một instance, Account, Search và Booking mỗi loại hai instance, mỗi Redis/PostgreSQL/Elasticsearch một instance. S2/S3 tách instance khi việc chuyển đích cần nhìn thấy. Các lifeline cấp service còn lại đại diện service logic, với số instance gốc trong JSON. Ngưỡng auto-scaling thuộc D15.

## 10. Checklist C4

| Check | Áp dụng ở D14 |
|---|---|
| Sequence · N1 | Sáu file, mỗi file theo một luồng phẳng. S1 là luồng chính. S1 → S6 lần lượt có 14, 14, 12, 14, 14, 12 message. |
| U1 · N3 | ID theo nguồn D08/D10/D11. Bốn ID mang hậu tố `_1` hoặc `_2` lần theo instance của `account_service` hoặc `booking_service`. Account và Search dùng mức container. |
| U2 | Bảng theo số và `covers` trong JSON nối message về requirement. Lifeline kế thừa các ID từ những message nó tham gia. |
| U3 | Nhãn ngắn mở đầu bằng động từ. Kênh hoặc topic nằm trong bảng message. Nét đứt cho Kafka và reply, nét liền cho lời gọi đồng bộ và xử lý nội bộ. |
| U4 · N9 | Mọi lifeline container hoặc component có công nghệ. `external: false` cho cấu trúc Sequence. Head CP, Shared PMS và PayPal giữ nhãn `[External System: …]` để chỉ đúng vai trò. |
| U5 · MI | JSON giữ số instance D08 cho container. Search Service ở S4 và Booking Service ở S5 có hai ô đầu xếp chồng và tên kèm `x 2` trên cùng một lifeline. Mỗi lifeline riêng ở S2/S3 biểu thị một instance. |
| U6 | Mọi lifeline đều tham gia message. Chủ sở hữu DB theo D08. S2–S6 liên thông. S1 có ngoại lệ U6: phase check-in dùng self-message ở Escrow Service nên cặp Escrow Service và PayPal tách về hình học. Bước 13 giải thích luồng kích hoạt từ Booking Scheduler hoặc Reservation Service. |
| U7 · N2 | Cột cố định và mũi tên chạy theo thứ tự dọc. Checker đo đầu và cuối mũi tên cách tâm lifeline tối đa 2 px, kể cả self-message. Excalidraw biểu diễn lifeline bằng line, nên D14 dùng kiểm tra hình học thay cho binding. |
| L1/L2 | L1 và L2 được kiểm ở view nguồn. D10/D11 kiểm các tầng, D08 giữ Discovery Service. Sequence chọn các bên tham gia theo từng luồng. |
| N6 · S1 | Theo D10, duyệt giữ escrow `HELD`. Gọi PayPal từ phase check-in, hoặc ngay khi duyệt vào/sau ngày check-in. |
| N7 · S5 | Chặng nội bộ dùng `pp.pms.booking-create.request` theo D10 và Kafka catalog. |
| N4 · S4 | Kafka chỉ vẽ vòng request/response đầu. Các phase sau thể hiện breaker, B1 và quay lại ES trong Search Service. |
| Định dạng Obsidian | Sáu tệp dùng JSON thường, xuống dòng LF và ID 8 ký tự nhất quán giữa `Text Elements` và scene. Checker đối chiếu từng nhãn. |

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|Walkthrough D14]] · [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale|Rationale 10]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]]
- [[technical-documents/c4/02-container-provider-portal|D08 Provider Portal]] · [[technical-documents/c4/04-component-booking-service|D10 Booking Service]] · [[technical-documents/c4/05-component-pms-integration-service|D11 PMS Integration Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Quyết định đã chốt]] · [[technical-documents/external-systems/01-pp-kafka-message-catalog|PP Kafka Catalog]] · [[c4-rules/00-index|C4 Rules]]
