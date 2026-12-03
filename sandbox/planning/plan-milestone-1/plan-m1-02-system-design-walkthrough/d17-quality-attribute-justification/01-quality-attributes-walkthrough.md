---
id: PLAN-M1-02
design: D17
tags: [planning, milestone-1, design-walkthrough, quality-attributes, pps]
aliases: [D17 Walkthrough, Quality Attribute Justification Walkthrough]
status: in-progress
updated: 2026-11-29
---
# D17 - Giải trình sáu thuộc tính chất lượng

> [!abstract] Phạm vi
> Hai ưu điểm và hai hạn chế cho mỗi thuộc tính maintainability, extensibility, resilience, scalability, security, performance, từ kiến trúc và data model của Provider Portal (M1-P03). Đây là v1 **chờ review**, làm đầu vào cho phần report S2-13a/b/c. Chưa có code và chưa có số đo: mọi hành vi là thiết kế, mọi số hiệu năng là ước tính hoặc cấu hình. Ví dụ từ data model gộp CP + PP đã đối chiếu với bản gộp đã merge (CP PR #126, 2026-12-01).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/00-index|D17]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-14-d17-quality-attributes/01-d17-quality-attributes-handoff|HO-M1-14]] · [[design-rationales/architecture-design-rationales/13-quality-attribute-justification-rationale|Rationale 13]]

## 1. Cách đọc

Định nghĩa thuộc tính lấy theo `03-quality-attributes.md` của repo API contract squad (Contract 1.0.0, PR #3 đã merge ngày 2026-12-01). Tài liệu đó nói về ranh giới CP - PP; note này nói về bên trong PP.

| Thuộc tính | Định nghĩa dùng |
|---|---|
| Maintainability | Khả năng đưa hệ thống về, hoặc giữ ở, trạng thái hoạt động bằng người có đúng kỹ năng theo quy trình định sẵn |
| Extensibility | Thêm tính năng, trường hay thông điệp bằng cách thêm thành phần mới thay vì viết lại thành phần cũ |
| Resilience | Lường trước gián đoạn, chịu được, thích nghi và phục hồi kịp thời (gồm availability và reliability) |
| Scalability | Giữ hiệu năng chấp nhận được khi tải, dữ liệu hay người dùng tăng, và dùng ít tài nguyên hơn khi nhu cầu giảm |
| Security | Bảo vệ hệ thống và dữ liệu khỏi truy cập, hư hại hay tấn công trái phép |
| Performance | Thực hiện chức năng trong giới hạn thời gian và tài nguyên |

| Ký hiệu | Nghĩa |
|---|---|
| ✅ | Đã chốt, kèm mã PQ hoặc ngày chốt |
| 📝 | Đề xuất hoặc còn chờ; số liệu kèm theo là ước tính |
| `[D]` | Dẫn data model hoặc bố trí dữ liệu |
| `[FE]` `[BE]` `[INF]` | Lớp của ví dụ: frontend, backend, hạ tầng |
| `[C]` | Trùng chủ đề với tài liệu quality của contract; mỗi thuộc tính tối đa một điểm |

Đoạn **Squad data model (D16)** ở ba điểm (Maintainability S1, Extensibility S2, Scalability S1) lấy từ data model gộp đã merge: [`17-squad-data-model.md`](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/blob/main/technical-documents/sdd/17-squad-data-model.md) ở repo CP ([CP PR #126](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/pull/126), merge 2026-12-01) và ERD PP v0.2.1 trên `main` (rà 2026-12-02).

### Bảng tóm tắt

| Thuộc tính | Ưu 1 | Ưu 2 | Hạn chế 1 | Hạn chế 2 |
|---|---|---|---|---|
| Maintainability | Mỗi dữ liệu có đúng một service sở hữu | Frontend chia gói theo tính năng, tách UI, hook và service, có lớp headless | Bảy service cộng hạ tầng tạo nhiều repository và pipeline cho ba người | Dữ liệu tách nhỏ kéo theo nhiều bộ migration và chỉ mục phải đồng bộ |
| Extensibility | Provider Portal chỉ nói chuyện với Shared PMS qua PMS Integration Service | Thêm nước cư trú hoặc thêm bản sao đọc không đụng service nguồn | Thêm một nước có chỗ ở là thay đổi lớn trên nhiều thành phần | Bitmask lọc tìm kiếm đã dùng hết 64 bit |
| Resilience | Booking vẫn chạy khi một instance chết, ở cả hai cửa vào | Tìm kiếm lùi về PostgreSQL khi Elasticsearch lỗi hoặc chậm | Không có standby: mất Máy 6 thì Provider Portal dừng | Kafka chỉ có một broker, replication factor 1 |
| Scalability | Shard theo nước, có directory định tuyến, nên đường nóng chỉ đụng một shard | Ở tầng service, Search tăng quy mô tách khỏi Booking nhờ read model riêng | Tầng dữ liệu không tăng riêng được: mọi kho nằm trên một VM không nâng được | Một API Gateway giữ bộ đếm rate limit trong bộ nhớ |
| Security | Chỉ Account phát token, token tách nơi giữ và việc thu hồi fail-closed | Quyền tối thiểu: mỗi service một credential database riêng | Bucket ảnh phòng và logo đọc công khai, URL không hết hạn | Partner được xác thực bằng một API key tĩnh dùng chung |
| Performance | Trang kết quả tìm kiếm được cache và vô hiệu hóa theo phiên bản city | Frontend tải code theo route | Cái giá của read model có cache: kết quả có thể trễ, lặp hoặc sót giữa các trang | Mỗi request cần đăng nhập tốn hai lớp mật mã và một lượt đi tới kho thu hồi |

## 2. Maintainability

### Maintainability - S1: Mỗi dữ liệu có đúng một service sở hữu

**Ví dụ:** Số phòng đang giữ và đã xác nhận thuộc Booking. Search và Catalogue chỉ giữ bản sao đọc nhận qua `pp.booking.inventory-changed`, không đọc database của Booking. Cách lưu tồn kho được thiết kế để đổi trong phạm vi Booking, miễn event giữ nguyên.

**Squad data model (D16):** Giữa hai portal không có database hay bảng dữ liệu dùng chung (`outbox_message`, `processed_message` chỉ chung định nghĩa cột): mọi liên kết CP ↔ PP là tham chiếu bằng ID tới stub, không có foreign key chéo. Ngày 2026-11-29 PP đổi tên hai stub (`order` → `customer_order`, `customer` → `customer_account`) và việc đổi tên không kéo theo đổi khóa, cột hay quan hệ nào. Cái giá: đổi tên một bảng được tham chiếu vẫn phải báo và sửa ở phía bên kia; trong hình gộp, năm tên bảng có ở cả hai portal (`country_shard_map`, `shard_migration`, `sso_identity`, `account_lock`, `refresh_token`) nên người đọc phải dựa vào boundary để phân biệt.

**Cái giá / giảm nhẹ:** Dữ liệu được sao chép và chỉ nhất quán sau một khoảng trễ.

**Chứng minh:** Container diagram D08: mỗi PostgreSQL chỉ có mũi tên từ service sở hữu. Chưa có code để kiểm.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#4. Quyền sở hữu dữ liệu|D03 §4]] 📝 D03 v0.4 chờ review · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#2.1. PostgreSQL (15 instance)|D05 §2.1]] ✅ PQ-22, PQ-44 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw|ERD gộp PP]] ✅ PQ-40 · [CP issue #6](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/6) · ✅ D16 đã gộp ([CP PR #126](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/pull/126), merge 2026-12-01)

**Requirement:** Ultimo: BE-U01, BE-U03 · Cấp dưới còn hiệu lực: BE-S02 (tách tầng và repository), BE-M07

**Lớp:** [D] [BE]

### Maintainability - S2: Frontend chia gói theo tính năng, tách UI, hook và service, có lớp headless

**Ví dụ:** Khi API booking đổi, thiết kế chỉ yêu cầu sửa service và mapper của gói Booking; UI lấy dữ liệu qua hook. Lớp headless không import service, State hay gói nghiệp vụ nên dùng lại và kiểm riêng được.

**Cái giá / giảm nhẹ:** Một màn hình có nhiều file và nhiều lớp hơn để đọc.

**Chứng minh:** Quy tắc phụ thuộc trên frontend container và Booking Components diagram. Kiểm bằng lint khi có code.

**Nguồn:** [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale#2. Đề xuất|Rationale FE 02 §2 (F2, F8)]] ✅ PQ-58 · [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale#5. Tác động tới quality attributes|Rationale FE 03 §5]] ✅ PQ-59

**Requirement:** Ultimo: FE-U01, FE-U02 · Cấp dưới còn hiệu lực: FE-L01 → FE-L05, FE-M01 → FE-M03

**Lớp:** [FE]

### Maintainability - L1: Bảy service cộng hạ tầng tạo nhiều repository và pipeline cho ba người

**Ví dụ:** Một thay đổi đi qua booking, tìm kiếm và PMS phải mở, review và phát hành ở nhiều service.

**Cái giá / giảm nhẹ:** Giảm một phần bằng một mẫu tên biến và một file Compose mỗi máy.

**Chứng minh:** Đếm service trên container diagram D08. Công sức vận hành chưa đo.

**Nguồn:** [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale#4. Tác động tới quality attributes|Rationale 02 §4]] 📝 D03 v0.4 chờ review · [[design-rationales/architecture-design-rationales/11-deployment-view-rationale#5. Tác động tới quality attributes|Rationale 11 §5]] ✅ PQ-63

**Requirement:** Ultimo: BE-U01 (cái giá của microservices), DEP-U01 · Cấp dưới: không có

**Lớp:** [INF]

### Maintainability - L2: Dữ liệu tách nhỏ kéo theo nhiều bộ migration và chỉ mục phải đồng bộ

**Ví dụ:** Có 15 bộ migration Flyway, một Elasticsearch phải đồng bộ từ PostgreSQL và thêm thư viện ICU4J để tách từ tiếng Thái.

**Cái giá / giảm nhẹ:** Mọi kho cùng một kiểu vận hành, không có runbook promote; một `SearchTermParser` dùng cho cả hai engine.

**Chứng minh:** Danh sách datasource ở DevOps registry. Thời gian chạy migration chưa đo.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#11. Trade-off theo quality attributes|D05 §11]] ✅ PQ-44 (số kho) · 📝 PQ-48 (giao thức đồng bộ)

**Requirement:** Ultimo: BE-U03 · Cấp dưới còn hiệu lực: BE-M07, PP-SEARCH-M01 🎁

**Lớp:** [D]

## 3. Extensibility

### Extensibility - S1: Provider Portal chỉ nói chuyện với Shared PMS qua PMS Integration Service

**Ví dụ:** Khi giao thức PMS đổi, phần sửa được thiết kế để nằm trong adapter; Booking vẫn sở hữu tồn kho và hiệu ứng đặt, hủy, nhận yêu cầu qua ba cặp `pp.pms.*`.

**Cái giá / giảm nhẹ:** Thêm một chặng Kafka nội bộ giữa PMS và Booking.

**Chứng minh:** Sequence S5, S6 của D14. Chưa thử với partner.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R8 - PMS Integration là adapter riêng|D03 R8]] 📝 PQ-52 (topic nội bộ) · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#1. Ranh giới và đầu vào|D06 §1]] ✅ PQ-42, PQ-55 đã đóng cho M1 (2026-12-02; PMS contract draft 0.1, Squad 10 chưa xác nhận)

**Requirement:** Ultimo: BE-U09 · Cấp dưới còn hiệu lực: PP-PMS-S01, PP-PMS-S02

**Lớp:** [BE] [C]

### Extensibility - S2: Thêm nước cư trú hoặc thêm bản sao đọc không đụng service nguồn

**Ví dụ:** Provider cư trú ở một nước mới chỉ cần thêm dòng `country_shard_map` và dùng shard sẵn có. Một bản sao đọc mới chỉ cần thêm một consumer group.

**Squad data model (D16):** Stub bảng PP ở phía CP chỉ mang ID (`provider_account`, `room_listing`, `reservation`, `booking_quote`), không mang shard hay `country_shard_map` của PP. Vì vậy PP thêm dòng ánh xạ cho một nước cư trú mới không đổi bảng nào bên CP.

**Cái giá / giảm nhẹ:** Đổi ánh xạ của nước đã có tài khoản thì phải chuyển shard (SM-04).

**Chứng minh:** Bảng ánh xạ ở data model; consumer group ở D06. Chưa chạy thử.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#11. Trade-off theo quality attributes|D05 §11]] ✅ PQ-22 (bố trí shard) · 📝 PQ-48, PQ-52 (giao thức) · [CP issue #6](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/6) · ✅ D16 đã gộp ([CP PR #126](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/pull/126), merge 2026-12-01)

**Requirement:** Ultimo: BE-U02 · Cấp dưới còn hiệu lực: BE-M07, PP-REG-S04

**Lớp:** [D] [BE]

### Extensibility - L1: Thêm một nước có chỗ ở là thay đổi lớn trên nhiều thành phần

**Ví dụ:** Cần thêm shard cho Catalogue, Search, Booking, thêm index Elasticsearch, consumer group, seed city, luật địa chỉ và sửa contract với CP.

**Cái giá / giảm nhẹ:** Luật địa chỉ đã gói trong `CountryAddressPolicy` (Strategy) nên phần đó thêm được mà không sửa luật cũ.

**Chứng minh:** Liệt kê thay đổi từ data model và contract. Chưa diễn tập.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#11. Trade-off theo quality attributes|D05 §11]] 📝 PQ-48 · [[design-rationales/geography-design-rationales/01-country-selection-rationale#2. Quyết định đề xuất|Country Rationale §2]] (đề xuất G6)

**Requirement:** Ultimo: PP-SEARCH-U01 · Cấp dưới còn hiệu lực: BE-M07

**Lớp:** [D] [INF]

### Extensibility - L2: Bitmask lọc tìm kiếm đã dùng hết 64 bit

**Ví dụ:** Muốn thêm một giá trị lọc, ví dụ một tiện nghi mới, phải hạ trần số term hoặc đổi cấu trúc bitmask.

**Cái giá / giảm nhẹ:** Hai cách giảm đều là thay đổi schema hoặc luật tìm kiếm, cần làm trước khi thêm giá trị.

**Chứng minh:** Đọc định nghĩa bitmask ở D05. Chưa có kế hoạch mở rộng.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#11. Trade-off theo quality attributes|D05 §11]] 📝 PQ-48

**Requirement:** Ultimo: không có ID riêng · Cấp dưới còn hiệu lực: PP-SEARCH-S01, PP-SEARCH-M01 🎁, PP-ROOM-M01

**Lớp:** [D]

## 4. Resilience

### Resilience - S1: Booking vẫn chạy khi một instance chết, ở cả hai cửa vào

**Ví dụ:** Tắt `booking-1`: lễ tân duyệt booking, Gateway không kết nối được thì gửi sang `booking-2`. CP gửi qua Kafka, partition được gán lại cho `booking-2`. Business key `orderId` và `version` chặn xử lý trùng.

**Cái giá / giảm nhẹ:** Chuyển đổi không tức thì: VM chết thì tối đa 500 ms kết nối cho mỗi lần chọn trúng, phía Kafka tối đa 10 s `session.timeout` cộng rebalance (cấu hình, chưa đo). Failover không che được lỗi kho dữ liệu dùng chung.

**Chứng minh:** Sequence S3 và drill T04. Chưa chạy.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover|D07 §8]] ✅ PQ-61 (phía Gateway) · ✅ PQ-52, PQ-53 (phía Kafka và CP) · [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills|Drill T04]]

**Requirement:** Ultimo: PP-BOOK-U01, INT-U01 · Cấp dưới còn hiệu lực: PP-BOOK-S01, PP-BOOK-S02, BE-U07

**Lớp:** [BE] [C]

### Resilience - S2: Tìm kiếm lùi về PostgreSQL khi Elasticsearch lỗi hoặc chậm

**Ví dụ:** Khi 50% lời gọi lỗi hoặc chậm hơn 200 ms, breaker mở và Search dùng full-text của PostgreSQL (B1) trong 30 s. B1 cho cùng điểm số khi dữ liệu đã đồng bộ.

**Cái giá / giảm nhẹ:** B1 dùng năng lực của PostgreSQL nên bị giới hạn số truy vấn cùng lúc.

**Chứng minh:** Sequence S4; drill làm chậm Elasticsearch (đề xuất). Chưa chạy.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.4. B1 - FTS PostgreSQL khi Elasticsearch không dùng được|D05 §7.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1|D05 §7.8]] 📝 PQ-62 (ngưỡng)

