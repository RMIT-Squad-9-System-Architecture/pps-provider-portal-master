---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🔌 PLAN-M2-13 - I03 API và sự kiện

> [!abstract] TL;DR
> Tiền tố `/api/v1`, cần access token của provider. Lỗi trả `code` ở cấp ngoài cùng cho web, và nằm trong `error` cho CP theo contract.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/00-index|03-design]]

## Endpoint

| Method, path | Task | Ghi chú |
|---|---|---|
| `GET /locations/cities` | S5-28 | 12 thành phố; `cityId` là mã contract, ví dụ `VN-HAN` |
| `GET /branches` | S5-28 | Đọc cả hai shard; kèm `roomCount` |
| `POST /branches`, `PUT /branches/{id}` | S5-28 | Không đổi được nước, vì nước là shard key |
| `POST /rooms`, `GET`, `PUT /rooms/{id}` | S5-29, S5-30 | Giá USD; `roomType` bắt buộc; `available` chỉ có trong kết quả trả về |
| `GET /rooms` | S5-30 | `branchId`, `status`, `q`, `sort=room, capacity, available, price` kèm `asc, desc`, `cursor`, `limit` 1 → 50 |
| `PUT /rooms/{id}/amenities` | S5-31 | Thay cả danh sách |
| `POST /rooms/{id}/archive` | S5-33 | |
| `POST /rooms/{id}/images`, `DELETE .../{imageId}` | S5-32 | Multipart, trường `files`; trả lại cả phòng. Xem [[#Ảnh phòng]] |
| `GET /partner/locations/cities` | S5-28 | Cho CP, cần `X-Gateway-Auth` |

## Mã lỗi

| Mã | HTTP | Khi nào |
|---|---|---|
| `VALIDATION_FAILED` | 400 | Thiếu, sai, quá dài; `details.field` là tên trường |
| `CITY_OUT_OF_REGION` | 400 | Thành phố ngoài danh sách |
| `BRANCH_COUNTRY_FIXED` | 400 | Đổi chi nhánh hoặc phòng sang nước khác |
| `UNAUTHENTICATED` | 401 | Không có token, hoặc sai `X-Gateway-Auth` |
| `FORBIDDEN` | 403 | Chi nhánh, phòng của provider khác |
| `NOT_FOUND` | 404 | |
| `QUANTITY_BELOW_BOOKED` | 409 | Giảm `quantity` xuống dưới số phòng đã đặt |
| `ROOM_ARCHIVED`, `ROOM_HAS_ACTIVE_BOOKINGS` | 409 | |
| `INVALID_IMAGE` | 400 | Không phải JPEG, PNG, WebP; không giải mã được; quá 40 megapixel; cạnh quá 16383 px; JPEG quá 100 lượt quét |
| `IMAGE_TOO_LARGE` | 413 | Một file quá 5 MB |
| `TOO_MANY_IMAGES` | 409 | Quá 10 ảnh |
| `LAST_IMAGE` | 409 | Xóa ảnh cuối cùng (SM-05 T4) |
| `DATA_SHARD_UNAVAILABLE` | 503 | Database không trả lời trong 1 giây |
| `IMAGE_STORAGE_UNAVAILABLE` | 503 | R2 không ghi được (D19 §9) |
| `LOCATIONS_UNAVAILABLE` | 503 | Chưa đọc được danh sách thành phố |
| `SERVICE_UNAVAILABLE` | 503 | Không nén được ảnh |

Ba mã `503` đầu kèm header `X-Dependency-Failure`, để Gateway không tính là service hỏng (D07 §7.2).

Mọi lỗi trả cùng một dạng `{error, requestId}` như các service của I01 và contract với CP. Catalogue, Booking, Rating dùng chung dạng này:

| Trường | Nghĩa |
|---|---|
| `error.code`, `error.message` | Mã ở bảng trên và câu giải thích |
| `error.retryable` | Gửi lại có thể được không |
| `error.details` | Có thì mới gửi, ví dụ `field` |
| `requestId` | Header `X-Request-Id` do Gateway gắn, dùng để tìm log. Không có thì rỗng |

UI chưa có câu dịch cho `BRANCH_COUNTRY_FIXED`, `FORBIDDEN`, `SERVICE_UNAVAILABLE`.

## Ảnh phòng

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19]] S8 và SM-05 T4, T5:

