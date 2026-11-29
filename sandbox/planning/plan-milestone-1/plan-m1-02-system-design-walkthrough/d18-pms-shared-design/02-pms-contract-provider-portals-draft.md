---
id: PLAN-M1-02
design: D18
tags: [planning, milestone-1, design-walkthrough, pms, integration, contract, pps]
aliases: [PMS Contract Provider Portals Draft, D18 PMS Contract Draft]
status: Draft
created: 2026-11-28
---
# 📝 D18 - PMS contract, phần Provider Portals (bản nháp của Team 17)

> [!abstract] Tóm tắt
> Bản nháp phần **Provider Portals** của PMS contract hai squad (S1-16), do Team 17 (PP Squad 9) viết theo PMS plan 0.1 của CP (`pms-master` PR #3) và PMS Shared Design Rationale PM1 → PM13. Nội dung contract viết bằng tiếng Anh để đưa nguyên vào PMS contract sau khi Bách review trong PR D18. Mọi điểm là **đề xuất của Squad 9**, thành "Agreed" khi Squad 10 xác nhận (AGENTS của `pms-master` §3). Bốn điểm còn chờ quyết định D18 (D18-1 → D18-4) được đánh dấu ngay tại chỗ. Câu trả lời PQ-55 của CP (2026-11-28, Hải chấp nhận 4 điều kiện) đã đưa vào §2 và §5.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]] · [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]

## Điểm cần duyệt (Bách review trong PR D18)

| # | Điểm | Đề xuất trong bản nháp | Ghi chú |
|---|---|---|---|
| 1 | Giá trị `squadCode` | `SQUAD-9`, `SQUAD-10` | Plan 0.1 chỉ nói "thêm `squadCode`", chưa có giá trị |
| 2 | `source` của envelope thêm `PMS` | `PP`, `CP`, `PMS` | Contract Squad 9 chỉ có `CP`, `PP` |
| 3 | Tên lỗi mới | `SUBSCRIPTION_INACTIVE`, `LISTING_NOT_PUBLISHED`, `STALE_LISTING_VERSION`, `BOOKING_NOT_FOUND` | Theo mẫu `<ĐỐI TƯỢNG>_NOT_FOUND` của contract Squad 9. ✅ `BOOKING_NOT_FOUND` chốt 2026-11-29 (dùng lại mã có sẵn, ở PMS tra theo `pmsBookingId`), thay cho `BOOKING_NOT_FOUND` trong PQ-55 |
| 4 | Quote qua PMS không có giảm giá Premium | `discount` luôn `null` | Theo PM6: PMS không mang giảm giá Premium |
| 5 | D18-1 → D18-4 | ✅ D18-1 (§5.1, §5.3), D18-2 (§3, §6), D18-3 (§4.1, §7) chốt 2026-11-28. D18-4 (§5.2) viết theo PQ-13, PQ-43 đã chốt từ trước | Không còn điểm để trống |
| 8 | Gia hạn được mở từ 30 ngày trước hạn | 30 ngày | Con số đề xuất trong D18-3, đổi được |
| 7 | Mã lỗi `BOOKING_IN_PROGRESS` | `retryable` true, dùng khi lệnh hủy tới lúc create của cùng khóa đang chạy | Theo D18-1 |

## Quyết định D18 đã chốt

| # | Câu hỏi | Kết quả | Vì sao | Ai chốt |
|---|---|---|---|---|
| D18-1 | Lệnh hủy từ PMS tới đúng lúc PP đang tạo booking cho cùng khóa (`pms_forwarded_booking` đang `RECEIVED`) | **Trả `BOOKING_IN_PROGRESS` (`retryable` true), không đổi gì; PMS gửi lại trong vòng đối soát.** Báo giá không tạo bản ghi (SM-17 T5) | Cách "semantic lock, fail and retry" của saga: đúng khi bên gửi chắc chắn thử lại, và PQ-55 đã ghi vòng đối soát không bao giờ tự dừng. Không phải thêm cột hay trạng thái vào ERD. Đã loại: ghi nhận ngay rồi tự hủy khi tạo xong (phải thêm cột `cancel_requested_at`, sửa ERD); chờ tạo xong trong cùng request (dễ vượt mốc 3 s của PMS) | Tran Dinh Hai 2026-11-28 |
| D18-2 | Rating của khách squad đối tác gửi về PP (`pms.rating.snapshot`) tính theo provider hay theo phòng | **Theo provider**: key `providerId`, mỗi provider một bản tóm tắt cho mỗi squad đối tác | SRS và contract Squad 9 định nghĩa review là của cả provider, "Room" chỉ là một tiêu chí chấm điểm, nên không có rating của một phòng. Khớp D06 §7 (key `providerId`) và PMS plan 0.1 của CP ("rating summaries of shared providers"); mỗi provider một message. Đã loại: theo phòng (phải chép cùng một số cho mọi phòng, hoặc Squad 10 tự tính theo phòng, trái SRS); cả hai (phức tạp nhất). Đây cũng là câu trả lời cho câu Minh mở ở PR #92 (PQ-63, Minh đề xuất đổi thành PQ-65) | Tran Dinh Hai 2026-11-28 |
| D18-3 | Gia hạn gói PMS thế nào để phòng không bị gỡ khỏi PMS lúc gói cũ hết hạn | **Mua trước gói nối tiếp**: trong 30 ngày cuối được mua gói năm sau; gói mới bắt đầu ngày sau khi gói cũ hết; thanh toán xong PP gửi lại listing với `subscriptionValidTo` mới | Không có khoảng hở, khách đối tác vẫn thấy phòng. Không đổi ERD vì bảng đã cho một provider nhiều gói; đúng quy ước Q4 và ghi chú "gia hạn = gói mới" của D04. Đã loại: kéo dài chính gói đang có (trái ghi chú của D04, lịch sử từng năm chỉ còn trong bảng payment); giữ như cũ (phòng bị gỡ rồi đăng lại, booking mới bị chặn trong khoảng hở) | Tran Dinh Hai 2026-11-28 |
| D18-4 | `PARTNER_COLLECTED` trong PMS contract nghĩa là gì | Squad gửi booking đã thu tiền; PP chủ phòng giữ phòng, ghi booking, không đụng tới tiền (không escrow, không PayPal, không hoàn tiền), giữ `total` để lễ tân xem; luật hủy theo squad thu tiền; hai squad tự thanh toán với nhau ngoài sandbox | Không phải quyết định mới: chép từ PQ-13 (2026-11-24), PQ-43 (2026-11-25, Rationale 03 R15) và PMS plan 0.1 §7 sang contract | Đã chốt ở PQ-13, PQ-43 |

## Đề nghị cập nhật tài liệu của người khác (D18-2)

D18 không sửa tài liệu của Minh, Bách. Các chỗ dưới đây cần owner cập nhật khi làm lần tới:

| Tài liệu (owner) | Đề nghị |
|---|---|
| Field guide 05 §3.5 `partner_rating_snapshot` (Bách) | ✅ Đã làm ở PR #102 (ERD v0.2.1, 2026-11-29). Bỏ `FK publication_id`, thêm `RF provider_id` tới `provider_account`; một dòng cho mỗi `provider_id` và `partner_squad_code`, giữ bản có `as_of` mới nhất |
| Field guide 05 §2 (Mermaid), §4 quan hệ m7 (Bách) | ✅ Đã làm ở PR #102 (ERD v0.2.1, 2026-11-29). m7 đổi thành `provider_account` (stub) → `partner_rating_snapshot`, 1 : 0..N, nét đứt (`RF`), cột `provider_id` |
| ERD 05 và ERD tổng, Excalidraw (Bách) | ✅ Đã vẽ lại đường m7 ở ERD v0.2.1 (PR #102, 2026-11-29); không làm bản v03 riêng |
| D11 walkthrough §6, đặc tả C4 05 dòng 87, Rationale 12 dòng 77 (Minh, PR #92) | Bỏ ghi chú "khóa đang lệch"; bước 2 của §6 ghi "giữ bản mới nhất theo provider và squad đối tác". Sơ đồ C4 05 không cần đổi |
| Sổ PQ trong PR #92 (Minh) | PQ-63 (Minh đề xuất đổi thành PQ-65) chuyển sang Đã chốt theo D18-2 |
| D06 §7 (Minh) | Không cần sửa: key đã là `providerId` |
| SM-14 (HO-M1-03, owner D04) theo D18-3 | T1: điều kiện "không có gói `ACTIVE` khác" đổi thành "không có gói `ACTIVE` khác, trừ khi gói đó còn 30 ngày hoặc ít hơn và chưa có gói nối tiếp". T2: gói nối tiếp nhận `valid_from` = `valid_to` cũ + 1 ngày, `valid_to` = +1 năm. Thêm định nghĩa: gói **đang hiệu lực** khi `ACTIVE` và hôm nay nằm trong `valid_from` → `valid_to`. T4: khi gói cũ hết hạn mà có gói nối tiếp đã trả tiền thì không kích hoạt SM-16 T4 (không gỡ phòng) |
| Field guide 05 §3.1, quan hệ m1 (Bách) | Không đổi bảng. Ghi thêm: một provider có tối đa một gói nối tiếp chưa tới ngày hiệu lực |
| D11 §7 "Hết hạn gói" (Minh, PR #92) | PMS Scheduler chỉ gỡ phòng khi provider không có gói nối tiếp đã trả tiền; khi gói nối tiếp được thanh toán, Publication Service gửi lại listing với `subscriptionValidTo` mới |

## Đề nghị cập nhật SM-17 (HO-M1-03, owner D04)

D18 không sửa state machine của D04. Đề nghị owner D04 thêm vào [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-17 PMS forwarded booking|SM-17]]:

| # | Từ | Sự kiện | Guard | Đến | Hành động | Nguồn |
|---|---|---|---|---|---|---|
| T6b | `RECEIVED` | Cancel request từ PMS | Create của cùng `pms_booking_id` chưa có kết quả | Giữ `RECEIVED` | Trả `BOOKING_IN_PROGRESS`, `retryable` true | D18-1 |
| T8 | `[*]` | Cancel request từ PMS | Chưa có dòng nào cho `pms_booking_id` | `CANCELLED` (`booking_id` để `NULL`) | Ghi lại khóa đã hủy, trả `BOOKING_NOT_FOUND` | PQ-55 |
| T1 (thêm guard) | `[*]` | Create request từ PMS | Khóa đã có dòng `CANCELLED` từ T8, hoặc đã qua `deadlineAt` | `REJECTED` hoặc giữ dòng cũ | Không tạo booking; trả kết quả đã lưu hoặc `BOOKING_NOT_FOUND` | PQ-55 |
| 6 | PQ-55 | ✅ Đã đưa câu trả lời của CP vào §2, §5.2, §5.3, §5.5 | CP đồng ý 2026-11-28, Hải chấp nhận 4 điều kiện; chờ Squad 10 |

---

## PMS contract, part "Provider Portals" (draft 0.1 by Squad 9 Team 17)

Status: **Proposed by Squad 9.** Team 18 (CP Squad 9) accepted PM1 to PM13 on 2026-11-25 (PMS plan 0.1). Squad 10 has not reviewed it yet. A point becomes **Agreed** only when both squads confirm it.

### 1. Scope

This part covers every message between a Provider Portal (PP) and the PMS, in both squads:

| Operation | From | To | PMS module (builder) | Requirement |
|---|---|---|---|---|
| Publish or update a shared room | PP | PMS | Listing Publication (Squad 10 PP) | PP-PMS-S02, BE-U09, Forum D02 §1b |
| Withdraw a shared room | PP | PMS | Listing Publication | PP-PMS-S02 |
| Quote a room for a partner customer | PMS | owning PP | Booking Relay (Squad 9 PP) | BE-U09, INT-U01 |
| Create a partner booking | PMS | owning PP | Booking Relay | PP-BOOK-S02, BE-U09 |
| Cancel a partner booking | PMS | owning PP | Booking Relay | PP-BOOK-S02 |
| Receptionist decision, one-way | owning PP | PMS | Booking Relay | PP-BOOK-S02 |
| Partner rating summary, one-way | PMS | owning PP | Rating Sharing (Squad 10 CP) | PP SRS §1, PP-PMS-S02 |

The Customer Portal parts (`pms.search.*`, `pms.booking.*`, `pms.rating.summaries`, `pms.rating.reviews`) are written by Team 18 and the Squad 10 CP team.

### 2. Conventions

- **Brokers (PM4).** The PMS is a client of the Kafka broker on Machine 4 of each squad. A PP connects only to its own squad's broker. On each broker the PMS has its own SASL/SCRAM user over TLS, with ACLs only on `pms.*` topics, accepted only from Machine 5's address (Team 18 condition).
- **Topic names.** `pms.<domain>.<action>.request` and `.response` for a request and its response; one topic for a one-way message.
- **Envelope.** Every message uses the envelope of the squad contracts (Squad 9 contract `00-conventions.md` §8.2) with two changes:

| Field | Type | Rule |
|---|---|---|
| `source` | string, `PP`, `CP` or `PMS` | Producer |
| `squadCode` | string, `SQUAD-9` or `SQUAD-10` | Squad of the producer. When the PMS produces, the squad whose request it carries |
| `deadlineAt` | timestamp, `pms.reservation.create.request` and `pms.reservation.cancel.request` only | `sentAt` of the requesting CP's attempt that the PMS is forwarding, plus 10 s. The PMS keeps the same value when it resends to the owning PP (PQ-55) |

- **Correlation.** The `correlationId` stays the same across both hops, from the requesting CP to the owning PP and back (PM4).
- **Timing (PM5, PQ-55).** The requesting CP waits 10 s for each attempt and sends at most 4 attempts, resending after 2, 4 and 8 s, as in the squad contract (§8.3). Every attempt has its own deadline (`deadlineAt`). The PMS waits **3 s** for the owning PP and resends once after 1 s (7 s in total). For quotes and listings, the message then goes to `<topic>.dlt`; a create or cancel whose result is not known goes to reconciliation instead (§5.5). A receptionist's decision is outside this window and arrives later as `pms.reservation.outcome`.
- **Clocks.** Every machine of both squads that produces or consumes `pms.*` messages keeps its clock in sync through NTP, because deadlines allow only 2 s of clock skew (PQ-55).
- **PP → PMS requests** (publish, withdraw) follow the squad contract rule: wait 10 s, resend after 2, 4 and 8 s with the same `correlationId`.
- **Idempotency.** The responder handles each `correlationId` once and sends the stored response again for a resend. Business keys: `roomId` and `listingVersion` for listings, `pmsBookingId` for bookings, `outcomeId` for outcomes.
- **Shared types.** `Money`, `CityRef`, `RoomType`, `ProviderCategory`, `Amenity`, `BookingStatus` and `CancelledBy` keep their meaning from the squad contracts. Every price is in `USD`.
- **Data never sent through the PMS:** passwords, login email or phone of a provider, passports, birthdays, card data, PayPal accounts, Premium discounts (PM6, PM7).

### 3. Topics

| Topic | Producer | Consumer | Key | Payload |
|---|---|---|---|---|
| `pms.listing.publish.request` | PP | PMS | `roomId` | `SharedListing` |
| `pms.listing.publish.response` | PMS | PP | `roomId` | `ListingAck` |
| `pms.listing.withdraw.request` | PP | PMS | `roomId` | `ListingWithdrawal` |
| `pms.listing.withdraw.response` | PMS | PP | `roomId` | `ListingAck` |
| `pms.reservation.quote.request` | PMS | owning PP | `roomId` | `PartnerQuoteRequest` |
| `pms.reservation.quote.response` | owning PP | PMS | `roomId` | `Quote` |
| `pms.reservation.create.request` | PMS | owning PP | `pmsBookingId` | `PartnerBookingRequest` |
| `pms.reservation.create.response` | owning PP | PMS | `pmsBookingId` | `PartnerBooking` |
| `pms.reservation.cancel.request` | PMS | owning PP | `pmsBookingId` | `PartnerCancellationRequest` |
| `pms.reservation.cancel.response` | owning PP | PMS | `pmsBookingId` | `PartnerBooking` |
| `pms.reservation.outcome` | owning PP | PMS | `pmsBookingId` | `PartnerBookingOutcome` |
| `pms.rating.snapshot` | PMS | owning PP | `providerId` | `PartnerRatingSnapshot` |

Who creates each topic on each broker is an open point of the PMS plan (§10).

### 4. Listings

#### 4.1 Publish or update (`SharedListing`)

The PP sends a room only while its provider's PMS subscription is active (PP-PMS-S02). Every change of a shared room sends the full static record again with a higher `listingVersion`.

| Field | Type | Required | Rule |
|---|---|---|---|
| `roomId` | string (UUID) | yes | ID of the room in the owning PP |
| `listingVersion` | integer | yes | Increases on every change; the PMS keeps the highest version and ignores older ones |
| `provider` | object | yes | `providerId` (UUID), `name`, `category` (`ProviderCategory`) |
| `branch` | object | yes | `branchId`, `name`, `address`, `city` (`CityRef`, PM12) |
| `name` | string | yes | Room name |
| `roomType` | `RoomType` | yes | |
| `description` | string | yes | UTF-8; names may be in Thai or another local script (PQ-51) |
| `amenities` | array of `Amenity` | yes | |
| `imageUrls` | array of string | yes | Public URLs that do not expire |
| `basePricePerNight` | `Money` | yes | Base price, without any discount |
| `totalRooms` | integer | yes | Total rooms of this type; not availability for a stay (PM6) |
| `subscriptionValidTo` | date | yes | Last day of the provider's paid PMS subscriptions, so the PMS can check it on every operation (PM10). When the provider has already paid the next year (§7), it is the last day of that next year |

Response `ListingAck`

| Field | Type | Rule |
|---|---|---|
| `roomId` | string (UUID) | |
| `pmsListingId` | string | ID given by the PMS, stable for the room |
| `listingVersion` | integer | Version the PMS now holds |
| `state` | `PUBLISHED` or `WITHDRAWN` | |

Errors: `STALE_LISTING_VERSION` (`retryable` false) when the PMS already holds a higher version; `SUBSCRIPTION_INACTIVE` (`retryable` false) when `subscriptionValidTo` is in the past.

```json
{
  "roomId": "e6a2d9c4-1f7b-4e3a-8c5d-2b9f0a7e4c16",
  "listingVersion": 7,
  "provider": { "providerId": "0b7f4c2e-5d1a-4e8b-9c3f-6a2d8e1b7f40", "name": "Saigon Riverside Hotel", "category": "HOTEL" },
  "branch": {
    "branchId": "5c1e8a7d-2f4b-4d6e-9a3c-7b0d1e5f2a84",
    "name": "Saigon Riverside Hotel - District 1",
    "address": "12 Ton Duc Thang, District 1",
    "city": { "cityCode": "VN-SGN", "name": "Ho Chi Minh City", "countryCode": "VN", "timeZone": "Asia/Ho_Chi_Minh" }
  },
  "name": "Deluxe Double",
  "roomType": "DOUBLE_BED",
  "description": "Double room with a river view",
  "amenities": ["FREE_WIFI", "PRIVATE_BATHROOM", "AIR_CONDITIONING"],
  "imageUrls": ["https://img.example.com/rooms/e6a2d9c4/1.jpg"],
  "basePricePerNight": { "currency": "USD", "value": "45.00" },
  "totalRooms": 10,
  "subscriptionValidTo": "2027-11-27"
}
```

#### 4.2 Withdraw (`ListingWithdrawal`)

| Field | Type | Required | Rule |
|---|---|---|---|
| `roomId` | string (UUID) | yes | |
| `listingVersion` | integer | yes | Higher than the last published version |
| `reason` | `PROVIDER_UNSHARED`, `ROOM_ARCHIVED` or `SUBSCRIPTION_ENDED` | yes | |

Withdrawing stops new quotes and bookings for the room. Bookings already made continue (PM11).

### 5. Partner bookings

A customer of the requesting squad books a room of the owning squad. The requesting squad collects the payment on its own portal; the owning PP holds the rooms and records the booking without escrow (PM13, PQ-13).

#### 5.1 Quote (`PartnerQuoteRequest` → `Quote`)

| Field | Type | Required | Rule |
|---|---|---|---|
| `pmsListingId` | string | yes | |
| `roomId` | string (UUID) | yes | |
| `checkIn`, `checkOut` | date | yes | Same rules as the squad contract (at most 30 nights, `checkIn` not before today in the branch time zone) |
| `quantity` | integer | yes | 1 to 20 |

The response is the squad contract's `Quote`. `discount` is always `null`, because the PMS never carries Premium status (PM6). A quote does not hold rooms; it expires after 15 minutes.

Errors: `ROOM_NOT_FOUND`, `LISTING_NOT_PUBLISHED`, `SUBSCRIPTION_INACTIVE`, `INVALID_DATE_RANGE`, `INVALID_QUANTITY`, `NOT_ENOUGH_ROOMS`.

A quote creates no record in the owning PP; the PP only forwards it to its booking service and returns the result (SM-17 T5, D18-1).

#### 5.2 Create (`PartnerBookingRequest` → `PartnerBooking`)

| Field | Type | Required | Rule |
|---|---|---|---|
| `pmsBookingId` | string | yes | Given by the PMS; the owning PP creates at most one booking per value |
| `quoteId` | string (UUID) | yes | From 5.1; the owning PP uses its stored price |
| `requestingSquadCode` | string | yes | Squad whose customer books |
| `guest` | object | yes | `fullName`, `email`, `phone`, `countryCode` only (PM7) |
| `adults`, `children` | integer | yes | Guest counts |
| `payment` | object | yes | `mode` `PARTNER_COLLECTED`, `collectedBySquadCode`, `total` (`Money`). See "`PARTNER_COLLECTED`" below |

Response `PartnerBooking`

| Field | Type | Rule |
|---|---|---|
| `pmsBookingId` | string | |
| `bookingId` | string (UUID) | Booking ID in the owning PP |
| `status` | `BookingStatus` | `PENDING_APPROVAL` after create |
| `checkIn`, `checkOut`, `quantity` | | |
| `total` | `Money` | |

Errors: `QUOTE_EXPIRED`, `NOT_ENOUGH_ROOMS`, `LISTING_NOT_PUBLISHED`, `SUBSCRIPTION_INACTIVE` (subscription ended before the booking was created, PM11).

**`PARTNER_COLLECTED` (D18-4).** A payment mode defined in this PMS contract, not in the squad contracts. It means:
- The requesting squad has already collected the payment, into its own PayPal platform account, before it sends the create.
- The owning PP holds the rooms and records the booking, but moves no money: no escrow, no PayPal call, no release on the check-in day, no refund on a cancel. It keeps `total` only so the receptionist can see the price of the stay.
- When the booking is rejected or cancelled, the requesting squad refunds its own capture (PM13).
- Cancellation follows the rules of the squad that collected the payment (PQ-13). The owning PP accepts every cancel the PMS forwards for a booking that is not already `CANCELLED`.
- No money reaches the owning squad's provider inside the system, because the PMS never carries PayPal accounts. The two squads settle outside the sandbox. This is a known limitation (PMS plan 0.1 §7).

**Rules of the owning PP (PQ-55, agreed by Team 18 on 2026-11-28):**
- It creates nothing after `deadlineAt`, allowing 2 s of clock skew. A request that arrives later still receives the stored result of an earlier attempt with the same `pmsBookingId`.
- A resend with the same `pmsBookingId` never creates a second booking: the owning PP answers the stored result, or the error `BOOKING_NOT_FOUND` (`retryable` false) when it never created one. After it has answered `BOOKING_NOT_FOUND` past `deadlineAt`, it never creates a booking for that `pmsBookingId`.
- When the result is not known within 7 s, the PMS continues as described in §5.5.

#### 5.3 Cancel (`PartnerCancellationRequest` → `PartnerBooking`)

| Field | Type | Required | Rule |
|---|---|---|---|
| `pmsBookingId` | string | yes | |
| `cancelledBy` | `CancelledBy` | yes | `CUSTOMER` for a request from the partner customer |
| `reason` | string | no | |

Cancellation follows the rules of the squad that collected the payment (PQ-13); that squad refunds its own capture (PM13). A booking stays cancellable after the subscription ends (PM11).

**Cancel by key (PQ-55).** The PMS may send a cancel at any time, also while the result of the create is not known, because the partner customer decides to cancel or to keep waiting. The owning PP handles the cancel by `pmsBookingId` and records that this key is cancelled, so a create with the same key that arrives later creates nothing.

**Cancel while the create is still running (D18-1).** When the owning PP is still creating the booking for this key, it answers the error `BOOKING_IN_PROGRESS` with `retryable` true and changes nothing. The PMS sends the cancel again: once after 1 s inside its 7 s window, then in the reconciliation of §5.5, which never stops on its own. Once the create has finished, the cancel is handled like any other cancel.

Errors:
- `BOOKING_NOT_FOUND` (`retryable` false) when no booking exists for the key; the key is still recorded as cancelled.
- `BOOKING_IN_PROGRESS` (`retryable` true) while the create for the key is still running.

#### 5.4 Receptionist decision (`PartnerBookingOutcome`, one-way)

| Field | Type | Rule |
|---|---|---|
| `outcomeId` | string (UUID) | The PMS handles each value once |
| `pmsBookingId` | string | |
| `bookingId` | string (UUID) | |
| `status` | `CONFIRMED` or `CANCELLED` | |
| `cancelledBy` | `CancelledBy` or null | `RECEPTIONIST` when the receptionist cancels |
| `decidedAt` | timestamp | |

The PMS forwards the decision to the requesting CP on `pms.booking.outcome`. When the status is `CANCELLED`, the requesting squad refunds its own capture (PM13).

#### 5.5 Result not known: reconciliation by the Booking Relay (PQ-55)

Agreed by Team 18 on 2026-11-28 with four conditions, accepted by Team 17 on the same day. Squad 10 has not reviewed it yet.

| Step | Rule |
|---|---|
| 1. Answer to the requesting CP | When the owning PP has not answered a create within 7 s, the PMS answers `pms.booking.create.response` with envelope `status` `OK` and the payload state `OUTCOME_UNKNOWN`. It is not an error, so the CP stops resending. The answer and every later `pms.booking.outcome` carry the CP's `orderId` and the PMS booking reference |
| 2. Only one attempt goes on | The PMS forwards to the owning PP only an attempt whose `deadlineAt` has not passed. Later attempts with the same `correlationId` receive the current result. An attempt that has expired when the PMS reads it is skipped without an answer. When attempt 4 has expired and no attempt was forwarded, the PMS knows no booking exists and sends `FAILED` on `pms.booking.outcome` |
| 3. Asking the owning PP again | The Booking Relay resends the create (or the cancel) to the owning PP with the same `pmsBookingId` every minute for 30 minutes, then about every 10 minutes until the owning PP answers. It never stops on its own |
| 4. Final result | A stored booking → `CREATED` on `pms.booking.outcome`. `BOOKING_NOT_FOUND` after `deadlineAt` → `FAILED` |
| 5. Customer and money | The partner customer decides whether to cancel or keep waiting; the requesting CP never cancels on its own. After 30 minutes the CP may offer "wait or cancel for a refund". The requesting squad refunds only after a `CANCELLED` or `FAILED` outcome, never while the result is unknown |

The requesting CP's side (`OUTCOME_UNKNOWN`, at most 4 attempts, no refund while the result is unknown) is written in the Booking part by Team 18 (T66). Both rules apply in both directions: when a Squad 10 customer books a Squad 9 room, PP Squad 9 is the owning PP and CP Squad 10 is the requesting CP.

### 6. Partner rating summary (`PartnerRatingSnapshot`, one-way)

The PMS sends the owning PP a summary of the ratings that partner customers wrote. The owning PP shows it to the receptionist while the subscription is active (PP-PMS-S02).

A review is about a provider as a whole, not about a room; Room is only a rating subcategory (CP SRS §2.6, PP SRS §2.7, Squad 9 contract `cp-provided/01-ratings-reviews.md`). The summary is therefore **one per provider and partner squad** (D18-2). The PMS sends a new summary when the partner CP's values change; the owning PP keeps only the latest one per `providerId` and `partnerSquadCode`, judged by `asOf`.

| Field | Type | Rule |
|---|---|---|
| `providerId` | string (UUID) | Provider of the owning PP that has at least one shared room |
| `partnerSquadCode` | string | Squad whose customers wrote the reviews |
| `overallAverage` | number or null | One decimal |
| `reviewCount` | integer | |
| `asOf` | timestamp | When the partner CP calculated the values |

### 7. Subscription and renewal

- The owning PP collects the 200 USD yearly PMS subscription of its own providers (PM9, PP-PMS-S01).
- The PMS checks `subscriptionValidTo` on every cross-platform operation, and a job runs every minute to withdraw rooms whose subscription has ended (PM10).
- When a subscription ends, new bookings are refused; pending and confirmed bookings continue to the end (PM11). This is Squad 9's reading of PP-PMS-S02 and still needs the lecturer's confirmation.
- **Renewal (D18-3).** A provider may pay for the next year during the last 30 days of the current subscription. The next year starts the day after the current one ends. As soon as it is paid, the owning PP sends every shared room again (`pms.listing.publish`, higher `listingVersion`) with the new `subscriptionValidTo`. The PMS therefore never withdraws the rooms at the old end date, and the `pmsListingId` stays the same. A provider who renews only after the end date buys a new subscription; its rooms were withdrawn at the end date and are published again after payment.

---

## Đối chiếu với D11 của Minh (PR #92, chưa merge)

| Điểm | D11 | Bản nháp này | Kết luận |
|---|---|---|---|
| Topic ngoài `pms.listing.*`, `pms.reservation.*`, `pms.rating.snapshot` | Như plan | Như plan | ✅ Khớp. `pp.pms.quote.request` trong D11 là cặp nội bộ PMS Integration → Booking (D06 Q2), không phải topic PMS |
| Chống trùng booking | `pms_booking_id` là khóa chính, `bookingId = UUIDv5(pmsBookingId)` | Khóa `pmsBookingId` | ✅ Khớp |
| `PARTNER_COLLECTED`, không escrow | Có | Có | ✅ Khớp; nghĩa chi tiết ở D18-4 |
| Khóa của `pms.rating.snapshot` | Còn mở, D11 đánh số **PQ-63** | Mở ở D18-2 | ⚠ Số PQ-63 trùng với PQ-63 của D15 đã có trên `main`. Đề nghị Minh đổi số trong PR #92 |
| Nguồn dữ liệu phòng khi gói vừa kích hoạt | Còn mở, D11 đánh số **PQ-64** | Không chạm contract | ⚠ Mã kế tiếp trên `main` là PQ-64, nên khi merge PR #92 Minh cần giữ đúng thứ tự |
| Kiểm gói | `valid_to` + `ACTIVE` ở mỗi thao tác | `subscriptionValidTo` gửi kèm listing | ✅ Bổ sung cho nhau: PP kiểm ở phía mình, PMS kiểm ở phía PMS (PM10) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]]
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất|D06 §7]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|Field Guide 05 - PMS Integration]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#5. PQ-55 - Đối soát kết quả commit muộn với PMS|PQ-55]]
