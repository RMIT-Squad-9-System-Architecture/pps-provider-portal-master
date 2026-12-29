---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, communication, pps]
aliases: [Form quyền Kafka của CP]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# Xác nhận quyền Kafka của Customer Portal

| Từ | Luong Chi Bach, Provider Portal |
|---|---|
| **Đến** | Lam Dao Duc, Customer Portal |
| **Về việc** | Bật phân quyền trên Kafka dùng chung (Máy 4) |
| **Hạn trả lời** | **18:00 ngày 01/01/2027** |

> **Cách điền:** chỉ điền vào cột **CP trả lời**. Đồng ý thì ghi "Đúng".

## Tóm tắt

- **Việc gì:** ngày 02/01, Kafka chuyển từ "có tài khoản là dùng được mọi topic" sang "chỉ dùng được phần đã cấp", theo mục 3 của `00-conventions.md` trong contract.
- **Ảnh hưởng tới CP:** quyền nào thiếu trong bảng sẽ bị chặn. Kafka khởi động lại hai lần.
- **CP cần làm:** trả lời bốn mục dưới đây. Không cần đổi mật khẩu.

![Hình 1](./fig-1-overview.png)

## 1. Bảng quyền

Danh sách topic và group của từng tài khoản nằm ở **Phụ lục** cuối trang.

| Tài khoản | CP trả lời (Đúng, hoặc ghi chỗ cần sửa) |
|---|---|
| `cp-search-service` | Đúng |
| `cp-order-service` | Đúng |
| `cp-review-service` | Đúng |
| `cp-premium-service` | Đúng |
| `cp-identity-service` | Đúng |
| `cp-notification-service` | Đúng |

## 2. Câu hỏi

| # | Câu hỏi | Lựa chọn | CP&nbsp;trả&nbsp;lời&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; |
|---|---|---|---|
| 2.1 | Group đọc `rs.booking.outcome`: contract ghi `cp-order-booking-outcome`, code đang chạy là `cp-order-booking-outcomes`. CP giữ tên nào? | **A.** Giữ tên trong code, CP sửa contract<br>**B.** Đổi code theo contract, ghi ngày lên live | **A.** Giữ `cp-order-booking-outcomes` như code. CP sửa contract |
| 2.2 | `cp.order.confirmed` và `cp.order.cancelled` có trong tài liệu nhưng code không dùng. CP còn cần không? | **A.** Không, PP không cấp<br>**B.** Có, ghi service đọc và ghi | **A.** Không cần. CP đã thay bằng `cp.order.outcome` (K101) |
| 2.3 | Ngoài 6 service, có công cụ nào đăng nhập Kafka bằng tài khoản CP không? | **A.** Không<br>**B.** Có, ghi tên công cụ | **A.** Không |

## 3. Giới hạn tốc độ ghi

Tổng của CP là 1024 KiB mỗi giây (1 MiB, đã thống nhất ngày 28/11). Kafka đặt giới hạn theo từng tài khoản nên cần chia.

| Tài khoản | PP đề xuất (KiB mỗi giây) | CP&nbsp;trả&nbsp;lời&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; |
|---|---:|---|
| `cp-review-service` | 704 | Đúng |
| `cp-search-service` | 128 | Đúng |
| `cp-order-service` | 96 | Đúng |
| `cp-premium-service` | 48 | Đúng |
| `cp-identity-service` | 24 | Đúng |
| `cp-notification-service` | 24 | Đúng |

## 4. Lịch khởi động lại

![Hình 2](./fig-2-process.png)

Khi Kafka khởi động lại, service của cả hai team và PMS tạm mất kết nối.

| # | Nội dung | CP&nbsp;trả&nbsp;lời&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; |
|---|---|---|
| 4.1 | Khung giờ ngày 02/01 CP **không** muốn bị gián đoạn | Tránh trước 18:00. CP trực từ 18:00 đến 23:00 ngày 02/01, PP làm cả hai lần trong khung này và báo trước ít nhất 30 phút cho mỗi lần |
| 4.2 | Người kiểm phía CP sau mỗi lần khởi động lại | Lam Dao Duc. Cấp quyền xong ở lần 1, PP nhắn Lam để restart các service CP có đọc Kafka rồi mới kiểm |
| 4.3 | Người phía CP review PR phân quyền | Lam Dao Duc |

