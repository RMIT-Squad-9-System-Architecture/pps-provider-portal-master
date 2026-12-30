---
tags: [design-rationale, architecture, c4, component, pms, milestone-1, pps]
aliases: [PMS Integration Component Rationale, Rationale D11]
status: proposed
created: 2026-11-26
---
# 🔌 PMS Integration Service Component (D11) - Design Rationale

> [!abstract] Tóm tắt
> D11 từng là component diagram thứ hai của backend (ARCH-D02); từ 2026-12-02 [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]] (D20, Catalogue) thay và D11 là thiết kế tham chiếu. Tran Nhat Minh chốt 17 component theo bốn tầng L1, sáu element ngoài ranh giới, walkthrough chín mục và cách ghi họ topic `pms.*` ngày 2026-11-26. Ngày 2026-11-30 sơ đồ thành 18 component theo D11-10 (Tran Dinh Hai, chờ Tran Nhat Minh review). Bản vẽ dùng mũi tên nét liền với động từ ngắn theo quyết định ngày 2026-11-27. Họ topic và chi tiết giao thức nằm trong đặc tả. Giao thức với Shared PMS là **PP đề xuất**, chờ CP và Squad 10 (PQ-42). Phần lấy từ D07 đã duyệt (PQ-61, 2026-11-28); phần D05 đã duyệt (PQ-48, 2026-11-30); phần D06 đã duyệt (PQ-52, 2026-11-30).

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · ← Prev [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Booking Service Component]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái phê duyệt]] |
| 7 | [[#7. Vị trí sơ đồ (2026-11-30)]] |
| 8 | [[#8. Thanh toán phí gói khi code (S5-54, 2026-12-30)]] |

## 1. Bối cảnh

ARCH-D02 đòi hai component diagram của backend, trong đó các component nói chuyện với nhau, với một subsystem đối tác và với một hệ thống ngoài. D10 đã làm Booking Service. D11 làm PMS Integration Service theo PQ-15, vì Catalogue không gọi hệ thống ngoài nào. **Căn cứ này hết hiệu lực ngày 2026-12-02:** Forum D07 xếp PMS và storage ngoài (R2) là hệ thống ngoài và đòi giao tiếp trực tiếp với partner, nên PMS Integration không đạt còn Catalogue đạt; D20 thay (Rationale 15). PMS Integration có cả hai bên cần thiết: **Shared PMS** là đối tác (qua Kafka) và **PayPal Sandbox** là hệ thống ngoài (thu phí gói PMS 200 USD/năm, PP-PMS-S01). Forum D02 §1b bắt PP publish phòng lên PMS.

Đầu vào chính là D08 (box và cạnh của PMS Integration), D06 §3, §4, §7 (topic, group, thời gian), PMS rationale PM1 → PM13, ERD 05 (năm bảng) và SM-14 → SM-17. Phía Booking của ba cặp `pp.pms.*` đã có ở D10 §5. Chưa có PMS contract (S1-16) và D18, và tin gửi CP về đề xuất PMS (PQ-42) chưa gửi.

Quy trình: deep interview bốn vòng (độ mơ hồ cuối 17%), rồi kế hoạch qua hai vòng Architect và Critic (plan v3). Spec và plan là file làm việc trong `.omc/`, không được Git theo dõi; quyết định được chép vào note này, đặc tả và walkthrough D11.

## 2. Quyết định

| # | Quyết định | Căn cứ |
|---|---|---|
| D11-1 | **17 component theo bốn tầng L1.** Điểm vào: Security Filter, PMS Subscription Controller, Listing Event Listener, Partner Event Listener, Partner Request Listener, Booking Reply Listener, PMS Scheduler. Service: Subscription, Publication, Partner Booking Relay. Domain Model: PMS Subscription, Shared Room Publication, Forwarded Booking, Partner Rating Snapshot. Repository: PMS Integration Repository. Hạ tầng: Outbox Relay, PayPal Client | Tran Nhat Minh, 2026-11-26 (Q1) |
| D11-2 | **Request chờ và correlation nằm trong Partner Booking Relay Service**, không có box riêng | Như trên; giống D10 gộp idempotency vào Reservation Service |
| D11-3 | **Sơ đồ gọn**: ngoài ranh giới chỉ có API Gateway, Discovery Service, Kafka Broker, `pms_integration`, PayPal Sandbox, Shared PMS. Booking và Catalogue được mô tả qua các quan hệ Kafka trong đặc tả §5. | Tran Nhat Minh, 2026-11-26 (Q2), giống D10-4 |
| D11-4 | **Walkthrough chín mục**: mua gói, publish, quote, create, cancel và outcome, rating, hết hạn, khi hỏng, độ phủ | Tran Nhat Minh, 2026-11-26 (Q3) |
| D11-5 | **Gom theo họ topic** `pms.listing.*`, `pms.reservation.*`, `pms.rating.snapshot`. Bản hiện tại để họ topic, tên đầy đủ, group và thời gian tại đặc tả §4, kèm nhãn PQ-42. | Tran Nhat Minh, 2026-11-26 (Q4); vị trí nhãn theo quyết định trình bày 2026-11-27 |
| D11-6 | **Partner Booking Relay Service là component duy nhất gửi thẳng lên Kafka**: request `pp.pms.*.request` sau khi ghi request chờ, reply `pms.reservation.*` sau khi commit. Subscription và Publication ghi outbox trong cùng giao dịch; Outbox Relay chỉ phát outbox | Plan v3, theo D06 §4.2, §4.6 và mẫu `listener_responses` của D10; ✅ PQ-52 |
| D11-7 | **Mũi tên lấy từ state machine**: thêm Subscription Service → Publication Service (SM-14 T2, T4 kích hoạt SM-16 T1, T4; bổ sung 2026-11-30 theo D18-3: T2 của gói nối tiếp kích hoạt SM-16 T3, T4 chỉ gỡ phòng khi không có gói nối tiếp), Publication Service → PMS Subscription (kiểm gói, PP-PMS-S02), Partner Booking Relay Service → PMS Subscription và Shared Room Publication (guard SM-17 T1). Đặc tả §3 có bảng component chịu trách nhiệm cho mọi chuyển trạng thái SM-14 → SM-17 | Plan v3 (Architect vòng 1) |
| D11-8 | **Dữ liệu vẽ lưu `json` thường**, sinh bằng script từ spec JSON như D10-8, kiểm bằng `check_d11.js` viết từ plan | Plan v3; D02 đã giải nén ở `ed97be8` để diff đọc được |
| D11-9 | **Bảng quy ước state machine Q2** thêm một câu: request/response được gửi thẳng theo D06 §4.2, §4.6; event đổi trạng thái vẫn qua outbox | Plan v3 (N2); ✅ PQ-52 |
| D11-10 | **Thêm domain model Listing Source Replica** giữ ba bản sao provider, branch, phòng (D18-7); Listing Event Listener nhận cả ba topic. Sơ đồ thành 18 component, thêm `publication_source` và `repo_map_source`. Lý do: người xem thấy dữ liệu sao tách khỏi trạng thái đăng phòng, trong khi ba topic đều là nguyên liệu của một tin đăng nên một listener nhận chung | Tran Dinh Hai 2026-11-30 |

Phản hồi ngày 2026-11-26 dẫn đến việc vẽ bốn khung nét đứt cho các tầng L1. PayPal Client và Outbox Relay nằm ngoài bốn khung tầng, trong ranh giới PMS Integration Service.

Ngày 2026-11-27, người dùng chốt mũi tên nét liền và nhãn động từ ngắn phía trên đường nối. Các hàng giãn theo chiều dọc, các box giữ kích thước và bốn khung tầng có thêm khoảng đệm. Kênh của từng quan hệ tra ở đặc tả §3 và §5, họ topic PMS tra ở §4.

## 3. Lựa chọn thay thế đã cân nhắc

| Chủ đề | Lựa chọn | Vì sao loại |
|---|---|---|
| Request chờ | Box Pending Request Store riêng (18 component) | Thêm box mà không thêm trách nhiệm; tách khỏi giao dịch của Relay Service làm mất tính nguyên tử |
| Số component | Gộp listener còn 12–14 box | Mất truy vết group Kafka và hướng của từng luồng (INT-U02) |
| Chỗ đặt ba bản sao (D11-10) | Gộp vào Shared Room Publication, giữ 17 component · thêm cả listener riêng cho provider, branch và domain model (19 component) | Gộp thì một domain model chứa cả trạng thái đăng lẫn dữ liệu của service khác, người xem không thấy bản sao · thêm hai box và bốn mũi tên trên hình đã dày, rủi ro đường rối ngay trước ngày đóng băng |
| Ngoài ranh giới | Vẽ box Booking, hoặc Booking và Catalogue | Lệch D10-4; PMS Integration chỉ trao đổi với hai service này qua Kafka, nhãn topic đủ cho ARCH-D04 |
| Tên topic | Ghi đủ `pms.*` trên sơ đồ | PQ-42 chưa gửi; D18 đổi tên thì phải vẽ lại |
| Tên topic | Hoãn phần Shared PMS tới D18 | Mất ARCH-D02 (đối tác) trên sơ đồ trong lúc chờ |
| Gửi Kafka | Một box "Kafka Publisher & Outbox Relay" làm cả gửi thẳng và phát outbox | Gán sai cho D10 (ở D10 component gốc tự gửi); người đọc dễ hiểu mọi lần gửi đều chờ chu kỳ outbox |
| Gửi Kafka | Mọi thứ qua outbox | Thêm độ trễ chu kỳ đọc outbox vào ngân sách 3 s của PMS và 2 s của Booking; trái D06 §4.2 |
| Cách vẽ | Vẽ tay trong Obsidian | Chậm, khó chạy lại sau review, không bảo đảm khớp spec |
| Cách vẽ | Mermaid hoặc PlantUML | AGENTS §3a bắt sơ đồ C4 chính thức bằng Excalidraw |
| Định dạng | `compressed-json` (trước đây D08, D10 dùng) | Diff không đọc được khi review. Ngày 2026-11-26 cả sáu file C4 đã chuyển sang `json` thường và tùy chọn nén của plugin đã tắt (AGENTS §3a.6) |

## 4. Trade-off và rủi ro

| Trade-off | Được | Mất | Cách giảm rủi ro |
|---|---|---|---|
| Relay Service gửi thẳng lên Kafka | Đường có thời hạn hiện rõ; đúng mẫu D10 và D06 | Thêm một mũi tên Service → Kafka | Ghi rõ ở đặc tả §3 và checklist |
| Outbox Relay đọc thẳng Repository | Đúng mẫu relay của D05, D10; không thêm box | Lệch L1 có chủ đích | Ghi trong checklist của đặc tả |
| Mũi tên lấy từ state machine | Mọi chuyển trạng thái có chủ; script kiểm bắt thiếu cạnh | 38 mũi tên, vùng giữa Service và Domain Model dày | Bảng chuyển trạng thái ở đặc tả §3; nhãn đặt bằng thuật toán tránh chồng; ảnh render đã kiểm |
| Nhãn động từ ngắn | Sơ đồ dễ đọc hơn và ít phải vẽ lại khi D18 đổi tên topic | Người xem tra kênh và topic trong đặc tả | Legend trỏ tới đặc tả để tra họ topic (PQ-42). |
| `json` thường với xuống dòng LF | Diff đọc được và plugin nhận khối `Drawing` | File lớn hơn. ID nhãn bị lệch giữa `Text Elements` và scene có thể làm mất chữ khi lưu lại. | Git giữ LF. Tiêu đề và ngày dùng hai ID block 8 ký tự khớp giữa Markdown và scene, theo quy ước đã kiểm cho [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale#3. Cách sinh và kiểm tra sơ đồ\|D14 §3]]. |
| Làm D11 trước khi có PMS contract | Kịp hạn S1-27; có đầu vào cho D14, D18 | Có thể phải sửa đặc tả §4 và walkthrough sau D18 | Mọi điểm phía partner ghi nhãn PQ-42, PQ-55 (PQ-65 đã đóng theo D18-2); sơ đồ ít phụ thuộc tên |

Rủi ro mở: hai câu hỏi mới phát sinh ở D11. PQ-65: khóa của `pms.rating.snapshot` là `providerId` (D06 §7) hay `publication_id` (ERD 05 §3.5). PQ-64: khi gói vừa kích hoạt, lấy dữ liệu phòng ở đâu để publish, vì ERD 05 không có bản sao listing.

**Cập nhật 2026-11-29.** PQ-65 đóng theo D18-2: rating theo `providerId`, ERD v0.2.1 đã theo. PQ-55 được CP đồng ý ngày 2026-11-28 (K81 → K85) và vẫn chờ Squad 10; walkthrough D11 §4, §5 và đặc tả §3 đã cập nhật. Sơ đồ C4 05 không đổi.

**Cập nhật 2026-11-30.** PQ-64 đóng theo D18-7: PMS Integration giữ ba bản sao provider, branch và phòng đã bật chia sẻ. Walkthrough D11 và đặc tả C4 05 đã sửa phần chữ (sửa 2026-11-30, Tran Dinh Hai, chờ Tran Nhat Minh review); hình C4 05 cập nhật cùng ngày theo D11-10.

## 5. Tác động tới quality attributes

| Thuộc tính | Tác động |
|---|---|
| Correctness | Create từ PMS lặp lại an toàn nhờ `pms_booking_id`; Booking lặp lại an toàn nhờ `UUIDv5(pmsBookingId)`; outbox ghi cùng giao dịch với trạng thái |
| Availability | Một instance; mất instance thì message nằm lại trên Kafka và được xử lý khi lên lại; PayPal hỏng chỉ chặn mua gói |
| Security | Kiểm lại JWE ở Security Filter; Shared PMS chỉ vào bằng Kafka với principal riêng và ACL trên `pms.*` (✅ PQ-53) |
| Interoperability | Envelope chung, `squadCode`, `correlationId` giữ qua hai chặng; mock Squad 10 nếu partner trễ (Forum D02) |
| Maintainability | Spec JSON là nguồn duy nhất cho sơ đồ, bảng element và bảng quan hệ; mỗi bảng dữ liệu thuộc một Domain Model |
| Traceability | Mỗi element và quan hệ có `covers`; bảng chuyển trạng thái ở đặc tả §3; bảng độ phủ ở walkthrough §9 |

## 6. Trạng thái phê duyệt

| Phần | Trạng thái |
|---|---|
| D11-1 → D11-5 | ✅ Tran Nhat Minh chốt 2026-11-26 |
| D11-6, D11-9 | ✅ Theo D06 (PQ-52, 2026-11-30) |
| D11-10 | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Tran Nhat Minh review |
| D11-7, D11-8 | 📝 Plan v3, chờ review của team |
| Giao thức với Shared PMS (PM1 → PM13) | 🤝 PP đề xuất, chờ CP và Squad 10 (PQ-42); kết quả chưa biết PQ-55 (CP đồng ý, chờ Squad 10) |
| Phần D05, D07 dùng trong D11 | ✅ PQ-61 (D07), PQ-48 |
| PQ-64 | ✅ Đóng theo D18-7 (Tran Dinh Hai 2026-11-29) |
| PQ-65 | ✅ Đóng theo D18-2 (Tran Dinh Hai 2026-11-28) |
| Review của team cho D11 | ⏳ Chưa có |

## 7. Vị trí sơ đồ (2026-11-30)

**Quyết định (người dùng, 2026-11-30):** bốn view chia theo [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]] ở `technical-documents/c4/` là sơ đồ nộp. [[technical-documents/c4/05-component-pms-integration-service.excalidraw|Sơ đồ đầy đủ]] làm bản tham chiếu, ở `technical-documents/c4/`.

- **Thay đổi cùng ngày:** ban đầu sơ đồ đầy đủ chuyển sang folder planning D11; sau đó người dùng đưa nó trở lại `technical-documents/c4/`, cạnh bốn view.
- **Đổi lại:** thư mục sơ đồ nộp có cả bản tham chiếu không nộp, nên phải ghi rõ bản nào nộp; đổi component thì phải sửa cả view lẫn bản tham chiếu.
- **Legend:** mỗi view có legend theo [[c4-rules/03-excalidraw-c4-drawing#5. Legend và trình bày|C4 Rules §5]] (người dùng yêu cầu 2026-11-30, thay lựa chọn bỏ legend ở bản view nháp).

## 8. Thanh toán phí gói khi code (S5-54, 2026-12-30)

Năm điểm thiết kế chưa nói tới, lộ ra khi viết và review code (`pps-pms-integration-service` PR #9). Trạng thái: 📝 đề xuất của Tran Nhat Minh, đã có trong code, chờ team review.

| Mã | Quyết định | Lý do | Đã loại | Đổi lại |
|---|---|---|---|---|
| P1 | Chỉ ghi "không thu tiền" khi biết chắc; order đã gọi capture mà không có kết quả thì giữ `APPROVED`, chặn mua lại, quá 3 giờ 5 phút cần người kiểm | Câu trả lời bị mất hoặc lần capture lại bị từ chối không chứng minh lần đầu đã thất bại | Đóng order sau 3 giờ: có thể thu tiền mà không có gói, hoặc thu hai lần | Một provider có thể bị chặn mua tới khi người vận hành sửa tay |
| P2 | Job mỗi phút capture order đã duyệt còn trong 3 giờ | Provider đóng tab sau khi duyệt vẫn được gói | Chỉ capture khi provider quay về: mất order đã duyệt | Service gọi PayPal cho từng order mở mỗi phút |
| P3 | Tự gia hạn chỉ lưu ý muốn (`pms_renewal_setting`) | PayPal Orders không thu được khi provider không duyệt | PayPal Billing: thêm luồng và webhook ngoài D04, PP-PMS-S01 không đòi | Công tắc không tự thu tiền; web phải nói rõ và nhắc gia hạn |
| P4 | Khóa theo order trong bộ nhớ, service chạy 1 bản | D15 đã đặt 1 instance; không giữ kết nối database trong lúc chờ PayPal | Khóa hàng trong database suốt lời gọi PayPal; cột lease: chưa cần khi có 1 instance | Tăng instance thì phải đổi trước |
| P5 | Bấm hủy ở PayPal không đóng order | PayPal chưa thu gì; bấm mua lại mở đúng order đó (D18-16) | Đóng ngay khi web thấy `?paypal=cancel`: địa chỉ quay về không chứng minh order chưa được trả | Order treo tới hết 3 giờ rồi mới đóng |

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/05-component-pms-integration-service|C4 L3 - PMS Integration Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/00-index|HO-M1-09]]
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[design-rationales/integration-design-rationales/03-messaging-integration-rationale|Messaging & Integration Rationale (D06)]]
- [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale 08 - Booking Service Component]]
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]]
