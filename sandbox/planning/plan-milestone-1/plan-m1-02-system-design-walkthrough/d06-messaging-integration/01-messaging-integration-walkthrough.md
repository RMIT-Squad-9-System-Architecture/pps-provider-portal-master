---
id: PLAN-M1-02
design: D06
tags: [design-walkthrough, kafka, integration, pps]
status: proposed
aliases: [D06 Walkthrough, Messaging and Integration]
---
# D06 - Messaging & Integration (Kafka)

> [!abstract] Tóm tắt
> D06 quy định Kafka cho bảy service PP, CP và PMS. Broker chung CP trên Máy 4, DB từng service giữ dữ liệu nghiệp vụ. Người dùng đã duyệt plan viết D06. Giao thức chi tiết team PP duyệt 2026-11-30 (PQ-52); thay đổi liên team đã chốt (PQ-53 ngày 2026-12-03, PQ-55 ngày 2026-12-02) và theo PMS contract.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/00-index|D06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[technical-documents/external-systems/01-pp-kafka-message-catalog|Catalog JSON]]

## 1. Ranh giới và đầu vào

| Nguồn | Áp dụng |
|---|---|
| D03 §6, R2/R8/R13/R15 | Bảy service, Kafka nội bộ, PMS chỉ qua PMS Integration, một broker |
| D05 §5–6, PQ-48 | Directory dẫn tới DB shard, outbox cùng transaction nghiệp vụ, inbox, parked event. Phương án mở rộng D06 ghi theo PQ-52 (✅ 2026-11-30) |
| PR #3 contract `5e71144` | Bản nháp đối chiếu `00-conventions.md` §7–9, `02-kafka-topics.md`, `pp-provided/02-booking-payment.md`, `03-quality-attributes.md`. So lại trước khi gửi đề xuất |
| PQ-12/13/32/33/41/42 | PMS sao chép listing tĩnh, chuyển tiếp booking về PP sở hữu; thanh toán đối tác theo phân công hiện có; tên/luồng liên squad vẫn đề xuất |
| Forum D02 §1b, CL-01 | PP publish phòng lên PMS; mock khi partner trễ; giữ 🎁 escrow, FTS và event favorite |

Q0–Q5 của plan giữ đủ sáu phần thiết kế, ba cặp PMS nội bộ, chính sách lỗi theo loại, user Kafka theo service và compact full state cho bản sao đọc. Chi tiết cấu hình, ACL, schema, thứ tự publish, recovery và thay đổi DB dưới đây: phần nội bộ PP đã duyệt (PQ-52, 2026-11-30), phần liên team và ERD đã chốt (PQ-53, PQ-54, PQ-55). Kafka xử lý giao nhận ít nhất một lần. Các thao tác DB, PayPal và nghiệp vụ dùng khóa idempotency riêng.

## 2. Contract CP có 22 topic

Một dòng là một topic; cột “Bên tạo” giữ nguyên contract, kể cả hai topic event do CP tạo. Mỗi topic có 3 partition theo §8.4, cùng broker RF 1. Key và payload của `rs.*` giữ nguyên bản pin, kể cả `source = CP/PP`; không thêm trường nội bộ vào contract. Retention do bên tạo quyết định ở PR #3; dùng delete theo thời gian, con số phải xác nhận và đo ở GĐ2. `rs.event.favorite.dlt` là dòng PP đề xuất và giữ 3 partition theo baseline; quy tắc 1 partition chỉ cho DLT nội bộ mới.

| Topic | Gửi | Đọc | Bên tạo | Key | Service PP |
|---|---|---|---|---|---|
| `rs.search.providers.request` | CP | PP | PP | `cityCode` | Search |
| `rs.search.providers.response` | PP | CP | CP | `cityCode` | Search |
| `rs.search.rooms.request` | CP | PP | PP | `providerId` | Search |
| `rs.search.rooms.response` | PP | CP | CP | `providerId` | Search |
| `rs.booking.quote.request` | CP | PP | PP | `roomId` | Booking |
| `rs.booking.quote.response` | PP | CP | CP | `roomId` | Booking |
| `rs.booking.create.request` | CP | PP | PP | `orderId` | Booking |
| `rs.booking.create.response` | PP | CP | CP | `orderId` | Booking |
| `rs.booking.cancel.request` | CP | PP | PP | `bookingId` | Booking |
| `rs.booking.cancel.response` | PP | CP | CP | `bookingId` | Booking |
| `rs.booking.eligibility.request` | CP | PP | PP | `customerId` | Booking |
| `rs.booking.eligibility.response` | PP | CP | CP | `customerId` | Booking |
| `rs.booking.outcome` | PP | CP | CP | `bookingId` | Booking |
| `rs.rating.statistics.request` | PP | CP | CP | `providerId` | Rating |
| `rs.rating.statistics.response` | CP | PP | PP | `providerId` | Rating |
| `rs.rating.summaries.request` | PP | CP | CP | Không có | Rating |
| `rs.rating.summaries.response` | CP | PP | PP | Không có | Rating |
| `rs.rating.reviews.request` | PP | CP | CP | `providerId` | Rating |
| `rs.rating.reviews.response` | CP | PP | PP | `providerId` | Rating |
| `rs.event.favorite` | CP | PP | CP | `eventId` | Event |
| `rs.event.notification` | PP | CP | CP | `eventId` | Event |
| `rs.event.favorite.dlt` | PP | PP | PP | `eventId` | Event (PP đề xuất) |

Search định tuyến theo city, hoặc theo provider/room directory và các shard liên quan. Booking định tuyến quote bằng `roomId`, create bằng room/quote trong payload (key `orderId` dành cho thứ tự/idempotency), cancel bằng `bookingId`. Eligibility nhận `customerId` và `providerId`; tra các shard provider có listing, chỉ kết luận không đủ điều kiện nếu mọi shard liên quan đã trả lời. Nếu có bằng chứng đủ điều kiện ở một shard thì trả kết quả theo contract; shard chưa trả lời mà chưa có bằng chứng thì trả lỗi thử lại được. Rating dùng ba cặp cùng một group response; summaries poll mỗi 10 phút theo D03 R4, lưu revision tại Rating trước khi xuất snapshot cho Search. Event Notification giữ lịch theo SM-13 và publish qua topic do CP tạo.

