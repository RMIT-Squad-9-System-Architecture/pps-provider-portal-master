---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 📍 PLAN-M2-15 - I05 Status Tracking

> [!abstract] TL;DR
> Cập nhật 2026-12-27. Backend xong 6/6 task, đã sửa theo review ngày 2026-12-26. PR #5 chờ review lại.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## Trạng thái task

| Task | Issue | Trạng thái | PR, bằng chứng |
|---|---|---|---|
| S5-41 | [#286](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/286) | ✅ Done, merge và deploy 27/12 | [PR #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5) |
| S5-42 | [#287](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/287) | ✅ Done, merge và deploy 27/12 | Như trên |
| S5-43 | [#288](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/288) | ✅ Done, merge và deploy 27/12 | Như trên, và nhánh S5-30 của Catalogue |
| S5-44 | [#289](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/289) | ✅ Done, merge và deploy 27/12 | Như trên |
| S5-45 | [#290](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/290) | ✅ Done, merge và deploy 27/12 | [Booking #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5), [UI #9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9), [Deploy #26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) |
| S5-46 | [#291](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/291) | ✅ Done, merge và deploy 27/12 | [PR #26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26), PR #5 |

## Chi tiết từng task

### S5-41 Danh sách booking

| | |
|---|---|
| **Làm được** | 4 danh sách kèm số đếm; lọc theo chi nhánh; tìm theo tên khách hoặc mã; sắp xếp 5 cột; 10 dòng mỗi trang |
| **Cách chạy** | Mỗi danh sách có thứ tự mặc định riêng; Chờ duyệt mới nhất lên đầu. Đọc cả hai database rồi trộn, phân trang bằng cursor như danh sách phòng ở I03. Một database không trả lời thì vẫn hiện booking của nước còn lại và ghi rõ nước nào đang thiếu |
| **Code** | `BookingController` → `FrontDeskService.list`, `counts` → `BookingRepository` |
| **Test** | `listsAreSearchedSortedAndPagedAcrossBothCountries`, `everyListStartsInItsOwnOrder`, `aCountryThatCannotBeReadIsNamed` |
| **Còn lại** | Kiểm trên `main` |

### S5-42 Duyệt, từ chối, hủy, lưu trữ

| | |
|---|---|
| **Làm được** | Lễ tân duyệt, từ chối, hủy (bắt buộc có lý do), lưu trữ, khôi phục; CP nhận kết quả |
| **Cách chạy** | Mỗi thao tác là một transaction: khóa phòng, đọc lại booking, so `version`, kiểm trạng thái, đổi số phòng giữ, ghi booking, ghi event |
| **Hai tab cùng duyệt** | Tab sau cũng duyệt thì nhận `200` với booking hiện tại; chọn hủy trên bản cũ thì nhận `409 VERSION_CONFLICT`, UI tự đọc lại |
| **Tiền** | Duyệt: tiền escrow vẫn giữ. Hủy: ghi đang chờ hoàn và báo CP `ESCROW_REFUND`, `PENDING`; phần hoàn ở S5-45 |
| **Code** | `FrontDeskService.approve`, `cancel`, `archive`, `restore`; luật thao tác ở `Booking.allowedActions`; `BookingEvents.outcome` |
| **Test** | `aBookingOfCpIsApprovedAndReported` |
| **Còn lại** | Kiểm trên `main` |

### S5-43 Giữ phòng, gửi inventory

| | |
|---|---|
| **Làm được** | Đặt là giữ phòng ngay, không hết hạn; số trống ở Room detail đổi theo; không bán quá số phòng |
| **Cách chạy** | Bảng `room_night_inventory` có hai số cho mỗi đêm: đang giữ và đã duyệt. Trước khi đổi luôn khóa dòng của phòng, nên hai yêu cầu cùng lúc phải xếp hàng |
| **Event** | `InventoryChanged` là ảnh chụp 366 đêm, chỉ liệt kê đêm có người đặt, kèm số booking đang hoạt động. Mỗi đêm 00:05 gửi lại cho phòng có kỳ ở vừa xong |
| **Số trống giảm khi nào** | Màn trừ theo **đêm đông nhất**. Booking 2 phòng làm số trống giảm 2 khi rơi vào đêm đông nhất; rơi vào đêm vắng hơn thì có thể giảm ít hơn hoặc không đổi |
| **Code** | `InventoryRepository`, `BookingEvents.inventoryChanged`, `InventoryCalendar`; bên Catalogue là `InventoryListener` |
| **Test** | `theLastRoomIsSoldOnce`; bên Catalogue `bookedRoomsLowerTheAvailabilityAndCancelledOnesGiveItBack` |
| **Còn lại** | Test hai yêu cầu chạy đúng cùng lúc |

### S5-44 Nhận booking từ CP

| | |
|---|---|
| **Làm được** | Trả báo giá, nhận đặt phòng, trả lời khách có được đánh giá không |
| **Báo giá** | Kỳ ở 1 đến 30 đêm, bắt đầu từ hôm nay theo giờ chi nhánh; 1 đến 20 phòng; hạn 15 phút; không giữ phòng |
| **Đặt phòng** | Kiểm lần lượt: báo giá có thật, khớp phòng, ngày, số phòng và chưa dùng; số phòng không quá số khách; đã trả tiền đúng số; báo giá còn hạn lúc trả tiền; còn phòng |
| **Gửi lại** | Cùng `correlationId` thì trả đúng câu cũ, kể cả câu từ chối. Cùng `orderId` thì trả kết quả đã có của đơn đó, kể cả khi đã bị từ chối. Phòng PP chưa biết: đặt phòng trả `BOOKING_UNAVAILABLE`, báo giá trả `ROOM_NOT_FOUND` |
| **Tin sai** | Vào bảng `message_quarantine`, consumer chạy tiếp; đọc được `correlationId` thì trả thêm `INVALID_REQUEST` |
| **Code** | `CpRequestListener` → `CpBookingService`; kiểm trường ở `CpRequests`; `ReplicaListener` → `ReplicaProjectionService` giữ bản sao phòng, chi nhánh |
| **Test** | `aBookingOfCpIsApprovedAndReported`, `requestsThatBreakTheContractAreRefused`, `aWrongMessageIsQuarantinedWithoutItsContentAndTheConsumerGoesOn`, `onlyAConfirmedStayThatHasStartedMayBeReviewed` |
| **Còn lại** | Thử với CP thật (M2-13.2, Sprint 6) |

### S5-46 Hạ tầng, dữ liệu mẫu

| | |
|---|---|
| **Làm được** | Service nối 3 database ở Máy 1, Máy 2; thêm topic của Booking; 25 booking mẫu đủ 4 danh sách |
| **Cách chạy** | Seed chờ phòng mẫu từ Catalogue tới, thử lại mỗi 5 giây. ID cố định nên hai bản service cùng chạy cũng không nhân bản |
| **Code** | `BookingSeeder`, `seed/bookings.json`; `pps-deploy`: `machines/m1`, `machines/m2`, `topics.txt` |
| **Test** | Chạy thử ở laptop đủ 12, 4, 2, 2 booking của `owner.vn`; script topic `OK 22/22` trên broker tạm. Chưa có test tự động cho seed |
| **Còn lại** | Thêm secret ở hai máy |

### S5-45 Hoàn tiền

| | |
|---|---|
| **Làm được** | Hủy booking escrow thì tiền tự hoàn; lỗi thì lễ tân thấy lý do và bấm gửi lại; khách hủy được từ CP trước ngày check-in (PQ-1502) |
| **Cách chạy** | Hủy và tạo khoản hoàn chung một transaction. Sau commit, `EscrowService` gọi PayPal. Có kết quả thì ghi lại và báo CP `FUNDS_UPDATED` |
| **PayPal không trả lời** | Mỗi phút hỏi lại với cùng khóa `{bookingId}-ESCROW_REFUND-{lần}`, nên không hoàn hai lần. PayPal lỗi nhiều thì ngắt mạch 30 giây; lễ tân vẫn hủy được |
| **PayPal giả** | Chưa có tài khoản sandbox (TD-07), không có tiền thật chuyển. Mã thanh toán bắt đầu bằng `DECLINE` thì lần đầu bị từ chối, để demo |
| **Code** | `BookingCancellation`, `BookingScheduler` → `EscrowService`, `EscrowRepository`, `PayPalGateway`, `CpBookingService.cancel` |
| **Test** | `aDeclinedRefundIsSentAgainByTheFrontDesk`, `aRefundWithoutAnAnswerIsAskedForAgainWithTheSameKey`, `theGuestCancelsBeforeTheCheckInDay`, `moneyThatIsWithTheProviderBlocksTheCancellation`, `PayPalGatewayTests` |
| **Còn lại** | PayPal thật và chuyển tiền cho provider ngày check-in (M2-07.5); kiểm trên `main` |

## 🔗 Liên kết kiến thức
- [[sandbox/status-tracking|Status Tracking chung]]
