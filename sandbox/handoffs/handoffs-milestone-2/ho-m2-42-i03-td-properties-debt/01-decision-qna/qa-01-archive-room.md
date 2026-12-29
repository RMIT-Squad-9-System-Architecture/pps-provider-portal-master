---
id: HO-M2-42
tags: [handoffs, milestone-2, qna, pps]
aliases: [QA-01 Lưu trữ phòng]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 QA-01 - PQ-4201: Catalogue hỏi Booking thế nào trước khi lưu trữ phòng?

> [!abstract] TL;DR
> Hiện nay Catalogue lưu trữ phòng dựa trên một con số chép lại từ Booking, chậm vài giây. Cách mới: Catalogue báo Booking trước, Booking **ngừng nhận đơn rồi mới đếm**, và Catalogue chờ câu trả lời. Cách này **không thêm trường vào message, không thêm bảng hay cột**, đúng yêu cầu của Luong Chi Bach ngày 30/12: không đổi contract và ERD.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/01-qna-log|QnA Log]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** PQ-4201 đã chốt cách D ngày 30/12, code chưa viết. Đã sửa theo [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05]]

## 1. Câu chuyện

Anh Nam có phòng 101 và muốn ngừng cho thuê, nên anh bấm **Lưu trữ**. Đúng lúc đó chị Lan đang đặt phòng 101.

Hai việc này do hai service khác nhau xử lý:
- **Catalogue** giữ thông tin phòng và xử lý nút Lưu trữ của anh Nam.
- **Booking** giữ các đơn đặt phòng, trong đó có đơn của chị Lan. Đây là "sổ thật".

Catalogue không đọc được sổ thật. Catalogue chỉ có một "sổ chép tay": mỗi khi số đơn thay đổi, Booking gửi tin sang và Catalogue chép lại.

## 2. Hiện nay sai ở đâu

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-1-today.excalidraw.png]]

*Chị Lan đặt trước, nhưng tin báo sang Catalogue tới sau khi anh Nam bấm lưu trữ. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-1-today.excalidraw|mở bản Excalidraw]]*

- **Chị Lan** có đơn ở một phòng đã đóng.
- **Anh Nam** tưởng phòng đã ngừng cho thuê, nhưng vẫn phải đón chị Lan hoặc hủy đơn của chị.

Lỗi này hiếm, vì hai người phải thao tác cách nhau vài giây.

## 3. Cách mới

Ý chính: Booking **khóa cửa trước, đếm người sau**. Nếu đếm trước rồi mới khóa thì vẫn có người lọt vào giữa hai bước.

**Trường hợp phòng không có khách**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-2-room-free-v2.excalidraw.png]]

*Booking xác nhận hết đơn thì Catalogue mới chuyển phòng sang bảng lưu trữ. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-2-room-free-v2.excalidraw|mở bản Excalidraw]]*

**Trường hợp phòng đang có khách**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-3-room-booked-v2.excalidraw.png]]

*Booking báo còn 1 đơn, nên Catalogue mở lại phòng. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-3-room-booked-v2.excalidraw|mở bản Excalidraw]]*

**Hai người thao tác cùng một lúc**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-6-same-moment.excalidraw.png]]

*Ai tới Booking trước thì được xử lý trước; cả hai khả năng đều đúng. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-6-same-moment.excalidraw|mở bản Excalidraw]]*

## 4. Vì sao không phải đổi contract

Hai tin này đã có trong [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]], và catalog đã ghi sẵn hai quy tắc:

| Tin | Catalog đã ghi | Code hiện nay |
|---|---|---|
| Catalogue gửi `ListingChanged`, `status=ARCHIVED` | Booking từ chối báo giá mới | Đã làm |
| Booking gửi `InventoryChanged`, `status=ARCHIVED` | Gửi *"sau khi xác nhận hết booking active"* | **Chưa làm**, luôn ghi `ACTIVE` (nợ TD-I05-10) |

Ghép hai quy tắc lại là có một lượt hỏi và đáp. Catalogue đọc câu trả lời như sau:

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-5-read-answer.excalidraw.png]]

*Ba câu hỏi Catalogue tự trả lời khi nhận tin. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-5-read-answer.excalidraw|mở bản Excalidraw]]*

| Catalogue đang chờ và nhận được | Nghĩa là gì | Catalogue làm gì |
|---|---|---|
| `ARCHIVED` | Booking đã ngừng nhận đơn và không còn đơn nào | Lưu trữ phòng |
| `ACTIVE`, từ 1 đơn trở lên | Phòng còn khách | Mở lại phòng |
| `ACTIVE`, 0 đơn | Tin thường ngày, gửi trước khi Booking kịp đóng phòng | Bỏ qua, chờ tiếp |

## 5. Vì sao không phải đổi ERD

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-4-room-states-v2.excalidraw.png]]

*Trạng thái của phòng suy ra từ những bảng đã có. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-4-room-states-v2.excalidraw|mở bản Excalidraw]]*

Catalogue phải nhớ "phòng 101 đang chờ Booking", kể cả khi service khởi động lại. Ta không thêm cột, vì có thể ghi điều này vào bảng `outbox_message` có sẵn:

