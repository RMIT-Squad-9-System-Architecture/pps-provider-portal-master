---
id: PLAN-M1-02
design: D11
tags: [planning, milestone-1, design-walkthrough, c4, component, pms, pps]
aliases: [D11 Walkthrough, PMS Integration Component Walkthrough]
status: proposed
created: 2026-11-26
---
# 🔌 D11 - Walkthrough PMS Integration Service

> [!abstract] Tóm tắt
> D11 phóng to **PMS Integration Service** thành component diagram theo bốn tầng L1: hàng điểm vào (Security Filter, PMS Subscription Controller, bốn Kafka listener, PMS Scheduler), ba Service, năm Domain Model, một Repository và hai component hạ tầng (Outbox Relay, PayPal Client). Note này đi qua chín mục: mua gói, publish phòng, ba luồng quote/create/cancel từ PMS, rating đối tác, hết hạn gói, khi hỏng và độ phủ requirement. Sơ đồ, element và spec ở [[technical-documents/c4/05-component-pms-integration-service|C4 L3 - PMS Integration Service]]. Giao thức với Shared PMS là **PP đề xuất**, chờ CP và Squad 10 (PQ-42).

> [!info] Đổi vai trò 2026-12-02
> Từ 2026-12-02 D11 là thiết kế tham chiếu, không còn nộp làm backend component diagram thứ hai của ARCH-D02: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/00-index|D20]] (Catalogue) thay theo Forum D07 và D10 (người dùng duyệt). Thiết kế D11 vẫn đúng và vẫn là đầu vào của D14.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index|D11 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking Service]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index|D14 Feature Flow Traces]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 0 | [[#0. Đầu vào và quyết định]] |
| 1 | [[#1. Mua gói PMS qua PayPal]] |
| 2 | [[#2. Publish, cập nhật và gỡ phòng]] |
| 3 | [[#3. Quote từ PMS]] |
| 4 | [[#4. Create từ PMS]] |
| 5 | [[#5. Cancel từ PMS và outcome]] |
| 6 | [[#6. Rating đối tác]] |
| 7 | [[#7. Hết hạn gói]] |
| 8 | [[#8. Khi từng thành phần hỏng]] |
| 9 | [[#9. Độ phủ requirement và thay đổi truy vết]] |

## 0. Đầu vào và quyết định

| Đầu vào | Dùng cho | Trạng thái |
|---|---|---|
| PQ-15, PQ-35 | D11 là component của PMS Integration; D14 chỉ vẽ luồng | ✅ |
| Forum D02 §1b | PP phải publish phòng lên PMS | ✅ Requirement |
| PQ-13, PQ-43 | Booking từ squad đối tác là `OWNER_COLLECTED` (contract PMS phần 4 (bản 18/12), thay `PARTNER_COLLECTED`), không escrow | ✅ |
| D06 Q2 | Ba cặp request/response nội bộ quote, booking-create, booking-cancel | ✅ |
| PM1 → PM13 ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|PMS rationale]]) | Topic, thời gian chờ, dữ liệu, rating, gói, hết hạn | 🟡 PP chốt đề xuất, chờ CP + Squad 10 (PQ-42) |
| SM-14 → SM-17 ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-14 PMS subscription\|HO-M1-03]]) | Trạng thái gói, thanh toán, publication, booking chuyển tới | 📝 Đề xuất D04 |
| D05, D06, D07 | Kho dữ liệu, giao thức Kafka, edge | ✅ kho (PQ-44, PQ-119), edge PQ-61, PQ-48, PQ-52 |
| D10 §5 | Phía Booking của ba cặp `pp.pms.*` | 🟡 Vào `main` qua PR #88, chờ review |
| D18 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|contract PP]], D18-1 → D18-13) | Trường dữ liệu và luật của luồng với Shared PMS | ✅ Team 17 chốt · ⏳ Squad 10 |

Quyết định của Tran Nhat Minh ngày 2026-11-26 (spec deep interview, plan consensus v3, [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|rationale 12]]):

| # | Quyết định |
|---|---|
| Q1 | 17 component theo L1 (18 từ D11-10, 2026-11-30); request chờ và correlation nằm trong Partner Booking Relay Service |
| Q2 | Sáu element ngoài ranh giới. Luồng với Booking và Catalogue đi qua box Kafka Broker. Tên service và kênh giao tiếp nằm ở đặc tả §3 và §4. |
| Q3 | Walkthrough chín mục này |
| Q4 | Sơ đồ dùng mũi tên nét liền và nhãn động từ ngắn. Đặc tả §3 ghi kênh giao tiếp, §4 ghi các họ và tên topic, gồm `pms.listing.*`, `pms.reservation.*` và `pms.rating.snapshot`. |

## 1. Mua gói PMS qua PayPal

**Component tham gia:** API Gateway → Security Filter → PMS Subscription Controller → Subscription Service → PMS Subscription, PMS Integration Repository; Subscription Service → PayPal Client → PayPal Sandbox; Subscription Service → Publication Service.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Provider bấm mua gói. Security Filter kiểm lại JWE và role; Controller gọi Subscription Service | ✅ D07 E3 (PQ-61) |
| 2 | Subscription Service kiểm provider được mua: không có gói `PENDING_PAYMENT` (đã có thì không tạo gói mới, đi SM-14 T1b, xem "Hủy và lỗi"); và chưa có gói `ACTIVE`, hoặc gói đang hiệu lực còn 30 ngày hoặc ít hơn và chưa có gói nối tiếp. Đạt thì tạo `pms_subscription` `PENDING_PAYMENT` với 200.00 USD (SM-14 T1) | ✅ PP-PMS-S01 · ✅ D18-3, D18-16 · 📝 SM-14 |
| 3 | PayPal Client tạo order PayPal với khóa idempotency; lưu `paypal_order_id` (duy nhất) và payment `CREATED` (SM-15 T1). Frontend chuyển provider sang trang duyệt của PayPal | 📝 SM-15 · redirect vẽ ở D09 |
| 4 | Provider duyệt; frontend quay về và gọi Controller (`capture`, §1.1). Subscription Service hỏi PayPal, ghi payment `APPROVED` **trước** khi thu (SM-15 T2), capture, rồi `CAPTURED` (SM-15 T3). Provider không quay về thì job mỗi phút làm đúng bước này cho order đã duyệt còn trong 3 giờ | ✅ code S5-54 · 📝 SM-15 |
| 5 | Gói thành `ACTIVE` (SM-14 T2). Không còn gói đang hiệu lực: `valid_from` hôm nay, `valid_to` sau một năm; Subscription Service gọi Publication Service để đưa các phòng đang bật chia sẻ trong `listing_replica` vào hàng chờ publish (SM-16 T1, xem §2). Gói nối tiếp: `valid_from` là `valid_to` cũ cộng 1 ngày, `valid_to` sau đó một năm; Publication Service gửi lại mọi phòng đang chia sẻ với `subscriptionValidTo` mới và `listingVersion` cao hơn (SM-16 T3), phòng đã `WITHDRAWN` đi SM-16 T1 | ✅ D18-3 · 📝 SM-14 T2 → SM-16 T1, T3 |
| 6 | Trang PMS đọc trạng thái, ngày hết hạn, lịch sử thanh toán và `openPayment` qua `/pms` (§1.1) | ✅ PP-PMS-S01 (lưu và hiển thị) |

**Hủy và lỗi.** Provider bấm hủy trên PayPal thì không có tiền bị thu và server không đổi gì: order chờ, bấm mua lại mở lại đúng order đó (D18-16). Order chưa từng capture mà quá 3 giờ thì PMS Scheduler đưa payment về `CANCELLED` và gói về `CANCELLED` (SM-15 T4, SM-14 T3). PayPal từ chối thu ở lần capture đầu thì payment `FAILED` (SM-15 T5). Đã gọi capture mà không biết kết quả thì hệ thống **không** coi là chưa thu: payment giữ `APPROVED`, không cho mua lần hai, job hỏi lại mỗi phút; quá 3 giờ 5 phút vẫn chưa có kết quả thì báo `PAYMENT_UNCONFIRMED` và cần người kiểm (SM-15). Mỗi order một thao tác một lúc, khóa trong bộ nhớ, nên PMS Integration chạy một bản (D15). Mỗi provider chỉ có một gói `PENDING_PAYMENT` (D18-16); bấm mua lần nữa dùng lại order đang chờ; chỉ khi order đó quá 3 giờ hoặc PayPal không nhận được nữa thì đóng nó rồi mới tạo gói mới (SM-14 T1b). Khóa idempotency suy từ gói nên PayPal không tạo hai order cho cùng một lần thanh toán.

### 1.1. API cho web

Mọi route đi qua Gateway. Provider lấy từ access token, không nhận từ request.

| Route | Việc | Trả về |
|---|---|---|
| `GET /api/v1/pms/subscription` | Đọc gói | `status` (`INACTIVE`, `ACTIVE`, `EXPIRED`), `price`, `activeUntil`, `daysLeft`, `autoRenew`, `payments[]`, `purchaseAvailable`, `openPayment` |
| `POST /api/v1/pms/subscription/checkout` | Mua hoặc gia hạn | `approvalUrl`: trang PayPal, hoặc trang PMS khi PayPal đã có phê duyệt |
| `POST /api/v1/pms/subscription/capture` với `{orderId}` | Provider quay về từ PayPal; gọi lại nhiều lần không thu hai lần | Như `GET` |
| `PUT /api/v1/pms/subscription/auto-renew` với `{autoRenew}` | Lưu ý muốn gia hạn (§1.2) | Như `GET` |

`daysLeft` là số ngày sau hôm nay (UTC+7) tới `activeUntil`, `null` khi không còn hạn. `openPayment` là `NONE`, `CONFIRMING` (đang chờ kết quả, không đề nghị trả thêm) hoặc `UNCONFIRMED` (quá 3 giờ 5 phút, cần người kiểm). PayPal đưa provider về `<PP_FE_ORIGIN>/pms?paypal=return&token=<orderId>` hoặc `?paypal=cancel`. Sau `return`, web gọi `capture` tới khi có câu trả lời cuối: 3 lần cách 5 s, rồi cách 15 s, tối đa 20 lần; hết lần thì báo chưa có kết quả và ngừng hỏi.

| Mã lỗi | HTTP | Khi nào |
|---|---|---|
| `VALIDATION_FAILED` | 400 | Thân request sai |
| `UNAUTHENTICATED` | 401 | Token không phải của provider |
| `NOT_FOUND` | 404 | Order không tồn tại hoặc của provider khác |
| `INVALID_STATE` | 409 | Chưa tới lúc gia hạn (chỉ trong 30 ngày cuối, D18-3) |
| `PAYMENT_PROCESSING` | 409 | PayPal đang xử lý, hoặc chưa trả lời sau khi đã gọi capture |
| `PAYMENT_UNCONFIRMED` | 409 | Quá 3 giờ 5 phút không có kết quả cuối |
| `PAYMENT_NOT_COMPLETED` | 422 | Không thu tiền |
| `PAYMENT_UNAVAILABLE` | 503 | Không hỏi được PayPal về order chưa capture (kể cả khi PayPal từ chối câu hỏi trong 3 giờ đầu) hoặc service thiếu khóa; gọi lại được |

### 1.2. Gia hạn tự động

Công tắc tự gia hạn chỉ **lưu ý muốn** của provider (`pms_renewal_setting`, D04). PayPal Orders không thu được tiền khi provider không duyệt, nên không có thu tự động: provider vẫn bấm gia hạn trong 30 ngày cuối.

§1 bước 4, 6, phần "Hủy và lỗi", §1.1, §1.2, §7 và §8 sửa ngày 2026-12-30 theo code S5-54 (`pps-pms-integration-service` PR #9, chưa merge).

## 2. Publish, cập nhật và gỡ phòng

**Component tham gia:** Kafka Broker ⇢ Listing Event Listener → Publication Service → Shared Room Publication, Listing Source Replica, PMS Subscription, PMS Integration Repository; Outbox Relay ⇢ Kafka Broker ⇢ Shared PMS; Shared PMS ⇢ Kafka Broker ⇢ Partner Event Listener → Publication Service.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Ba nguồn dữ liệu (D18-7): Catalogue phát `pp.catalogue.listing-changed` và `pp.catalogue.branch-changed`, Account phát `pp.account.provider-changed`. PMS Integration nhận cả ba ở group `pp-pms-main`, cập nhật `listing_replica`, `branch_replica`, `provider_replica` theo `source_version` và không lưu `payee`. Listing Event Listener nhận cả ba; ba bản sao thuộc domain model Listing Source Replica (D11-10) | ✅ D18-7 · ✅ D06 §3 (PQ-52) |
| 2 | Publication Service kiểm provider có gói đang hiệu lực (`publication_plan_check`, PP-PMS-S02) và event nguồn mới hơn bản đã xử lý. Mỗi lần gửi tăng `listing_version`, nên gửi lại do gói nối tiếp không cần phòng thay đổi | ✅ D18-3 · 📝 SM-16 T1, T3 |
| 3 | Trong **một giao dịch**, ghi publication `PENDING_PUBLISH`, `listing_snapshot` ghép từ ba bản sao, chỉ gồm thông tin tĩnh công khai (PM6; trường theo contract PP §4.1), và outbox để gửi request publish. Thiếu bản sao provider hoặc branch, hoặc phòng chưa có ảnh (R16), thì chưa gửi; khi event còn thiếu tới thì đăng (SM-16 T1) | ✅ D18-7 · 📝 PM6 (PQ-42), SM-18 |
| 4 | Outbox Relay phát `pms.listing.publish.request` lên Kafka. Shared PMS trả `pms.listing.publish.response`. Partner Event Listener (group `pp-pms-partner-responses`) chuyển kết quả cho Publication Service, cập nhật `PUBLISHED` và lưu `pms_listing_id` (SM-16 T2). Chỉ phản hồi của request mới nhất được áp dụng. Dữ liệu đổi khi chưa có phản hồi thì gửi bản mới với `listing_version` cao hơn (SM-16 T3b) | 📝 D06 §7, đặc tả §4 (PQ-42) |
| 5 | Khi phòng bị archive, provider bỏ chia sẻ, branch bị archive, provider bị khóa hay xóa, hoặc gói hết hạn (§7), đưa publication sang `PENDING_WITHDRAW` và ghi outbox để gửi `pms.listing.withdraw.request` (SM-16 T4). PMS xác nhận thì ghi `WITHDRAWN` (SM-16 T5). | 📝 SM-16, PQ-42 |
| 6 | PMS từ chối hoặc không trả lời: mỗi lần chờ 10 s, backoff 2/4/8 s; hết lần thì `FAILED` và PMS Scheduler đưa về `PENDING_*` để thử lại (SM-16 T6) | 📝 D06 §4.1 |

**Nguồn dữ liệu phòng (D18-7, đóng PQ-64).** PMS Integration giữ sẵn mọi provider, mọi branch và các phòng đã bật chia sẻ, nên khi gói kích hoạt không phải đọc lại topic. Đã loại: đọc lại topic compact khi gói kích hoạt; Catalogue chép dữ liệu provider vào event phòng. Ba bảng ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|Field Guide 05]] §3.6 → §3.8.

§1 bước 5, §2 → §5, §8 và §9 sửa ngày 2026-11-30 theo D18-7 → D18-13 (Tran Dinh Hai sửa, chờ Tran Nhat Minh review). Hình C4 05 cập nhật cùng ngày (D11-10).

## 3. Quote từ PMS

**Component tham gia:** Shared PMS ⇢ Kafka Broker ⇢ Partner Request Listener → Partner Booking Relay Service → PMS Subscription, Shared Room Publication; Partner Booking Relay Service ⇢ Kafka Broker ⇢ (Booking) ⇢ Kafka Broker ⇢ Booking Reply Listener → Partner Booking Relay Service ⇢ Kafka Broker ⇢ Shared PMS.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Shared PMS gửi `pms.reservation.quote.request`; Partner Request Listener nhận ở group `pp-pms-partner-requests` | 📝 PM4, D06 §7 (PQ-42) |
| 2 | Relay Service kiểm phòng đã `PUBLISHED` và gói còn hạn (`relay_publication_check`, `relay_plan_check`); sai thì trả lỗi ngay | 📝 SM-17 T5, PM10 |
| 3 | Ghi request chờ (correlation, attempt, deadline) rồi **gửi thẳng** `pp.pms.quote.request` cho Booking; Booking nghe ở `pp-booking-requests` | ✅ D06 §4.2 (PQ-52) · ✅ D06 Q2 |
| 4 | Booking đọc giá và tồn kho theo shard, **lưu báo giá** vào `booking_quote` với `source = PMS_PARTNER` (hạn 15 phút) rồi trả `pp.pms.quote.response`; Booking Reply Listener (`pp-pms-responses`) chuyển cho Relay Service. Request chỉ có phòng, ngày và số phòng | ✅ D18-8 · D10 §5 |
| 5 | Relay Service trả `pms.reservation.quote.response` cho PMS, giữ nguyên `correlationId` của chặng ngoài | 📝 PM4 |

**Ngân sách thời gian.** Phía PMS chờ 3 s mỗi lần và gửi lại một lần sau 1 s, tổng 7 s, để kịp mốc 10 s của CP (PM5). Chặng nội bộ tới Booking chờ tối đa 2 s mỗi lần trong deadline còn lại, chừa 1 s cho queue, route, commit và trả lời (📝 D06 §4.1). Hết ngân sách thì trả `BOOKING_UNAVAILABLE` (`retryable` true) nếu còn đường trả. Snapshot listing ở PMS không quyết định còn phòng; Booking mới quyết định.

## 4. Create từ PMS

**Component tham gia:** như §3, cộng Forwarded Booking và PMS Integration Repository.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Shared PMS gửi `pms.reservation.create.request` có định danh booking của PMS | 📝 D06 §7 (PQ-42) |
| 2 | Relay Service **tra `pms_booking_id` trước** khi chuyển tiếp: đã có thì trả lại kết quả đã lưu với `correlationId` hiện tại, không tạo lần hai | 📝 khóa chính ERD 05 (Draft) · 📝 D06 §4.6 |
| 3 | Kiểm phòng `PUBLISHED`, provider có gói đang hiệu lực (SM-14) (SM-17 T1, PM10). Create mới đã qua `deadlineAt` thì không kiểm tiếp: ghi dòng khóa đã đóng rồi trả `BOOKING_NOT_FOUND` (SM-17 T1c, D18-14); khóa đã đóng thì cũng trả `BOOKING_NOT_FOUND` (§5). Phòng hoặc gói sai thì `REJECTED` và trả lỗi (SM-17 T1b) | 📝 SM-17 · 📝 PQ-55 · ✅ D18-14 |
| 4 | Ghi `pms_forwarded_booking` `RECEIVED` với `guest_snapshot` gồm bốn trường khách (PM7), cùng request chờ, rồi gửi `pp.pms.booking-create.request` mang ngày, số phòng, số khách, thông tin khách và `payment` có `capturedAt`. Mã squad đối tác ở lại `partner_squad_code`. Booking dùng `bookingId = UUIDv5(pmsBookingId)` nên gửi lại cùng khóa an toàn | ✅ D18-8 · 📝 PM7 · ✅ D05 §5.3 (PQ-48) |
| 5 | Booking dùng **giá đã lưu** của `quoteId`, kiểm phòng, ngày, số phòng, số khách; tự hỏi PayPal xem khách đã trả đúng tiền, đúng hạn chưa; kiểm lại tồn kho rồi giữ phòng một lần, tạo booking `OWNER_COLLECTED` có `quote_id`, **không** tạo escrow; trả `pp.pms.booking-create.response`. Mã lỗi ở catalog Kafka §6 | ✅ PQ-13, PQ-43, D18-8 · D10 §5 |
| 6 | Booking Reply Listener chuyển kết quả: `FORWARDED`, lưu `booking_id` (SM-17 T2), hoặc `REJECTED` (SM-17 T2b). Relay Service trả PMS **sau khi commit**; không chờ lễ tân duyệt | 📝 D06 §4.6 |

Squad đối tác tự thu tiền khách của họ; PP chỉ ghi nhận booking và số tiền theo báo giá (`total_amount`, `currency`, PQ-43). Chiều ngược lại, khách CP đặt phòng Squad 10, do CP quyết định (PQ-41), không thuộc D11.

## 5. Cancel từ PMS và outcome

**Component tham gia:** Partner Request Listener → Partner Booking Relay Service → Forwarded Booking; Booking Reply Listener → Partner Booking Relay Service; Outbox Relay ⇢ Kafka Broker ⇢ Shared PMS.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Shared PMS gửi `pms.reservation.cancel.request`; Relay Service tra booking đã nhận theo định danh PMS và gửi `pp.pms.booking-cancel.request` có `cancelledBy`, `reason`. Booking kiểm mapping PMS–PP và quyền sở hữu, hủy theo SM-08 T8, xử lý lặp lại an toàn: booking đã hủy trả kết quả đã lưu (SM-17 T6c, SM-08 T5), khóa không có booking trả `BOOKING_NOT_FOUND` (SM-17 T8b). Đã qua `checkOut` theo giờ branch thì trả `BOOKING_ENDED` (SM-08 T9) | ✅ D18-9 · 📝 D06 §7 · D10 §5 |
| 2 | Booking đã nhận vẫn hủy được sau khi gói hết hạn (PM11) | 📝 PM11 |
| 3 | Lễ tân duyệt hoặc hủy trên PP; Booking phát `pp.booking.status-changed` (có `cancelledBy`, `reason`) (không gửi `rs.booking.outcome`, không gọi PayPal). Booking Reply Listener (`pp-pms-status`) chuyển cho Relay Service: `CONFIRMED` (SM-17 T3) hoặc `CANCELLED` (SM-17 T4) | D10 §5 · 📝 SM-17 |
| 4 | Relay Service ghi outbox `pms.reservation.outcome`; Outbox Relay phát cho PMS | 📝 SM-18 |
| 5 | Event trạng thái đến **trước** khi có liên kết `booking_id` (create response chưa xử lý xong) thì vào `parked_event`, xử lý lại khi liên kết được ghi | ✅ D06 §5.2 (PQ-52) |

**Chưa biết kết quả (PQ-55).** Booking có thể đã commit ở PP mà phản hồi không về tới PMS. Squad 9 đã thống nhất cách xử lý: CP đồng ý ngày 2026-11-28 ([CP K81 → K85](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/blob/main/design-rationales/01-decisions-log.md)), phía PP ghi ở D18 ([PR #100](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/100), vào `main` 2026-11-29). Squad 10 chưa xác nhận, nên đây vẫn là **đề xuất**. Hết giờ chờ **không** có nghĩa là hủy; không ai tự nhả phòng hay tự hoàn tiền.

Vòng đối soát với chủ phòng do module Booking Relay **trong PMS** chạy, không phải Partner Booking Relay Service của PP. Khi PP là chủ phòng:

| Tình huống | PP xử lý | Nguồn |
|---|---|---|
| PMS chưa có kết quả create | Booking Relay gửi lại cùng `pmsBookingId` mỗi phút trong 30 phút, sau đó khoảng 10 phút một lần. PP trả kết quả đã lưu, không tạo lần hai | 📝 PQ-55 (K82, K83) |
| Create tới khi đã qua `deadlineAt` | Không tạo booking (dung sai lệch đồng hồ 5 s, D18-17; trước là 2 s). Khóa chưa có dòng thì lưu dòng khóa đã đóng trước khi trả lời (SM-17 T1c). Khóa đã có kết quả thì vẫn trả kết quả đó | 📝 PQ-55 (K85) · ✅ D18-14 |
| Hỏi lại khóa chưa từng tạo | Trả `BOOKING_NOT_FOUND`. Đã trả sau `deadlineAt` thì không bao giờ tạo booking cho khóa đó | 📝 PQ-55 (K83); tên mã lỗi theo D18 |
| Cancel tới khi chưa có booking | Ghi khóa là đã hủy (`CANCELLED`, `booking_id` `NULL`), trả `BOOKING_NOT_FOUND`; create đến muộn không tạo gì | 📝 PQ-55 (K84); SM-17 T8 đề xuất ở D18 |
| Cancel tới khi create đang chạy | Trả `BOOKING_IN_PROGRESS` (`retryable` true), không đổi gì; PMS gửi lại sau | 📝 D18-1; SM-17 T6b đề xuất ở D18 |

Chặng nội bộ PMS Integration → Booking giữ nguyên: request `pp.pms.*` chưa có phản hồi thì PMS Scheduler cho Relay Service gửi lại cùng khóa, outcome vẫn đi qua outbox (✅ D06 §4.6, §4.7, PQ-52).

**Việc của module Booking Relay trên Shared PMS** không nằm trong service này: xóa thông tin khách khi có kết quả cuối (D18-11), bản ghi thanh toán giữa hai squad (D18-12), kết thúc mỗi lượt tạo bằng một `CREATE_RESOLVED` (D18-13) và lưu outcome đã gửi để gửi lại khi bên đặt cần (D18-15). Quy tắc ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft|contract PP]] §2, §5.5, §8.

## 6. Rating đối tác

**Component tham gia:** Shared PMS ⇢ Kafka Broker ⇢ Partner Event Listener → Publication Service → Partner Rating Snapshot; PMS Subscription Controller → Publication Service.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Shared PMS gửi `pms.rating.snapshot` (tóm tắt rating mà khách squad đối tác viết cho provider có phòng chia sẻ), key `providerId`; Partner Event Listener nhận ở group `pp-pms-partner-events` | 📝 PM8, D06 §7 (PQ-42) · ✅ D18-2 |
| 2 | Publication Service ghi `partner_rating_snapshot` (`overall_average`, `review_count`, `as_of`): một dòng cho mỗi `provider_id` và `partner_squad_code`, giữ bản có `as_of` mới nhất | ✅ D18-2 · 📝 ERD 05 §3.5 (v0.2.1) |
| 3 | Lễ tân xem rating đối tác trên trang PMS qua `/pms` | 📝 SM-14 (trang hồ sơ) |

Chiều ngược lại, rating và review mà khách CP viết cho phòng PP thì **CP trả lời PMS trực tiếp**; PP không chuyển tiếp (PM8, chờ CP đồng ý ở PQ-42).

**Khóa của rating snapshot (D18-2, Tran Dinh Hai 2026-11-28; đóng PQ-65).** Rating tính theo provider, khớp key `providerId` ở D06 §7. SRS và contract Squad 9 coi review là của cả provider, "Room" chỉ là một tiêu chí chấm điểm, nên không có rating riêng của một phòng. ERD 05 đã theo cách này từ v0.2.1 ([PR #102](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/102)). Sơ đồ C4 giữ nguyên mô tả "Partner rating summary received from PMS". Giao thức ngoài vẫn chờ Squad 10 (PQ-42).

## 7. Hết hạn gói

**Component tham gia:** PMS Scheduler → Subscription Service → PMS Subscription; Subscription Service → Publication Service; mọi Service kiểm gói qua PMS Subscription.

| Bước | Việc | Nguồn |
|---|---|---|
| 1 | Job mỗi phút: gói `ACTIVE` có `valid_to` đã qua thành `EXPIRED` (SM-14 T4) | 📝 PM10 |
| 2 | Không chờ job: mọi thao tác liên nền tảng tự kiểm provider có gói đang hiệu lực (hôm nay nằm trong `valid_from` → `valid_to`) (`publication_plan_check`, `relay_plan_check`) | 📝 PM10, PP-PMS-S02 |
| 3 | Provider **không** có gói nối tiếp đã trả tiền: Subscription Service gọi Publication Service gỡ mọi phòng của provider trong cùng lần chạy (SM-16 T4). Có gói nối tiếp: giữ phòng | ✅ D18-3 · 📝 SM-16 |
| 4 | Không có gói nối tiếp: chặn booking **mới** (SM-17 T1b). Có gói nối tiếp: vẫn nhận booking mới. Cả hai trường hợp, booking đã nhận hoặc đã duyệt đi tiếp tới khi xong, kể cả cancel (PM11) | ✅ D18-3 · 📝 PM11 |
| 5 | Gia hạn trước: trong 30 ngày cuối, provider mua gói nối tiếp qua §1. Gói đã hết hạn thì mua gói mới, quay về §1 (SM-14 T5) | ✅ D18-3 · 📝 SM-14 |

**Gói đang hiệu lực** và **gói nối tiếp** theo định nghĩa ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-14 PMS subscription|SM-14]]. §1 bước 2, 5, §4 bước 3 và §7 bước 2 → 5 sửa ngày 2026-11-30 theo D18-3 (Tran Dinh Hai sửa, chờ Tran Nhat Minh review).

Job mỗi phút của §1 chạy trong cùng lịch: nó hỏi PayPal về mọi order còn mở trước, rồi mới đánh dấu gói hết hạn.

PM11 là cách hiểu của nhóm, có thể bị đọc chặt hơn từ "only while ... active" của PP-PMS-S02. Rationale PMS §5 đề nghị ghi rõ vào PMS contract và hỏi giảng viên.

## 8. Khi từng thành phần hỏng

**Component tham gia:** PMS Scheduler, Partner Booking Relay Service, Publication Service, Subscription Service, PayPal Client, Outbox Relay, PMS Integration Repository và bốn listener.

| Hỏng | Hành vi | Trạng thái để lại | Nguồn |
|---|---|---|---|
| Kafka broker tạm dừng | Outbox giữ `pms.listing.*` và outcome chưa ack; request tới Booking nằm trong bảng chờ; listener đọc tiếp từ offset đã commit khi broker lên lại | Publication `PENDING_*`, forwarded booking `RECEIVED` | 📝 D06 §5.6 |
| Shared PMS không trả lời | Publish/withdraw chờ 10 s, backoff 2/4/8 s, rồi `FAILED` và thử lại theo lịch; outcome đã được Kafka ack dù PMS chưa đọc | Publication `FAILED`, outbox đã gửi | 📝 D06 §4.1, §5.6 |
| PayPal lỗi hoặc breaker mở | Breaker mở: lời gọi bị từ chối ngay, provider thử lại sau. Order chưa từng capture giữ `CREATED`, quá 3 giờ thì đóng khi PayPal trả lời được. Order đã gọi capture giữ `APPROVED` tới khi PayPal trả lời. Lỗi ngay lúc tạo order thì chưa có payment; bấm mua lại tạo order cho gói đó (SM-14 T1b). PayPal từ chối thu ở lần đầu thì `FAILED` | Gói `PENDING_PAYMENT`; payment `CREATED`, `APPROVED` hoặc `FAILED` | ✅ code S5-54 · 📝 mẫu R13a, SM-15 |
| Booking không phản hồi | Hết 2 s thì trả PMS `BOOKING_UNAVAILABLE` (retryable) nếu còn đường trả; lần PMS gửi lại dùng cùng khóa; job đối soát gửi lại khi cần | Forwarded booking `RECEIVED`, request chờ còn mở | 📝 D06 §4.1, §4.7, PQ-55 |
| Dữ liệu provider hoặc branch tới sau dữ liệu phòng | Phòng chưa được gửi; khi event còn thiếu tới thì đăng | Chưa có publication | ✅ D18-7 · SM-16 T1 |
| `pms_integration` chết | Không nhận thao tác mới: REST trả lỗi phụ thuộc, listener tạm dừng và không commit offset; readiness không gồm DB nên Gateway không loại instance | Message nằm lại trên Kafka | ✅ D07 §7 (PQ-61) · D05 |
| Restart giữa chừng | Request chờ được đọc lại từ DB và gửi lại cùng khóa; create lặp lại bị chặn bởi `pms_booking_id`; event chưa xử lý đọc lại từ offset; event đến sớm nằm trong `parked_event` | Không mất trạng thái đã commit | 📝 D06 §4.2, §5.2 |

## 9. Độ phủ requirement và thay đổi truy vết

| ID | Đáp ứng ở | Component chính | Ghi chú |
|---|---|---|---|
| PP-PMS-S01 | §1, §7 | PMS Subscription Controller, Subscription Service, PayPal Client, PMS Subscription | Thu phí qua PayPal, lưu và hiển thị trạng thái và thời hạn |
| PP-PMS-S02 | §2 → §5, §7 | Publication Service, Partner Booking Relay Service, PMS Subscription | Chỉ thao tác liên nền tảng khi gói còn hiệu lực; "premium membership" hiểu là gói PMS (Forum D03, nhóm chốt) |
| BE-U09 | §2 → §6 | Bốn listener, Partner Booking Relay Service, Outbox Relay | Giao tiếp với hệ sinh thái khác qua Shared PMS bằng Kafka |
| INT-U01 | §3 → §5 | Partner Request Listener, Partner Booking Relay Service | Dùng và cung cấp dịch vụ với subsystem partner qua Kafka |
| INT-U02 | §3, §4 | Partner Booking Relay Service, Booking Reply Listener | Kênh gửi và kênh nhận riêng; `correlationId` giữ qua hai chặng |
| INT-U03 | §2, §5, §8 | PMS Scheduler, Partner Booking Relay Service, Publication Service | Gửi lại request thất bại qua Kafka |
| BE-U01, BE-U02, BE-U03, BE-U05, BE-U06 | Sơ đồ | Toàn bộ | Theo D08: service riêng, Kafka, DB riêng, qua Gateway, đăng ký Discovery |
| ARCH-D02 | Sơ đồ | Toàn bộ | Component nói chuyện với nhau, với Shared PMS và PayPal Sandbox. Forum D07 xếp PMS là hệ thống ngoài, nên điều kiện partner không đạt; ARCH-D02 do D20 đảm nhiệm từ 2026-12-02 |
| ARCH-D04 | Sơ đồ | Element ngoài ranh giới | Container khác là box trừu tượng |
| ARCH-D05 | Sơ đồ và đặc tả §2 → §4 | Toàn bộ | Sơ đồ ghi tên, loại, công nghệ và trách nhiệm của từng element cùng động từ trên mỗi mũi tên. Đặc tả ghi kênh giao tiếp và topic. |

### Thay đổi truy vết để dán vào PR

Các dòng dưới đây dùng để cập nhật [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|ma trận D01]] khi merge PR theo PQ-30 (Bách là đầu mối, duyệt 2026-12-02).

| ID | Service/Entity | Phủ | Lỗ hổng G-NN |
|---|---|---|---|
| PP-PMS-S01 | PMS Integration Service sở hữu `pms_subscription` và `pms_subscription_payment` | D11 §1 và đặc tả §5 thể hiện mua gói qua PayPal và ghi trạng thái, thời hạn. FE trang hồ sơ đọc trực tiếp qua `/pms`. Đổi mapping `PMS + PAY + PRF` thành PMS Integration Service theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R3 - G05 và ARCH-D02: thanh toán là service riêng hay nằm trong service trả tiền\|D03 R3-B]]. | G05 ✅ Đã chốt ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|PQ-17]]. Bỏ cờ `⚠ G05` ở dòng D01. |
| PP-PMS-S02 | PMS Integration Service · `pms_subscription`, `shared_room_publication` | D11 §2 → §5, §7. Nhóm đã chốt “premium membership” là gói PMS của provider theo [[assignment-requirements/forum-qna/discussion-03/03-interpretation\|Forum D03 Q1]], giảng viên đã xác nhận. Điều kiện cho booking đã nhận là cách nhóm hiểu, thuộc đề xuất PM11, chờ PQ-42. | Không phát sinh |
| BE-U09 | PMS Integration Service · Kafka Broker · Shared PMS | D11 §2 → §6 và đặc tả §4. Kafka là kênh tích hợp. Topic và payload phía Shared PMS là PP đề xuất (PQ-42). | Không phát sinh |
| INT-U01 | PMS Integration Service · Partner Request Listener, Partner Booking Relay Service | D11 §3 → §5 cho quote, create và cancel qua Kafka. Giao thức ngoài là PP đề xuất (PQ-42). | Không phát sinh |
| INT-U02 | PMS Integration Service · Partner Booking Relay Service, Booking Reply Listener | D11 §3, §4 và đặc tả §4 cho kênh request/response riêng và `correlationId` qua hai chặng. Giao thức ngoài là PP đề xuất (PQ-42). | Không phát sinh |
| INT-U03 | PMS Integration Service · PMS Scheduler, Partner Booking Relay Service, Publication Service | D11 §2, §5, §8 và đặc tả §4 cho gửi lại request thất bại. Giao thức ngoài là PP đề xuất (PQ-42), xử lý kết quả chưa biết theo §5 (PQ-55, chờ Squad 10). | Không phát sinh |
| ARCH-D02 (không còn nộp; D20 thay từ 2026-12-02) | PMS Integration Service · component nội bộ, Shared PMS và PayPal Sandbox | [[technical-documents/c4/05-component-pms-integration-service\|C4 L3]] ghi quan hệ nội bộ và quan hệ với hệ thống ngoài. | Không phát sinh |

#### Mapping cần bỏ tham chiếu D11

Phạm vi D11 theo PQ-15 là PMS Integration Service. Với các ID dưới đây, cập nhật dẫn chiếu về thiết kế của service sở hữu. D11 §2 dùng `pp.catalogue.listing-changed` cho publication của PMS.

| ID | Service/Entity | Phủ | Lỗ hổng G-NN |
|---|---|---|---|
| PP-ROOM-S01 → S04, PP-ROOM-M01 | Catalogue Service · `Branch`, `RoomListing`, `ArchivedRoomListing`, `RoomAmenity` | Quản lý chi nhánh, phòng, archive và tiện nghi ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#3. Danh mục service\|D03 §3]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide\|D04 Catalogue]]. | Không phát sinh |
| PP-ROOM-S05 | Catalogue Service · `RoomImage`, bucket R2 `pp-room-images` | D04 Catalogue và D05 lưu trữ ảnh. | G07 ✅ PQ-19 |
| PP-SEARCH-S01 → S03, PP-SEARCH-U02, PP-ROOM-U02 (gộp với PP-SEARCH-U02) | Search Service · read model phòng, provider và rating | D03 §3 chốt owner, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7. Tìm kiếm\|D05 §7]] mô tả read model và D06 §2 ghi contract Kafka với CP. | Không phát sinh |
| PP-SEARCH-M01 🎁 | Search Service · Elasticsearch và FTS PostgreSQL | D05 §7 thiết kế FTS và đường lùi B1. D14 S4 truy vết hành vi khi Elasticsearch lỗi. | G11 ✅ D02 N6 |
| PP-DISCOUNT-S01 | Catalogue Service · `DiscountPackage`, `RoomDiscountPolicy` | D03 §3 và D04 Catalogue cho gói giảm giá và chính sách áp dụng theo phòng. | Không phát sinh |

Câu hỏi còn mở: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] (PQ-41, PQ-42, PQ-55; PQ-53 đóng 2026-12-03). PQ-64 đóng theo D18-7; PQ-48, PQ-52 đóng 2026-11-30.

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/05-component-pms-integration-service|C4 L3 - PMS Integration Service]]
- [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|Rationale 12 - PMS Integration Component]]
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất|D06 §7]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency|D06 §4]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#5. Ba cặp request/response với PMS Integration|D10 §5]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|ERD 05 Field Guide]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-17 PMS forwarded booking|SM-17]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/00-index|HO-M1-09]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]] · [[assignment-requirements/forum-qna/discussion-03/03-interpretation|Forum D03 Interpretation]]
