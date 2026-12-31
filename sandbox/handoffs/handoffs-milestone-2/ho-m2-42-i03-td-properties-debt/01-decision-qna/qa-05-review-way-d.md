---
id: HO-M2-42
tags: [handoffs, milestone-2, qna, pps]
aliases: [QA-05 Review cách D]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 QA-05 - Cách D có lỗi gì trong design không?

> [!abstract] TL;DR
> Có. Hướng của cách D giữ nguyên, nhưng bản design đầu tiên có 2 lỗi làm nó không chạy và thiếu 3 chỗ. Cả 5 điểm sửa được mà **không đổi contract với CP, PMS, không đổi tin Kafka và ERD**. Luong Chi Bach đồng ý sửa ngày 30/12.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-archive-room|QA-01]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** đã sửa design và rollout, code chưa viết. Kết luận dựa trên đọc code, chưa chạy thử.

## 1. Nhắc lại câu chuyện

> [!tip] Đọc phần nào
> Mục 1 đến 5 giải thích bằng hình, không cần biết code. Mục 6 đi từng bước trong code.

Anh Nam bấm lưu trữ phòng 101. Catalogue gửi Booking tin `ARCHIVED` để xin đóng phòng, rồi chờ. Booking ngừng nhận đơn, đếm đơn thật và trả lời. Năm điểm dưới đây là những chỗ câu chuyện này bị đứt.

| Điểm | Mức | Nếu không sửa |
|---|---|---|
| 1. Tin `ARCHIVED` không được gửi đi | Lỗi | Không phòng nào lưu trữ được |
| 2. Sửa gói giảm giá làm mất trạng thái chờ | Lỗi | Phòng tự mở lại, câu trả lời của Booking bị bỏ qua |
| 3. Thứ tự đọc dữ liệu lúc gửi tin | Thiếu | Phòng còn khách vẫn bị lưu trữ, hoặc phòng chờ mãi |
| 4. Phòng bị kẹt không có lối ra | Thiếu | Anh Nam không làm gì được với phòng đó |
| 5. Web không biết phòng đang chờ | Thiếu | Anh Nam không hiểu vì sao phòng không sửa được |

## 2. Điểm 1: tin ARCHIVED không được gửi đi

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-1-signal.excalidraw.png]]

*Hàng trên là design cũ, hàng dưới là sau khi sửa. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-1-signal.excalidraw|mở bản Excalidraw]]*

Design cũ cho rằng `outbox_message` lưu sẵn nội dung tin. Thật ra Catalogue chỉ lưu tín hiệu "phòng 101 có thay đổi". Tới lúc gửi, hàm [`CatalogueEvents.current`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/messaging/CatalogueEvents.java) mới đọc lại phòng. Phòng đang chờ vẫn ở `room_listing`, nên tin luôn ghi `ACTIVE`.

**Sửa:** Catalogue ghi thêm dấu `archiving: true` vào JSON của tín hiệu. Lúc gửi, thấy dấu thì ghi `status=ARCHIVED` và bỏ dấu khỏi tin. Booking, Search và PMS không thấy trường mới nào.

## 3. Điểm 2: sửa gói giảm giá làm mất trạng thái chờ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-2-discount.excalidraw.png]]

*Dấu chờ phải đi theo tín hiệu mới nhất. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-2-discount.excalidraw|mở bản Excalidraw]]*

Design cũ chỉ chặn anh Nam sửa phòng 101. Nhưng khi anh Nam sửa một **gói giảm giá**, hàm [`followDiscount`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/service/RoomListingService.java) cũng tạo tín hiệu mới cho mọi phòng dùng gói đó. Tín hiệu mới không có dấu, nên Catalogue tưởng phòng 101 không còn chờ.

**Sửa:** phòng đang chờ thì mọi tín hiệu mới đều mang theo dấu. Dấu chỉ mất khi Booking trả lời là còn đơn.

## 4. Điểm 3: thứ tự đọc dữ liệu lúc gửi tin

Cả hai service đều đọc nhiều thứ rồi mới ghép thành một tin. Giữa hai lần đọc, người khác có thể thay đổi dữ liệu.

**Ở Booking**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-3-booking-order.excalidraw.png]]

*Đọc trạng thái trước thì số đơn đếm sau đó không thể tăng. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-3-booking-order.excalidraw|mở bản Excalidraw]]*

**Ở Catalogue**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-4-catalogue-order.excalidraw.png]]

*Đọc phiên bản trước thì tin ARCHIVED không bị bỏ qua. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-4-catalogue-order.excalidraw|mở bản Excalidraw]]*

**Sửa:** ghi rõ thứ tự vào design và viết test cho từng thứ tự. Booking: phiên bản, trạng thái, rồi đếm đơn. Catalogue: phiên bản, rồi dấu chờ.