**Requirement:** Ultimo: không có ID riêng · Cấp dưới còn hiệu lực: PP-SEARCH-S01, PP-SEARCH-M01 🎁

**Lớp:** [D] [BE]

### Resilience - L1: Không có standby: mất Máy 6 thì Provider Portal dừng

**Ví dụ:** Đĩa Máy 6 hỏng: API cần dữ liệu trả `503` kèm `Retry-After`. M2 không có quy trình dựng lại Máy 6.

**Cái giá / giảm nhẹ:** Bản `pg_dump` mỗi đêm nằm ở bucket R2 ngoài GCP nên dữ liệu còn tới đêm gần nhất. Tắt Máy 1 hoặc 2 không mất database.

**Chứng minh:** Drill khôi phục một database `*_global` từ backup (đề xuất). Chưa chạy.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough#5. Backup và khôi phục|D15 §5]] ✅ PQ-63 (V11), V1 chốt 2026-11-26 · [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale#5. Tác động tới quality attributes|Rationale 04 §5]] ✅ PQ-44

**Requirement:** Ultimo: DEP-U01, DEP-U02 · Cấp dưới còn hiệu lực: BE-U07

**Lớp:** [D] [INF]

### Resilience - L2: Kafka chỉ có một broker, replication factor 1

**Ví dụ:** Broker tạm dừng thì request liên service và với partner không đi được. Mất cả volume thì không bảo đảm lấy lại được lịch sử.

