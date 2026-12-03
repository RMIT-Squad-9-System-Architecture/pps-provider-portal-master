---
tags: [design-rationale, architecture, c4, component, booking, escrow, milestone-1, pps]
aliases: [Booking Service Component Rationale, Rationale D10]
status: proposed
created: 2026-11-26
---
# 🧾 Booking Service Component (D10) - Design Rationale

> [!abstract] Tóm tắt
> Ghi lý do của D10, component diagram thứ nhất của backend (ARCH-D02). **Đã chốt** (Tran Nhat Minh, 2026-11-26): tổ chức 18 component theo bốn tầng L1 có hàng điểm vào; sơ đồ gọn chỉ vẽ 9 element ngoài ranh giới; giữ PP-MONEY-M03; giữ API frontend của D12 §5 (PQ-60). Phần D10 lấy từ D07 đã duyệt (PQ-61, 2026-11-28). Phần lấy từ D05 đã duyệt (PQ-48, 2026-11-30); phần D06 đã duyệt (PQ-52, 2026-11-30), phía CP đã đồng ý (PQ-53: quota K75, phần còn lại 2026-12-03), phía PMS PQ-55 đã đóng. Vì vậy rationale này để `proposed` tới khi team review D10.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · ← Prev [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Edge, Security & Resilience]] · Next → [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|PMS Integration Component]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái phê duyệt]] |

## 1. Bối cảnh

ARCH-D02 đòi đúng hai component diagram của backend, trong đó các component nói chuyện với nhau, với một subsystem đối tác và với một hệ thống ngoài. D10 chọn Booking Service vì nó có cả hai: Customer Portal (đối tác, qua Kafka và PP-API-09) và PayPal Sandbox (hệ thống ngoài, cho escrow 🎁). C4 rule L1 bắt mọi component diagram của backend có đủ Controller, Service, Domain Model và Repository. Booking lại có nhiều đường vào khác nhau: REST của lễ tân, REST của partner, Kafka của CP và PMS Integration, Kafka của bản sao, và job theo lịch. D05 và D06 đòi kết quả cuối, thay đổi tồn kho và outbox ghi trong **một** giao dịch shard. Hạn của D10 là 26/11 22:00, cùng ngày với D08, D11 và D14.

Quy trình chốt: deep interview sáu vòng (độ mơ hồ cuối 16%), rồi kế hoạch qua hai vòng Architect và Critic (plan v3). Spec phỏng vấn và plan là file làm việc trong thư mục `.omc/`, không được Git theo dõi; các quyết định của chúng được chép vào note này và walkthrough D10. Plan v3 lệch Q1 ở cách gộp component, và Tran Nhat Minh đã xác nhận chỗ lệch đó.

## 2. Quyết định

| # | Quyết định | Ai chốt, khi nào |
|---|---|---|
| D10-1 | **18 component theo bốn tầng L1**, có hàng điểm vào gồm Security Filter, Booking REST Controller, Partner Booking Controller, Booking Request Listener, Replica Event Listener và Booking Scheduler. Service: Reservation, Escrow, Replica Projection. Domain Model: Reservation, Room Night Inventory, Escrow Transaction, Payment Operation. Repository: Shard Booking, Booking Directory, Shard Routing Cache Client. Hạ tầng: Outbox Relay & Applier, PayPal Client | Tran Nhat Minh, 2026-11-26 (Q1, xác nhận lệch Q1 của plan v3) |
| D10-2 | **Idempotency nằm trong Reservation Service**: `request_response` ghi trong cùng giao dịch shard với tồn kho, booking và outbox | Như trên; căn cứ D06 §4.6 (✅ PQ-52) |
| D10-3 | **Reconciler và job release gộp thành Booking Scheduler** ở hàng điểm vào, gọi xuống Reservation Service và Escrow Service | Như trên |
| D10-4 | **Sơ đồ gọn**: ngoài ranh giới chỉ vẽ API Gateway, Discovery Service, Kafka Broker, `booking_vn`, `booking_th`, `booking_global`, Booking Routing Cache, PayPal Sandbox, Customer Portal. Search, Catalogue, Account, PMS Integration được mô tả qua các quan hệ Kafka trong đặc tả §5. | Tran Nhat Minh, 2026-11-26 (Q6) |
| D10-5 | **Giữ PP-MONEY-M03**: báo `funds.status` cho CP trong `rs.booking.outcome` (SM-11) và giữ tham chiếu PayPal trong `payment_operation`. Đây là giả định của nhóm, đề xuất hỏi giảng viên | Tran Nhat Minh, 2026-11-26 (Q4) |
| D10-6 | **API REST cho frontend**: giữ D12 §5, thêm lặp lại an toàn, luật `409 VERSION_CONFLICT`, `504 OUTCOME_UNKNOWN` | Tran Nhat Minh, 2026-11-26 (PQ-60); phần lặp lại theo D07 ✅ PQ-61 (2026-11-28) |
| D10-7 | **Phản hồi Kafka publish sau commit** từ Booking Request Listener; outbox chỉ cho sự kiện | Theo D06 §4.6 (✅ PQ-52) |
| D10-8 | **Vẽ bằng script** từ spec JSON trong note đặc tả (plan v3, phương án A4), kiểm bằng script AC-30 và ảnh render | Plan v3, Tran Nhat Minh duyệt thực hiện 2026-11-26 |

