---
id: HO-M2-30
tags: [handoffs, milestone-2, infrastructure, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 🔐 HO-M2-30 - Danh sách quyền Kafka và giải thích

> [!abstract] TL;DR
> Sau khi khóa quyền, mỗi service đăng nhập Kafka bằng tài khoản riêng và chỉ dùng được đúng các topic trong danh sách này. Có 8 tài khoản mới của PP, 6 tài khoản của CP và 1 của Shared PMS. Script đã viết và thử trên laptop. Quyền **chưa bật trên server**.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/02-permission-list/00-index|Danh sách quyền]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-kafka-overview|QA-01: Vụ Kafka này là thế nào?]]

> [!note] Bản nào là gốc?
> Bản đang áp dụng là file `machines/m4-shared/kafka/access.txt` trong repo `pps-deploy`. File này viết lại cho dễ đọc và giải thích lý do. Hai bên khác nhau thì theo `access.txt` và sửa file này.

## 1. Đọc danh sách thế nào?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/02-permission-list/01-1-booking-example.excalidraw.png]]

| Từ | Nghĩa |
|---|---|
| **Đọc** | Service nhận tin từ topic. Phải có thêm quyền dùng **group** thì mới đọc được |
| **Ghi** | Service gửi tin vào topic |
| **Group** | Tên nhóm đọc. Kafka nhớ nhóm này đã đọc tới tin nào. Dùng group của service khác thì có thể lấy mất tin của họ |
| **`transactional.id`** | Tên dùng khi service gửi nhiều tin thành một khối: vào hết hoặc không tin nào vào |
| **`.dlt`** | Topic ghi lại tin hỏng. Service đọc topic `pp.*` nào thì được ghi vào `.dlt` của topic đó |
| **Giới hạn ghi** | Số KiB tối đa mỗi giây. Vượt thì Kafka làm chậm lại, không bỏ tin |

Quyền đọc và ghi đều kèm quyền **xem thông tin** topic (`Describe`), vì service cần biết topic có mấy partition.

## 2. Nhìn nhanh 7 service của PP

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-5-permission-matrix.excalidraw.png]]

**Không service nào của PP được tạo, xóa hay sửa topic.** Người quản trị tạo topic bằng script từ `topics.txt`.

## 3. Quyền của từng service PP

### 3.1 `pp-account` (Account)

| Quyền | Topic | Dùng để làm gì |
|---|---|---|
| Ghi | `pp.account.provider-changed` | Báo khi provider đổi tên, logo hay thông tin nhận tiền |

- **Group:** Không có
- **`transactional.id`:** `pp.account.provider-changed`
- **Giới hạn ghi:** 128 KiB mỗi giây
- **Lưu ý:** Account không đọc topic nào.

### 3.2 `pp-catalogue` (Catalogue)

| Quyền | Topic | Dùng để làm gì |
|---|---|---|
| Đọc | `pp.booking.inventory-changed` | Biết phòng còn đơn không; nhận trả lời của Booking khi lưu trữ phòng |
| Ghi | `pp.catalogue.branch-changed`<br>`pp.catalogue.listing-changed` | Báo khi chi nhánh hoặc phòng thay đổi |
| Ghi tin lỗi | `pp.booking.inventory-changed.dlt` | Ghi lại tin đọc không được |

- **Group:** `pp-catalogue-vn`, `pp-catalogue-th`
- **`transactional.id`:** Bắt đầu bằng `catalogue.`
- **Giới hạn ghi:** 256 KiB mỗi giây

### 3.3 `pp-search` (Search)

| Quyền | Topic | Dùng để làm gì |
|---|---|---|
| Đọc | `pp.account.provider-changed`<br>`pp.catalogue.branch-changed`<br>`pp.catalogue.listing-changed`<br>`pp.booking.inventory-changed`<br>`pp.rating.summary-updated` | Giữ bản sao để tìm phòng nhanh |
| Đọc | `rs.search.providers.request`<br>`rs.search.rooms.request` | CP gửi yêu cầu tìm kiếm |
| Ghi | `rs.search.providers.response`<br>`rs.search.rooms.response` | Trả kết quả tìm kiếm cho CP |
| Đọc | `pp.search.top-providers.request` | Event hỏi provider tốt nhất trong thành phố |
| Ghi | `pp.search.top-providers.response` | Trả lời Event |
| Ghi tin lỗi | `.dlt` của 6 topic `pp.*` ở trên mà Search đọc | Ghi lại tin đọc không được |