## 5. Điểm 4 và 5: phòng bị kẹt, và anh Nam thấy gì

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-5-web.excalidraw.png]]

*Mỗi trường hợp đều có một lời báo và một việc làm tiếp. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-5-web.excalidraw|mở bản Excalidraw]]*

- **Điểm 4:** nếu câu trả lời rơi vào `.dlt` thì không ai hỏi lại Booking. **Sửa:** anh Nam bấm lưu trữ lần nữa thì Catalogue tăng phiên bản phòng và gửi lại câu hỏi. Booking trả lời mỗi khi nhận phiên bản mới.
- **Điểm 5:** phòng đang chờ và phòng bình thường đều là `ACTIVE`, 0 đơn, nên tải lại trang là mất dòng "đang lưu trữ". **Sửa:** web chỉ chờ trên trang đang mở, tối đa 30 giây. Sửa phòng đang chờ thì API trả lỗi `409` với mã `ROOM_ARCHIVING`. Mã này chỉ dùng giữa web và Catalogue, không thuộc contract với CP hay PMS.

## 6. Đi sâu vào luồng code

> [!note] Cách đọc
> Khối "Hiện nay" là code trên `main` ngày 30/12, có rút gọn. Khối "Sẽ sửa" là **bản phác thảo**, chưa viết và chưa chạy. Số bước khớp với số trong hình.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-7-code-flow.excalidraw.png]]

*Mỗi ô là một hàm; số bước dùng lại ở các mục dưới. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-7-code-flow.excalidraw|mở bản Excalidraw]]*

### Bước 1: anh Nam bấm lưu trữ