## 3. Topic và group PP

Catalog là nguồn cho khóa, payload, JSON, bên tạo, retention và ACL theo hàng. Tóm tắt logic phục hồi và ranh giới tiêu thụ:

| Topic hoặc cặp | Bên gửi → bên dùng | Chính sách và group |
|---|---|---|
| `pp.account.provider-changed` | Account → Search, Booking, Event, PMS Integration | Compact theo provider; mỗi shard Search/Booking đọc độc lập; Event `pp-event-main`; PMS `pp-pms-main` |
| `pp.catalogue.branch-changed` | Catalogue → Search, Booking, PMS Integration | Compact theo branch; group theo shard và PMS `pp-pms-main` |
| `pp.catalogue.listing-changed` | Catalogue → Search, Booking, PMS Integration | Compact theo room; group theo shard và PMS `pp-pms-main` |
| `pp.booking.inventory-changed` | Booking → Search, Catalogue | Compact theo room; group theo shard |
| `pp.rating.summary-updated` | Rating → Search | Compact theo provider; group theo shard; Rating là bản sao CP |
| `pp.booking.status-changed` | Booking → PMS Integration | Delete, `pp-pms-status`; sự kiện nghiệp vụ cần lịch sử |
| `pp.booking.payment-outcome` | Booking → PMS Integration | Delete, `pp-pms-status`; kết quả hoàn tiền của khách squad khác |
| `pp.search.top-providers.request/.response` | Event → Search → Event | Delete, `pp-search-requests` / `pp-event-responses` |
| `pp.pms.quote.request/.response` | PMS Integration → Booking → PMS Integration | Delete, `pp-booking-requests` / `pp-pms-responses` |
| `pp.pms.booking-create.request/.response` | Như quote | Delete, cùng group |
| `pp.pms.booking-cancel.request/.response` | Như quote | Delete, cùng group |

Projection DB shard dùng `pp-<service>-vn` và `pp-<service>-th` và nhận đủ stream đã subscribe. Mọi group shard đã subscribe đều thấy từng snapshot branch/listing/inventory. Nếu country khớp thì upsert; nếu country không khớp thì gỡ projection/child index cục bộ và giữ version marker của key, kể cả khi row chưa từng tồn tại. Khi đổi nước, snapshot mới đủ để shard cũ dọn và shard mới dựng. Envelope country là nguồn định tuyến cho projection, còn việc đổi nơi sở hữu dữ liệu cần design dữ liệu riêng. Account/Rating cung cấp bản chung cho các shard có listing liên quan; country cư trú không dùng để loại provider khỏi shard có chỗ ở. Lưu cha tham chiếu hoặc full snapshot mới nhất ngay cả khi listing tới muộn; khi parent cần thiết chưa tới thì park theo §5. D05 dùng applier nội bộ cho bản sao ở `global`.

Request group `pp-{booking,search}-requests` nghe cả cặp CP và PP của service tương ứng. Booking và Search có hai instance cùng group, mỗi instance truy cập được cả hai shard; failover của process khác với DB shard outage. Giới hạn timeout kết nối SQL theo ngân sách request để request của shard lỗi không giữ worker lâu; partition Kafka là hash key, có thể chứa cả hai nước. Chặng trả lời của Rating dùng `pp-rating-responses`; Event nhận favorite bằng `pp-event-favorites`. Chặng PMS nói trực tiếp ở §7 dùng group riêng của PMS Integration. Với Booking group classic, `session.timeout.ms = 10000` theo PP-API-08; kiểm heartbeat thấp hơn timeout, broker cho phép giá trị này và đo cả rebalance lẫn thời gian chạy lại request ở M2. Frontend đi đường Gateway và instance dự phòng vẫn đọc cùng DB theo D03.

## 4. Request/response, thời gian và idempotency

| Quy tắc | Lý do | Lỗi xử lý |
|---|---|---|
| **Lưu yêu cầu trước khi gửi.** Ghi `pending` vào DB, dùng khóa hoặc CAS để chỉ một worker gửi lần kế. | Tiến trình khởi động lại có thể tiếp tục từ trạng thái đã lưu. | Tiến trình chết quanh lúc gửi hoặc hai worker cùng thử lại. |
| **Gửi lại có giới hạn.** Giữ `correlationId` và khóa nghiệp vụ, cấp `messageId` mới. Các luồng `rs.*` trong bảng dưới gửi tối đa bốn lần. | Bên nhận nhận ra cùng một yêu cầu dù message được gửi lại. | Timeout, lỗi tạm thời hoặc lần gửi trùng. |
| **Kiểm tra phản hồi trước khi dùng.** Đối chiếu topic, nguồn, loại, correlation và operation. Kết quả cuối từ lần gửi cũ vẫn dùng được khi còn `pending`. | Gắn kết quả vào đúng yêu cầu và tránh gửi thừa do lỗi tạm thời của lần cũ. | Phản hồi sai luồng, đến muộn hoặc đến đảo thứ tự. |
| **Giữ shard gốc cho booking create.** Lần ghi directory đầu tiên giữ shard và fingerprint. Retry khớp payload dùng lại shard đó. Đổi payload hoặc đích thì trả xung đột. | Cùng một khóa đặt phòng luôn tra cứu và ghi trên cùng shard. | Giữ phòng trùng khi cache đổi, shard tạm lỗi hoặc cùng khóa được dùng với payload khác. |
| **Lưu kết quả cùng giao dịch nghiệp vụ.** Ghi booking, kết quả cuối và outbox cần thiết trong một giao dịch. Chờ Kafka ack phản hồi rồi mới commit offset. | Lần xử lý lại đọc kết quả đã lưu và trả phản hồi, kể cả khi correlation mới. | Tiến trình chết sau khi giữ phòng nhưng trước Kafka ack hoặc commit offset. |
| **Đối soát khi create/cancel chưa rõ kết quả.** Kiểm tra deadline trước khi tạo hiệu ứng mới. Lưu bằng chứng nếu create/cancel đã đóng mà kết quả còn bất định. | Booking có thể đã commit trước khi bên gửi hết lượt chờ. Cách đối soát với CP/PMS đã chốt ở PQ-53/PQ-55. | Mất phản hồi create, giữ phòng mới sau deadline hoặc hủy nhầm booking đã commit. |