## Người xác nhận

| Họ tên | Ngày giờ | Ghi chú |
|---|---|---|
| Lam Dao Duc | 30/12/2026 04:01 | Đã so bảng quyền với code CP trên `main` (`47d436d`) và PR #74, #111 |

## Phụ lục. Quyền theo từng tài khoản

Nguồn: code CP trên `main` ngày 29/12 (`47d436d`), contract, và hai PR đang mở [#74](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-code/pull/74), [#111](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-code/pull/111).

- Quyền **Đọc** gồm cả quyền tạo topic đó. `cp-premium-service` cũng được tạo `rs.event.favorite`.
- Dấu `*` nghĩa là mọi group bắt đầu bằng phần đứng trước.
- **Sắp có:** code chưa lên `main`, PP cấp trước để CP không bị chặn.

### cp-search-service

| Đọc | Ghi | Group |
|---|---|---|
| `rs.search.providers.response`<br>`rs.search.rooms.response`<br>`pms.search.cities.response`<br>`pms.search.providers.response`<br>`pms.search.rooms.response` | `rs.search.providers.request`<br>`rs.search.rooms.request`<br>`pms.search.cities.request`<br>`pms.search.providers.request`<br>`pms.search.rooms.request` | `cp-search-service-*` |

### cp-order-service

| Đọc | Ghi | Group |
|---|---|---|
| `rs.booking.quote.response`<br>`rs.booking.create.response`<br>`rs.booking.cancel.response`<br>`rs.booking.outcome`<br>`cp.review.created`<br>`cp.review.archived`<br>`cp.membership.changed` (sắp có)<br>`pms.booking.quote.response` (sắp có)<br>`pms.booking.create.response` (sắp có)<br>`pms.booking.cancel.response` (sắp có)<br>`pms.booking.outcome` (sắp có) | `rs.booking.quote.request`<br>`rs.booking.create.request`<br>`rs.booking.cancel.request`<br>`cp.order.outcome`<br>`pms.booking.quote.request` (sắp có)<br>`pms.booking.create.request` (sắp có)<br>`pms.booking.cancel.request` (sắp có) | `cp-order-service-*`<br>`cp-order-booking-outcomes`<br>`cp-order-provider-reviews`<br>`cp-order-memberships` (sắp có)<br>`cp-order-pms-outcomes` (sắp có) |

### cp-review-service

| Đọc | Ghi | Group |
|---|---|---|
| `rs.rating.statistics.request`<br>`rs.rating.summaries.request`<br>`rs.rating.reviews.request`<br>`rs.booking.eligibility.response`<br>`cp.order.outcome`<br>`pms.rating.summaries.request`<br>`pms.rating.reviews.request`<br>`pms.rating.partner-summaries.response`<br>`pms.rating.partner-reviews.response` | `rs.rating.statistics.response`<br>`rs.rating.summaries.response`<br>`rs.rating.reviews.response`<br>`rs.booking.eligibility.request`<br>`cp.review.created`<br>`cp.review.archived`<br>`pms.rating.summaries.response`<br>`pms.rating.reviews.response`<br>`pms.rating.partner-summaries.request`<br>`pms.rating.partner-reviews.request` | `cp-review-service`<br>`cp-review-service-*` |

### cp-premium-service

| Đọc | Ghi | Group |
|---|---|---|
| `rs.event.notification` (sắp có) | `cp.notification.requested`<br>`rs.event.favorite` (sắp có)<br>`cp.membership.changed` (sắp có) | `cp-premium-event-notification` (sắp có) |

### cp-identity-service

| Đọc | Ghi | Group |
|---|---|---|
| Không có | `cp.account.registered`<br>`cp.account.locked` | Không có |

### cp-notification-service

| Đọc | Ghi | Group |
|---|---|---|
| `cp.account.registered`<br>`cp.account.locked`<br>`cp.notification.requested`<br>`cp.order.outcome` | Không có | `cp-notification` |

---

[Mục lục](00-index.md) · [Thư gửi kèm](01-message.md)