- **Group:** `pp-search-vn`, `pp-search-th`, `pp-search-requests`
- **`transactional.id`:** Không dùng
- **Giới hạn ghi:** 3072 KiB mỗi giây
- **Lưu ý:** Search có mức ghi cao nhất vì kết quả tìm kiếm là loại tin lớn nhất.

### 3.4 `pp-booking` (Booking)

| Quyền | Topic | Dùng để làm gì |
|---|---|---|
| Đọc | `pp.account.provider-changed`<br>`pp.catalogue.branch-changed`<br>`pp.catalogue.listing-changed` | Giữ bản sao provider, chi nhánh, phòng để tính giá |
| Đọc | `rs.booking.quote.request`<br>`rs.booking.create.request`<br>`rs.booking.cancel.request`<br>`rs.booking.eligibility.request` | CP xin báo giá, đặt, hủy, và hỏi khách có được review không |
| Ghi | `rs.booking.quote.response`<br>`rs.booking.create.response`<br>`rs.booking.cancel.response`<br>`rs.booking.eligibility.response` | Trả lời CP |
| Ghi | `rs.booking.outcome` | Báo CP khi đơn được duyệt, bị hủy hay tiền thay đổi |
| Ghi | `pp.booking.inventory-changed` | Báo số phòng trống thay đổi |
| Ghi | `pp.booking.status-changed`<br>`pp.booking.payment-outcome` | Báo PMS Integration về đơn và tiền |
| Đọc | `pp.pms.quote.request`<br>`pp.pms.booking-create.request`<br>`pp.pms.booking-cancel.request` | PMS Integration xin báo giá, đặt, hủy |
| Ghi | `pp.pms.quote.response`<br>`pp.pms.booking-create.response`<br>`pp.pms.booking-cancel.response` | Trả lời PMS Integration |
| Ghi tin lỗi | `.dlt` của 6 topic `pp.*` ở trên mà Booking đọc | Ghi lại tin đọc không được |

- **Group:** `pp-booking-vn`, `pp-booking-th`, `pp-booking-requests`
- **`transactional.id`:** Bắt đầu bằng `booking.`
- **Giới hạn ghi:** 1024 KiB mỗi giây
- **Lưu ý:** Code trên `main` chưa dùng `pp.booking.status-changed` và các topic `pp.pms.*`. PP cấp trước để I07 không bị chặn.

### 3.5 `pp-rating` (Rating)

| Quyền | Topic | Dùng để làm gì |
|---|---|---|
| Ghi | `rs.rating.statistics.request`<br>`rs.rating.summaries.request`<br>`rs.rating.reviews.request` | Hỏi CP điểm và review của provider |
| Đọc | `rs.rating.statistics.response`<br>`rs.rating.summaries.response`<br>`rs.rating.reviews.response` | Nhận trả lời của CP |
| Ghi | `pp.rating.summary-updated` | Báo Search điểm mới |

- **Group:** `pp-rating-responses`
- **`transactional.id`:** Bắt đầu bằng `rating.`
- **Giới hạn ghi:** 256 KiB mỗi giây
- **Lưu ý:** Rating không ghi `.dlt` nào: tin hỏng từ CP nằm trong bảng quarantine của Rating.

### 3.6 `pp-event` (Event Notification)

| Quyền | Topic | Dùng để làm gì |
|---|---|---|
| Đọc | `pp.account.provider-changed` | Lấy tên và logo provider |
| Đọc | `rs.event.favorite` | CP báo khách thích hoặc bỏ thích một sự kiện |
| Ghi | `pp.search.top-providers.request` | Hỏi Search provider tốt nhất |
| Đọc | `pp.search.top-providers.response` | Nhận trả lời của Search |
| Ghi | `rs.event.notification` | Gửi gợi ý cho CP |
| Ghi tin lỗi | `rs.event.favorite.dlt`<br>`pp.account.provider-changed.dlt`<br>`pp.search.top-providers.response.dlt` | Ghi lại tin đọc không được |

- **Group:** `pp-event-main`, `pp-event-favorites`, `pp-event-responses`
- **`transactional.id`:** Không dùng
- **Giới hạn ghi:** 128 KiB mỗi giây
- **Lưu ý:** Quyền đọc `pp.account.provider-changed`, ghi `.dlt` của nó và group `pp-event-main` được cấp trước cho phần code chưa viết. Đường gửi gợi ý cho CP đang tắt cho tới khi bật S6-11.

