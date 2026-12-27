---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🗄️ PLAN-M2-13 - I03 Dữ liệu

> [!abstract] TL;DR
> Ba database: `catalogue_vn`, `catalogue_th` theo nước của chi nhánh, và `catalogue_global` làm sổ tra ID nằm ở shard nào.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/00-index|03-design]]

## Bảng và shard

| Database | Bảng |
|---|---|
| `catalogue_global` | `branch_directory`, `room_directory` |
| `catalogue_vn`, `catalogue_th` | `country`, `city`, `branch`, `room_listing`, `room_amenity`, `room_image`, `archived_room_listing`, `outbox_message`, `publish_mark` |

| `search_global` | `provider_shard_directory`, `room_directory_replica` |
| `search_vn`, `search_th` | `provider_search_doc`, `branch_search_doc`, `room_search_doc`, `rating_summary_snapshot`, `room_inventory_snapshot`, `room_night_availability`, `index_outbox` |

Khác ERD (D04):

| Chỗ khác | Vì sao |
|---|---|
| Thêm `room_listing.booked_quantity`, `inventory_version` | Số đã đặt lấy từ Booking để tính số trống (PQ-1303) |
| Thêm `outbox_message.seq` | Giữ thứ tự gửi khi hai dòng cùng thời điểm |
| Thêm bảng `publish_mark` | Phiên bản cuối của mỗi key mà Kafka đã nhận (D06 §6.2) |
| Search: thêm `status`, bỏ khóa ngoại | Phòng có thể đến trước chi nhánh; giữ phiên bản của dòng đã gỡ |
| Search: thêm `room_inventory_snapshot` | Biết Booking đã gửi số liệu đến ngày nào; ngoài khoảng đó không coi là còn phòng |
| Search: `index_outbox` một dòng mỗi phòng, xong thì xóa | Chỉ trạng thái mới nhất cần vào index, nên không cần cột `PUBLISHED` |
| Search: chưa có `search_vector` | Thuộc `ANY` (Sprint 6) |

## Migration và index

Flyway chạy khi service khởi động, cho cả ba database.

| File | Nội dung |
|---|---|
| `global/V1__directories.sql` | Hai bảng tra |
| `shard/V1__catalogue_shard.sql` | Bảng chính, outbox, 2 nước, 12 thành phố |
| `shard/V2__archive_and_inventory.sql` | Bảng archive, phiên bản inventory |
| `shard/V3__booked_rooms.sql` | Số phòng đã đặt |
| `shard/V6__outbox_sent_index.sql`, `global/V3__outbox_sent_index.sql` | Index để xóa tin đã gửi quá 7 ngày |
| `shard/V7__publish_mark.sql` | Bảng `publish_mark`; index outbox còn chờ đổi sang `(topic, seq)` |
| Search: `global/V1__search_global.sql`, `shard/V1__search_shard.sql` | Các bảng của Search ở trên |

Index: chi nhánh theo provider, phòng theo chi nhánh, outbox còn chờ gửi theo topic. Danh sách phòng phân trang bằng keyset, không dùng `OFFSET`.

## Dữ liệu seed

4 chi nhánh, 14 phòng của `owner.vn`, `owner.th`, giống dữ liệu mock, giá USD. Seed đi qua service nên có event cho Search, Booking, PMS. ID cố định: chạy lại không nhân bản và không ghi đè dòng đã sửa. Bật bằng `PPS_SEED_ENABLED`. Mỗi phòng có 2 ảnh do code tự vẽ; chưa cấu hình R2 thì bỏ qua ảnh.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide|D04 Catalogue fields]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]]