Phản hồi ngày 2026-11-26 dẫn đến việc vẽ bốn khung nét đứt cho các tầng L1. PayPal Client và Outbox Relay & Applier nằm ngoài bốn khung tầng, trong ranh giới Booking Service.

Ngày 2026-11-27, người dùng chốt mũi tên nét liền và nhãn động từ ngắn phía trên đường nối. Các hàng giãn theo chiều dọc, các box giữ kích thước và bốn khung tầng có thêm khoảng đệm. Tên các service, công nghệ và giao thức vẫn tra được trong đặc tả §5.

## 3. Lựa chọn thay thế đã cân nhắc

| Chủ đề | Lựa chọn | Vì sao loại |
|---|---|---|
| Tổ chức component | Chia theo tính năng: mỗi cụm Reservation, Escrow, PMS có đủ 4 tầng | 25–30 box, khó đọc, lặp Repository giữa các cụm |
| Tổ chức component | Gộp còn 8–10 box | Không truy vết được PP-MONEY-U01 và PP-BOOK-U01 tới component cụ thể |
| Idempotency | Idempotency Service riêng ở tầng Service | Tự ghi `request_response` ngoài giao dịch shard sẽ phá tính nguyên tử mà D06 §4.6 yêu cầu |
| Reconciler | Box Reconciler ở tầng Service, do Scheduler gọi | Thêm box mà không thêm trách nhiệm mới; logic đối soát thuộc Reservation và Escrow Service |
| Domain Model | Một box "Booking Domain Model" | Trái Q1 (bốn box) và che mất SM-07, SM-09, SM-10 |
| Ngoài ranh giới | Vẽ thêm PMS Integration, hoặc đủ mọi container | Các service này trao đổi với Booking qua Kafka. Tên service và chi tiết quan hệ ghi ở đặc tả §5. |
| PP-MONEY-M03 | Coi bị PP-MONEY-U01 thay thế | SRS chỉ ghi M01, M02 bị thay; AGENTS §3b.1 và §3b.4 bắt giữ cách hiểu chặt hơn |
| API frontend | Bỏ `funds-retry`; đổi sang `PATCH` trạng thái | Lệch SM-09 T7; phải sửa D12 nhiều mà không thêm lợi ích |
| Cách vẽ | Sửa tay từ bản vẽ D08; Obsidian Excalidraw CLI | Sửa tay chậm và khó chạy lại sau review; CLI không có trong môi trường làm việc |

## 4. Trade-off và rủi ro