### 4.1. Thời gian chờ và gửi lại theo luồng

| Chặng | Người gửi → người trả | Thời gian và lần gửi lại |
|---|---|---|
| Search/Booking và Rating `rs.*` | CP → Search/Booking, Rating → CP | 10 s/lần; gửi lại sau 2, 4, 8 s sau khi timeout hoặc lỗi retryable. Tối đa bốn lần, lịch chờ danh nghĩa 54 s gồm bốn mốc 10 s |
| Top providers | Event → Search | 10 s đề xuất mỗi lần; khi lỗi tạm thời lên lịch lại mỗi phút (đề xuất), đến hết ngày sự kiện theo múi giờ sự kiện. Lỗi schema vào DLT; không chuyển timeout hạ tầng thành lỗi dữ liệu |
| Publish/withdraw listing | PMS Integration → PMS | Đề xuất chờ 10 s/lần và backoff 2/4/8 s theo mẫu §8.3, rồi đánh dấu publication cần đối soát theo SM-16; chờ PMS contract xác nhận |
| Reservation ngoài | PMS → PMS Integration | Đề xuất chờ 3 s/lần, gửi lại một lần sau 1 s, danh nghĩa 7 s. Chừa 3 s cho chi phí ngoài chuỗi PMS→PP trong ngân sách 10 s của CP |
| Reservation nội bộ | PMS Integration → Booking | Tối đa 2 s/lần và trong deadline còn lại, chừa 1 s mỗi lần cho queue, route, commit và trả response ngoài. Hết ngân sách thì trả retryable nếu còn đường trả; lần ngoài tiếp theo gọi lại bằng cùng khóa. Lễ tân duyệt/outcome chạy sau |

### 4.2. Ghi yêu cầu và gửi lại

- Ghi pending vào DB trước khi publish, gồm correlation, operation, partner, response topic, immutable body/key, attempt, thời điểm và trạng thái; claim bằng khóa/CAS để chỉ một worker gửi lần kế.
- Lời gọi chờ ngay dùng send trực tiếp có giới hạn thời gian, lấy pending làm căn cứ phục hồi nếu chết trước/sau send. Lịch nền có thể dùng outbox theo SM-18, nhưng lúc tính timeout dùng thời điểm gửi attempt.
- Gửi lại có `messageId` mới, cùng `correlationId`, attempt tăng. Crash/send không rõ kết quả cho phép gửi lại, giữ khóa nghiệp vụ.

### 4.3. Kiểm tra và áp dụng phản hồi

- Response phải đúng topic, nguồn, type, correlation và operation. Response terminal hợp lệ từ attempt cũ được nhận khi operation vẫn pending.
- Nếu xác định retryable thuộc attempt cũ, chỉ dùng cho telemetry. Với envelope partner không echo attempt, chỉ phản ứng sớm khi mới gửi một attempt; sau đó dùng timer hiện hành để lên lịch và tránh response retryable cũ kích hoạt lần gửi thừa.
- Response không nhận dạng hoặc đến sau đóng pending được log theo ID và không áp dụng lại; với create/cancel đã đóng bất định, TX ghi bằng chứng đối soát bền vững gồm business key, correlation, kết quả hoặc ID và thời điểm rồi mới commit offset. Giữ business outcome riêng với trạng thái chờ response.

### 4.4. Xác thực và xác định khóa nghiệp vụ

- Xác định response topic từ bảng allowlist, kiểm `replyTo` khớp và quyền của caller theo payload/partner.
- Đọc hoặc giữ khóa `(partner, operation, businessKey)` và fingerprint của payload nghiệp vụ chuẩn hóa, bỏ metadata lần gửi như correlation, message ID, attempt và thời điểm gửi.
- Booking create CP dùng `orderId`; PMS dùng `pmsBookingId` trong phạm vi đã xác thực. D18 xác nhận phạm vi duy nhất với PMS trước tích hợp.
- Cancel CP dùng `cancel-{bookingId}` từ bookingId đã xác thực (quy ước PP-API-08), giữ Kafka envelope gốc. Các thao tác đọc dùng `(partner, operation, correlationId)`.

### 4.5. Giữ shard gốc khi tạo booking

Dùng quy tắc [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại|D05 §5.3]].
- TX-G đầu tiên ghi shard và `request_fingerprint` theo `booking_id`; chỉ sau khi xác nhận commit mới được ghi shard.
- Retry khớp payload dùng shard đã ghi, kể cả cache đổi. Cùng khóa nhưng khác payload hoặc đích yêu cầu thì trả xung đột và giữ binding cũ.
- Shard tạm lỗi hoặc commit chưa rõ thì thử lại hoặc đối soát trên shard đã ghi, kể cả khi hết thời gian chờ response. Giữ nguyên envelope ngoài và theo PQ-53/55 (đã chốt) về cách biểu diễn lỗi.

### 4.6. Ghi kết quả và commit offset

- Một TX shard ghi thay đổi tồn kho/booking, kết quả terminal và outbox cần thiết. Hai instance cạnh tranh cùng khóa, một TX thắng và bên kia đọc kết quả đã commit.
- Nếu cùng business key và payload nhưng correlation mới, bọc lại kết quả lưu bằng correlation hiện tại và message ID mới. Lỗi hạ tầng trước commit thì retryable và chưa có kết quả terminal.
- Giữ kết quả thay đổi trạng thái tối thiểu 24 h theo §7. Ngoài cửa sổ đó, giữ binding và đối soát nếu thiếu bằng chứng kết quả.
- Sau commit, publish và chờ Kafka ack rồi commit offset. Nếu chết giữa commit và ack/offset, đọc lại kết quả.
- Nếu ack fail, pause/seek tại record đó hoặc chỉ commit tới mốc hoàn thành liên tục cùng partition.
- PayPal/escrow dùng idempotency của D04/D10 và job đối soát độc lập.

### 4.7. Request quá hạn và kết quả bất định