- Mỗi lần phòng thay đổi, Catalogue ghi một **tín hiệu** vào `outbox_message`. Tín hiệu là một đoạn JSON, không chứa nội dung phòng.
- Khi anh Nam bấm lưu trữ, Catalogue ghi thêm dấu `archiving: true` vào JSON đó.
- Tín hiệu mới nhất của phòng 101 có dấu, mà phòng vẫn ở `room_listing`: phòng **đang chờ**.
- Phòng đã sang `archived_room_listing`: phòng **đã lưu trữ**.
- Tín hiệu mới nhất không có dấu: phòng **đang mở**.

Bảng này được dọn sau 7 ngày. Job dọn phải chừa lại tín hiệu của phòng còn đang chờ. Vì sao cần dấu: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05, điểm 1]].

## 6. Sẽ sửa gì trong code

| Chỗ sửa                                                                                                                                                                                                                 | Code đang làm gì                                | Sẽ đổi gì                                                              |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- | ---------------------------------------------------------------------- |
| [`RoomListingService.java`, dòng 196-211](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/service/RoomListingService.java#L196-L211) | Bản sao ghi 0 đơn thì **lưu trữ ngay**          | Chỉ gửi tin `ARCHIVED` rồi chờ. Phòng đang chờ thì chưa cho sửa. Bấm lần nữa thì hỏi lại Booking |
| [`CatalogueEvents.java`, hàm `current`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/messaging/CatalogueEvents.java) | Đọc lại phòng lúc gửi, nên luôn ghi `ACTIVE` cho phòng còn ở `room_listing` | Thấy dấu chờ thì ghi `ARCHIVED`. Đọc phiên bản trước, đọc dấu sau |
| [`RoomListingService.java`, hàm `followDiscount`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/service/RoomListingService.java) | Tạo tín hiệu mới khi gói giảm giá đổi | Phòng đang chờ thì tín hiệu mới mang theo dấu |
| [`InventoryListener.java`, dòng 43-59](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/listener/InventoryListener.java#L43-L59)      | Chép số đơn vào bản sao                         | Thêm việc đọc câu trả lời theo bảng ở mục 4                            |
| [`BookingEvents.java`, dòng 72-95](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/a8f4039/src/main/java/com/roomscanner/pps/booking/messaging/BookingEvents.java#L72-L95)                 | `status` luôn là `ACTIVE`                       | Phòng đã đóng và hết đơn thì ghi `ARCHIVED`. Đọc trạng thái trước, đếm đơn sau |
| [`CpBookingService.java`, dòng 166-205](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/a8f4039/src/main/java/com/roomscanner/pps/booking/service/CpBookingService.java#L166-L205)         | Khóa dòng phòng, kiểm phòng còn mở, rồi lưu đơn | Không đổi. Khóa này làm cho đơn mới và việc đóng phòng không chen nhau |

Booking còn phải trả lời ngay khi nhận tin đóng phòng; hiện nay Booking chỉ gửi số đơn khi có người đặt hoặc hủy. Trên web, nút Lưu trữ hiện "đang lưu trữ" cho tới khi có kết quả.

## 7. Cái giá phải trả

- Anh Nam chờ vài giây. Trong lúc đó Search tạm ẩn phòng.
- Khách đặt đúng lúc phòng đang chờ thì bị từ chối hẳn, kể cả khi phòng được mở lại sau đó.
- Booking hỏng thì phòng ở trạng thái chờ cho tới khi Booking chạy lại. Tin Kafka không mất, nên sau đó phòng tự xong. Nếu câu trả lời rơi vào `.dlt` thì anh Nam bấm lưu trữ lần nữa để hỏi lại.
- Còn một khe hở rất hẹp. Phòng vừa được mở lại, khách cũ hủy đơn, anh Nam bấm lưu trữ lần nữa và khách mới đặt phòng, tất cả trong lúc một câu trả lời cũ còn trên đường. Khi đó Catalogue có thể nhầm câu trả lời cũ với câu trả lời mới. Muốn đóng hẳn khe này phải đánh số câu trả lời, tức là thêm trường. Catalogue ghi log cảnh báo nếu phòng đã lưu trữ mà Booking báo còn đơn.
- `ARCHIVED` có thêm nghĩa "đang xin lưu trữ" và có thể được rút lại. PMS (I07) phải xử lý được việc này, xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05 mục 7]].

## 8. Các cách đã xét

| Cách                                          | Contract        | ERD        | Kết luận                                                                         |
| --------------------------------------------- | --------------- | ---------- | -------------------------------------------------------------------------------- |
| **D. Dùng `status` có sẵn**                   | Không đổi       | Không đổi  | **Đã chọn**, Luong Chi Bach chốt 30/12                                           |
| A. Thêm `closing` và `closedAtListingVersion` | Thêm 2 trường   | Thêm 2 cột | Loại: Luong Chi Bach không muốn đổi contract và ERD                              |
| B. Giữ như hiện nay                           | Không đổi       | Không đổi  | Lỗi còn nguyên, và code trái câu *"after Booking confirms"* ở report M1 trang 59 |
| C. Catalogue gọi REST sang Booking            | Thêm API nội bộ | Không đổi  | Trái D03                                                                         |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design|Design của PLAN-M2-42]] mục 3
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/04-pending-questions/01-open-questions|PQ-4201]]
- [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/01-design|Design của PLAN-M2-44]], phần việc của Booking
