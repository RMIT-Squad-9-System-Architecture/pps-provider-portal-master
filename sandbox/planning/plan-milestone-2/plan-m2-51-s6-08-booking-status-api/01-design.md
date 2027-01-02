---
id: PLAN-M2-51
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🧩 PLAN-M2-51 - S6-08 - Design

> [!abstract] TL;DR
> Gateway đã kiểm key và chuyển yêu cầu sang Booking, nhưng Booking chưa có API để trả lời. Việc còn lại là thêm một API chỉ đọc.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/00-index|PLAN-M2-51]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/00-index|Rollout]]

## 1. Vấn đề

![[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/01-design-1-repair-flow.excalidraw.png]]

*Các chặng đỏ là phần phải làm. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/01-design-1-repair-flow.excalidraw|mở bản Excalidraw]]*

Bình thường PP báo kết quả cho CP qua Kafka. CP lỡ tin đó thì đơn của khách nằm mãi ở "chờ duyệt", dù lễ tân đã duyệt.

| Phần | Hiện trạng (kiểm 02/01) |
|---|---|
| Đường vào ở Gateway | ✅ `GET /api/v1/partner/bookings/{bookingId}`, chỉ cho CP có key |
| Gọi thiếu key trên server | ✅ Đã thử, nhận `401` |
| Booking chỉ nhận yêu cầu đi qua Gateway | ✅ Đường `/api/v1/partner/**` đã được khóa sẵn |
| API trong Booking | ⬜ Chưa có, nên có key đúng cũng nhận `404` |
| CP gọi API này | ✅ Code CP trên `main` có sẵn: đơn chờ duyệt hỏi lại sau 5 phút, đơn đã xác nhận sau 1 giờ. ⬜ Chưa kiểm được trên server CP |

## 2. Trả lời gì

![[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/01-design-2-answers.excalidraw.png]]

*Hai dòng xanh Gateway đã làm. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/01-design-2-answers.excalidraw|mở bản Excalidraw]]*

| Phần | Giá trị |
|---|---|
| Gọi | `GET /api/v1/partner/bookings/{bookingId}?customerId={customerId}` |
| Header | `X-Partner-Id: CP`, `X-Api-Key`, `X-Request-Id` |
| Trả lời `200` | `Booking`, **cùng hàm** với câu trả lời lúc tạo và hủy booking, nên ba chỗ luôn giống nhau |

Hai quyết định nhỏ trong design:
- **Booking của squad khác trả `404`**, không trả `403`. CP không có quyền biết booking đó tồn tại (SM-08: booking của PMS không đi sang CP).
- **Database hỏng trả `BOOKING_UNAVAILABLE`**, không trả `DATA_SHARD_UNAVAILABLE`. Contract chỉ có mã đầu; mã sau dành cho web của PP.

## 3. Việc phải làm

| # | Việc | File |
|---|---|---|
| 1 | Thêm `PartnerBookingController` với một API chỉ đọc | `controller` |
| 2 | Thêm hàm `status(bookingId, customerId)`: tìm shard, tìm booking, kiểm khách, trả `Booking` | `CpBookingService` |
| 3 | Đổi lỗi database thành `BOOKING_UNAVAILABLE` cho riêng đường của CP, giữ header `X-Dependency-Failure` để Gateway không loại nhầm bản Booking đang khỏe | `ApiExceptionHandler` |

Không sửa Gateway, không thêm biến, không có migration.

## 4. Trường hợp biên

| Trường hợp | Phải thấy |
|---|---|
| Booking chờ duyệt, đã xác nhận, đã hủy | `200`, đúng trạng thái và `funds` |
| Booking đã lưu trữ trên web PP | `200`, vì lưu trữ chỉ ẩn khỏi danh sách của lễ tân |
| Không có `bookingId` này | `404 BOOKING_NOT_FOUND` |
| Đúng booking, sai `customerId` | `403 NOT_BOOKING_OWNER`, không lộ thông tin nào của booking |
| Booking của squad khác | `404 BOOKING_NOT_FOUND` |
| Thiếu `customerId`, hoặc mã sai dạng | `400` |
| Gọi thẳng vào Booking, không qua Gateway | `401` |
| Có token của provider nhưng không có partner key | `401` ở Gateway |
| Database `vn` hỏng | Booking ở VN `503`, booking ở TH vẫn `200` |
| Một bản Booking dừng | Gateway chuyển sang bản còn lại, CP vẫn nhận `200` |
| Gọi hai lần liên tiếp | Kết quả giống nhau, không ghi gì vào database |

## 5. Vì sao chọn các con số

| Con số | Vì sao | Căn cứ |
|---|---|---|
| 10 lần mỗi giây | Đã có ở Gateway, không đổi | ✅ Contract, RL-2 |
| Gateway chờ tối đa 3 giây | CP chờ 5 giây, nên CP luôn nhận được câu trả lời rõ ràng trước khi bỏ cuộc | ✅ SDD Edge §2; 5 giây đọc từ code CP |

> [!note] CP có thể chạm mức 10 lần mỗi giây
> Mỗi đợt CP hỏi lại tối đa 40 đơn liền nhau. Nếu chạy nhanh hơn 10 đơn mỗi giây thì các đơn sau nhận `429`, và CP hỏi lại ở đợt sau (5 phút hoặc 1 giờ). Hiện server chỉ có 30 booking, tính cả dữ liệu mẫu, nên chưa cần đổi.

## 6. Xong khi

- [ ] Đủ test cho mục 4
- [ ] Trên server: key đúng nhận trạng thái thật, key sai nhận `401`
- [ ] CP xác nhận đơn bị lỡ tin tự cập nhật đúng, hoặc ghi rõ là chưa thử chung được
- [ ] Merge, deploy; đóng [#205](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/205)

## 🔗 Liên kết kiến thức
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]]
