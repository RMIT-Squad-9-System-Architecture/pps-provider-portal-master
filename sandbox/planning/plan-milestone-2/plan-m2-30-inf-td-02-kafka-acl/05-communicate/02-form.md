---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, communication, pps]
aliases: [Form quyền Kafka của CP]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 📝 Form: quyền Kafka của Customer Portal

> [!abstract] TL;DR
> Người điền: **Lam Dao Duc** (CP). Người nhận: **Luong Chi Bach** (PP). Nhờ gửi lại trước **18:00 ngày 01/01/2027**. Đúng thì đổi `[ ]` thành `[x]`, sai thì ghi vào dòng "Cần sửa".

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/05-communicate/00-index|Communicate]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/05-communicate/01-message|Tin nhắn]]

## 1. Chuyện gì sắp xảy ra?

![Kafka hôm nay và sau khi bật phân quyền](01-what-changes.excalidraw.png)

Contract `00-conventions.md` mục 3 yêu cầu mỗi service chỉ dùng topic của mình. PP sắp bật luật này trên Kafka dùng chung. **Topic hoặc group nào không có trong bảng dưới sẽ bị chặn**, nên bảng phải đủ.

![Bốn bước bật phân quyền](03-steps.excalidraw.png)

## 2. Xác nhận quyền từng tài khoản

PP lấy từ code CP trên `main` (`47d436d`, 29/12) và hai PR đang mở. "Đọc" gồm cả quyền tạo topic đó.

### 2.1 `cp-search-service`

- **Đọc:** `rs.search.providers.response`, `rs.search.rooms.response`, `pms.search.cities.response`, `pms.search.providers.response`, `pms.search.rooms.response`
- **Ghi:** `rs.search.providers.request`, `rs.search.rooms.request`, `pms.search.cities.request`, `pms.search.providers.request`, `pms.search.rooms.request`
- **Group:** bắt đầu bằng `cp-search-service-`

- [ ] Đúng và đủ
- Cần sửa:

### 2.2 `cp-order-service`

- **Đọc:** `rs.booking.quote.response`, `rs.booking.create.response`, `rs.booking.cancel.response`, `rs.booking.outcome`, `cp.review.created`, `cp.review.archived`
- **Ghi:** `rs.booking.quote.request`, `rs.booking.create.request`, `rs.booking.cancel.request`, `cp.order.outcome`
- **Group:** bắt đầu bằng `cp-order-service-`; `cp-order-booking-outcomes`; `cp-order-provider-reviews`
- **Sắp có, PP cấp trước:**
  - [PR #111](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-code/pull/111): đọc `cp.membership.changed`, group `cp-order-memberships`
  - [PR #74](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-code/pull/74): đọc `pms.booking.quote.response`, `pms.booking.create.response`, `pms.booking.cancel.response`, `pms.booking.outcome`; ghi `pms.booking.quote.request`, `pms.booking.create.request`, `pms.booking.cancel.request`; group `cp-order-pms-outcomes`

- [ ] Đúng và đủ, gồm cả phần sắp có
- Cần sửa:

### 2.3 `cp-review-service`

- **Đọc:** `rs.rating.statistics.request`, `rs.rating.summaries.request`, `rs.rating.reviews.request`, `rs.booking.eligibility.response`, `cp.order.outcome`, `pms.rating.summaries.request`, `pms.rating.reviews.request`, `pms.rating.partner-summaries.response`, `pms.rating.partner-reviews.response`
- **Ghi:** `rs.rating.statistics.response`, `rs.rating.summaries.response`, `rs.rating.reviews.response`, `rs.booking.eligibility.request`, `cp.review.created`, `cp.review.archived`, `pms.rating.summaries.response`, `pms.rating.reviews.response`, `pms.rating.partner-summaries.request`, `pms.rating.partner-reviews.request`
- **Group:** `cp-review-service` và các group bắt đầu bằng `cp-review-service-`

- [ ] Đúng và đủ
- Cần sửa:

### 2.4 `cp-premium-service`

- **Đọc:** `rs.event.notification` (sắp có, T144)
- **Ghi:** `cp.notification.requested`; sắp có `rs.event.favorite`, `cp.membership.changed`
- **Tạo topic:** `rs.event.favorite`, `rs.event.notification`
- **Group:** `cp-premium-event-notification`, theo contract `cp-provided/03-regional-event-topics.md`

- [ ] Đúng và đủ
- Cần sửa:

### 2.5 `cp-identity-service`

- **Đọc:** không có
- **Ghi:** `cp.account.registered`, `cp.account.locked`
- **Group:** không có

- [ ] Đúng và đủ
- Cần sửa:

### 2.6 `cp-notification-service`

- **Đọc:** `cp.account.registered`, `cp.account.locked`, `cp.notification.requested`, `cp.order.outcome`
- **Ghi:** không có
- **Group:** `cp-notification`

- [ ] Đúng và đủ
- Cần sửa:

## 3. Ba chỗ cần CP để ý

![Các group của CP](02-cp-groups.excalidraw.png)

**3.1 Contract và code đang ghi khác nhau một chữ.** Contract `cp-provided/02-booking-outcomes.md` ghi group `cp-order-booking-outcome`, code và Kafka đang chạy là `cp-order-booking-outcomes` (có "s"). PP sẽ cấp theo code. CP chọn:

- [ ] Giữ tên trong code, CP sửa contract
- [ ] Đổi code theo contract, dự kiến lên live ngày:

**3.2 Topic `cp.order.confirmed` và `cp.order.cancelled`** có trong SDD nhưng code không dùng, code dùng `cp.order.outcome`.

- [ ] Không dùng nữa, PP không cấp
- [ ] Vẫn cần, service nào ghi và đọc:

**3.3 Có gì khác đăng nhập Kafka bằng tài khoản CP không?** Ví dụ script seed, mock, công cụ giám sát.

- [ ] Không có
- [ ] Có, đó là:

## 4. Chia giới hạn tốc độ ghi

K75 cho CP tổng 1 MiB mỗi giây. Kafka chỉ đặt được theo từng tài khoản, nên phải chia. PP đề xuất, đơn vị KiB mỗi giây:

| Tài khoản | PP đề xuất | CP muốn |
|---|---|---|
| `cp-review-service` | 704 | |
| `cp-search-service` | 128 | |
| `cp-order-service` | 96 | |
| `cp-premium-service` | 48 | |
| `cp-identity-service` | 24 | |
| `cp-notification-service` | 24 | |
| **Tổng** | **1024** | tối đa 1024 |

- [ ] Đồng ý mức đề xuất

## 5. Hẹn giờ khởi động lại

Kafka khởi động lại hai lần. Trong lúc đó mọi service của CP, PP và PMS mất kết nối Kafka.

- Khung giờ CP **không** muốn bị gián đoạn trong ngày 01/01 và 02/01:
- Người bên CP kiểm gửi nhận sau mỗi lần khởi động lại:
- Người bên CP review PR phân quyền trong `pps-deploy` (K80 yêu cầu cả hai team review):

## 6. Người điền

- Tên:
- Ngày giờ:
- Ghi chú thêm:

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design của PLAN-M2-30]]