### 3.7 `pp-pms` (PMS Integration)

| Quyền | Topic | Dùng để làm gì |
|---|---|---|
| Đọc | `pp.account.provider-changed`<br>`pp.catalogue.branch-changed`<br>`pp.catalogue.listing-changed` | Biết provider, chi nhánh, phòng để đăng lên Shared PMS |
| Đọc | `pp.booking.status-changed`<br>`pp.booking.payment-outcome` | Biết đơn và tiền thay đổi để báo Shared PMS |
| Ghi | `pp.pms.quote.request`<br>`pp.pms.booking-create.request`<br>`pp.pms.booking-cancel.request` | Xin Booking báo giá, đặt, hủy |
| Đọc | `pp.pms.quote.response`<br>`pp.pms.booking-create.response`<br>`pp.pms.booking-cancel.response` | Nhận trả lời của Booking |
| Đọc | `pms.listing.publish.response`<br>`pms.listing.withdraw.response` | Kết quả đăng và gỡ phòng |
| Đọc | `pms.reservation.quote.request`<br>`pms.reservation.create.request`<br>`pms.reservation.cancel.request` | Squad khác xin báo giá, đặt, hủy phòng của PP |
| Đọc | `pms.rating.response` | Nhận điểm rating |
| Ghi | `pms.listing.publish.request`<br>`pms.listing.withdraw.request` | Đăng và gỡ phòng |
| Ghi | `pms.reservation.quote.response`<br>`pms.reservation.create.response`<br>`pms.reservation.cancel.response` | Trả lời yêu cầu đặt phòng |
| Ghi | `pms.reservation.outcome`<br>`pms.reservation.payment.outcome` | Báo kết quả đơn và tiền |
| Ghi | `pms.rating.request` | Hỏi điểm rating |
| Ghi tin lỗi | `.dlt` của 8 topic `pp.*` ở trên mà PMS Integration đọc | Ghi lại tin đọc không được |

- **Group:** `pp-pms-main`, `pp-pms-status`, `pp-pms-responses`, `pp-pms-partner-requests`, `pp-pms-partner-responses`, `pp-pms-partner-events`
- **`transactional.id`:** Chốt khi viết code I07
- **Giới hạn ghi:** 256 KiB mỗi giây
- **Lưu ý:** Toàn bộ mục này cấp trước theo D06 và Kafka catalog, vì code I07 chưa viết. Khi I07 xong phải so lại.

### 3.8 `pp-monitor` (đo tin dồn)

Tài khoản này chỉ **xem thông tin** topic và group để biết service nào đang đọc chậm. Nó không đọc được nội dung tin của service nào. INF-TD-04 dùng sau.

Ngoại lệ duy nhất là topic thử `pp.healthcheck`: tài khoản này được đọc và ghi, với group `pp-healthcheck`. Script `check-kafka.sh` gửi rồi nhận một tin ở đó để biết Kafka còn chạy.

### 3.9 `pp` (tài khoản cũ)

Hôm nay cả 7 service cùng dùng `pp`. Trong lúc chuyển đổi, `pp` vẫn có quyền để service chưa đổi không bị dừng. Khi không còn ai dùng thì gỡ quyền, rồi xóa tài khoản ở bước S8.

## 4. Quyền của Shared PMS

| Tài khoản | Quyền | Group | Giới hạn ghi |
|---|---|---|---|
| `pms` | Đọc, ghi và **tạo** mọi topic bắt đầu bằng `pms.` | `pms` | 5 MiB mỗi giây |

- `pms` được tạo topic vì Shared PMS tự tạo topic lúc khởi động. Contract PMS cho phép điều này.
- `pms` không đọc được topic `pp.*`, `cp.*` hay `rs.*`.
- `pms` chỉ vào được từ Máy 5. Trước khi đóng `pms`, script `audit` so địa chỉ thật trong log Kafka với địa chỉ đã khai.

## 5. Quyền của 6 tài khoản CP

Lam Dao Duc xác nhận bảng này ngày 30/12. Quyền **đọc** của CP gồm cả quyền **tạo** topic đó. Dấu * là phần code CP chưa có trên `main`, PP cấp trước.

