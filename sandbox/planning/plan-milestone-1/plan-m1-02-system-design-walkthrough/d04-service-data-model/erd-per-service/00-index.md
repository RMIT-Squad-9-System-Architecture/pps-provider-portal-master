---
id: PLAN-M1-02
design: D04
tags: [moc, planning, milestone-1, data-model, erd, pps]
aliases: [D04 ERD per Service, ERD per Service]
---
# 🗂️ D04 - ERD per Service - Mục lục

> [!abstract] Phạm vi
> ERD của Provider Portal chia **mỗi service một file Excalidraw**, cộng một file legend + bảng chung. Mỗi file có legend ở trên cùng nên đọc riêng được. Bảng của service khác mà service này tham chiếu tới (stub, bảng xám "ref only") nằm **ngoài** boundary của service. **Mỗi service được tham chiếu có đúng một khung đại diện** trong view: khung viền đứt mang tên và màu của service đó, chứa tất cả stub của nó; nét đứt đi xuyên qua cạnh boundary. Bản hiện tại: **draft v0.2.1** (file vẫn giữ hậu tố `-v02`; v0.2.1 Tran Dinh Hai vẽ 2026-11-29, Bách approve, merge ở PR #102 ngày 2026-11-29). Bản tổng [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw|ERD all services]] chỉ đặt 7 file này cạnh nhau; tất cả sinh từ cùng một nguồn dữ liệu. Các cột và bảng [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05]] đề xuất thêm chỉ mới có trong field guide; đã được duyệt (PQ-46, PQ-54 ngày 2026-12-02; PQ-62 ngày 2026-11-30), cần vẽ thêm vào bộ hình này, không làm bản v03 riêng. Phần đã chốt đã vẽ ở v0.2.1: URL ảnh công khai (CP P1), `PARTNER_COLLECTED` và cột thanh toán cho NULL ở `reservation` (PQ-13, PQ-43), `room_directory_replica` (PQ-43), `total_amount` và `currency` ở `pms_forwarded_booking` (PQ-43), `partner_rating_snapshot` theo `provider_id` (D18-2).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index|D04 Index]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]

## 📚 Danh sách

| # | File | Nội dung | Review |
|---|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-v02.excalidraw\|Legend + Common tables]] | Ký hiệu crow's foot, cột khóa `PK FK UK SK RF`, kiểu dữ liệu, tag shard; `outbox_message`, `processed_message` có trong mọi DB | Mọi người đọc trước |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-erd-v02.excalidraw\|Account Service]] | Tài khoản provider, hồ sơ, SSO, token kích hoạt/refresh, login sai và khóa, `country_shard_map`, directory, chuyển shard | Cụm A - S1-17 (#21) |
| 03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-erd-v02.excalidraw\|Catalogue Service]] | Branch, phòng, ảnh (object key R2), tiện ích, gói giảm giá, `country`/`city`, bảng archive, directory | Cụm B - S1-18 (#22) |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-erd-v02.excalidraw\|Search Service]] | Read model (`*_doc`) nhận từ Kafka, phòng trống theo đêm, snapshot rating, directory. Hình chưa vẽ Elasticsearch 🎁 (D05 §7) | Cụm B - S1-18 (#22) |
| 05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-erd-v02.excalidraw\|PMS Integration Service]] | Gói PMS 200 USD/năm và thanh toán, phòng chia sẻ sang PMS, booking do PMS chuyển tới, snapshot rating đối tác | Cụm B - S1-18 (#22) |
| 06 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw\|Booking Service]] | Reservation, quote, khách, tồn kho theo đêm, replica, escrow, payment operation, archive workflow, directory | Cụm C - S1-19 (#23) |
| 07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-erd-v02.excalidraw\|Rating Service]] | Yêu cầu rating và bản sao thống kê do CP tính (tổng, theo tiêu chí, lựa chọn có sẵn, review) | Cụm C - S1-19 (#23) |
| 08 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-erd-v02.excalidraw\|Event Notification Service]] | Lịch gửi thông báo theo favorite, gợi ý event và provider được gợi ý | Cụm C - S1-19 (#23) |

## 📖 Field guide theo view

Mỗi view có một note giải thích **mục đích từng trường** (khóa, kiểu, mục đích, requirement), từng quan hệ (bản số, nét, cột nối) và stub/store. Khóa và kiểu sinh từ cùng nguồn với file Excalidraw nên khớp từng cột. 🎁 = phục vụ bonus feature ([[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]]).

| # | Field guide | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide\|Legend + Common tables fields]] | Cách đọc ký hiệu, cột khóa, kiểu, tag vị trí, mẫu thiết kế; từng trường của `outbox_message`, `processed_message` |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-field-guide\|Account Service fields]] | 10 bảng: tài khoản, hồ sơ, SSO, token, login sai/khóa, directory, chuyển shard + 3 store |
| 03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide\|Catalogue Service fields]] | 9 bảng: gói giảm giá, country/city, branch, phòng, archive, ảnh, tiện nghi, room directory |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/04-search-service-field-guide\|Search Service fields]] | 6 bảng read model: document (`ALL` + đường lùi FTS 🎁), rating snapshot, tồn kho theo đêm, provider shard directory; Elasticsearch ở mục store |
| 05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide\|PMS Integration Service fields]] | 5 bảng: gói PMS, thanh toán gói, publication, booking từ PMS, rating đối tác |
| 06 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide\|Booking Service fields]] | 11 bảng: replica, tồn kho, quote, reservation, khách, archive quy trình, escrow 🎁, payment operation 🎁, directory, room directory replica |
| 07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-field-guide\|Rating Service fields]] | 6 bảng: request, rating tổng, kết quả thống kê, review, hạng mục con, lựa chọn soạn sẵn |
| 08 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-field-guide\|Event Notification Service fields]] | 3 bảng 🎁: lịch theo favorite, thông báo, provider được gợi ý |

