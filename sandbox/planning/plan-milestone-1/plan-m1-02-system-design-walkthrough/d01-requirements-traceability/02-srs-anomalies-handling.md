---
id: PLAN-M1-02
design: D01
tags: [planning, milestone-1, design-walkthrough, traceability, requirements, assumptions, pps]
aliases: [D01 SRS Anomalies Handling, Xử lý điểm bất thường SRS]
status: Draft
created: 2026-11-24
---
# ⚠️ D01 - Xử lý các điểm bất thường của PP SRS

> [!abstract] Tóm tắt
> 13 điểm bất thường/mơ hồ (A01 → A13) trong PP SRS và Common Requirements ảnh hưởng tới baseline: 7 điểm đã có trong [[assignment-requirements/vi/03-provider-portal-srs-vi#Các điểm bất thường trong bản gốc|bản dịch]], 6 điểm phát hiện thêm khi đối chiếu PDF. Mỗi điểm có **cách hiểu đề xuất** theo nguyên tắc "chọn cách đáp ứng Ultimo chặt hơn và ghi giả định" (AGENTS §3b.4, §3d.3) vì **chưa có `CL-NN`** nào trả lời. Ban đầu 6 điểm được đề xuất hỏi giảng viên (câu hỏi tiếng Anh ở §3); **A12 và A13 đã được người dùng chốt ngày 2026-11-24, không hỏi nữa (bỏ Q-05, Q-06)**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index|D01 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|Requirement Baseline]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|Traceability Matrix]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bảng tổng hợp]] |
| 2 | [[#2. Phân tích từng điểm]] |
| 3 | [[#3. Câu hỏi đề xuất gửi giảng viên]] |
| 4 | [[#4. Trả lời câu hỏi mở của PLAN-M1-02]] |

## 1. Bảng tổng hợp

| Mã  | Vị trí                     | Bất thường (ngắn)                                                                                                                                 | Cách hiểu đề xuất                                                           | Hỏi giảng viên? | Design bị ảnh hưởng |
| --- | -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- | --------------- | ------------------- |
| A01 | PP-LOGIN                   | Không có PP-LOGIN-U05                                                                                                                             | Giữ nguyên ID, không tự đánh số lại                                         | Không           | D01                 |
| A02 | PP-ROOM-U02                | ID của nhóm Phòng nằm ở bảng Ultimo của Booking; trùng PP-SEARCH-U02                                                                              | Gộp với PP-SEARCH-U02                                                       | Không           | D06, D11            |
| A03 | PP-SEARCH-U01              | Nói "rating information" trong mục Search                                                                                                         | Hiểu là dữ liệu tìm kiếm (gồm rating snapshot)                              | Không           | D05                 |
| A04 | PP-PMS-S02                 | Hậu tố S ở mục Ultimo; ghi "premium membership"                                                                                                   | Yêu cầu Ultimo; điều kiện là **gói PMS** của provider                       | Có (Q-01)       | D06, D11            |
| A05 | Tiện nghi                  | Search lọc Free WiFi, Private Bathroom, Air-conditioning, Disabled Facilities; PP-ROOM-S06 dùng Free Wifi, Kitchen, Washing Machine, Pets Allowed | Một danh mục cố định gồm **hợp của 7 giá trị**                              | Không           | D04, API contract   |
| A06 | Phân loại                  | "room category" trong PP-SEARCH-S01 thực chất là loại provider; CP SRS có loại phòng Bunk/Single-Twin/Double                                      | Hai trục riêng: `providerType` (4 giá trị) và `roomType`                    | Không           | D04, API contract   |
| A07 | 2.1 vs PP-REG-S04          | Form ghi "country", S04 ghi "country of residence"                                                                                                | Là quốc gia cư trú, danh sách chọn, tách khỏi country của branch            | Không           | D04                 |
| A08 | PP-LOGIN-M04 vs mở đầu 2.2 | M04 chỉ nói JWE **non-SSO**; mở đầu 2.2 nói thu hồi Redis áp cho **cả** cục bộ và SSO                                                             | Thu hồi **mọi JWE do ứng dụng phát hành**, kể cả sau SSO                    | Có (Q-02)       | D07                 |
| A09 | PP-MONEY-U01               | Ultimo "requires ... Escrow" nhưng U01 gọi là "optional flow", bằng chứng ghi "If escrow is implemented"                                          | Chọn escrow; Medium thanh toán trực tiếp bị thay                            | Có (Q-03)       | D06, D10            |
| A10 | BE-M07, BE-M08             | BE-U01 chỉ dẫn chiếu BE-M01 → M06; không rõ shard + Redis cache còn bắt buộc ở microservices                                                      | Coi là **không bị thay thế** → vẫn thiết kế                                 | Có (Q-04)       | D05                 |
| A11 | PP-ROOM-M02                | Nằm ở mục Phòng nhưng nội dung là danh sách **booking**                                                                                           | Dữ liệu thuộc Reservation; màn hình thuộc PP FE                             | Không           | D03, D04            |
| A12 | PP-BOOK-S01 + Common §7    | S01 nói "service/API"; PP-BOOK-U01 nói "normal entry points" của CP; INT-U01 bắt Kafka                                                            | **Đã chốt:** CP → PP booking qua **Kafka request/response**; failover qua consumer group | Không - đã chốt 2026-11-24 (bỏ Q-05) | D06, D07, D10       |
| A13 | 2.1, 2.6                   | "Chỉ lễ tân được duyệt" nhưng lễ tân dùng chính tài khoản provider                                                                                | **Đã chốt:** một role duy nhất cho tài khoản provider; không có tài khoản lễ tân riêng | Không - đã chốt 2026-11-24 (bỏ Q-06) | D02, D04            |

## 2. Phân tích từng điểm

### A01 - Thiếu PP-LOGIN-U05

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | PDF liệt kê PP-LOGIN-U01 → U04 rồi U06 (đã kiểm tra bằng `pdftotext`) |
| Quyết định đề xuất | Trích dẫn đúng ID gốc; trong ma trận ghi chú "không có U05" để người chấm không nghĩ nhóm bỏ sót |

### A02 - PP-ROOM-U02

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | Mục 2.4.3 ghi "No Ultimo requirement"; PP-ROOM-U02 nằm trong bảng 2.6.3 và gần như trùng chữ với PP-SEARCH-U02 |
| Phương án | (a) Gộp với PP-SEARCH-U02 · (b) Hiểu là một kênh Kafka riêng cho "lấy listing của provider trong luồng booking" |
| Đề xuất | **(a)**. Phương án (b) không thêm hành vi nào khác so với PP-SEARCH-S03 qua Kafka; tạo topic thừa |
| Cách trace | Ma trận ghi PP-ROOM-U02 cùng dòng service/topic với PP-SEARCH-U02 |

### A03 - "rating information" trong PP-SEARCH-U01

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | *"Avoid querying unrelated shards to collect required rating information"* nằm trong mục Search |
| Đề xuất | Hiểu là "thông tin cần cho kết quả search". Vì kết quả search có rating (PP-SEARCH-S02), API contract đã chọn lưu snapshot `RatingSummary` cạnh provider trong cùng shard (rationale API contract D3) → cả hai cách đọc đều được đáp ứng |

### A04 - PP-PMS-S02

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | ID mang hậu tố S nhưng đặt dưới heading Ultimo của 2.9; câu chữ "premium membership is active" trong khi mục 2.9 nói rõ gói PMS **khác** Premium của khách |
| Đề xuất | Coi là yêu cầu Ultimo; điều kiện là **gói PMS 200 USD/năm của provider** còn hiệu lực. Hiểu theo nghĩa Premium của khách là vô lý: provider không có Premium |
| Liên quan Forum D02 | PP phải publish phòng lên PMS; cả 4 team kết nối PMS |

### A05 - Hai danh mục tiện nghi khác nhau

| Nguồn | Giá trị |
|---|---|
| PP-SEARCH-S01 (ví dụ, "at least 4") | Free WiFi, Private Bathroom, Air-conditioning, Facilities for Disabled Guests |
| PP-ROOM-S06 (bắt buộc) | Free Wifi, Kitchen, Washing Machine, Pets Allowed |
| **Đề xuất** | Một enum cố định 7 giá trị: `FREE_WIFI`, `KITCHEN`, `WASHING_MACHINE`, `PETS_ALLOWED`, `PRIVATE_BATHROOM`, `AIR_CONDITIONING`, `DISABLED_FACILITIES`. Thỏa cả PP-ROOM-S06, PP-ROOM-M01 (phân loại cố định) và PP-SEARCH-S01 (≥ 4 giá trị lọc) |
| Việc kèm | Thống nhất enum với CP trong API contract (S1-14, S1-15) |

### A06 - Loại provider vs loại phòng

| Trục | Giá trị | Nguồn |
|---|---|---|
| `providerType` | Resort, Hotel, Motel/Hostel, Homestay | PP 2.3, PP-ROOM-S06, PP-SEARCH-S01 |
| `roomType` | Bunk, Single-Twin, Double (theo CP SRS); "Single Bed" xuất hiện trong ví dụ PP-SEARCH-M01 | CP SRS, PP-SEARCH-M01 |
| **Đề xuất** | Hai thuộc tính riêng; `providerType` gắn với provider/branch, `roomType` gắn với listing. FTS (PP-SEARCH-M01) index cả hai. Chốt danh sách `roomType` với CP |

### A07 - Quốc gia trong form đăng ký

Đề xuất: trường form là `countryOfResidence` (danh sách chọn, PP-REG-S04). Quốc gia nơi chỗ ở tọa lạc thuộc **branch** (PP-ROOM-S01, Forum D02 §1a). Mã quốc gia của số điện thoại là trường thứ ba, độc lập.

### A08 - Phạm vi thu hồi token bằng Redis

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | PP-LOGIN-M04: *"store and check **non-SSO** JWE revocation status"*. Mở đầu 2.2: *"Redis revocation and application access/refresh behavior apply to **both local and SSO accounts** at their applicable feature levels."* |
| Cách đọc | M04 là Medium (lúc đó chưa có SSO) nên ghi non-SSO; khi lên Ultimo có SSO, JWE của ứng dụng phát sau SSO cũng cần thu hồi được |
| Đề xuất | Redis revocation áp cho **mọi** JWE do ứng dụng phát (cục bộ và SSO). Không áp cho token của chính SSO provider (Google...) vì ứng dụng không giữ token đó |

### A09 - Escrow là bắt buộc hay tùy chọn?

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | Mở đầu 2.6.3: *"Ultimo requires booking-service redundancy and Escrow payment"*; PP-MONEY-U01: *"This optional flow replaces..."*; bằng chứng: *"If escrow is implemented..."*, *"Booking-service redundancy is required at Ultimo"* |
| Đề xuất | Chọn escrow (AGENTS §3b, rationale Ultimo U1). Hệ quả: PP-MONEY-M01, M02 🔁; demo chỉ luồng escrow |
| Rủi ro | Escrow phụ thuộc CP làm Authorize + Capture; nếu CP không làm thì luồng hỏng → theo dõi qua stand-up blocks |

### A10 - BE-M07 (shard) và BE-M08 (Redis cache) ở microservices

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | BE-U01: *"capability modules satisfying BE-M01 through BE-M06"* - không nhắc M07, M08. Nhưng PP-REG-U03, PP-LOGIN-U03/U04, PP-PROFILE-U01/U02, PP-SEARCH-U01 tự đòi shard + Redis; PP SRS §3 nói "FTS trên shard liên quan" |
| Đề xuất | Coi BE-M07, M08 **không bị thay thế** (AGENTS §3b.1, PLAN-M1-02 Q1). Dù câu trả lời ra sao, các ID `PP-*` ở trên vẫn bắt buộc shard tài khoản và shard search |

### A11 - PP-ROOM-M02 nằm sai nhóm

Đề xuất: tính năng là "danh sách booking theo quy trình" nên dữ liệu thuộc service Reservation; màn hình nằm trong PP FE cùng chỗ duyệt booking (ứng viên cho FE component D12). "Archive quy trình" là trạng thái hiển thị riêng, **không** phải hủy booking (PP-MONEY-S01) và **không** phải archive phòng (PP-ROOM-S04) → cần trường/entity riêng.

### A12 - Kênh tạo booking từ CP

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | PP-BOOK-S01 "service/API"; PP-BOOK-U01 *"through their normal entry points"*; Common §7 *"Ultimate service integration uses Kafka request/response rather than an additional duplicate REST version"*; INT-U01 |
| Phương án | (a) CP gửi Kafka request; failover nhờ các instance Reservation cùng consumer group · (b) CP gọi REST qua API Gateway; failover nhờ discovery + gateway |
| Đề xuất | **(a)** cho CP, đúng INT-U01 và không làm bản REST trùng. PP FE vẫn đi REST qua API Gateway (BE-U05 → U07). Như vậy bằng chứng PP-BOOK-U01 có **hai** cơ chế failover khác nhau cần demo - nêu rõ ở D07, D10 |
| Lưu ý | API contract D8 hiện ghi cả "consumer group" và "REST qua API Gateway" - khớp với đề xuất |
| Trạng thái | ✅ **Đã chốt** - người dùng duyệt phương án (a) ngày 2026-11-24 |
| Lý do không hỏi giảng viên | INT-U01 và Common §7 đã ghi rõ tích hợp PP ↔ CP ở Ultimo dùng Kafka, không làm bản REST trùng; rủi ro hiểu sai thấp, bỏ để tin nhắn gọn |

Thiết kế đã chốt (dùng cho D06, D07, D08, D10, D14):

| Bên gửi tới Reservation Service | Cửa vào | Cơ chế khi instance chính lỗi | Thể hiện ở |
|---|---|---|---|
| PP frontend (lễ tân) | REST qua **API Gateway** | Service Discovery loại instance lỗi, Gateway định tuyến sang instance còn sống (BE-U05 → U07) | D07, D08, D14 |
| CP backend | **Kafka** request topic, response trên topic riêng có correlation ID (INT-U01, U02) | Các instance cùng **consumer group**; Kafka giao lại partition cho instance còn sống, message vẫn nằm trong topic | D06, D08, D10, D14 |

Bằng chứng M2 cho PP-BOOK-U01 phải demo **cả hai** cơ chế khi tắt instance chính.

### A13 - Actor và quyền duyệt booking

| Hạng mục | Nội dung |
|---|---|
| Bằng chứng | 2.1: *"The receptionist uses that account; separate staff accounts are not required."* 2.6: *"only the receptionist, using the provider account, can approve"* |
| Đề xuất | Một tài khoản = một role `PROVIDER`; "lễ tân" là người dùng tài khoản đó. "Chỉ lễ tân duyệt" nghĩa là **chỉ tài khoản provider sở hữu booking** được duyệt; khách/CP không duyệt được. Không thiết kế tài khoản nhân viên theo branch |
| Trả lời | PLAN-M1-02 Q5 (xem §4) |
| Trạng thái | ✅ **Đã chốt** - người dùng duyệt ngày 2026-11-24 |
| Lý do không hỏi giảng viên | Đề bài tự trả lời: 2.1 *"separate staff accounts are not required"* và 2.6 *"using the provider account"* |
| Hệ quả thiết kế | Data model chỉ có `ProviderAccount` (không có bảng nhân viên/role theo branch); kiểm tra quyền duyệt = booking thuộc provider đang đăng nhập; khách và CP chỉ được hủy, không được duyệt |

## 3. Câu hỏi đề xuất gửi giảng viên

Soạn sẵn bằng tiếng Anh để đưa vào email S1-01. Khi có trả lời, ghi thành `CL-NN` theo AGENTS §3d.4 và cập nhật note này + baseline.

| Mã | Điểm | Câu hỏi (EN) |
|---|---|---|
| Q-01 | A04 | PP-PMS-S02 is listed under Ultimo but has an "S" suffix and mentions "premium membership". Should we treat it as an Ultimo requirement where the condition is the provider's active annual PMS subscription (200 USD/year)? |
| Q-02 | A08 | PP-LOGIN-M04 mentions "non-SSO JWE revocation", while section 2.2 says Redis revocation applies to both local and SSO accounts. At Ultimo, should the application-issued JWE after SSO login also be revoked through the dedicated Redis instance? |
| Q-03 | A09 | Section 2.6.3 says Ultimo "requires ... Escrow payment", but PP-MONEY-U01 calls escrow an "optional flow". If we implement escrow, do we only need to demonstrate escrow and not the Medium direct payment and separate payout (PP-MONEY-M01, M02)? |
| Q-04 | A10 | BE-U01 references BE-M01 to BE-M06 only. Are BE-M07 (sharding the Primary Resource) and BE-M08 (Redis caching) still required for a microservices backend? |
| Q-05 | A12 | **Đã bỏ (2026-11-24) - A12 do nhóm chốt, không gửi.** For PP-BOOK-U01, may the Customer Portal send booking requests to the Provider Portal via Kafka request/response (failover through a consumer group), while the Provider Portal frontend uses the API Gateway, or must both go through the API Gateway? |
| Q-06 | A13 | **Đã bỏ (2026-11-24) - A13 do nhóm chốt, không gửi.** Since the receptionist uses the provider's single account, is it acceptable that "only the receptionist can approve" means only the owning provider account can approve, without separate staff roles? |

## 4. Trả lời câu hỏi mở của PLAN-M1-02

Đối chiếu với [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#6. Câu hỏi mở cần chốt trong walkthrough|Overview §6]]:

| # | Câu hỏi | Kết quả từ D01 |
|---|---|---|
| Q1 | BE-M07, BE-M08 còn hiệu lực? | Đề xuất giữ (A10); đưa vào email Q-04. Chốt cuối ở D05 |
| Q2 | PP-ROOM-U02 | Gộp với PP-SEARCH-U02 (A02) - **đề xuất đóng** |
| Q3 | PMS lưu bản sao hay forward | Không giải quyết ở D01; vẫn chốt trong PMS contract (S1-16, S2-11) |
| Q4 | Phân loại + tiện nghi | Hai trục `providerType` / `roomType` (A06) + enum 7 tiện nghi (A05); chờ CP đồng ý |
| Q5 | Actor của PP | Một tài khoản provider, lễ tân dùng chung, không có role nhân viên (A13) - **đã đóng** (người dùng chốt 2026-11-24, không hỏi giảng viên) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index|D01 Index]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 - Requirement Baseline]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|D01 - Traceability Matrix]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi#Các điểm bất thường trong bản gốc|PP SRS - điểm bất thường]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