| Tài khoản | Đọc | Ghi | Group | Giới hạn ghi |
|---|---|---|---|---|
| `cp-search-service` | `rs.search.providers.response`<br>`rs.search.rooms.response`<br>`pms.search.cities.response`<br>`pms.search.providers.response`<br>`pms.search.rooms.response` | `rs.search.providers.request`<br>`rs.search.rooms.request`<br>`pms.search.cities.request`<br>`pms.search.providers.request`<br>`pms.search.rooms.request` | Bắt đầu bằng `cp-search-service-` | 128 KiB |
| `cp-order-service` | `rs.booking.quote.response`<br>`rs.booking.create.response`<br>`rs.booking.cancel.response`<br>`rs.booking.outcome`<br>`cp.review.created`<br>`cp.review.archived`<br>`cp.membership.changed`<br>`pms.booking.quote.response` *<br>`pms.booking.create.response` *<br>`pms.booking.cancel.response` *<br>`pms.booking.outcome` * | `rs.booking.quote.request`<br>`rs.booking.create.request`<br>`rs.booking.cancel.request`<br>`cp.order.outcome`<br>`pms.booking.quote.request` *<br>`pms.booking.create.request` *<br>`pms.booking.cancel.request` * | Bắt đầu bằng `cp-order-service-`<br>`cp-order-booking-outcomes`<br>`cp-order-provider-reviews`<br>`cp-order-memberships`<br>`cp-order-pms-outcomes` * | 96 KiB |
| `cp-review-service` | `rs.rating.statistics.request`<br>`rs.rating.summaries.request`<br>`rs.rating.reviews.request`<br>`rs.booking.eligibility.response`<br>`cp.order.outcome`<br>`pms.rating.summaries.request`<br>`pms.rating.reviews.request`<br>`pms.rating.partner-summaries.response`<br>`pms.rating.partner-reviews.response` | `rs.rating.statistics.response`<br>`rs.rating.summaries.response`<br>`rs.rating.reviews.response`<br>`rs.booking.eligibility.request`<br>`cp.review.created`<br>`cp.review.archived`<br>`pms.rating.summaries.response`<br>`pms.rating.reviews.response`<br>`pms.rating.partner-summaries.request`<br>`pms.rating.partner-reviews.request` | `cp-review-service`<br>Bắt đầu bằng `cp-review-service-` | 704 KiB |
| `cp-premium-service` | `rs.event.notification` | `cp.notification.requested`<br>`rs.event.favorite`<br>`cp.membership.changed` * | `cp-premium-event-notification` | 48 KiB |
| `cp-identity-service` | Không có | `cp.account.registered`<br>`cp.account.locked` | Không có | 24 KiB |
| `cp-notification-service` | `cp.account.registered`<br>`cp.account.locked`<br>`cp.notification.requested`<br>`cp.order.outcome` | Không có | `cp-notification` | 24 KiB |

- `cp-premium-service` được tạo cả `rs.event.favorite`, dù chỉ ghi vào đó. Contract giao CP tạo hai topic `rs.event.*` này.
- `cp-order-booking-outcomes` có chữ "s" ở cuối, theo code CP đang chạy.
- CP không đọc hay ghi được topic `pp.*`. PP không đọc hay ghi được topic `cp.*`.

## 6. Vì sao tổng giới hạn ghi là các số này?

- **PP:** 3072 + 1024 + 3 × 256 + 2 × 128 = 5120 KiB, đúng 5 MiB contract cho PP.
- **CP:** 704 + 128 + 96 + 48 + 2 × 24 = 1024 KiB, đúng 1 MiB contract cho CP.

## 7. Khi nào phải sửa danh sách?

| Chuyện xảy ra | Phải làm |
|---|---|
| Một service cần topic hoặc group mới | Thêm vào `access.txt` và file này, chạy `grant` trên Máy 4, **trước khi** deploy service đó. Không phải khởi động lại Kafka |
| CP đổi topic, group hoặc tài khoản | Lam Dao Duc báo PP, hai team cùng review PR |
| Code I07 viết xong | So lại mục 3.4 và 3.7 với code |
| Đổi thứ nằm trong contract (tên topic, ai đọc, ai ghi, tổng giới hạn ghi) | Cập nhật repo contract, CP phải đồng ý |

**Dấu hiệu thiếu quyền:** log của service có `TopicAuthorizationException` hoặc `GroupAuthorizationException`. Service có thể vẫn báo "healthy", nên phải xem log. Cấp thêm quyền xong phải khởi động lại service đó, vì nó đã ngừng đọc từ lúc bị từ chối.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-cp-permission-list|QA-03: CP cần những quyền nào?]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
