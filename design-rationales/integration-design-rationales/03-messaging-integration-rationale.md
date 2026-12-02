---
id: D06
tags: [design-rationale, kafka, integration, pps]
status: approved
date: 2026-11-25
aliases: [D06 Rationale, Kafka Integration Rationale]
---
# D06 — Rationale thiết kế Kafka

> [!abstract] Quyết định đề xuất
> D06 dùng full state compact cho bản sao đọc và log có thời hạn cho request, response và sự kiện nghiệp vụ. Đề xuất job snapshot của service nguồn cho phục hồi sau restore nguồn hoặc mất broker. Người dùng đã duyệt plan D06. Nội dung giao thức nội bộ team PP duyệt 2026-11-30 (PQ-52); phần liên team đã chốt (PQ-53 ngày 2026-12-03, PQ-55 ngày 2026-12-02).

**Điều hướng:** ⬆ [[design-rationales/integration-design-rationales/00-index|Integration Rationales]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Walkthrough]]

## 1. Bối cảnh và yếu tố quyết định

- D03 có bảy service và một broker chung CP trên Máy 4. D05 giữ transaction cục bộ theo shard. Kafka đưa dữ liệu giữa service, còn DB giữ dữ liệu nghiệp vụ và kết quả idempotent.
- Cần dựng lại projection ngay cả khi backup DB đọc cũ, đồng thời xác định giới hạn khi DB nguồn hoặc broker mất dữ liệu. Booking cần giữ đúng một lần ngay khi consumer hoặc requester chết giữa chừng.
- Luồng đối tác cần correlation, retry theo contract, quyền tối thiểu và giữ khoảng thời gian trả lời. Forum D02 yêu cầu PP publish phòng lên PMS và cho phép mock khi Squad 10 trễ.

## 2. Quyết định, lý do và phương án đã xem

| Điểm | Phương án chọn / đề xuất | Lựa chọn khác và lý do |
|---|---|---|
| R1. Projection và recovery | Full state compact theo key cho 5 luồng snapshot; source job và generation staging khi nguồn hoặc broker mất tính liên tục | Delta với retention dài giảm payload, nhưng cửa sổ hữu hạn và vẫn mất khi broker mất. Quét source cho mọi lần restore thêm tải dù Kafka còn lành |
| R2. Tính đơn điệu | Publisher logic có mốc per-key trước append và broker fencing, đọc canonical snapshot; consumer áp dụng version | Chỉ so version ở consumer đủ cho projection chạy liên tục, nhưng compact có thể giữ v1 nếu v1 append sau v2; replay từ rỗng sẽ sai |
| R3. PMS nội bộ | Quote/create/cancel là ba cặp request/response đến Booking qua PMS Integration, giữ R8 | Event forward một chiều thiếu đường trả bookingId hoặc hết phòng. Để Booking đọc `pms.*` bỏ ranh giới partner. Giữ replica tồn kho tại PMS Integration có thể báo giá sai vì lag |
| R4. Failure và thứ tự | Phân lỗi hạ tầng/message hỏng/không rõ/thiếu parent; pause theo partition, park có kiểm version, DLT ack trước offset | “3 lần rồi DLT” cho mọi lỗi làm event hợp lệ vào DLT khi shard chết. Retry topic cho stream snapshot/chuỗi nghiệp vụ có thể đảo thứ tự theo key |
| R5. Quyền và quota | User theo service, quyền exact topic/consumer group, admin riêng. Fallback một user PP nếu CP yêu cầu | Một user thuận cho quota tổng nhưng mọi service chia quyền. Hai client/credential cho mỗi service nhận/ghi nội bộ và đối tác tăng vận hành; PQ-53 xác nhận cách áp quota tổng |
| R6. Request có hiệu ứng | Pending bền, unique business key, fingerprint nội dung. Booking create cố định shard ở `booking_directory` (D05 G4), ghi kết quả terminal cùng TX nghiệp vụ và ack trước offset | Giữ pending trong RAM mất correlation khi restart. Khóa mỗi correlation không chặn booking trùng khi CP đổi correlation. Đổi shard theo timeout có thể tạo hai hold nếu TX cũ commit muộn. CP đã đồng ý lỗi terminal và timeout (PQ-53, 2026-12-03) |
| R7. Broker và schema | RF1 theo D03, JSON versioned dùng mẫu contract, kiểm schema và retention ở GĐ2 | Broker nhân bản trên cùng máy không chịu được Máy 4 chết. Schema Registry giúp enforce phiên bản nhưng thêm hạ tầng; trước mắt cùng library/validation của PP và test contract |

## 3. Trade-off theo quality attribute

| Thuộc tính | Hệ quả và cách kiểm |
|---|---|
| Availability | Hai Booking instance cùng consumer group và dùng cùng DB shard, bảo vệ mất process. Một broker và mất DB shard vẫn là điểm lỗi. Diễn tập process/broker/shard và đo rebalance + redelivery |
| Consistency | Outbox, business key và version guard chịu giao nhận lặp. Rating, Catalogue, Search và PMS có độ trễ projection. Với hiệu ứng giữ phòng, dùng Booking chính chủ; hết timeout chạy đối soát, không đoán đã hủy |
| Recoverability | Dựng staging và cutover có kiểm tập key, watermark và RPO. Tạm dừng ghi khi source restore, cần quyền vận hành được duyệt. Snapshot không phục hồi giao dịch đã mất hoặc lịch sử ngoài retention |
| Performance / capacity | Compact full state giữ record lớn hơn delta; một publisher/stream dễ lý giải permit và thứ tự nhưng giới hạn thông lượng. Đo size inventory, lag theo partition, overhead transaction, disk và producer throttle GĐ2 |
| Security / privacy | Phân quyền theo service giảm blast radius. ACL topic chưa đủ để ngăn hai subscriber đọc một trường, nên payee nhạy cảm chỉ Booking được giải mã và DLT giữ tối thiểu |
| Interoperability | Giữ envelope và 22 topic ở bản pin; trao đổi qua PR #3/S1-16 nếu thay đổi contract. CP có thể chạy monolith hoặc microservice với cùng giao thức Kafka |

## 4. Trạng thái và bước nối tiếp

D07 tiếp nhận ACL/quota, D08 topology, D10/D11 hai đầu Booking/PMS Integration, D14 các sequence, D15 diễn tập phục hồi, D17 các trade-off và D18/S1-16 kế hoạch ký PMS contract. Câu hỏi tập trung tại [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]]. Chỉ nâng trạng thái sau khi có bằng chứng PP, CP và Squad 10 cho phần họ sở hữu.

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Walkthrough]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Catalog Kafka PP]]
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Rationale]]
- [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|D05 Rationale]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02]]
- [Apache Kafka compaction and quota](https://kafka.apache.org/design/)