## 🧭 Thứ tự đọc

```mermaid
flowchart TB
    L["01 Legend + Common tables"] --> A["02 Account"]
    A --> C["03 Catalogue"] --> S["04 Search"]
    C --> P["05 PMS Integration"]
    A --> B["06 Booking"] --> R["07 Rating"]
    B --> E["08 Event Notification"]
    style L fill:#1F618D,stroke:#154360,color:#ffffff
    style A fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style C fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style S fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style P fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style B fill:#f4ecf7,stroke:#8e44ad,color:#1a1a1a
    style R fill:#f4ecf7,stroke:#8e44ad,color:#1a1a1a
    style E fill:#f4ecf7,stroke:#8e44ad,color:#1a1a1a
```

Mũi tên là thứ tự nên đọc: service ở dưới tham chiếu tới bảng của service ở trên (stub trong khung mang tên service đó). Màu theo cụm review: xanh dương = A, xanh lá = B, tím = C.

## 🔗 Khung đại diện service trong từng file

Mỗi dòng dưới đây là **một** khung trong view; bảng xám liệt kê là các stub nằm chung khung đó.

| File | Khung service được tham chiếu → stub bên trong | Phía đặt |
|---|---|---|
| 02 Account | - (không tham chiếu ra ngoài) | - |
| 03 Catalogue | Account Service → `provider_account` | Trên |
| 04 Search | Account Service → `provider_account` | Trái |
| 04 Search | Catalogue Service → `branch`, `room_listing` | Trái |
| 05 PMS Integration | Account Service → `provider_account` | Trái |
| 05 PMS Integration | Catalogue Service → `room_listing` | Trái |
| 05 PMS Integration | Booking Service → `reservation` | Phải |
| 06 Booking | Catalogue Service → `room_listing` | Trên |
| 06 Booking | Account Service → `provider_account` | Trên |
| 06 Booking | Customer Portal → `customer_order`, `customer_account` | Dưới |
| 06 Booking | PMS Integration Service → `pms_forwarded_booking` | Dưới |
| 07 Rating | Account Service → `provider_account` | Trái |
| 07 Rating | Customer Portal → `review` | Dưới |
| 08 Event Notification | Customer Portal → `event_favorite` | Trái |
| 08 Event Notification | Account Service → `provider_account` | Phải |

> [!note] Booking - `customer_account`
> Để `customer_order` và `customer_account` chung một khung Customer Portal, `customer_account` chuyển từ bên phải xuống dưới; nét đứt `customer_account` → `reservation_guest.customer_id` chạy theo hành lang ngay ngoài cạnh phải boundary rồi vào bảng từ bên phải.