**Cái giá / giảm nhẹ:** Khi volume còn, outbox giữ record chưa được ack và consumer đọc tiếp từ offset đã commit.

**Chứng minh:** Drill T05. Chưa chạy.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#5.6. Khi broker, partner hoặc shard gián đoạn|D06 §5.6]] ✅ một broker (người dùng chốt 2026-11-24) · 📝 PQ-52 (phục hồi) · [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills|Drill T05]]

**Requirement:** Ultimo: BE-U02, INT-U03, DEP-U04 · Cấp dưới: không có

**Lớp:** [INF]

## 5. Scalability

### Scalability - S1: Shard theo nước, có directory định tuyến, nên đường nóng chỉ đụng một shard

**Ví dụ:** Tìm theo city `VN-DAD` hoặc giữ phòng chỉ truy vấn một shard; `cityCode` mang sẵn mã nước.

**Squad data model (D16):** Mỗi bên chia shard theo khóa riêng: PP chia dữ liệu chỗ ở và booking theo nước của chỗ ở, tài khoản provider theo `country_shard_map` (shard `vn`, `th`); CP chia tài khoản khách theo `country_shard_map` (2 shard) và review theo `providerId` (3 shard). Liên kết giữa hai bên là ID, không có foreign key hay join chéo, nên một bên đổi cách shard không buộc bên kia đổi theo. Cái giá: ghép dữ liệu hai bên phải đi qua message hoặc API.