[`RoomListingService.archive`, dòng 196-211](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/service/RoomListingService.java#L196-L211)

```java
// Hiện nay: bản sao ghi 0 đơn thì chuyển phòng đi ngay
if (rooms.find(shard, roomId).orElseThrow().activeBookingCount() > 0) {
	throw new CatalogueException(ErrorCode.ROOM_HAS_ACTIVE_BOOKINGS, "The room still has active bookings");
}
rooms.archive(shard, roomId);
```

```java
// Sẽ sửa: vẫn kiểm bản sao, nhưng chỉ ghi câu hỏi
rooms.nextVersion(shard, roomId);        // bấm lần nữa cũng tạo phiên bản mới (điểm 4)
events.archiveRequested(shard, room);    // tín hiệu có archiving = true (điểm 1)
```

Các hàm sửa phòng đi qua hàm `change` (dòng 221). Ở đó thêm một chỗ kiểm: phòng đang chờ thì trả `ROOM_ARCHIVING` (điểm 5). Riêng `followDiscount` (dòng 180) không đi qua `change`, nên phải tự mang dấu theo (điểm 2).

### Bước 2 và 3: relay dựng tin rồi gửi

[`OutboxRelay.send`, dòng 82-89](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/messaging/OutboxRelay.java#L82-L89) và [`CatalogueEvents.current`, dòng 62-75](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/messaging/CatalogueEvents.java#L62-L75)

```java
// Hiện nay: signal không có nội dung phòng, nên đọc lại phòng
RoomListing room = rooms.find(shard, id).orElseThrow();
yield message(signal, room.version(), payload(room));   // còn ở room_listing: luôn ACTIVE
```

```java
// Sẽ sửa: đọc phòng (có phiên bản) trước, đọc dấu sau (điểm 3)
RoomListing room = rooms.find(shard, id).orElseThrow();
boolean waiting = outbox.archiving(shard, id);          // tín hiệu mới nhất của phòng có dấu?
yield message(signal, room.version(), payload(room, waiting ? RoomStatus.ARCHIVED : room.status()));
// message() bỏ trường archiving trước khi gửi
```

Vì sao thứ tự quan trọng: `send` bỏ qua tín hiệu có phiên bản đã gửi (`alreadySent`). Nếu bản 9 lỡ đi ra với `ACTIVE`, tín hiệu `ARCHIVED` của chính bản 9 sẽ bị bỏ qua.

### Bước 4: Booking đóng phòng và ghi câu trả lời

[`ReplicaProjectionService.saveRoom`, dòng 76-90](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/a8f4039/src/main/java/com/roomscanner/pps/booking/service/ReplicaProjectionService.java#L76-L90)

```java
// Hiện nay: chỉ lưu bản sao, không trả lời
replicas.saveRoom(shard, room, version);
```

```java
// Sẽ sửa: cùng một giao dịch
boolean saved = replicas.saveRoom(shard, room, version);   // false khi tin cũ hoặc trùng
if (saved && "ARCHIVED".equals(room.status())) {
	replicas.room(shard, room.roomId()).ifPresent(copy -> events.inventoryChanged(shard, copy));
}
```

Lệnh lưu này khóa dòng `room_replica`. Lệnh đặt phòng ([`CpBookingService.book`, dòng 166-205](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/a8f4039/src/main/java/com/roomscanner/pps/booking/service/CpBookingService.java#L166-L205)) khóa đúng dòng đó rồi mới kiểm phòng còn mở. Vì vậy hai việc không chen nhau: đơn của chị Lan hoặc xong trước khi đóng phòng, hoặc bị từ chối.

### Bước 5: Booking dựng câu trả lời

[`BookingEvents.currentInventory`, dòng 72-95](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/a8f4039/src/main/java/com/roomscanner/pps/booking/messaging/BookingEvents.java#L72-L95)

```java
// Hiện nay
payload.put("status", "ACTIVE");
payload.put("activeBookingCount", inventory.activeBookings(shard, roomId, today));
```

```java
// Sẽ sửa: phiên bản, trạng thái, rồi mới đếm (điểm 3)
long version = inventory.version(shard, roomId);
boolean closed = replicas.listingArchived(shard, roomId);
int active = inventory.activeBookings(shard, roomId, today);
payload.put("status", closed && active == 0 ? "ARCHIVED" : "ACTIVE");
payload.put("activeBookingCount", active);
```

> [!warning] Không dùng `Room.active` ở đây
> `Room.active` là `false` cả khi chi nhánh ngừng hoạt động hoặc provider bị khóa. Dùng nó thì Booking báo `ARCHIVED` cho phòng không ai xin lưu trữ. Phải đọc riêng cột `listing_status`.

### Bước 6 và 7: Catalogue xử lý câu trả lời

[`InventoryListener.apply`, dòng 43-59](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/listener/InventoryListener.java#L43-L59) và [`RoomListingService.applyInventory`, dòng 214-218](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/c0cb74f/src/main/java/com/roomscanner/pps/catalogue/service/RoomListingService.java#L214-L218)

```java
// Hiện nay: không đọc status, chỉ chép số đơn
rooms.applyInventory(shards.get(shard), roomId, activeBookings, booked, version);
```

```java
// Sẽ sửa: trong một giao dịch, sau khi khóa dòng phòng
if (!rooms.applyInventory(shard, roomId, active, booked, version)) return;  // tin cũ
if (!outbox.archiving(shard, roomId)) return;                               // phòng không chờ
if (archived) {
	rooms.archive(shard, roomId);               // 7a, rồi gửi ListingChanged như hiện nay
} else if (active > 0) {
	rooms.nextVersion(shard, roomId);
	events.reopened(shard, room);               // 7b, tín hiệu mới không có dấu
}                                                // ACTIVE, 0 đơn: chờ tiếp
```

- Sau 7a, Catalogue vẫn gọi `directory.markRoomArchived` như hàm `archive` đang làm.
- Mỗi tin tới cả hai shard. Chỉ ghi log cảnh báo khi phòng nằm trong `archived_room_listing` của **đúng shard đó**, nếu không shard kia sẽ báo nhầm.

### Trên web

`useRoomDetail.ts` hiện báo "đã lưu trữ" ngay khi API trả lời. Sẽ sửa: nhận `202` thì tải lại phòng 2 giây một lần. `ARCHIVED` là xong, `ACTIVE` có đơn là bị từ chối, quá 30 giây thì mời bấm lại.

## 7. Hai điều chấp nhận

- **`ARCHIVED` có thêm một nghĩa.** SM-05 T2 gửi tin này cùng lúc phòng vào bảng lưu trữ. Ở cách D, tin còn có nghĩa "đang xin lưu trữ" và có thể được rút lại bằng `ACTIVE`. Cấu trúc tin không đổi, nhưng người làm I07 phải biết: PMS nhận `ACTIVE` sau `ARCHIVED` thì đăng lại phòng.
- **Khe hở ở QA-01 mục 7 vẫn còn.** Catalogue ghi log cảnh báo khi phòng đã lưu trữ mà Booking báo còn đơn, để nhóm biết và xử lý tay.

## 8. Đã ghi vào đâu

| Nơi | Ghi gì |
|---|---|
| [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design\|Design PLAN-M2-42]] mục 3, 7 | Luồng đã sửa, năm điểm, test |
| [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/01-design\|Design PLAN-M2-44]] mục 4, 5 | Phần việc của Booking, test |
| [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/01-deploy\|Rollout I03-TD]] | Thứ tự deploy, cách kiểm từng điểm, cách gỡ phòng kẹt |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-archive-room|QA-01: cách D chạy thế nào]]