## 🔍 Kiểm tra đã chạy

| File | Text element | Tổng element | Đường cắt bảng | Đường cắt nhau |
|---|---|---|---|---|
| 01 Legend + Common | 24 | 55 | 0 | 0 |
| 02 Account | 70 | 205 | 0 | 0 |
| 03 Catalogue | 67 | 200 | 0 | 0 |
| 04 Search | 63 | 165 | 0 | 0 |
| 05 PMS Integration | 57 | 155 | 0 | 0 |
| 06 Booking | 100 | 290 | 0 | 1 |
| 07 Rating | 56 | 146 | 0 | 0 |
| 08 Event Notification | 41 | 107 | 0 | 0 |
| Bản tổng | 394 | 1106 | 0 | 1 |

- v0.2.1 (2026-11-29): `room_directory_replica` nối từ stub `room_listing` có sẵn (b17), `partner_rating_snapshot` nối từ stub `provider_account` có sẵn (m7, vòng ra mép trái); không thêm khung hay stub nào, số đường cắt giữ nguyên.
- S2-04 (2026-11-29), theo tên bảng CP gửi ở [CP issue #6](https://github.com/8Knights-Squad-System-Architecture/cps-customer-portal-master/issues/6): stub `order` → `customer_order`, `customer` → `customer_account` (khóa giữ nguyên); `partner_squad_code` → `VARCHAR(10)`; cột `pms_booking_id`, `partner_squad_code` gắn nhãn "proposed, waiting for Squad 10"; bản tổng lưu dạng `json` thường (không `compressed-json`) để CP copy element và đọc diff. "ERD v03" CP đang chờ là bộ v0.2.1 này.
- Sửa lỗi hiển thị (2026-11-29, ở hình tổng và cả 8 file riêng): bản merge ở PR #102 có sọc nền đè mất dòng `currency` (`pms_forwarded_booking`) và `updated_at` (`room_directory_replica`); sọc nền được tính lại theo từng dòng chữ và nằm dưới chữ. Các file riêng còn bị lệch sọc sẵn từ v0.2 (sọc cách theo dòng cao 17,5 px, chữ cao 16,1 px), nay cũng đã canh lại; không đổi bảng, cột hay quan hệ.
- SM-17 T8 (2026-11-29, Luong Chi Bach chọn, Tran Dinh Hai sửa ở PR #100): 9 cột của `pms_forwarded_booking` cho `NULL` (`publication_id`, `guest_snapshot`, `check_in`, `check_out`, `quantity`, `adults`, `children`, `total_amount`, `currency`), kèm `CHECK` ở field guide 05 §3.4; sửa ở ERD 05 và hình tổng.
- D18-7, D18-8 (2026-11-29, Tran Dinh Hai; Luong Chi Bach giao ERD và data model): ERD 05 và hình tổng thêm `listing_replica`, `branch_replica`, `provider_replica`, stub `branch` trong khung Catalogue và ba đường m8 → m10; `partner_rating_snapshot` chuyển xuống dưới. ERD 06 và hình tổng: `booking_quote` thêm `source`, `membership_tier` cho `NULL`. Chờ Bach review.
- Mỗi service được tham chiếu đúng một khung; khung cách boundary ít nhất 20 px và không chồng nhau; không đường nào cắt khung của service khác, chữ tiêu đề service hay chữ tên khung.
- Mọi id text đúng 8 ký tự, tách đúng bằng regex `\s\^(.{8})[
]+` của plugin, nội dung khớp `originalText`; không emoji; id element không trùng.
- Mọi file là tên mới, chưa từng mở trong Obsidian; theo dõi hash 21 giây không đổi, khối dữ liệu vẫn là `json`.
- **Chưa** thấy plugin render thật trong Obsidian: mở từng file một lần để xác nhận.
- Sửa model thì sinh lại **cả 8 file và bản tổng** từ cùng nguồn, ghi sang tên mới để Obsidian không ghi đè.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw|ERD all services]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis|D04 Pending Decisions]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Design Conventions]]
- [[obsidian-skills/05-excalidraw|Excalidraw rules]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/01-legend-and-common-tables-field-guide|Field guide - Legend + Common tables]]