1. Kiểm phòng của provider, đang Active, còn chỗ. Sai thì dừng, chưa xử lý file.
2. Kiểm byte đầu file (không tin tên file), đọc kích thước **trước khi** giải mã để chặn ảnh quá 40 megapixel.
3. Xoay ảnh theo EXIF, vẽ lại thành ảnh mới nên EXIF và GPS mất. Tạo bản cạnh dài 1600 px và 400 px, không phóng to, WebP chất lượng 80.
4. Ghi R2: `rooms/{roomId}/{imageId}.webp` và `-thumb.webp`.
5. Một transaction: khóa phòng, đếm lại, ghi `room_image` và outbox. Lỗi thì xóa object vừa ghi.

- WebP tạo bằng `cwebp` có sẵn trong image Docker, giống logo của Account.
- Xóa ảnh là soft delete, giữ object vì CP được lưu URL.
- Mỗi lúc chỉ xử lý một ảnh, ảnh sau chờ tối đa 5 giây rồi trả `503`. Container 1 GB; ảnh 40 megapixel đủ bốn loại đo được đỉnh 609 MB.
- WebP trên 10 megapixel được `cwebp` thu nhỏ trước, vì thư viện Java đọc cả ảnh sẽ hết bộ nhớ.
- Web không nhận được trả lời thì đọc lại phòng trước khi gửi lại, để không trùng ảnh.
- Giới hạn 5 MB theo SDD 01 và Gateway (6 MB cả request). Issue #277 ghi 10 MB, đã chốt theo SDD (PQ-1307).

## Sự kiện Kafka và outbox

| Topic | Chiều | Khi nào |
|---|---|---|
| `pp.catalogue.branch-changed` | Gửi | Tạo, sửa chi nhánh |
| `pp.catalogue.listing-changed` | Gửi | Tạo, sửa phòng, đổi tiện nghi, thêm hoặc xóa ảnh, lưu trữ (`status=ARCHIVED`) |
| `pp.booking.inventory-changed` | Nhận | Group `pp-catalogue-vn`, `pp-catalogue-th`; tin sai vào `.dlt` |

- Event là ảnh chụp đầy đủ theo [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]], key là ID chi nhánh hoặc phòng, `sourceVersion` tăng theo mỗi lần sửa.
- `correlationId` tạo một lần cho mỗi event, giữ nguyên khi gửi lại. Tra theo phòng, chi nhánh thì dùng `aggregateId`.
- Outbox chỉ là tín hiệu: relay đọc lại chi nhánh, phòng lúc gửi, nên Kafka không nhận bản cũ sau bản mới. Một topic lỗi thì chỉ topic đó dừng. Thiết kế: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay|Outbox relay]].

## Contract với CP

- PP-API-01 `GET /partner/locations/cities`: đúng 12 thành phố, đúng thứ tự (nước, rồi tên).
- Search nhận qua Kafka, group `pp-search-requests`, trả về topic `.response` với cùng key và `correlationId`:

| Request | Có thêm | Trả về |
|---|---|---|
| `ProviderSearchRequest` | | Danh sách provider theo thành phố (PP-API-02) |
| `ProviderSearchRequest` | `providerId` | Chi tiết một provider (PP-API-03) |
| `RoomListingsRequest` | | Phòng còn trống của provider, rẻ trước (PP-API-04) |
| `RoomListingsRequest` | `roomId` | Một phòng (PP-API-05), hết chỗ vẫn trả với số trống bằng 0 |