- Proposed guard tính tuổi từ `sentAt` từng attempt, kiểm clock skew, các chặng nội bộ mang `deadlineAt` UTC và dùng monotonic timer cục bộ. Kiểm ngân sách trước chạy và trước hiệu ứng mới.
- Request đến sau giờ vẫn có thể đọc kết quả đã commit nếu contract cho phép; không tạo hold mới. `sentAt` của lần gửi lại mới không biểu diễn deadline tổng CP.
- PP có thể commit ngay trước CP hết lần 4. PP-API-09 hiện là REST lookup theo `bookingId`; CP chỉ có `orderId` khi mất create response.
- PQ-53 (✅ 2026-12-03) chốt đề xuất lookup theo orderId hoặc đối soát outcome tương quan, trạng thái bất định, owner quyết định hủy/nhả hold và escrow.
- Chạm timeout không đồng nghĩa hủy. PQ-55 xử lý cùng bài toán ở chặng PMS, không mặc định giải phóng phòng.

## 5. Consumer, lỗi, DLT và broker outage

| Quy tắc | Lý do | Lỗi xử lý |
|---|---|---|
| **Lỗi hạ tầng tạm thời.** Với event, pause partition bị lỗi, tiếp tục poll và retry có backoff. Với request, trả lỗi retryable nếu còn đường trả lời. | Partition lành vẫn tiến được, còn record lỗi vẫn có cơ hội xử lý khi hạ tầng hồi phục. | DB hoặc broker gián đoạn, phản hồi chưa được Kafka ack. |
| **Message hỏng vào DLT hoặc quarantine.** Dùng DLT được cấp quyền hoặc lưu bền trong DB nội bộ. Chỉ commit offset sau khi lưu thành công. | Giữ bằng chứng điều tra để luồng tiếp tục qua record hỏng. | Sai schema, version hoặc key. DLT hoặc quarantine lỗi thì giữ offset. |
| **Lỗi chưa rõ nguyên nhân.** Thử tối đa ba lần tổng cộng rồi đưa vào DLT hoặc quarantine. Lưu bền bộ đếm theo record và consumer group. | Giới hạn thử lại vẫn có hiệu lực sau restart hoặc rebalance. | Một record liên tục gây lỗi chưa phân loại và chặn partition. |
| **Event thiếu bản ghi cha.** Ghi `parked_event` trong DB rồi commit offset. Áp dụng theo phiên bản khi bản ghi cha đến. | Giữ được event đang chờ và cho phép consumer xử lý các record khác. | Bản ghi con đến trước cha hoặc event cũ đến sau phiên bản mới. |
| **Phục hồi sau gián đoạn broker.** Outbox giữ bản ghi chưa được Kafka ack. Consumer tiếp tục từ offset đã commit khi broker lên lại và volume còn. | Outbox hỗ trợ gửi lại. Kafka ack xác nhận broker đã nhận, còn trạng thái bên nhận cần đối soát khi mất log. | Broker tạm dừng hoặc partner chưa đọc outcome. Mất log hoặc quá retention thì theo §6. |

### 5.1. Phân loại lỗi theo luồng xử lý

| Loại lỗi | Event | Request / response |
|---|---|---|
| Hạ tầng tạm thời (DB/circuit/broker) | Pause partition lỗi trong group shard, vẫn poll/heartbeat; exponential backoff có jitter (đề xuất 1–60 s), thử lại vô hạn trong lúc log còn giữ record; không tăng bộ đếm lỗi không rõ | Request trả `ERROR` retryable ngay khi đường trả lời dùng được; nếu không ack được, giữ offset chưa commit và retry. Consumer response gặp DB lỗi thì giữ offset để apply lại, không ghi đè pending terminal |
| Message hỏng, sai schema/version/key | Ghi DLT/quarantine ngay theo quyền | DLT/quarantine có kiểm soát; chỉ trả lỗi terminal nếu xác thực được caller, correlation và topic phản hồi |
| Lỗi không rõ | Ba lần xử lý tổng cộng, đề xuất lần đầu + hai lần thử lại; sau đó DLT/quarantine theo quyền | Áp dụng khi không phân loại được lỗi; nếu xác định DB chưa commit có thể trả retryable, nếu commit không rõ thì tra khóa idempotency trước |
| Thiếu parent | TX ghi `parked_event` rồi commit offset; worker áp dụng theo version khi parent đến, cảnh báo theo tuổi | Tra DB nguồn của chính service; lỗi hợp lệ như not found chỉ trả terminal khi nguồn đã xác nhận, hạ tầng trả retryable |

### 5.2. Cách ly partition và xử lý event chờ

- Các group shard có listener tách riêng. Nếu dùng Spring Kafka, dùng pause/seek theo partition và vẫn poll; `ContainerPausingBackOffHandler` pause cả container nên không dùng chung container để giả lập cách ly partition.
- Khi record đậu trong `parked_event`, phép upsert theo version giữ trạng thái mới nhất; với event nghiệp vụ đòi thứ tự, park cả chuỗi key sau điểm gãy hoặc chặn key đến khi giải quyết.
- D05 giữ `processed_message` cho sự kiện nghiệp vụ và dùng business ID cho chống lặp; projection dùng version.

### 5.3. Bộ đếm cho lỗi chưa rõ nguyên nhân

- Bộ đếm lỗi không rõ lưu bền theo `(consumer_group, topic, partition, offset)` của generation hiện hành, tăng mỗi lần xử lý lỗi không rõ và giữ qua restart/rebalance.
- Nếu DB giữ bộ đếm mất, xử lý theo lỗi hạ tầng và giữ offset.
- Dọn trạng thái theo TTL sau khi record đã hoàn thành/DLT và commit; việc ghi quarantine/DLT có khóa sự cố idempotent theo cùng định danh.

### 5.4. Ghi DLT hoặc quarantine