**Cái giá / giảm nhẹ:** Danh sách booking của lễ tân vẫn đọc cả hai shard (PQ-24), và một nước đông vẫn là hot shard.

**Chứng minh:** Bảng định tuyến ở D05 §4.2. Chưa đo tải.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#4.2. Request tới đúng shard bằng gì|D05 §4.2]] ✅ PQ-24 · 📝 PQ-48 (giao thức) · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#11. Trade-off theo quality attributes|D05 §11]] ✅ PQ-22 · [CP SDD identity](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/blob/main/technical-documents/sdd/14-identity-service-data-model.md) · [CP SDD review](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/blob/main/technical-documents/sdd/01-review-service-data-model.md) · ✅ D16 đã gộp ([CP PR #126](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/pull/126), merge 2026-12-01)

**Requirement:** Ultimo: PP-SEARCH-U01, PP-PROFILE-U01 · Cấp dưới còn hiệu lực: BE-M07

**Lớp:** [D] [BE] [C]

### Scalability - S2: Ở tầng service, Search tăng quy mô tách khỏi Booking nhờ read model riêng

**Ví dụ:** Tải tìm kiếm tăng thì thêm instance Search, không phải thêm Booking, vì Search trả kết quả từ read model của chính nó.

**Cái giá / giảm nhẹ:** Read model phải được nuôi bằng event từ Account, Catalogue và Booking. Lợi ích này chỉ ở tầng service, kho dữ liệu xem L1.

