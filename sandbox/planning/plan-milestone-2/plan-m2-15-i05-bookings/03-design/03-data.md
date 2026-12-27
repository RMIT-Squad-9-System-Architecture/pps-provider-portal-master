---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🗄️ PLAN-M2-15 - I05 Dữ liệu

> [!abstract] TL;DR
> Ba database: `booking_vn`, `booking_th` theo nước của chi nhánh, và `booking_global` làm sổ tra.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/00-index|03-design]]

## Bảng và shard

| Database | Bảng |
|---|---|
| `booking_global` | `booking_directory`, `room_directory_replica`, `message_quarantine` |
| `booking_vn`, `booking_th` | Bản sao: `provider_replica`, `branch_replica`, `room_replica`. Nghiệp vụ: `booking_quote`, `reservation`, `reservation_guest`, `room_night_inventory`, `workflow_archive`, `escrow_transaction`, `payment_operation`. Kafka: `request_response`, `outbox_message`, `publish_mark` |

Khác ERD (D04):

| Chỗ khác | Vì sao |
|---|---|
| Thêm bảng `branch_replica` thay cho cột `room_replica.branch_ref` | Event phòng chỉ có `branchId`, và có thể đến trước event chi nhánh |
| Thêm bảng `publish_mark` | D06 §6.2: không gửi bản cũ sau bản mới |
| Chưa lưu nơi nhận tiền của provider | Cần khi chuyển tiền cho provider (M2-07.5) |
| `total_amount`, `subtotal` là `NUMERIC(14,2)` | 30 đêm nhân 20 phòng có thể vượt `NUMERIC(10,2)` |

## Migration và index

Flyway chạy khi khởi động: `global/V1__directories.sql`, `V2__message_quarantine.sql`, `V3__booking_binding.sql` (`request_fingerprint`, `touched_at`); `shard/V1__booking_shard.sql`, `V2__business_key_and_erd_columns.sql` (kết quả theo `orderId`, thêm `nights`, `note`, `version` của ERD), `V3__payment_operation.sql` (mỗi lần hoàn tiền một dòng; booking đang chờ hoàn từ trước cũng được tạo dòng), `V4__outbox_sent_index.sql` (xóa tin đã gửi quá 7 ngày), `V5__publish_mark.sql` (phiên bản cuối của mỗi phòng mà Kafka đã nhận; index outbox còn chờ đổi sang `(topic, seq)`). `bookingId` là UUIDv5 sinh từ `orderId`. Mỗi câu SQL tối đa 1 giây (SDD 01 §10). Index: booking theo provider và trạng thái, theo phòng, khách theo `customer_id`, chi nhánh theo provider, outbox còn chờ. Danh sách phân trang bằng keyset.

## Dữ liệu seed

25 booking: `owner.vn` 21 (12 chờ duyệt, 4 đã duyệt, 3 đã hủy, 2 lưu trữ), `owner.th` 4 (mỗi danh sách một). Seed chờ phòng mẫu của Catalogue đến rồi mới thêm. Booking tạo sẵn ở trạng thái đã duyệt, đã hủy **không** gửi kết quả cho CP; nhưng khi lễ tân bấm duyệt một booking mẫu thì có gửi, với `orderId` mà CP không biết. Booking 25 (Mia Schneider) đã hủy và hoàn tiền lỗi, để thử nút gửi lại.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|D04 Booking fields]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]]
