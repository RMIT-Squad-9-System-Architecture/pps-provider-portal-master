---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, decision-log, pps]
aliases: [Pending Questions - Closed, Câu hỏi đã đóng, Đã chốt]
status: Active
created: 2026-11-24
---
# 🗃️ Đã chốt - lịch sử

> [!abstract] Tóm tắt
> Lịch sử lưu 68 mục đã chốt tính đến 2026-11-25, kèm nguồn. Cột "Mã gốc" dùng để tra từ tài liệu cũ. D06 ghi sáu quyết định phỏng vấn Q0–Q5 tại đây. Các đề xuất cần quyết định của team hoặc partner tiếp tục theo dõi trong sổ mở.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team|Team CP]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis|Phân tích D04]]

## 1. Danh sách

| Mã gốc | Nội dung | Kết quả | Nguồn chốt |
|---|---|---|---|
| Q-05 · A12 | CP → PP booking qua Kafka hay Gateway | Kafka request/response, failover qua consumer group; FE qua Gateway. **Bỏ câu hỏi giảng viên** | Người dùng 2026-11-24 |
| Q-06 · A13 · Overview Q5 · D02 C1 | Actor PP, quyền duyệt booking | Một tài khoản `PROVIDER`, lễ tân dùng chung; một person trên L1. **Bỏ câu hỏi giảng viên** | Người dùng 2026-11-24 |
| D02 C2 · N1 | Vẽ Guest nối CP | Có | Người dùng 2026-11-24 (N1) |
| D02 C3 · G02 | SSO provider | Google | Người dùng 2026-11-24 (N1) |
| D02 C4 · N2 · G02 | Payment gateway | PayPal sandbox, tài khoản platform dùng chung với CP | PP xác nhận 2026-11-24 (N2) |
| D02 C5 · G02 | Email | "Email Service [SMTP]", sản phẩm chốt ở devops registry | Người dùng 2026-11-24 (N1) |
| D02 C6 | Kênh CP → PP | Kafka + REST (PP-API-01, PP-API-09) | Theo contract (CP K17) |
| D02 C7 (hướng) | PMS ↔ PP | (b) publish + PMS chuyển booking về PP; chi tiết ở PQ-12 | Người dùng 2026-11-24 (N1) |
| D02 C8 | CP nối PMS | Có | Forum D02 |
| D02 C9 | Kafka / Gateway ở L1 | Không vẽ | c4-rules |
| D02 C10 | Boundary ở L1 | 3 enterprise boundary | Người dùng yêu cầu 2026-11-24 |
| D02 N5 | Cập nhật cột "Phủ" D01 §6 dòng D02 | Đã cập nhật | 2026-11-24 |
| D02 N6 · Q-D03-7 · G11 | CP có làm 3 bonus CL-01 | Làm hết (CP-MONEY-U04, CP-EVENT-U03, CP-SEARCH-M01); mock CP chỉ dự phòng | Người dùng 2026-11-24 |
| Q-D03-4 (phần sửa file) | Contract PMS ghi "CP never connects to the PMS" | Đã sửa thành draft 0.2.1; phần PR còn ở PQ-09 | 2026-11-24 |
| Q-D03-5 | Kafka 3 broker hay 1 | Giữ 1 broker dùng chung CP (trade-off R13) | Người dùng 2026-11-24 |
| Q-D03-6 (phần quyết định) | City cache ở Redis hay bộ nhớ | Bộ nhớ của Catalogue; phần commit còn ở PQ-09 | Người dùng 2026-11-24 |
| Q-D04-2 · D1 | Thời gian khóa tài khoản | 15 phút tự mở + mở khi reset mật khẩu (R12) | Người dùng 2026-11-24 |
| Q-D04-3 · D2 | Hủy sau khi escrow release | ~~Phương án B: cấm hủy khi đã / đang release~~ → **đổi sang phương án A**: escrow giữ tới ngày check-in, job release đầu ngày check-in (giờ branch) hoặc ngay khi duyệt vào/sau ngày đó; khách hủy trước check-in luôn refund, từ check-in dùng `CHECK_IN_REACHED` đã có. PayPal qua circuit breaker (R13, R13a). Luật lễ tân hủy sau release ở PQ-37 | B: người dùng ủy quyền 2026-11-24 · A: CP C4, người dùng chốt theo CP 2026-11-24 |
| Q-D04-1 (phần công cụ) · D4 | Công cụ vẽ ERD | ~~Khác công cụ, cùng ký hiệu~~ → **cả squad dùng Excalidraw** (R14 đã sửa) | Người dùng 2026-11-24; CP C3 / K46 |
| A09 (phần "optional") | Escrow có bắt buộc không | Là bonus | [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]] |
| Q-D04-3 cạnh `RELEASE_PENDING → REFUND_PENDING` | Đang release có hủy được không | Bỏ cạnh (vẫn đúng với phương án A: release chỉ chạy từ ngày check-in, khi khách đã không hủy được) | Theo phương án B, giữ ở A |
| PQ-12 · Overview Q3 · D02 N4 · D18 P1 | PMS lưu bản sao hay forward | **Phòng: PMS lưu bản sao** (CP của squad đối tác đọc được phòng mà không phụ thuộc PP đang chạy). **Booking: PMS chỉ forward** về PP, PP vẫn là nơi quyết định booking (C7). Khớp CP K37 | Người dùng 2026-11-24 (PP + CP tự chốt, không chờ squad đối tác) |
| PQ-13 · Q-D04-4 · D3 · D18 P3 | `payment_mode` của booking `source = PMS_PARTNER` | Thêm giá trị **`PARTNER_COLLECTED`**: squad đối tác tự thu tiền, PP chỉ ghi nhận booking, không escrow (escrow chỉ chạy với tài khoản PayPal platform của squad mình). Luật hủy theo bên đã thu tiền | Người dùng 2026-11-24 (PP + CP tự chốt) |
| PQ-06 · Overview Q4 · A05 · A06 | Danh mục phân loại và tiện nghi chung với CP | 7 `Amenity`, `ProviderCategory` (4 giá trị), `RoomType` theo contract 0.2.0; tên trong tài liệu PP thống nhất `providerCategory` / `provider_category` | CP 2026-11-24 (CP A10, CP Alignment §2) |
| PQ-07 · Q-D04-1 · D4 · S1-14 | CP đồng ý bộ ký hiệu ERD | CP nhận toàn bộ HO-M1-03 (K45); cả squad dùng Excalidraw (K46); bản gộp: Dat (CP T05) ghép, Bach review, S2-04 cùng PR | CP C1, C3 (2026-11-24) |
| PQ-08 · Q-D04-3 (việc kèm) | Báo CP thêm lỗi `409 CANCELLATION_NOT_ALLOWED` | ⚫ Bỏ - D2 đổi sang phương án A nên không cần lỗi mới | CP C4 + người dùng 2026-11-24 |
| PQ-10 · O2 · CP B8 | Dùng chung `country_shard_map` với CP | Không cần dùng chung; mỗi portal shard tài khoản của mình, CP có thể dùng lại bảng của PP | CP C8 (2026-11-24) |
| CP P1 · R5 · D03 R9 | URL ảnh phòng / logo | URL **công khai, không hết hạn** (base URL bucket + key), bỏ URL có chữ ký 1 h; vẫn chỉ lưu object key; ghi chú trên ERD sinh lại ở PQ-38 | Người dùng nhận đề nghị CP 2026-11-24 |
| CP C5 · Geo Model §3 | Danh sách `cityCode` của squad | 12 mã: `VN-HAN`, `VN-SGN`, `VN-DAD`, `VN-HUI`, `VN-DLI`, `VN-PTO`, `TH-BKK`, `TH-CNX`, `TH-HKT`, `TH-KBV`, `TH-URT`, `TH-CBI` | CP duyệt 2026-11-24 |
| PQ-01 → PQ-04 · Q-01 → Q-04 · A04, A08, A09, A10 | Bốn câu hỏi thầy | Design chốt theo giả định (xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions\|Hỏi thầy]]); câu hỏi vẫn gửi để xác nhận | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-14 · Q-D03-1 | Giữ 7 service hay gộp Event / Rating vào Search | Giữ **7 service** (Ultimo; hạ cấp phải hỏi người dùng - AGENTS §3b.3) | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-15 · Q-D03-2 | Trọng tâm D11 | D11 = BE component **PMS Integration** (Catalogue không gọi hệ thống ngoài, ARCH-D02); đã đổi tên ở Overview, PLAN index, D11 index | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-17 · D03 R1 → R16 · G03, G04, G05, A11 | Đề xuất decomposition v0.4 | Chốt toàn bộ: R1-A gộp Account, R2-A Event hỏi Search, R3-B escrow trong Booking, R4 PP-ROOM-M02 thuộc Booking, R5-A tồn kho, R6 → R16 như note D03 | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-18 · D02 C11, C13, C14, C15 | Quan hệ L1 mới | Bỏ CP → PayPal; thêm Provider → PayPal; PMS ↔ đối tác hai chiều; nhãn Kafka đủ request / response / event (đã vẽ ở C4 L1) | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-19 · G07 · D02 C12 · D03 R9 · SD11 | Kho ảnh | Cloudflare R2, 2 bucket, resize trong service sở hữu, URL công khai (CP P1) | Người dùng chọn R2 + nhận P1, 2026-11-24 |
| PQ-20 · Overview Q2 · A02 | PP-ROOM-U02 | Gộp với PP-SEARCH-U02 (D01 A02 phương án a) | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-21 · Q-D04-5 | `country_of_residence` tham chiếu `country_shard_map` | Map **global**, nhỏ, đọc qua cache; không copy vào shard | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-23 · O3 (sharding) | `rs.booking.create.request` chỉ có `roomId`, Booking biết shard bằng gì | Tra **room directory** global + Redis cache (D04 R7 đã có directory cho room); không đổi contract | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") (đề xuất "routing `room_id → shard`") |
| PQ-24 · O4 | Danh sách booking của lễ tân theo `providerId` | Truy vấn song song cả 2 shard `vn`, `th` (fan-out chặn ở số nước, giống D03 R11) | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-25 · O5 | Search field guide §3.4 lệch D03 R11 | Đã sửa field guide theo R11: tìm chỉ theo tên → cả 2 shard; `provider_shard_directory` dùng khi có `providerId`. **Bổ sung 2026-11-25 (D05 §4.2):** với CP ca "chỉ theo tên" không xảy ra vì `cityCode` bắt buộc ở PP-API-02 | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-26 · O6 | Cache routing trỏ sai shard ngay sau migration | Shard trả "không có dòng" thì đọc lại directory một lần rồi mới báo lỗi; đã ghi ở D05 §4.2 | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-37 · CP P3, O4 | Lễ tân hủy booking escrow từ ngày check-in | Escrow còn `HELD` / `FAILED` → hủy + refund; `RELEASE_PENDING` / `RELEASED` → PP FE khóa nút hủy, BE trả lỗi nội bộ `FUNDS_RELEASED`; overbooking sau release xử lý ngoài hệ thống (R13, SM-08 T7, SM-09 T8) | Người dùng 2026-11-24 ("cái gì assume rồi thì tích xanh") |
| PQ-11 (phía PP) · D02 C3 | SSO của PP | Google; CP tự chọn của mình (PQ-11 còn ở Team CP) | Người dùng 2026-11-24 (N1) |
| PQ-01, PQ-03 · Q-01, Q-03 · A04, A09 · CP O2, O1, C9 | "premium membership" của PP-PMS-S02; escrow có thay hẳn luồng Medium | ✅ **Đóng.** PQ-01: gói PMS 200 USD/năm của provider, không phụ thuộc Premium của khách. PQ-03: chỉ làm escrow, không làm thêm direct payment + payout riêng. Câu hỏi đã đăng ở [[assignment-requirements/forum-qna/discussion-03/00-index\|Forum D03]], thầy chưa trả lời; trả lời khác thì mở lại | Người dùng 2026-11-25 (chốt theo CP: K47, C9; CP cũng hiểu PP-PMS-S02 là gói của provider) |
| PQ-05 | Gửi thầy các câu hỏi còn lại (S1-24) | ✅ Q-01, Q-03 ở [[assignment-requirements/forum-qna/discussion-03/00-index\|Forum D03]] (24/11); Q-02, Q-04 ở [[assignment-requirements/forum-qna/discussion-04/00-index\|Forum D04]] (25/11). Thầy chưa trả lời cả hai thread | Người dùng 2026-11-25 (xác nhận đã đăng Canvas) |
| PQ-22 · O1 · G08, G09 | Shard vật lý: 2 schema hay 2 instance | ♻ **Sửa ở PQ-44.** Bản đầu: **2 instance PostgreSQL** mỗi service có shard: `vn` ở Máy 1 (kèm phần `global`), `th` ở Máy 2. Chuyển shard tài khoản chạy theo bước SM-04, không còn là một transaction ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale PS1]]) | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5) |
| PQ-27 · D03 R13 | Hot standby cho Booking DB | ♻ **Sửa ở PQ-44: không standby.** Bản đầu: **Có, chỉ Booking**: streaming replication bất đồng bộ sang máy kia, promote thủ công ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale PS2]]). Cần Minh xác nhận hai máy backend cùng mạng (hết cần từ PQ-44) | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5) |
| PQ-28 · G01 | Issue cho D14 | D14 nằm trong S1-27 (#76, Minh). D14 phải phủ các ID của G01: PP-EVENT-U02, PP-BOOK-U01, PP-LOGIN-U03/U06, PP-PROFILE-U02 | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5) |
| PQ-29 · G06 | Quy tắc giảm giá | Đã có trong contract `pp-provided/02-booking-payment.md` ("Discount rules": điều kiện, cách tính, đổi/hủy); snapshot là `booking_quote.applied_discount`, reservation đọc qua `quote_id` | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5) |
| PQ-31 · D18 P2 | Ai host PMS, PMS gồm gì, 4 team góp gì | Squad 9 host Máy 5; modular monolith; module: PP9 Booking Relay · CP9 Listing Search · PP10 Listing Publication · CP10 Rating Sharing ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM1 → PM3]]) | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5); **PP chốt đề xuất, chờ CP + Squad 10** (PQ-42) |
| PQ-32 · D18 P4 | Topic, correlation, gửi lại với PMS | PMS nối broker từng squad; `pms.<domain>.<action>.request/.response`; chặng PMS → PP chờ 3 s, gửi lại 1 lần ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM4, PM5]]) | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5); **PP chốt đề xuất, chờ CP + Squad 10** (PQ-42) |
| PQ-33 · D18 P5 | Dữ liệu chia sẻ, rating đối tác | Phòng: thông tin tĩnh. Khách: tối thiểu như contract 0.2.1. Rating và review: CP trả lời PMS trực tiếp ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM6 → PM8]]) | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5); **PP chốt đề xuất, chờ CP + Squad 10** (PQ-42) |
| PQ-34 · D18 P6 | Gói PMS: thu tiền, hết hạn | PP mỗi squad tự thu; kiểm `valid_to` mỗi thao tác + job mỗi phút; hết hạn chỉ chặn booking mới ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM9 → PM11]]) | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5); **PP chốt đề xuất, chờ CP + Squad 10** (PQ-42) |
| PQ-35 · D18 P7 | PMS Integration ở D11 hay D14 | D11 (theo PQ-15); D14 chỉ vẽ luồng chạy | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5) |
| PQ-36 · D18 P8 | Squad 10 ở nước nào, `cityCode` | Hàn Quốc, Nhật Bản (CP K44). `cityCode` `^[A-Z]{2}-[A-Z]{3}$`, luôn kèm `name`, `countryCode`, `timeZone` ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM12]]) | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5); **PP chốt đề xuất, chờ CP + Squad 10** (PQ-42) |
| PQ-39 · CP O3, P3 | Báo CP kết quả PQ-13, PQ-37 | CP đã ghi cả hai trên `main` (note `06-pp-design-alignment` §4, §7; K48). Phần đưa `PARTNER_COLLECTED` vào PMS contract thuộc S1-16, D18 | Tran Dinh Hai 2026-11-25 (Stand-up 24/11 #5) |
| PQ-43 · PQ-13, PQ-23 | Schema theo kịp `PARTNER_COLLECTED` và room directory | (a) `payment_gateway = NONE`, `payment_reference` và `payment_status` `NULL` khi `PARTNER_COLLECTED`, có CHECK; `pms_forwarded_booking` thêm `total_amount`, `currency`. (b) Booking global thêm `room_directory_replica` nạp từ `pp.catalogue.listing-changed` ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2b. R12 - R14: quyết định chốt từ D04 Pending Decisions\|Rationale R15]]). Hình ERD sửa ở PQ-38, Bách review | Tran Dinh Hai 2026-11-25 (ủy quyền chọn phương án tối ưu) |
| PQ-44 | Sửa PS1, PS2 của rationale 04 khi làm D05 | **Đồng ý.** Mỗi service có shard 3 instance (`vn`, `th`, `global` riêng) → **15 PostgreSQL**; **không standby** (volume + WAL + backup ngoài Máy 6); mọi DB ở Máy 6 (PLAN-M2-01 PQ-119 (d)). Đã loại: giữ 13 PostgreSQL ở Máy 1, 2 (`vn` chết kéo theo `th`, tắt Máy 1 mất DB); standby Booking (promote thủ công, split-brain). Bỏ standby và cô lập máy là hạ mức so với bản đầu, do người dùng quyết định ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]], [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]]) | Tran Nhat Minh đề xuất, Tran Dinh Hai xác nhận 2026-11-25 (Minh báo lại) |
| PQ-51 · D05 Q3 | Tên provider, branch, phòng có được dùng chữ Thái? | **Được: chữ Latin hoặc chữ Thái.** `q` tiếng Thái tách từ bằng ICU4J trong Search Service, dùng chung cho Elasticsearch và B1. Vì provider Thái dùng được tên thật và hai engine vẫn cùng điểm. Đã loại: chỉ chữ Latin (Q3 bản đầu; phải phiên âm, khách Thái không tìm được bằng chữ Thái), tách trong Elasticsearch (B1 không tách được nên lệch điểm, cursor hỏng). Chi tiết khớp là đề xuất G11, duyệt cùng PQ-48 ([[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7. Tìm kiếm\|D05 §7]]) | Tran Nhat Minh 2026-11-25 |
| PQ-11 (phía CP) · CP C10 | CP chọn SSO provider nào | Đóng phía PP: hai portal dùng OAuth client riêng nên CP chọn gì cũng không đổi PP (PP giữ Google). CP nghiêng về Google, chốt ở kickoff 25/11 | Tran Dinh Hai 2026-11-25 (ủy quyền chọn phương án tối ưu) |
| D06 Q0 | Phạm vi walkthrough | Đủ sáu phần D06. D18 giữ nghiệp vụ và trường dữ liệu PMS, D07 định lượng quota/rate limit | Tran Nhat Minh, phỏng vấn 2026-11-25 |
| D06 Q1 | Đầu ra | Walkthrough, rationale 03 và một note kỹ thuật chứa catalog cùng JSON mẫu cho mọi message `pp.*`. JSON của `pms.*` ở D18/S1-16 | Tran Nhat Minh, phỏng vấn 2026-11-25 |
| D06 Q2 | Giao tiếp nội bộ PMS Integration ↔ Booking | Ba cặp request/response quote, booking-create, booking-cancel thay `pp.pms.booking-forwarded`, giữ R8. Timeout 2 s là đề xuất ở PQ-52 | Tran Nhat Minh, phỏng vấn 2026-11-25 |
| D06 Q3 | Phương án credential PP | Đưa đề xuất một SASL/SCRAM principal mỗi service vào PR #3, chuẩn bị cấu hình lùi dùng principal PP chung. Cấp quyền và quota do CP xác nhận ở PQ-53 | Tran Nhat Minh, phỏng vấn 2026-11-25 |
| D06 Q4 | Phân loại lỗi | Event gặp lỗi hạ tầng tiếp tục thử lại với backoff và pause partition bị ảnh hưởng. Request trả `ERROR` retryable khi gửi được. Message hỏng vào DLT ngay, lỗi không rõ thử ba lần, thiếu cha ghi `parked_event`. Chi tiết ack/offset và replay thuộc PQ-52 | Tran Nhat Minh, phỏng vấn 2026-11-25 |
| D06 Q5 | Dựng lại bản sao đọc | Topic state compact và replay từ đầu khi nguồn/log còn lành. Thiết kế generation, fencing và cắt chuyển khi mất log hoặc rollback nguồn thuộc PQ-52/D15 | Tran Nhat Minh, phỏng vấn 2026-11-25 |
| D07 Q1 · E1 · D03 R7 | Token Revocation Store lỗi thì xử lý request có JWE thế nào | **Fail-closed, trả `503`**, vì không kiểm được thu hồi thì không hứa được PP-LOGIN-M03. Đã loại: fail-open tới khi hết hạn, đọc cho qua / ghi chặn ([[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale\|Rationale 07]]) | Tran Dinh Hai 2026-11-25 |
| D07 Q2 · E2 | Thời hạn và nơi giữ token trên FE | **Access JWE 15 phút trong bộ nhớ, refresh 7 ngày trong cookie HttpOnly**, vì XSS không đọc được refresh token; FE và Gateway cùng domain gốc, có CORS. Đã loại: cả hai ở `localStorage`, cả hai ở cookie ([[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale\|Rationale 07]]) | Tran Dinh Hai 2026-11-25 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging & Integration]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|System Context and Service Decomposition Rationale]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment 2026-11-24]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
