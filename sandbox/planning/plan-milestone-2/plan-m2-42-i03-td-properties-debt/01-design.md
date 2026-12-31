---
id: PLAN-M2-42
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I03
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🧩 PLAN-M2-42 - I03-TD - Design

> [!abstract] TL;DR
> Sáu nợ, hai chỗ nguy hiểm: lưu trữ phòng đúng lúc khách đang đặt, và job dọn ảnh có thể xóa nhầm ảnh mà đơn của CP còn dùng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/00-index|PLAN-M2-42]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/00-index|Rollout]]

## 1. Từng nợ

| Mã | Code trên `main` đang làm gì (30/12) | Cách trả | Repo |
|---|---|---|---|
| TD-I03-02 | Catalogue ghi `branch_directory`, `room_directory` trước rồi mới ghi shard. Ghi shard lỗi thì dòng thừa nằm lại mãi | Job mỗi giờ xem các dòng cũ hơn 1 giờ. Shard trả lời rõ là không có chi nhánh hay phòng (kể cả bảng phòng đã lưu trữ) thì mới xóa. Shard không trả lời thì bỏ qua | Catalogue |
| TD-I03-03 | Catalogue chỉ xem bản sao số booking, trễ vài giây | Xem mục 3 | Catalogue, Booking, web |
| TD-I03-05 | Tin lỗi được chép nguyên văn vào `.dlt` | Gửi theo mẫu `DeadLetter` của [[technical-documents/external-systems/01-pp-kafka-message-catalog\|Kafka catalog]]: chỉ có vị trí, mã lỗi, group, số lần thử; không chép nội dung tin | Catalogue, Search |
| TD-I03-06 | Registry còn thiếu 6 biến | Xem mục 6 | Tài liệu |
| TD-I03-10 | Chưa có API đổi thứ tự ảnh, chưa có job dọn R2 | Xem mục 5 | Catalogue, web |
| TD-I03-11 | Bảng `branch` có cột `deleted_at` nhưng chưa có API xóa | Xem mục 4 | Catalogue, web |
| TD-I03-12 | Số lần thử lại nằm trong bộ nhớ của Spring Kafka | **Không làm ở đợt này**, xem mục 2 | Không có |

## 2. TD-I03-12 để lại trong sổ nợ

D06 §5.3 yêu cầu lưu bền số lần thử lại, nhưng ERD chưa có bảng nào cho việc này. Luong Chi Bach chốt ngày 30/12 là không đổi ERD trong đợt này (PQ-4202), nên số lần thử vẫn nằm trong bộ nhớ. Hệ quả: service khởi động lại thì tin lỗi được thử thêm vài lần rồi mới vào `.dlt`; không mất tin.

## 3. Lưu trữ phòng (TD-I03-03, làm cùng TD-I05-10)

> [!success] Đã chốt PQ-4201 ngày 30/12
> Ràng buộc của Luong Chi Bach ngày 30/12: không đổi contract và ERD. Giải thích bằng hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-archive-room|QA-01]].

| Bước | Ai | Làm gì |
|---|---|---|
| 1 | Catalogue | Provider bấm lưu trữ. Bản sao còn booking thì từ chối ngay. Không còn thì gửi `ListingChanged` có `status=ARCHIVED`, **chưa** chuyển phòng sang bảng lưu trữ |
| 2 | Booking | Khóa dòng phòng, ghi trạng thái mới, đếm booking còn hiệu lực trong database của chính Booking, rồi trả lời ngay bằng `InventoryChanged` |
| 3a | Booking, hết booking | Gửi `status=ARCHIVED`, danh sách đêm rỗng (TD-I05-10). Catalogue chuyển phòng sang bảng lưu trữ |
| 3b | Booking, còn booking | Gửi `status=ACTIVE` với `activeBookingCount` lớn hơn 0. Catalogue mở lại phòng, gửi `ListingChanged` có `status=ACTIVE` |