- Mỗi nguồn `pp.*` có `<topic>.dlt` theo catalog. Với `rs.*` và `pms.*` chưa có DLT được cấp quyền, lưu PP-local quarantine bền ở DB service với metadata và tham chiếu payload đã lọc/mã hóa (TTL đề xuất 7 ngày); chỉ commit offset sau khi lưu.
- Nếu nguồn lỗi schema của request nhưng route/correlation/identity còn hợp lệ, có thể trả lỗi terminal đã chuẩn hóa; ack response trước offset nếu đã chọn gửi. Khi quarantine không ghi được, giữ offset và pause thay vì bỏ record.
- `rs.event.favorite.dlt` theo PR #3; trước khi partner duyệt hoặc grant chưa có thì dùng quarantine cục bộ tương tự.
- Consumer ghi metadata cần điều tra (topic, partition, offset, key an toàn, lỗi, reference/payload đã giới hạn) rồi ack mới commit. DLT lỗi thì nguồn vẫn chưa commit.
- Nội dung nhạy cảm nằm trong quarantine mã hóa và có TTL, không ghi nguyên văn vào log.

### 5.5. Điều tra, phát lại và giám sát

- Ops dùng role riêng đọc DLT/quarantine và kiểm nguyên nhân, phiên bản, khóa và idempotency.
- Với compact yêu cầu publisher gốc đọc lại full state rồi phát hợp lệ (không phát lại byte cũ); với event lịch sử dùng luồng replay có kiểm soát từ producer/ops, giữ ID nghiệp vụ và so với kết quả đã xử lý.
- Request hết hạn chuyển đối soát hoặc một request mới được chủ nghiệp vụ cho phép.
- Khi có message mới vào DLT của Booking/PMS, phát log có cấu trúc để tạo cảnh báo theo log. Dashboard Cloud Monitoring dùng số đo do ứng dụng hoặc bộ thu Kafka cung cấp cho lag, tuổi partition bị pause, retry exhaustion, parked age, outbox age và quota throttle. Ghi `correlationId` để tra chuỗi xử lý qua Cloud Logging. Ngưỡng được đo ở GĐ2 (D07/D15).

### 5.6. Khi broker, partner hoặc shard gián đoạn

- Một broker RF 1 có `acks=all`, nhưng chỉ một replica xác nhận. Broker tạm dừng với volume còn thì outbox nghiệp vụ giữ record chưa ack; broker lên lại, consumer đọc từ offset commit.
- CP down thì PP vẫn làm nội bộ khi phụ thuộc cho phép; rating request hết lượt, outcome và event dựa vào outbox/retention.
- PMS down thì listing chờ response nghiệp vụ và SM-16 retry/đối soát. Outcome có thể đã được Kafka ack dù PMS chưa đọc, nên outbox ack chỉ xác nhận broker nhận.
- Nếu Kafka retention hết hoặc mất log, đối soát lại outcome từ trạng thái/lịch sử Booking và trạng thái chuyển tiếp PMS, phát qua relay chính chủ với ID nghiệp vụ cũ. PP không tự tạo booking thay partner.
- Shard lỗi thì group projection tương ứng tạm dừng, shard lành xử lý; request chung vẫn trả cho shard lành theo giới hạn ở §3.
- Nếu outage vượt retention delete hoặc mất cả Kafka volume, không bảo đảm có lại lịch sử; dùng §6 và đối soát booking/payment/CP/PMS. Giám sát disk/lag so với retention, báo trước khi backlog quá cửa sổ giữ.

## 6. Phục hồi bản sao và thứ tự publish

| Quy tắc | Lý do | Lỗi xử lý |
|---|---|---|
| **Phát trạng thái đầy đủ theo key.** Mỗi snapshot có `sourceVersion` tăng và trạng thái xóa rõ ràng. | Bản sao có thể lấy trạng thái mới nhất của từng key và nhận biết key đã xóa. | Event cũ đến muộn hoặc dấu xóa hết hạn trong log. |
| **Giữ thứ tự ghi vào topic compact.** Publisher đọc lại snapshot từ nguồn, bỏ phiên bản cũ và dùng Kafka fencing để chặn producer cũ khi takeover. | Kafka compaction giữ bản ghi có offset cuối của key. Kiểm tra version ở consumer chỉ bảo vệ bản sao đang chạy. | Phiên bản cũ được ghi sau phiên bản mới hoặc producer cũ gửi tiếp sau failover. |
| **Giữ phiên bản tăng khi Account đổi shard.** Shard đích cấp phiên bản cao hơn. Publisher kiểm tra định tuyến chính thức và đợi chuyển shard xong. | Snapshot sau khi chuyển shard tiếp nối phiên bản ở shard nguồn. | Relay cũ phát dữ liệu từ shard nguồn sau khi route đã chuyển. |
| **Chỉ mất DB bản sao.** Khi nguồn và log còn tốt, replay topic compact vào staging, tắt tác dụng phụ và kiểm tra key, số lượng, phiên bản trước khi chuyển đọc. | Dựng lại bản sao từ trạng thái còn trong Kafka và kiểm tra được kết quả trước khi phục vụ. | Mất projection, cache hoặc chỉ mục ES phụ thuộc. Replay có thể gửi lại email hoặc tạo hiệu ứng nghiệp vụ nếu bật các tác dụng phụ. |
| **DB nguồn restore bản cũ hoặc mất Kafka.** Cô lập luồng cũ, phát snapshot đầy đủ từ nguồn đã xác minh vào thế hệ topic/group mới và kiểm tra staging trước khi chuyển. | Nguồn và log có thể lệch nhau. Một thế hệ mới cho phép xác minh dữ liệu trước khi mở đọc và ghi. | Phục hồi nhầm bản ghi từ log cũ, thiếu key hoặc thiếu lịch sử booking/payment. Lịch sử thiếu cần đối soát riêng. |
| **Giữ thứ tự sự kiện booking.** Ghi số thứ tự cùng outbox, giữ event ID, chờ ack hoặc đối soát event đầu trước khi phát event sau cùng key. | Mỗi booking có lịch sử chuyển trạng thái theo thứ tự và bên nhận có thể nhận ra bản phát lại. | Outcome đến đảo thứ tự hoặc tạo hiệu ứng lần hai sau outage. |

### 6.1. Phát snapshot theo key

- Mỗi key có full snapshot và `sourceVersion` tăng, `version` là phiên bản schema. Xóa bằng trạng thái rõ ràng kèm snapshot cần thiết, không dựa tombstone hết hạn.
- Booking tăng `inventory_version` theo room trong TX cập nhật đêm, `activeBookingCount` và outbox; consumer thay toàn bộ projection đêm của room trong cùng TX theo version và dùng business guard hiện có cho thao tác nhạy cảm với tồn kho.
- Horizon và byte budget là đề xuất trong catalog; đo trước cam kết triển khai và đổi thiết kế key nếu cần, giữ đủ ngày hợp lệ được SRS cho phép.