**Chứng minh:** Container diagram: Search x 2 có kho riêng. Chưa đo tải.

**Nguồn:** [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale#4. Tác động tới quality attributes|Rationale 02 §4]] 📝 D03 v0.4 chờ review · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#4. Quyền sở hữu dữ liệu|D03 §4]]

**Requirement:** Ultimo: BE-U01, BE-U03 · Cấp dưới: không có

**Lớp:** [D] [BE]

### Scalability - L1: Tầng dữ liệu không tăng riêng được: mọi kho nằm trên một VM không nâng được

**Ví dụ:** Máy 6 chứa mọi database, cache và Elasticsearch. Tài khoản B đã dùng hết 8 vCPU. CPU ước tính 18% ở demo, 50% ở trần contract, mức cao 111%. Trần 50 search/s của contract chưa phải cam kết.

**Cái giá / giảm nhẹ:** Bulkhead 3 truy vấn tìm kiếm cùng lúc mỗi shard mỗi instance; nếu đo vượt ngưỡng thì chuyển Elasticsearch sang máy khác, phải hỏi người dùng.

**Chứng minh:** Công thức CPU ở D05 §3.2; đo ở GĐ2. Số hiện tại chưa đo.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU|D05 §3.2]] 📝 PQ-62 · ước tính · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#11. Trade-off theo quality attributes|D05 §11]] ✅ PQ-44 (bố trí)

