---
id: PLAN-M2-50
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🧩 PLAN-M2-50 - S6-07 - Design

> [!abstract] TL;DR
> Booking đã nhận gói giảm giá của phòng và hạng thành viên của khách, nhưng chưa dùng để tính tiền. Việc còn lại là tính, lưu, và trả `discount` trong báo giá và booking.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/00-index|PLAN-M2-50]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/00-index|Rollout]]

## 1. Vấn đề

![[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/01-design-1-price-example.excalidraw.png]]

*Dòng đỏ là điều đang xảy ra trên server. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/01-design-1-price-example.excalidraw|mở bản Excalidraw]]*

Web CP ghi "Premium 10% off" ở trang tìm kiếm, nhưng tới lúc đặt thì khách Premium vẫn bị thu đủ.

| Phần | Hiện trạng (kiểm 02/01) |
|---|---|
| CP gửi hạng thành viên | ✅ Code CP gửi `membership` thật của khách trong mỗi lần hỏi giá |
| Booking biết gói của phòng | ✅ Cột `room_replica.discount_policy`. Trên server có 4 phòng đang có gói: 10%, 10%, 15% và 12% |
| Booking tính giảm giá | ⬜ `CpBookingService.newQuote` đặt `total` bằng giá gốc và `discount` bằng `null` |
| Booking lưu gói đã áp | ⬜ Cột `booking_quote.applied_discount` có sẵn nhưng chưa ghi |
| Trả `discount` trong booking | ⬜ `BookingEvents.booking` luôn trả `null` |
| Đã có khách Premium nào hỏi giá chưa | ⬜ Chưa thấy: 10 báo giá còn lưu trên server đều của khách thường |

## 2. Ai được giảm

![[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/01-design-2-who-gets-discount.excalidraw.png]]

*Thiếu một điều kiện thì báo giá đủ, không báo lỗi. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/01-design-2-who-gets-discount.excalidraw|mở bản Excalidraw]]*

"Hôm nay" là ngày **hỏi giá** theo giờ của chi nhánh, không phải ngày nhận phòng. Ngày cuối của gói vẫn được giảm.

## 3. Cách tính

| Trường | Công thức | Ví dụ |
|---|---|---|
| `subtotal` | giá một đêm x số đêm x số phòng | 45.00 x 3 x 2 = 270.00 |
| `discount.amount` | `subtotal` x phần trăm / 100, làm tròn hai số lẻ, 0.005 thì tròn lên | 27.00 |
| `total` | `subtotal` trừ `discount.amount` | 243.00 |

- Giá được chốt lúc báo giá. Provider đổi hay hủy gói sau đó thì báo giá và booking cũ **không đổi**.
- Booking dùng giá đã lưu, không tính lại và không tin số tiền CP gửi.
- Tiền giữ và tiền hoàn đều lấy từ `total`, nên tự đúng theo giá đã giảm.

## 4. Việc phải làm

| # | Việc | File |
|---|---|---|
| 1 | Đọc `discount_policy` khi lấy phòng. Tên trường trong database là `packageId`, `name`, `percent`, khác tên trong contract | `Room`, `ReplicaRepository.room` |
| 2 | Thêm hàm "Premium còn hạn vào ngày X không" | `Membership` |
| 3 | Thêm kiểu `Discount` và hàm tính tiền giảm | `domain/model` |
| 4 | Tính `total`, ghi `applied_discount`, trả `discount` trong báo giá | `CpBookingService.newQuote`, `Quote`, `QuoteRepository` |
| 5 | Đọc lại gói đã áp qua `reservation.quote_id`, trả trong `Booking` | `Booking`, `BookingRepository`, `BookingEvents.booking` |
| 6 | Web: ô phần trăm của màn Discounts chỉ nhận số nguyên từ 1 đến 99, câu báo lỗi đổi ở ba ngôn ngữ ([[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/04-pending-questions/02-closed-history\|PQ-5001, PQ-5002]]) | `pps-provider-client`: `validatePercentOff`, `DiscountHome`, `locales` |

`discount` trả cho CP gồm `policyId`, `name`, `percentOff`, `amount`. `applied_discount` lưu đúng bốn thông tin này. Không cần migration.

## 5. Trường hợp biên

| Trường hợp | Phải thấy |
|---|---|
| Khách thường, phòng có gói | Giá đủ, `discount` là `null` |
| Premium, phòng không có gói | Giá đủ, `discount` là `null` |
| Hôm nay đúng ngày cuối của Premium | Được giảm |
| Premium hết hạn hôm qua | Giá đủ |
| Giờ UTC đã sang ngày mới, giờ chi nhánh chưa, hoặc ngược lại | Tính theo giờ chi nhánh |
| `PREMIUM` nhưng thiếu `validUntil` | Giá đủ, vì không chứng minh được còn hạn |
| Số lẻ: 33.33 USD, giảm 15% | Giảm 5.00 (4.9995 làm tròn), trả 28.33 |
| Hỏi lại cùng `correlationId` | Trả đúng báo giá cũ, kể cả khi gói vừa đổi |
| Provider hủy gói giữa lúc báo giá và lúc đặt | Booking giữ giá đã giảm |
| CP trả giá gốc cho báo giá đã giảm | `PAYMENT_AMOUNT_MISMATCH` |
| Khách của squad khác đặt qua PMS | Giá đủ, không đổi so với hiện nay |
| Nhập 12.5, 0 hoặc 100 ở màn Discounts | Bị chặn: "Nhập số nguyên từ 1 đến 99." |
| Nhập 1 hoặc 99 ở màn Discounts | Lưu được |
| Báo giá tạo trước khi deploy | Giữ giá đủ tới khi hết hạn 15 phút |

## 6. Vì sao chọn các con số

| Con số | Vì sao | Căn cứ |
|---|---|---|
| Báo giá sống 15 phút | Đang chạy, không đổi trong task này | ✅ Contract PP-API-06 |
| Làm tròn hai số lẻ, 0.005 tròn lên | PP và CP phải ra cùng số tiền, lệch một cent là bị từ chối | ✅ Contract PP-API-06 |
| Ngày xét là ngày hỏi giá, theo giờ chi nhánh | Giá chốt lúc hỏi; chi nhánh VN và TH cùng múi giờ UTC+7 | ✅ Contract PP-API-06 |
| Phần trăm là số nguyên | Trang thanh toán của CP chỉ đọc số nguyên | ✅ EXP-PP-05, code CP chạy thử 02/01 |
| Tối đa 99% | 100% làm khách phải trả 0 USD, PayPal không thu được | 🟡 Chưa thử với PayPal |

## 7. Ngoài phạm vi

- Web PP chưa hiện dòng "đã giảm bao nhiêu" trong chi tiết booking. Yêu cầu không đòi; lễ tân vẫn thấy nhãn Premium và số tiền khách trả.
- PP không kiểm lại khách có Premium thật không. Contract giao việc này cho CP.

## 8. Xong khi

- [ ] Đủ test cho mục 5
- [ ] Trên server: cùng một phòng, khách Premium được giảm, khách thường trả đủ
- [ ] Booking của khách Premium lưu gói đã áp dụng
- [ ] Merge, deploy; đóng TD-I05-03, TD-I04-01 và [#203](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/203)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-field-guide|Booking field guide]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]]
