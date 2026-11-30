---
id: PLAN-M1-02
design: D18
tags: [planning, milestone-1, design-walkthrough, pms, integration, traceability, pps]
aliases: [D18 Field Trace, Truy vết trường PMS]
status: Draft
created: 2026-11-29
---
# 🔎 D18 - Truy vết từng trường qua PMS

> [!abstract] Tóm tắt
> Kiểm ngày 2026-11-29, cập nhật 2026-11-30, xem mỗi trường mà Customer Portal (phần Search và Booking của PMS contract, `pms-master` PR #5, PR #6) và Squad 10 cần có **đi được từ nơi sở hữu tới đối tác** không: nguồn, message, nơi lưu ở PP. Contract PP, ERD, state machine (D18-7 → D18-9) và message trong catalog Kafka (sửa 2026-11-30, chờ Tran Nhat Minh review) đã đủ trường. Đây là kiểm trên tài liệu, **chưa chạy thử**; phía Shared PMS và Squad 10 còn việc chờ (§5, §6).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft|PMS contract - Provider Portals]]

Cột **Đường đi**: ✅ message trong catalog đã chở đủ · 🔁 Booking Relay trên PMS tự điền.

## 1. Đăng phòng và tìm kiếm

| Trường đối tác cần | Nguồn sở hữu | Message vào PMS Integration | Lưu ở PMS Integration | Đường đi |
|---|---|---|---|---|
| `roomId`, tên, loại phòng, mô tả, tiện nghi, `maxGuests`, tổng số phòng, giá gốc, ảnh | Catalogue | `pp.catalogue.listing-changed` | `listing_replica` | ✅ |
| `providerId`, tên, loại, logo, mô tả, website, điện thoại công khai | Account | `pp.account.provider-changed` | `provider_replica` | ✅ |
| `branchId`, tên branch, địa chỉ, `cityCode`, `countryCode`, `timeZone` | Catalogue | `pp.catalogue.branch-changed` | `branch_replica` | ✅ |
| `city.name` | Catalogue (`city.name`) | `pp.catalogue.branch-changed` | `branch_replica.city_name` | ✅ `cityName` đã có trong payload |
| URL ảnh, URL logo | Ghép từ object key và URL công khai của R2 | - | Chỉ lưu key | ✅ cần biến cấu hình URL |
| `subscriptionValidTo` | PMS Integration | - | `pms_subscription.valid_to` (gói nối tiếp thì lấy hạn mới) | ✅ |
| `listingVersion` | PMS Integration | - | `shared_room_publication.listing_version` | ✅ |
| `rating` | CP Squad 10 qua Rating Sharing | - | Không từ PP | 🔁 |

## 2. Báo giá

| Trường | Nguồn | Message nội bộ | Lưu | Đường đi |
|---|---|---|---|---|
| Request: `roomId`, `checkIn`, `checkOut`, `quantity` | Squad đặt | `pp.pms.quote.request` | - | ✅ đã bỏ `adults`, `children` |
| `quoteId`, `total`, `expiresAt` | Booking | `pp.pms.quote.response` | `booking_quote` (`source = PMS_PARTNER`) | ✅ |
| `nights`, `pricePerNight`, `subtotal`, ngày, `quantity` | Booking | `pp.pms.quote.response` | `booking_quote` | ✅ |
| `discount` | - | - | `applied_discount` `NULL` | ✅ luôn `null` |

## 3. Đặt phòng

| Trường | Nguồn | Message nội bộ | Lưu | Đường đi |
|---|---|---|---|---|
| `pmsBookingId` | PMS | `pp.pms.booking-create.request` | `pms_forwarded_booking`, `reservation.pms_booking_id` | ✅ |
| `quoteId`, `roomId` | Squad đặt | như trên | `reservation.quote_id`, `room_id` | ✅ |
| Ngày ở, `quantity` | Squad đặt | như trên | `pms_forwarded_booking`, `reservation` | ✅ |
| `adults`, `children` | Squad đặt | như trên | `pms_forwarded_booking`, `reservation` | ✅ |
| Tên, email, điện thoại, quốc gia của khách | Squad đặt | như trên | `guest_snapshot`, `reservation_guest` | ✅ |
| `payment.amount`, `capturedAt`, squad thu | Squad đặt | như trên | `total_amount`, `reservation.captured_at`, `partner_squad_code` | ✅ mã squad lấy từ `pms_forwarded_booking` |
| Response: `bookingId`, `status` | Booking | `pp.pms.booking-create.response` | `pms_forwarded_booking.booking_id` | ✅ |
| Response: ngày, số khách, `total`, người hủy, lý do, thời điểm | Booking | như trên | `reservation` | ✅ |
| `orderId`, `squadCode`, tên provider, branch, phòng | Booking Relay | - | Bản sao trên PMS | 🔁 |
| Mã lỗi theo contract §5.2 | Booking | như trên | - | ✅ bảng mã ở catalog §6 |

## 4. Quyết định, hủy, rating

| Luồng | Nguồn và message | Lưu | Đường đi |
|---|---|---|---|
| Lễ tân duyệt hoặc từ chối | Booking, `pp.booking.status-changed` | `pms_forwarded_booking.status`, `decided_at` | ✅ |
| Khách đối tác hủy | `pp.pms.booking-cancel.request` | `reservation` (SM-08 T8, T9) | ✅ |
| Hủy trước khi có booking, hoặc create quá hạn | PMS Integration | Dòng `CANCELLED` không có `booking_id` (SM-17 T8, T1c) | ✅ |
| Tóm tắt rating đối tác | `pms.rating.snapshot` | `partner_rating_snapshot` | ✅ |
| Gia hạn gói | SM-14 T2 → SM-16 T3 | `pms_subscription` | ✅ |

## 5. Phía PMS, không nằm trong database của PP

| Việc | Ghi ở |
|---|---|
| Booking Relay xóa thông tin khách sau kết quả cuối (D18-11) | Contract §2 |
| Bản ghi thanh toán giữa hai squad (D18-12) | Contract §8 |
| Đối soát, log và cảnh báo (D18-6) | Contract §5.5 |
| Lưu mỗi outcome đã gửi (không giữ chữ tự do) và gửi lại khi bên đặt yêu cầu (D18-15) | Contract §5.5 |

## 6. Còn chờ ngoài PP

| Việc | Ai |
|---|---|
| Squad 10: Nhóm 20 đồng ý chở đủ trường đăng phòng (`pms-master` PR #5, 2026-11-29); Nhóm 19 chưa trả lời | Squad 10 |
| CP đổi `NOT_FOUND` thành `BOOKING_NOT_FOUND`, sửa điều kiện `NOT_DUE`, thêm câu xóa thông tin khách vào kế hoạch PMS | Team 18 |
| K88: đã đối chiếu với `pms-master` PR #6 (`8cdac34`) ngày 2026-11-30, Team 17 đồng ý (D18-13, contract §5.5 bước 6); còn chờ trả lời trên PR #6 | Team 17 |
| Phần Provider Portals trên `pms-master` còn thiếu: chép đủ kiểu dữ liệu dùng chung và ví dụ JSON cho từng message (TW-U04) | Team 17 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough|D18 Walkthrough]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|PP Kafka message catalog]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|Field Guide 05]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|Field Guide 06]]