- Phòng **đang chờ** khi tín hiệu `ListingChanged` mới nhất của phòng trong `outbox_message` có dấu `archiving: true` mà phòng còn ở `room_listing`. Job dọn outbox chừa lại dòng này.
- Đang chờ mà nhận `ACTIVE` với 0 booking thì bỏ qua, vì đó là tin gửi trước khi Booking đóng phòng.
- Đang chờ thì Catalogue không cho sửa phòng. Không tự mở lại theo thời gian: Booking chạy lại thì trả lời tiếp.
- API lưu trữ trả `202` với dữ liệu phòng như cũ. Web hiện "đang lưu trữ" và tải lại 2 giây một lần, tối đa 30 giây: `ARCHIVED` là xong, `ACTIVE` có booking là bị từ chối, hết giờ thì mời bấm lại.
- Khe hở còn lại: câu trả lời cũ đến sau khi provider đã bấm lưu trữ lần hai. Xem QA-01 mục 7.

**Năm điểm bổ sung sau review ngày 30/12.** Giải thích bằng hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05]].

| Điểm | Service | Phải làm |
|---|---|---|
| 1 | Catalogue | Relay không gửi nội dung đã lưu mà đọc lại phòng. Vì vậy lưu dấu `archiving: true` trong JSON của tín hiệu; lúc gửi, có dấu thì ghi `status=ARCHIVED` và bỏ dấu khỏi tin |
| 2 | Catalogue | `followDiscount` và mọi chỗ tạo tín hiệu khác phải mang theo dấu khi phòng đang chờ |
| 3 | Cả hai | Lúc gửi, Catalogue đọc phiên bản trước rồi mới đọc dấu. Booking đọc phiên bản, trạng thái, rồi mới đếm booking |
| 4 | Cả hai | Bấm lưu trữ khi đang chờ thì Catalogue tăng phiên bản và gửi lại. Booking trả lời mỗi khi lưu được một phiên bản `ARCHIVED` mới, trong cùng giao dịch |
| 5 | Catalogue, web | Sửa phòng đang chờ thì trả `409 ROOM_ARCHIVING`. Mã này chỉ dùng giữa web và Catalogue |

- Catalogue ghi log cảnh báo khi phòng nằm trong `archived_room_listing` của đúng shard mà nhận `ACTIVE` có booking.
- `ARCHIVED` có thể được rút lại bằng `ACTIVE`. PMS Integration (I07) phải đăng lại phòng trong trường hợp này.

**Spec:** không sửa Kafka catalog, D04 và ERD. Ở S0 chỉ viết rõ luồng trên vào D20 §5 (bước 1 hiện chỉ ghi "theo giao thức PQ-52") và SM-05 T2.

## 4. Xóa chi nhánh

- `DELETE /api/v1/branches/{branchId}`, chỉ chủ chi nhánh gọi được.
- Còn phòng đang hoạt động thì trả `409`. Không còn thì ghi `deleted_at` và gửi `BranchChanged` có `status=ARCHIVED`, trong cùng một giao dịch.
- Tạo phòng và chuyển phòng sang chi nhánh khác hiện không khóa dòng chi nhánh. Phải thêm khóa này, nếu không provider có thể tạo phòng vào chi nhánh vừa bị xóa.
- Phòng đã lưu trữ của chi nhánh vẫn phải mở xem được, trong khi câu lệnh đọc hiện nay lọc bỏ chi nhánh đã xóa. Có test riêng cho chỗ này.
- Web: nút xóa có hộp xác nhận, và nói rõ lý do khi còn phòng.

## 5. Ảnh phòng

**Đổi thứ tự:** `PUT /api/v1/rooms/{roomId}/images/order` nhận danh sách mã ảnh. Danh sách phải đúng bằng tập ảnh chưa xóa, nếu không thì trả `400`. Ảnh đầu tiên là ảnh bìa.

**Dọn R2:** job chạy mỗi ngày, chỉ xét file cũ hơn 24 giờ, xóa file không có trong `room_image` và `listing_snapshot`.

> [!danger] Làm đúng câu chữ D19 thì sẽ xóa nhầm ảnh
> Khi lưu trữ phòng, code xóa dòng `room_listing`, kéo theo mọi dòng `room_image`, kể cả ảnh provider đã gỡ trước đó. Bản lưu chỉ giữ ảnh đang hiện. Job sẽ thấy ảnh đã gỡ là "không ai dùng" và xóa, trong khi D19 §10 cho phép CP giữ link ảnh đó trong đơn cũ.