### 6.2. Giữ thứ tự ghi vào topic compact

- Outbox của shard gửi tín hiệu refresh có key, dùng một publisher logic mỗi topic compact/generation. Publisher đọc lại snapshot chính chủ, theo thứ tự tuần tự mỗi key, không publish từ outbox payload cũ.
- Đề xuất mốc version đã dành theo key trong DB service, kèm dấu vân tay và snapshot/envelope bền vững nếu lần retry có thể đổi bytes. Khóa mốc và cập nhật có điều kiện trước append; relay takeover khởi tạo producer mới và đọc lại mốc trước cùng key.
- Bỏ version nhỏ hơn mốc; khi bằng, chỉ gửi lại cùng snapshot (dùng lại bytes đã lưu nếu mã hóa có nonce). Retry từ mốc chỉ sau khi đọc canonical state; nguồn thiếu hoặc bị restore thì dừng và chạy phục hồi.
- Mỗi publisher dùng `transactional.id` ổn định theo topic/generation để Kafka fence producer cũ khi takeover; consumer `read_committed`. Publisher mới không xử lý trước khi fence xong.
- Kết thúc bằng broker ack/commit rồi mới đánh dấu tín hiệu xử lý. DLT/operator không có quyền ghi trực tiếp compact topic; chỉ gọi publisher gốc.
- Mốc có thể cao hơn Kafka sau crash, lần sau gửi lại cùng hoặc mới hơn.
- Kafka compact chọn theo offset, nên version guard của consumer một mình không đủ nếu v1 từng được append sau v2.

### 6.3. Account đổi shard

- Sau freeze nguồn, copy giữ version, đích dành version mới lớn hơn nguồn.
- Publisher Account đọc route canonical và payload đúng shard, kiểm lại route trước khi dành/publish version.
- Nếu directory còn `MIGRATING`, đợi switch; relay cũ đi chung publisher và fence theo quy tắc trên. Như vậy sau switch, không append version nguồn nhỏ hơn snapshot đích.
- Kiểm v2 rồi tín hiệu v1, takeover khi producer cũ treo, rollback, và AK/DB nguồn restore; D05 §5.2 giữ quyền traffic, D06 bổ sung quyền publish.

### 6.4. Chỉ mất DB bản sao, nguồn và log lành

- Dừng consumer group đúng bản sao. Tạo projection staging trống (gồm cache/ES phụ thuộc) hoặc chứng minh bản sao sẵn có đủ và đúng tập key.
- Chụp end offset từng partition, replay từ earliest theo version đến mốc (sau khi xác nhận mọi trường/chính sách tương thích). Tắt tác dụng phụ như email, publish phòng, outcome và booking khi replay.
- Đối chiếu key/count/version với nguồn, disabled marker và child parks; catch up, đổi read pointer rồi bật group lại.
- Với PMS, reconcile staging với publisher listing đã gửi; chỉ phát thay đổi listing qua job có idempotency khi D18 xác nhận.

### 6.5. DB nguồn restore cũ hoặc mất Kafka

> **Phạm vi M2 (D15 V11, PQ-63, 2026-11-28):** khi mất Máy 6, M2 không dựng lại Máy 6 và không chạy các bước dưới; Provider Portal dừng, dữ liệu còn ở bucket R2 ngoài GCP. Các bước giữ làm mô tả thiết kế cho DB nguồn restore cũ hoặc mất Kafka, team PP duyệt 2026-11-30 (PQ-52).

- Người vận hành được PP duyệt điều phối. Cô lập phạm vi (đóng ghi/relay, fence producer cũ và dừng group), xác nhận snapshot authoritative nhất, WAL/backup còn lại, directory và hiệu ứng bên ngoài.
- Chọn generation mới từ registry vận hành nằm ngoài DB đã restore hoặc topic/group mới có ACL riêng, cùng broker nếu còn. Ops chọn registry ngoài vùng restore để chỉ có một generation đang phục vụ; client dùng mapping cấu hình topic/group của generation đó, gồm grant mới.
- Dựng staging trống và phát full snapshot từ nguồn đến watermark đã chụp khi dừng ghi, đối chiếu tập key, checksum/version, tombstone dạng state và dữ liệu mồ côi trước khi đổi route/offset.
- Mốc đọc vừa đổi phải giữ offset ngay sau watermark đã áp dụng hoặc idempotently bắt kịp phần đuôi trước khi mở đọc. Khi kiểm qua, cắt chuyển các service cùng generation rồi mới mở ghi.
- Lưu manifest generation, người phê duyệt, thời điểm, key count, offsets và bằng chứng dựng lại; nếu kiểm lỗi, giữ dừng ghi/cutover và khôi phục route chỉ khi thế hệ cũ còn đúng. Không reset version của projection đang phục vụ.
- Snapshot không tạo lại giao dịch mất ngoài RPO hay lịch sử req/outcome; dùng đối soát riêng theo orderId, bookingId, outbox, CP/PMS và PayPal.
- Diễn tập restore cả hai loại, crash trước/sau cutover, v1 đến sau v2 và thiếu key. Topic generation mới chỉ thuộc PP, không thay tên topic partner.

### 6.6. Thứ tự sự kiện booking

- `pp.booking.status-changed`, `rs.booking.outcome` và `pms.reservation.outcome` có log theo thời gian. Ghi số thứ tự tăng trong outbox của mỗi booking theo giao dịch, giữ business event ID.
- Relay có publisher được fence khi takeover, drain theo thứ tự key, giữ head của key cho tới khi Kafka ack hoặc được đối soát, không gửi event mới hơn khi head chưa rõ.
- PMS Integration kiểm sourceVersion/transition, chống lặp qua event ID và lưu outbox outcome có sequence cùng TX với mapping.
- Phát lại sau outage giữ ID và thứ tự, không tạo thêm hiệu ứng. Không thêm trường bắt buộc vào contract ngoài nếu chưa có PQ xác nhận.

