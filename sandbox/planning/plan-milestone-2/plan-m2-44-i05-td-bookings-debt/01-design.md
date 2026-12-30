---
id: PLAN-M2-44
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I05
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🧩 PLAN-M2-44 - I05-TD - Design

> [!abstract] TL;DR
> Ba nợ trong Booking. Khi dọn dữ liệu cũ không được đụng báo giá đã gắn với booking hoặc khoản thu tiền.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/00-index|PLAN-M2-44]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/00-index|Rollout]]

## 1. Từng nợ

| Mã | Code trên `main` đang làm gì (30/12) | Cách trả |
|---|---|---|
| TD-I05-05 | CP gửi lại yêu cầu báo giá thì Booking tạo báo giá mới. Bảng `request_response` chỉ dùng cho lệnh đặt phòng | Xem mục 2 |
| TD-I05-06 | `request_response` và `booking_quote` không bao giờ được dọn | Xem mục 3 |
| TD-I05-09 | Số lần thử lại nằm trong bộ nhớ | **Không làm ở đợt này**: phải thêm bảng, trái PQ-4202. Để lại trong sổ nợ |
| TD-I05-10 | Chưa gửi `InventoryChanged` có `status=ARCHIVED` | Phần Booking của [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design\|PLAN-M2-42]] §3, bước 2, 3a và 3b |

**Làm kèm:** Booking cũng chép nguyên văn tin lỗi vào `.dlt` như TD-I03-05, nhưng sổ nợ I05 chưa ghi. Đợt này sửa luôn theo cùng mẫu `DeadLetter`. Tin lỗi của CP vẫn vào bảng cách ly như cũ.

## 2. Báo giá gửi lại (contract §8.3)

- Lưu câu trả lời vào `request_response` với `operation=QUOTE` và khóa là `correlationId`, trong cùng giao dịch với báo giá.
- CP gửi lại cùng `correlationId` thì Booking trả đúng câu cũ: cùng `quoteId`, cùng giá, cùng hạn.
- Chỉ lưu câu trả lời cuối cùng. Lỗi tạm thời thì không lưu, để lần gửi lại được xử lý thật.
- Cùng `correlationId` nhưng phòng, ngày hoặc số lượng khác thì từ chối, không trả nhầm giá cũ.

## 3. Dọn dữ liệu cũ

Job chạy 1 phút sau khi service khởi động, rồi mỗi ngày một lần (I05-RC-06), xóa từng lô ở từng shard. Tin Kafka giữ 48 giờ, nên 7 ngày là dư cho mọi lần gửi lại.

| Bảng | Xóa khi | Không bao giờ xóa |
|---|---|---|
| `request_response` | Câu trả lời đã có và cũ hơn 7 ngày 15 phút | Dòng chưa có câu trả lời |
| `booking_quote` | Hết hạn quá 7 ngày | Báo giá có trong `reservation` hoặc `owner_payment` |

Lệnh đặt phòng rất cũ được gửi lại sau khi dọn vẫn an toàn: đã có booking thì Booking trả lại booking đó; từng bị từ chối thì báo giá không còn nên vẫn bị từ chối. Vì vậy Booking xóa báo giá trước và giữ câu trả lời lâu hơn 15 phút, bằng thời hạn của một báo giá. Nếu không, có một khoảng 15 phút mà câu từ chối đã mất nhưng báo giá vẫn còn.

## 4. Trả lời việc đóng phòng (TD-I05-10)

- Lưu được một phiên bản phòng mới có `ARCHIVED` thì Booking ghi luôn tín hiệu `InventoryChanged` trong cùng giao dịch. Tin lặp lại, cùng phiên bản, thì không trả lời thêm.
- Lúc gửi, Booking đọc phiên bản, rồi trạng thái phòng, rồi mới đếm booking. Đếm trước thì có thể báo hết booking trong khi vừa có khách đặt.
- Chỉ ghi `ARCHIVED` khi `listing_status` là `ARCHIVED` **và** hết booking. Không dùng `Room.active`: cờ này còn tắt khi chi nhánh ngừng hoặc provider bị khóa.
- Phòng chưa có bản sao chi nhánh thì chưa trả lời được. Provider bấm lại để hỏi lần nữa.

Giải thích bằng hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05 mục 4]].

## 5. Test phải có

| Nợ | Test |
|---|---|
| TD-I05-05 | Gửi hai lần, và gửi hai bản cùng lúc: chỉ có một dòng báo giá, hai câu trả lời giống nhau |
| TD-I05-06 | Báo giá đã đặt và báo giá có khoản thu được giữ; gửi lại lệnh đặt sau khi dọn không tạo booking thứ hai |
| TD-I05-10 | Đặt phòng cùng lúc với đóng phòng; phòng mở lại thì đặt được |
| TD-I05-10, điểm 3 | Khách đặt phòng giữa lúc relay đang đọc: không bao giờ gửi `ARCHIVED` khi còn booking |
| TD-I05-10 | Provider bị khóa, phòng chưa xin lưu trữ, 0 booking: vẫn gửi `ACTIVE` |
| TD-I05-10, điểm 4 | Nhận `ARCHIVED` phiên bản mới thì trả lời lại; nhận trùng phiên bản thì không |

**Trường hợp biên (unit test phải có)**

| Nợ | Trường hợp biên | Phải thấy |
|---|---|---|
| TD-I05-05 | Cùng `correlationId` nhưng khác phòng, ngày hoặc số lượng | Từ chối, không trả giá cũ |
| TD-I05-05 | Lần đầu gặp lỗi tạm thời, gửi lại | Được xử lý thật, không trả lỗi cũ |
| TD-I05-05 | Gửi lại sau khi báo giá đã hết hạn | Vẫn trả câu cũ, cùng hạn cũ |
| TD-I05-06 | Dòng đúng 7 ngày, ngay trước và ngay sau mốc | Chỉ xóa dòng cũ hơn 7 ngày |
| TD-I05-06 | Bảng rỗng; nhiều dòng hơn một lô; một shard hỏng | Không lỗi; dọn hết qua nhiều lô; shard kia vẫn được dọn |
| TD-I05-06 | Dòng `request_response` cũ nhưng chưa có câu trả lời | Giữ lại |
| TD-I05-10 | `ARCHIVED` phiên bản cũ đến sau phiên bản mới | Bỏ qua, không đóng phòng |
| TD-I05-10 | Booking cuối cùng bị hủy khi phòng đang chờ đóng | Tin gửi ra đúng với số booking lúc gửi |
| TD-I05-10 | Phòng chưa có bản sao chi nhánh | Không trả lời và không lỗi; bấm lại thì trả lời |
| Tin lỗi | Tin rỗng, tin không phải JSON | Vào `.dlt` đúng mẫu, không có nội dung tin gốc |

> [!note] Dễ đụng code
> S6-07 (trừ giảm giá Premium) cũng sửa hàm báo giá trong `CpBookingService`. Merge đợt này trước rồi mới làm S6-07.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Sổ nợ I05]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]]