| Trade-off | Được | Mất | Cách giảm rủi ro |
|---|---|---|---|
| Hàng điểm vào riêng cho Security Filter và Scheduler | L1 đúng trên mọi đường vào; thấy rõ ai gọi Service | Thêm hai box ở hàng trên | Script kiểm AC-30 có luật riêng cho Security Filter |
| Outbox Relay & Applier gọi thẳng Repository | Đúng mẫu relay và applier của D05; không thêm box thứ 19 | Lệch L1 có chủ đích (không qua Service) | Ghi trong checklist của note đặc tả, trích D05 |
| Sơ đồ gọn | Ít box ngoài ranh giới, dễ đọc | Người xem tra đặc tả để biết Search, Catalogue, PMS Integration nhận gì qua Kafka | Bảng luồng ở note đặc tả §3, §5 và walkthrough §1, §5 |
| Mũi tên vuông góc do script định tuyến (lệch plan v3, vốn chọn mũi tên thẳng) | Không mũi tên nào cắt qua box; nhãn đặt bằng thuật toán tránh chồng nhau | Đường đi dài, nhiều góc | Ảnh render được kiểm; Obsidian cho chỉnh tay sau |
| SVG sinh bằng script | Có ngay để xem trên GitHub | Nét khác bản Obsidian cho tới khi Obsidian xuất lại | Ghi rõ ở note đặc tả |
| Giữ PP-MONEY-M03 | Không mất điểm nếu giảng viên coi M03 còn hiệu lực | Có thể thừa nếu giảng viên coi đã bị thay | Đề xuất hỏi giảng viên; không tốn component mới |

Rủi ro mở: D05, D06 chưa duyệt (PQ-48, PQ-52); D07 đã duyệt (PQ-61). Nếu team đổi giao thức ghi hoặc cách gửi phản hồi, phải sửa D10 (spec, sơ đồ, walkthrough) cùng đợt.

## 5. Tác động tới quality attributes

| Thuộc tính | Tác động |
|---|---|
| Correctness | Một giao dịch shard cho tồn kho, booking, kết quả và outbox; gửi lại cùng khóa không tạo booking trùng |
| Availability | Hai instance; failover qua Gateway và consumer group; PayPal hỏng không chặn duyệt hay hủy |
| Security | Kiểm lại JWE ở Security Filter, secret Gateway cho đường partner, quyền sở hữu ở Reservation Service |
| Maintainability | Tầng rõ ràng, mỗi bảng dữ liệu thuộc một Domain Model; spec JSON là nguồn duy nhất cho sơ đồ |
| Traceability | Mỗi component và quan hệ có `covers`; bảng độ phủ ở walkthrough §8 |
| Performance | Routing Cache tránh tra global mỗi lần; timeout SQL 1 s ngắn hơn timeout Gateway (✅ D07) |

## 6. Trạng thái phê duyệt

| Phần | Trạng thái |
|---|---|
| D10-1 → D10-6 | ✅ Tran Nhat Minh chốt 2026-11-26 |
| D10-7 | ✅ Theo D06 (PQ-52, 2026-11-30) |
| Phần D05, D07 dùng trong D10 | ✅ PQ-61 (D07), PQ-48 |
| Phía CP, PMS | ✅ PQ-53, PQ-55 |
| Review của team cho D10 | ⏳ Chưa có |

## 7. Vị trí sơ đồ (2026-11-30)

**Quyết định (người dùng, 2026-11-30):** bốn view chia theo [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]] ở `technical-documents/c4/` là sơ đồ nộp. [[technical-documents/c4/04-component-booking-service.excalidraw|Sơ đồ đầy đủ]] làm bản tham chiếu, ở `technical-documents/c4/`.

- **Thay đổi cùng ngày:** ban đầu sơ đồ đầy đủ chuyển sang folder planning D10; sau đó người dùng đưa nó trở lại `technical-documents/c4/`, cạnh bốn view.
- **Đổi lại:** thư mục sơ đồ nộp có cả bản tham chiếu không nộp, nên phải ghi rõ bản nào nộp; đổi component thì phải sửa cả view lẫn bản tham chiếu.
- **Legend:** mỗi view có legend theo [[c4-rules/03-excalidraw-c4-drawing#5. Legend và trình bày|C4 Rules §5]] (người dùng yêu cầu 2026-11-30, thay lựa chọn bỏ legend ở bản view nháp).

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/04-component-booking-service|C4 L3 - Booking Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/00-index|HO-M1-07]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale 03 - Data Model per Service]]
- [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Rationale 06 - Data Storage Strategy]]
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07 - Edge, Security & Resilience]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]]