### 6.7. Điều kiện cấu hình ở D15/GĐ2

Với baseline một broker, kiểm `offsets.topic.replication.factor=1`, `transaction.state.log.replication.factor=1`, `transaction.state.log.min.isr=1` và `min.insync.replicas=1`; chạy thử commit offset, transaction và fencing trên broker Máy 4.

Xác nhận tên cấu hình theo phiên bản Kafka thực tế. [Apache Kafka broker configs](https://kafka.apache.org/40/configuration/broker-configs/)

## 7. PMS — giao thức phía PP đề xuất

Tên từ PMS rationale §4 và PQ-32. Request/response sử dụng hậu tố tương ứng. Field data/JSON ngoài PP do S1-16/D18 chốt; key ngoài ở bảng này là đề xuất kiểm lại với contract. Dùng broker squad theo PM4, cùng `correlationId` qua hai chặng và phân biệt direction/operation/partner để chống nhầm. Tổng thời gian ở §4.

| Topic gốc | Kiểu | Luồng và key đề xuất | Group phía PP |
|---|---|---|---|
| `pms.listing.publish`, `pms.listing.withdraw` | Cặp request/response | PMS Integration → PMS → PMS Integration, roomId và listingVersion | `pp-pms-partner-responses` |
| `pms.reservation.quote` | Cặp request/response | PMS → PMS Integration → PMS, roomId | `pp-pms-partner-requests` |
| `pms.reservation.create`, `pms.reservation.cancel` | Cặp request/response | PMS → PMS Integration → PMS, định danh PMS booking | `pp-pms-partner-requests` |
| `pms.reservation.outcome` | Event | PMS Integration → PMS, định danh PMS booking | Bên đọc PMS, proposal |
| `pms.rating` | Cặp request/response | PMS Integration → PMS → PMS Integration, `correlationId` | `pp-pms-partner-events` |

- **Quote.** PMS Integration kiểm quyền chia sẻ/còn hạn cho booking mới, chuyển `pp.pms.quote.request`; Booking đọc giá/tồn kho theo shard, trả quote hoặc lỗi. Snapshot listing của PMS không quyết định còn phòng. Booking lưu báo giá đối tác ở `booking_quote` với `source = PMS_PARTNER` (D18-8). Request không mang số khách.
- **Create.** PMS Integration kiểm listing/gói rồi chuyển `pp.pms.booking-create.request`; Booking idempotent, giữ phòng một lần và trả `bookingId`/trạng thái tiếp nhận. PMS Integration phản hồi sau khi nhận kết quả này, không chờ lễ tân duyệt. Theo contract PMS phần 4 (bản 18/12), booking là `OWNER_COLLECTED`: báo giá mang link PayPal của Provider Portal, create mang `orderId`, `paymentSessionId`, ngày, số phòng, số khách và thông tin khách. Booking tự hỏi PayPal xem khách đã trả đúng tiền trước khi báo giá hết hạn chưa, dùng giá đã lưu của `quoteId`, và giữ `quote_id` trên `reservation`.
- **Cancel.** Dùng `pp.pms.booking-cancel.request` và cặp response; Booking kiểm mapping PMS–PP và quyền sở hữu, xử lý idempotent. Gói hết hạn chặn tạo mới, còn booking đã có đi tiếp theo PM11. Khi lễ tân quyết định, Booking outbox `pp.booking.status-changed` → PMS Integration → `pms.reservation.outcome`; đối soát khi nhận muộn theo PQ-55. Cancel mang `cancelledBy`, `reason`; sau `checkOut` theo giờ branch, Booking trả `BOOKING_ENDED` (D18-9). `pp.booking.status-changed` mang thêm `cancelledBy`, `reason`. Mã lỗi từng cặp ở catalog §6.
- **Listing/rating.** Kiểm gói và publish/withdraw room tĩnh (Forum D02 §1b). Giữ `listingVersion`, retry/reconcile theo SM-16. PMS có thể gửi rating summary cho phòng đã chia sẻ; CP trả rating/reviews cho PMS trực tiếp theo PQ-33. Chiều CP↔PMS thuần CP dùng PMS rationale và D18. Mock Squad 10 publish/consume đúng cặp `pms.*`, mô phỏng out-of-order, duplicate, timeout và outcome muộn; giữ dấu vết demo khi có partner thật. PMS Integration đăng phòng từ ba bản sao dựng từ `pp.account.provider-changed`, `pp.catalogue.branch-changed` và `pp.catalogue.listing-changed` ở group `pp-pms-main` (D18-7).

Phần PMS ở §3 và §7 sửa ngày 2026-11-30 theo D18-7 → D18-9 (Tran Dinh Hai sửa, chờ Tran Nhat Minh review). Trường dữ liệu với Shared PMS theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft|contract PP của D18]], vẫn là đề xuất chờ Squad 10.

## 8. ACL và phân vùng tin cậy