**Requirement:** Ultimo: DEP-U02 · Cấp dưới còn hiệu lực: BE-M07

**Lớp:** [D] [INF]

### Scalability - L2: Một API Gateway giữ bộ đếm rate limit trong bộ nhớ

**Ví dụ:** Thêm Gateway thứ hai thì hai bộ đếm độc lập, nên phải chuyển bộ đếm sang Redis trước.

**Cái giá / giảm nhẹ:** Gateway không giữ phiên đăng nhập; bộ đếm mất khi khởi động lại được chấp nhận vì khóa tài khoản nằm ở Redis và database.

**Chứng minh:** Container diagram: API Gateway x 1. Chưa đo ngưỡng một Gateway chịu được.

**Nguồn:** [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale#5. Tác động tới quality attributes|Rationale 07 §5]] ✅ PQ-61 · [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale#4. Trade-off và rủi ro|Rationale 07 §4]]

**Requirement:** Ultimo: BE-U04, BE-U05 · Cấp dưới: không có

**Lớp:** [INF]

## 6. Security

### Security - S1: Chỉ Account phát token, token tách nơi giữ và việc thu hồi fail-closed

**Ví dụ:** Access token (JWE, 15 phút) nằm trong bộ nhớ JavaScript; refresh token (7 ngày) ở cookie `HttpOnly` mà JavaScript không đọc được. Logout ghi dấu thu hồi để Gateway từ chối token cũ.

**Cái giá / giảm nhẹ:** Token Revocation Store thành phụ thuộc của mọi API cần đăng nhập: kho lỗi thì trả `503`.

**Chứng minh:** Sequence S2: kiểm `401` sau logout và `503` khi tắt kho. Chưa chạy.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#6.1. Hai loại token (E2 ✅)|D07 §6.1]] ✅ E2 chốt 2026-11-25 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#6.3. Logout và thu hồi (E1 ✅, E4 📝)|D07 §6.3]] ✅ E1 chốt 2026-11-25, E4 theo PQ-61 · [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale#4. Trade-off và rủi ro|Rationale 07 §4]]

**Requirement:** Ultimo: PP-LOGIN-U01, PP-LOGIN-U02 · Cấp dưới còn hiệu lực: PP-LOGIN-M01, PP-LOGIN-M03, PP-LOGIN-M04

**Lớp:** [FE] [BE]

### Security - S2: Quyền tối thiểu: mỗi service một credential database riêng

**Ví dụ:** Search không có credential của database Booking, nên được thiết kế để lỗi hay lộ credential ở Search không cho quyền vào database Booking. Hỗ trợ thêm: key Redis băm dữ liệu cá nhân, TLS cho kết nối giữa các VM.

**Cái giá / giảm nhẹ:** Phải tạo, giữ và xoay nhiều credential.

**Chứng minh:** Drill T08 (quét cổng), T11 (không có secret trong Git). Chưa chạy.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#11. Trade-off theo quality attributes|D05 §11]] ✅ PQ-44 · [[technical-documents/sdd/01-edge-security-resilience#7. Redis, Elasticsearch|SDD Edge §7]] ✅ V5 chốt 2026-11-26

**Requirement:** Ultimo: BE-U03, BE-U06 · Cấp dưới còn hiệu lực: BE-M05

**Lớp:** [D] [INF]

### Security - L1: Bucket ảnh phòng và logo đọc công khai, URL không hết hạn

**Ví dụ:** Ai có URL ảnh thì tải được mãi, kể cả sau khi phòng được lưu trữ hay logo được thay, nếu object chưa bị xóa.

**Cái giá / giảm nhẹ:** Chỉ ảnh phòng và logo nằm trong bucket công khai; mỗi service một access key chỉ có quyền trên bucket của mình. Bản cũ dùng URL ký 1 h đã bỏ theo yêu cầu của CP.

**Chứng minh:** Đọc cấu hình bucket. Chưa dựng trên cloud.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#3. Danh mục service|D03 §3 (object_storage)]] ✅ đổi 2026-11-24 theo CP P1

**Requirement:** Ultimo: không có ID riêng · Cấp dưới còn hiệu lực: PP-ROOM-S05, PP-PROFILE-M01

**Lớp:** [D] [INF]

### Security - L2: Partner được xác thực bằng một API key tĩnh dùng chung

**Ví dụ:** Key không có hạn; đổi key cần hai team phối hợp triển khai.

**Cái giá / giảm nhẹ:** Chỉ lưu hash SHA-256, so sánh thời gian cố định, cho phép hai key cùng lúc khi xoay.

**Chứng minh:** Gọi partner API với key sai phải nhận `401`. Chưa chạy.

**Nguồn:** [[technical-documents/sdd/01-edge-security-resilience#3. Filter và danh tính|SDD Edge §3]] ✅ PQ-61 · Repo contract `03-quality-attributes.md` §4 (Contract 1.0.0, PR #3 đã merge ngày 2026-12-01)

**Requirement:** Ultimo: không có ID riêng · Cấp dưới còn hiệu lực: INT-M03

**Lớp:** [BE] [C]

## 7. Performance

### Performance - S1: Trang kết quả tìm kiếm được cache và vô hiệu hóa theo phiên bản city

**Ví dụ:** Giá phòng ở Đà Nẵng đổi thì phiên bản `ver:VN-DAD` tăng; trang cũ không còn ai đọc và tự hết hạn sau 60 s, không phải xóa từng key.

**Cái giá / giảm nhẹ:** Thêm một Redis và một bước tăng phiên bản trên đường ghi.

**Chứng minh:** Đo cache hit ở GĐ2. Chưa đo.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#8.2. Phiên bản theo city|D05 §8.2]] ✅ chọn cách làm 2026-11-25 · 📝 PQ-48 (giao thức)

**Requirement:** Ultimo: không có ID riêng · Cấp dưới còn hiệu lực: BE-M08, PP-SEARCH-S01

**Lớp:** [D] [BE]

### Performance - S2: Frontend tải code theo route

**Ví dụ:** Lễ tân mở trang booking thì trình duyệt được thiết kế để chỉ tải phần code của route đó.

**Cái giá / giảm nhẹ:** Mở trang tốn thêm một lượt refresh token.

**Chứng minh:** Kiểm kích thước bundle khi có code. Chưa đo.

**Nguồn:** [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale#5. Tác động tới quality attributes|Rationale FE 02 §5]] ✅ PQ-58

**Requirement:** Ultimo: không có ID riêng cho hiệu năng frontend · Cấp dưới: không có

**Lớp:** [FE]

### Performance - L1: Cái giá của read model có cache: kết quả có thể trễ, lặp hoặc sót giữa các trang

**Ví dụ:** Khách đang ở trang 2 thì giá hoặc tồn kho đổi: một provider đi qua ranh giới cursor có thể hiện hai lần hoặc không hiện.

**Cái giá / giảm nhẹ:** Tải lại từ trang đầu để lấy thứ tự theo dữ liệu hiện tại.

**Chứng minh:** Đổi dữ liệu giữa hai trang khi kiểm thử. Chưa chạy.

**Nguồn:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.5. Phân trang|D05 §7.5]] 📝 PQ-48, PQ-52 · Repo contract `03-quality-attributes.md` §3

**Requirement:** Ultimo: không có ID riêng · Cấp dưới còn hiệu lực: PP-SEARCH-M02

**Lớp:** [D] [C]

### Performance - L2: Mỗi request cần đăng nhập tốn hai lớp mật mã và một lượt đi tới kho thu hồi

**Ví dụ:** Gateway giải mã JWE, kiểm chữ ký bên trong, rồi hỏi Token Revocation Store trước khi chuyển tiếp; kho đặt khác máy với Gateway.

**Cái giá / giảm nhẹ:** Gateway kiểm token mà không gọi Account; lượt hỏi kho có timeout 100 ms và breaker riêng.

**Chứng minh:** Đo độ trễ Gateway ở GĐ2. Chưa đo.

**Nguồn:** [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale#5. Tác động tới quality attributes|Rationale 07 §5]] ✅ PQ-61 · [[technical-documents/sdd/01-edge-security-resilience#3. Filter và danh tính|SDD Edge §3]]

**Requirement:** Ultimo: BE-U04 (cùng chuỗi filter) · Cấp dưới còn hiệu lực: PP-LOGIN-M03, PP-LOGIN-M04

**Lớp:** [BE] [INF]

## 8. ID bị thay thế và lý do

Nguồn: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline#4. Giải thích các ID không còn hiệu lực đầy đủ|Baseline D01 §4]] và AGENTS §3b.1. Thiết kế và demo chỉ làm bản thay thế; phần "còn phải làm" vẫn giữ.

| ID | Hiệu lực | Thay bởi | Lý do và phần còn giữ |
|---|---|---|---|
| PP-LOGIN-S02 | Thay thế | PP-LOGIN-M01 | JWE thay JWS; danh tính và role chuyển vào JWE |
| PP-MONEY-M01 | Thay thế | PP-MONEY-U01 🎁 | Escrow thay thanh toán trực tiếp; duyệt không thu tiền lần hai |
| PP-MONEY-M02 | Thay thế | PP-MONEY-U01 🎁 | Hủy dùng Refund của escrow |
| PP-EVENT-M01 | Thay thế | PP-EVENT-U01 🎁 | Kafka thay socket |
| PP-MONEY-S01 | Một phần | PP-MONEY-U01 🎁 | Giữ duyệt chỉ lễ tân, hủy, báo CP |
| PP-MONEY-M03 | Một phần | PP-MONEY-U01 🎁 | Giữ trạng thái kết quả trả tiền và lý do lỗi |
| PP-EVENT-S02 | Một phần | PP-EVENT-U01 🎁 | Giữ bộ trường của mỗi provider, đổi kênh |
| PP-ROOM-U02 | Gộp | PP-SEARCH-U02 | Nội dung trùng, dùng chung kênh Kafka |
| BE-S01 → BE-S04 | Thay thế, trừ tách tầng và repository | BE-U01 | Microservices thay N-Tier và REST giữa service |

**Không bị thay thế (A10):** BE-M07 (shard) và BE-M08 (Redis cache) vẫn được thiết kế; giảng viên đã trả lời ở Forum D04 (2026-11-29): vẫn bắt buộc ở microservices. **A09:** escrow là bonus theo CL-01; team vẫn làm nên nó thay thanh toán trực tiếp.

## 9. Chuẩn bị vấn đáp

| Câu hỏi | Trả lời ngắn |
|---|---|
| Các điểm dựa trên thiết kế chưa chốt thì nói thế nào? | Nói rõ đang là đề xuất và mã PQ. Phần đã chốt: bố trí kho (PQ-22, PQ-44), edge (PQ-61), frontend (PQ-58, PQ-59). Team PP duyệt 2026-11-30: PQ-48, PQ-52, PQ-62 (số ước tính, đo ở GĐ2). PQ-53 (CP) đồng ý 2026-12-03. Không còn mục chờ trong sổ PQ |
| Vì sao một Máy 6 vừa là điểm yếu của resilience vừa của scalability? | Hai chuyện khác nhau: mất máy thì dừng (không có standby), còn máy chạy thì tầng dữ liệu không tách tải được |
| Bao nhiêu request một giây thì chịu được? | Chưa đo. 18% / 50% / 111% là ước tính CPU; 50 search/s chưa phải cam kết |
| Elasticsearch có giảm tải cho Máy 6 không? | Không. Nó cùng máy nên tổng CPU gần như không đổi; nó tách phần khớp chữ khỏi PostgreSQL |
| Mất Kafka thì mất booking không? | Booking đã commit nằm ở database. Message chờ ở outbox nếu volume còn; mất volume thì phải đối soát |
| Vì sao chấp nhận Gateway một instance? | Forum D02 xác nhận Kafka, Gateway, Discovery chung Máy 4 là đủ; cái giá và việc cần làm khi thêm Gateway nêu ở Scalability L2 |
| JWE có hai lớp để làm gì khi tốn thời gian? | Xem D07 §6.2: mã hóa để client không đọc được, chữ ký bên trong để chỉ Account phát được |

## 10. Phải cập nhật khi đầu vào đổi

| Khi | Rà các block |
|---|---|
| ✅ D16 gộp xong (CP PR #126 merge 2026-12-01) | Đã rà ba đoạn D16 (2026-12-02). Khi hình gộp đổi, rà lại Maintainability S1, Extensibility S2, Scalability S1; Extensibility L1 chưa có ví dụ liên team |
| GĐ2 đo được tải | Resilience S1, S2; Scalability L1; Performance S1, L2 |
| ✅ D18 vào `main` (PR #100) | Đã rà Extensibility S1: PQ-42, PQ-55 đóng cho M1 (2026-12-02). Squad 10 xác nhận hoặc đổi contract thì rà lại |
| PQ-48 hoặc PQ-52 chốt | Maintainability L2; Extensibility S1, S2, L1, L2; Resilience L2; Scalability S1; Performance S1, L1 |
| PQ-62 chốt | Resilience S2; Scalability L1 |
| ERD v03 (PQ-38, 46, 54) | Maintainability L2; Extensibility L2; Performance L1 |
| D03 được review | Maintainability S1, L1; Scalability S2 |

## 🔗 Liên kết kiến thức

- [[design-rationales/architecture-design-rationales/13-quality-attribute-justification-rationale|Rationale 13]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-14-d17-quality-attributes/00-index|HO-M1-14]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|Ma trận truy vết D01]] · [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements]]