- Lỗi: `CITY_REQUIRED`, `UNKNOWN_CITY`, `INVALID_DATE_RANGE`, `INVALID_FILTER`, `INVALID_CURSOR`, `PROVIDER_NOT_FOUND`, `ROOM_NOT_FOUND`, `SEARCH_UNAVAILABLE` (được gửi lại).
- Tin sai schema: vào bảng `message_quarantine` của `search_global` (PQ-1501), và CP nhận `INVALID_REQUEST` nếu đọc được `correlationId`. Consumer chạy tiếp. D06 §5.4 cho phép trả lỗi này. CP đồng ý ngày 2026-12-27, mã nằm ở [contract PR #17](https://github.com/RMIT-Squad-9-System-Architecture/squad-9-room-scanner-api-contract/pull/17), chờ merge vào contract 2.0.0.
- `matchMode=ANY` tạm trả `INVALID_FILTER` cho tới Sprint 6, vì trả kết quả của `ALL` sẽ là câu trả lời sai (TD-I03-07).
- Provider không có phòng nào được hiện thì chi tiết trả `PROVIDER_NOT_FOUND`: contract bắt buộc có `lowestPricePerNight`, mà provider này không có giá.

## Ví dụ dữ liệu

Lấy từ bản chạy thử ở laptop.

`POST /api/v1/rooms` gửi lên:

```json
{ "branchId": "00000000-0000-4000-8000-110000000010", "name": "Twin Ocean View", "description": "",
  "roomType": "SINGLE_TWIN_BED", "capacity": 2, "quantity": 6, "price": 55 }
```

`GET /api/v1/rooms/{id}` trả về, sau khi CP đặt 2 phòng:

```json
{ "roomId": "00000000-0000-4000-8000-120000000050", "branchId": "00000000-0000-4000-8000-110000000010",
  "branchName": "Da Nang Riverside", "name": "Twin Ocean View", "roomType": "SINGLE_TWIN_BED",
  "description": "Twin Ocean View: 2 guests, private bathroom, air conditioning.",
  "capacity": 2, "quantity": 6, "available": 4, "price": { "value": 55.0, "currency": "USD" },
  "amenities": ["FREE_WIFI"], "images": [], "status": "ACTIVE", "discountName": null, "activeBookings": 1 }
```

Lỗi khi giảm số phòng xuống 1 mà đã có 2 phòng được đặt:

```json
{ "error": { "code": "QUANTITY_BELOW_BOOKED", "message": "2 rooms are booked, so the quantity cannot be 1",
    "retryable": false, "details": { "quantity": 1, "booked": 2 } },
  "requestId": "7c1e2f0a-5d1b-4a53-9c1e-2f4f0c1d8a11" }
```

Event `pp.catalogue.listing-changed`:

```json
{ "messageId": "08b21faa-a262-44cd-bdeb-a4ee1e9dbd84", "correlationId": "4b2d52e6-6e43-4919-bb7c-ac549636a2d7",
  "type": "ListingChanged", "version": 1, "source": "catalogue", "sentAt": "2026-12-21T04:04:58.283Z",
  "countryCode": "VN", "aggregateId": "00000000-0000-4000-8000-120000000010", "sourceVersion": 1,
  "payload": { "roomId": "00000000-0000-4000-8000-120000000010", "branchId": "00000000-0000-4000-8000-110000000010",
    "providerId": "00000000-0000-4000-8000-000000000101", "status": "ACTIVE", "name": "Deluxe Double",
    "description": "Deluxe Double: 2 guests, private bathroom, air conditioning.", "roomType": "DOUBLE_BED",
    "amenities": ["FREE_WIFI"], "maxGuests": 2, "quantity": 10, "pricePerNight": { "currency": "USD", "value": "48.00" },
    "discountPolicy": null, "coverThumbnailKey": null, "imageObjectKeys": [], "sharedToPms": false } }
```

## 🔗 Liên kết kiến thức
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, Security]]