Đề xuất SASL/SCRAM qua TLS, credential riêng mỗi service, secret dùng cấu hình deploy, runtime tách admin. ACL của PP cấp đúng tên từng topic và group ở §3/§7, chặn mặc định. Danh sách áp dụng nằm ở `machines/m4-shared/kafka/access.txt` trong `pps-deploy`. Producer được Write/Describe trên đúng topic; consumer được Read/Describe topic và Read group tương ứng. Consumer kiểm `source` theo route/envelope cho phép. Kafka record không cung cấp SASL principal của producer để xác thực từng record; danh tính của đường gửi dựa vào ACL Write độc quyền trên topic nguồn. DLT chung nhiều writer kiểm topic gốc, danh sách service/group được phép, audit và metadata. Cấp quyền transactional ID/idempotent cần thiết theo broker đã chọn, không cấp Create/Delete/Alter cho service của PP; ops tạo topic của PP. Hai ngoại lệ về Create: tài khoản CP được tạo đúng các topic mà service đó phụ trách (contract `00-conventions.md` §8.4), tài khoản `pms` được tạo topic bắt đầu bằng `pms.` (contract PMS phần 1 §4.2). Không cấp Create trên cả cluster. Prefix chỉ dùng cho topic `pms.` của tài khoản `pms`, cho `transactional.id` của Catalogue, Booking, Rating, và cho group trả lời theo từng instance của CP. [Apache Kafka ACL](https://kafka.apache.org/40/security/authorization-and-acls/) · [Kafka SASL](https://kafka.apache.org/44/security/authentication-using-sasl/)

| Principal đề xuất | Read | Write |
|---|---|---|
| `pp-account` | Không có topic business inbound PP | `pp.account.provider-changed` |
| `pp-catalogue` | `pp.booking.inventory-changed` | `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed` |
| `pp-search` | Account/branch/listing/inventory/rating compact; hai search request `rs.*`, top providers request | Hai search response `rs.*`, top providers response |
| `pp-booking` | Account/branch/listing compact; bốn booking request `rs.*`; ba PMS request nội bộ | Inventory/status; `pp.booking.payment-outcome`; bốn booking response và outcome `rs.*`; ba PMS response nội bộ |
| `pp-rating` | Ba rating response `rs.*` | Ba rating request `rs.*`, rating summary nội bộ |
| `pp-event` | Account compact; favorite `rs.*`; top providers response | Top providers request; regional event notification và favorite DLT `rs.*` theo PR #3 |
| `pp-pms` | Account, branch và listing compact, Booking status, `pp.booking.payment-outcome`, ba PMS response nội bộ; listing responses, reservation requests, `pms.rating.response` | Ba PMS request nội bộ; listing requests, reservation responses, `pms.reservation.outcome`, `pms.reservation.payment.outcome` và `pms.rating.request` |
| `pp-admin` (chưa tạo tài khoản, chưa có code dùng) | DLT của PP theo group `pp-admin-dlt`, quarantine qua quyền vận hành | Replay qua endpoint/worker được uỷ quyền, không ghi trực tiếp vào compact stream |
| `pp-monitor` | Describe mọi topic và group để đo tin dồn, không đọc nội dung; đọc `pp.healthcheck` bằng group `pp-healthcheck` | `pp.healthcheck` |
| CP / PMS | Chỉ đúng luồng `rs.*` / `pms.*` tương ứng; CP thêm `cp.*` của mình | Chỉ đúng luồng partner, CP thêm `cp.*` của mình, không được `pp.*`. User của PMS chỉ vào được từ địa chỉ Máy 5, tối đa 5 MiB mỗi giây (contract PMS phần 1 §4.2) |

Mỗi service đọc topic nguồn có quyền write DLT tương ứng trong catalog. PP dùng Kafka nội bộ và `rs.*`/luồng PMS được grant, không đọc `cp.*`. DLT của PMS chỉ sau khi contract xác nhận. Không trao đổi password, token, passport, card hoặc credential provider; dữ liệu payee chỉ Booking được dùng; Search, Event và PMS Integration đọc cùng topic `provider-changed` nhưng không ghi trường này (catalog và PQ-52). PR #3 đang tính quota 5 MiB/s theo một principal PP, nhiều principal không tự chia chung một bucket. PQ-53 (quota ✅ K75) giữ ngân sách tổng, phân bổ/đo theo D07. Nếu CP chọn một user PP, đổi cấu hình credential và grant hợp nhất cho PP, giữ topic, group, payload, partition và chức năng; ghi nhận blast radius lớn hơn.

## 9. Truy vết và bàn giao

| Requirement | Bằng chứng D06 | Bước tiếp theo |
|---|---|---|
| BE-U02, BE-U03 | Catalog 7 service, outbox/inbox DB service và projection | D08/D11 và ERD v03 |
| BE-U09, PP-PMS-S01/S02, DEP-U05, Forum D02, TW-S06 | §7, giữ một PMS dùng chung; publish room và mock | D18/S1-16, mỗi squad giữ contract |
| INT-M03, BE-M05 | §8 SASL/ACL, giới hạn dữ liệu và DLT | D07 |
| INT-U01/U02/U03, PP-SEARCH-U02, PP-ROOM-U02 | §2–4, matrix key/owner và schedule resend | PR #3, D14 |
| PP-BOOK-U01, PP-BOOK-S01 | Booking group và shard route; eligibility, request_response | D08/D10/D11/D14, kiểm failover |
| PP-SEARCH-U01, PP-SEARCH-M01 🎁 | Projection theo shard, rating, FTS phục vụ Search | D08/D11/D17 |
| PP-RATING-U01/U02 | Rating request/response + retry và lưu pending | D14 |
| PP-EVENT-U01/U02 🎁 | Favorite và notification do CP tạo; top providers; lịch SM-13 | D14 và PR #3 |
| PP-MONEY-U01 🎁, PP-MONEY-M03, PP-ROOM-S04 | Đối soát outcome/escrow; giữ khóa booking và archive guard | D10, D14 |
| DEP-U04 | Kafka RF1 Máy 4, recovery D15 | D15/GĐ2 |

### Thay đổi truy vết để dán vào PR

| Hạng mục D01 | Đề xuất cập nhật |
|---|---|
| BE-U02 | Trỏ catalog pp.* và D06 §3–6 (projection, replay, consumer group) |
| BE-U09/INT-U01–03 | Trỏ D06 §2/§4/§7 và D18, ba cặp PMS nội bộ, giữ ngoài squad là đề xuất |
| PP-BOOK-U01/INT-M03 | Trỏ D06 §3/§8, chung group Booking và ACL từng service |
| PP-EVENT-U01/U02, PP-RATING-U01/U02, PP-SEARCH-U02 | Trỏ D06 §2 và §4, giữ 🎁 theo CL-01 |
| PP-PMS-S01/S02 | Trỏ D06 §7, chờ S1-16 chốt payload, quota/deadline |

Đọc câu hỏi còn mở tại [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] trước khi chuyển design. Các kiểm chứng runtime được chuyển D07/D15/D18 và M2, gồm đo retention/byte budget, timeline, failover, Kafka outage, stale append v1 sau v2, replay gây hiệu ứng và ACL deny.

## 🔗 Liên kết kiến thức

- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Catalog Kafka PP và JSON]]
- [[design-rationales/integration-design-rationales/03-messaging-integration-rationale|Rationale D06]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Rationale]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]]
- [Apache Kafka log compaction](https://kafka.apache.org/design/)