Cách tránh, thêm vào D19 §10 trong bước S0:
1. Lúc lưu trữ, ghi khóa của mọi ảnh, kể cả ảnh đã gỡ, vào `listing_snapshot`.
2. Các phòng đã lưu trữ trước bản này không còn thông tin ảnh đã gỡ, nên job bỏ qua hẳn thư mục ảnh của các phòng đó.
3. Lần đầu lên `main`, job chỉ ghi log danh sách sẽ xóa. Luong Chi Bach xem danh sách rồi mới bật xóa thật.

## 6. Biến còn thiếu trong DevOps registry (TD-I03-06)

`PPS_SEED_ENABLED`, `GATEWAY_SERVICE_SECRET_SEARCH`, `GATEWAY_SERVICE_SECRET_RATING`, `PP_PMS_RETURN_ORIGINS_SQUAD_10`, `RATING_MAX_REVIEWS`, `PPS_EVENT_SUGGESTIONS_ENABLED`. Ghi cùng lúc với biến mới của đợt này.

## 7. Test phải có

| Nợ | Test |
|---|---|
| TD-I03-02 | Dòng thừa cũ bị xóa; dòng mới, dòng của phòng đã lưu trữ và dòng khi shard hỏng được giữ |
| TD-I03-03 | Khách đặt phòng đúng lúc provider lưu trữ: chỉ một bên thắng, không có booking nào nằm trên phòng đã lưu trữ |
| TD-I03-03, điểm 1 | Bấm lưu trữ: tin gửi ra Kafka có `status=ARCHIVED` và không có trường `archiving` |
| TD-I03-03, điểm 2 | Sửa hoặc hủy gói giảm giá khi phòng đang chờ: phòng vẫn chờ, tin vẫn là `ARCHIVED` |
| TD-I03-03, điểm 3 | Bấm lưu trữ giữa lúc relay đang gửi tín hiệu cũ: tin `ARCHIVED` vẫn được gửi |
| TD-I03-03, điểm 4 | Bỏ mất câu trả lời đầu, bấm lại: phòng được lưu trữ. Job dọn không xóa tín hiệu của phòng đang chờ |
| TD-I03-03, điểm 5 | Sửa phòng đang chờ: nhận `409 ROOM_ARCHIVING` |
| TD-I03-05 | Tin trong `.dlt` đúng mẫu và không chứa nội dung tin gốc |
| TD-I03-10 | Danh sách thiếu, thừa, trùng ảnh bị từ chối; ảnh đã gỡ của phòng đã lưu trữ không bị xóa |
| TD-I03-11 | Tạo phòng cùng lúc xóa chi nhánh; người khác xóa bị từ chối |

**Trường hợp biên (unit test phải có)**

| Nợ | Trường hợp biên | Phải thấy |
|---|---|---|
| TD-I03-02 | Dòng cũ đúng 1 giờ, ngay trước và ngay sau mốc | Chỉ xóa dòng cũ hơn 1 giờ |
| TD-I03-02 | Shard hết giờ chờ hoặc trả lỗi | Giữ dòng, lần chạy sau xem lại |
| TD-I03-03 | Phòng chưa từng có booking; phòng chỉ còn booking đã hủy | Lưu trữ được |
| TD-I03-03 | Bấm lưu trữ hai lần liền; phòng đã lưu trữ rồi | Không lỗi, không lưu hai bản |
| TD-I03-03 | Trả lời `ACTIVE` có 0 booking khi đang chờ | Bỏ qua, phòng vẫn chờ |
| TD-I03-05 | Tin rỗng, tin không phải JSON | Vào `.dlt` đúng mẫu, không chặn tin sau |
| TD-I03-10 | Danh sách ảnh rỗng, phòng có một ảnh, mã ảnh của phòng khác | Rỗng khi phòng có ảnh và mã của phòng khác: `400`. Một ảnh: đạt |
| TD-I03-10 | File R2 đúng 24 giờ; công tắc xóa đang tắt; R2 trả lỗi giữa chừng | Chỉ xét file cũ hơn 24 giờ; tắt thì không xóa gì; lỗi thì dừng an toàn |
| TD-I03-11 | Xóa chi nhánh hai lần; chi nhánh chỉ còn phòng đã lưu trữ | Gửi `ARCHIVED` đúng một lần; chỉ còn phòng đã lưu trữ thì xóa được |
| Web | Chờ đúng 30 giây, mất mạng khi đang chờ | Mời bấm lại, không báo "đã lưu trữ" |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Sổ nợ I03]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
