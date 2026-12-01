---
id: PLAN-M1-02
design: D01
tags: [planning, milestone-1, design-walkthrough, traceability, requirements, pps]
aliases: [D01 Requirement Baseline, PP Requirement Baseline]
status: Draft
created: 2026-11-24
---
# 📋 D01 - Requirement Baseline: đủ 62 ID `PP-*` và hiệu lực ở cấp Ultimo

> [!abstract] Tóm tắt
> Danh sách **đủ 62 ID `PP-*`** trong `ProviderPortalSRS_v1.0.pdf` (đã đối chiếu với PDF gốc, không chỉ bản dịch), kèm trạng thái hiệu lực khi team nhắm **Ultimo** (AGENTS §3b): **54 ID còn hiệu lực đầy đủ**, **3 ID hiệu lực một phần**, **4 ID bị thay thế** bởi cấp cao hơn, **1 ID gộp** với ID trùng nội dung. Đây là **đề xuất** để team review trong walkthrough D01, chưa phải quyết định đã duyệt. **CL-01** chuyển 4 ID thành **bonus** 🎁 (PP-MONEY-U01, PP-EVENT-U01, PP-EVENT-U02, PP-SEARCH-M01): team vẫn làm cả 4 nên hiệu lực của 62 ID không đổi, chỉ gắn nhãn và thêm §5 (hệ quả nếu bỏ bonus); forum D01, D02 không làm đổi hiệu lực của ID nào.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index|D01 Index]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|Xử lý điểm bất thường SRS]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Căn cứ và cách xác định hiệu lực]] |
| 2 | [[#2. Tổng hợp theo nhóm tính năng]] |
| 3 | [[#3. Baseline chi tiết 62 ID]] |
| 4 | [[#4. Giải thích các ID không còn hiệu lực đầy đủ]] |
| 5 | [[#5. Bonus feature theo CL-01]] |
| 6 | [[#6. Việc cần team chốt]] |

## 1. Căn cứ và cách xác định hiệu lực

### 1.1. Nguồn và thứ tự ưu tiên

Theo AGENTS §3d.2 và §3e.2: câu trả lời giảng viên (`clarifications/`, `forum-qna/`) > PDF gốc > bản dịch `vi/` > giả định của nhóm.

| Nguồn | Trạng thái tại 2026-11-24 | Ảnh hưởng tới baseline |
|---|---|---|
| [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01 Bonus Feature]] | Đang hiệu lực | 4 ID thành bonus 🎁: không làm không bị trừ. Team vẫn làm (AGENTS §3b) → hiệu lực giữ nguyên; xem §5 |
| [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]] | Đang hiệu lực | PP-SEARCH-M01 cho phép dùng Elasticsearch. Nhóm cần giải thích lựa chọn và vai trò của chỉ mục dẫn xuất |
| [[assignment-requirements/forum-qna/discussion-01/03-interpretation\|Forum D01]] | Đang hiệu lực | Không đổi ID nào; ảnh hưởng cách vẽ ERD (D04, D16) |
| [[assignment-requirements/forum-qna/discussion-02/03-interpretation\|Forum D02]] | Đang hiệu lực | Không đổi ID nào; làm rõ PP-PMS-S01/S02 (PP **phải publish phòng lên PMS**), quốc gia = nơi chỗ ở tọa lạc (PP-ROOM-S01) |
| `ProviderPortalSRS_v1.0.pdf` | Nguồn chính thức | Danh sách ID trích trực tiếp từ PDF bằng `pdftotext`, khớp 62/62 với [[assignment-requirements/vi/03-provider-portal-srs-vi\|PP SRS (VI)]] |

### 1.2. Bốn trạng thái hiệu lực

Common Requirements §1 nói rõ: *"Preserve applicable behavior when refining a feature. Where a higher tier replaces an implementation, demonstrate the replacement rather than both versions."* Vì vậy một ID cấp thấp chỉ được bỏ khi bản gốc **ghi rõ** là bị thay thế (AGENTS §3b.1).

| Ký hiệu | Trạng thái | Nghĩa | Phải thể hiện trong thiết kế? |
|---|---|---|---|
| ✅ | Hiệu lực | ID còn nguyên giá trị khi nhắm Ultimo (cộng dồn) | Có, đầy đủ |
| ◐ | Hiệu lực một phần | Một phần của ID bị cấp cao thay thế (thường là **kênh truyền** hoặc **cơ chế thanh toán**), phần còn lại vẫn phải đáp ứng | Có, phần còn hiệu lực; ghi rõ phần bị thay |
| 🔁 | Bị thay thế | Bản gốc ghi rõ cấp cao thay thế cách làm này | Không vẽ/demo; chỉ nêu trong justification là "đã thay bằng ..." |
| 🔀 | Gộp | ID trùng nội dung với ID khác | Trace chung với ID được gộp vào |
| 🎁 | Bonus (nhãn phụ, CL-01) | ID làm thì được cộng điểm, không làm không bị trừ; ghi kèm một trong 4 trạng thái trên | Có - team đã chọn làm; ghi rõ "bonus" trong report |

### 1.3. Quy tắc "kênh truyền" khi nhắm Ultimo tích hợp

Common §7: *"Ultimate service integration uses Kafka request/response rather than an additional duplicate REST version of the same interaction."* Hệ quả cho baseline:

| Tương tác PP ↔ CP | ID nội dung (giữ) | Kênh ở Ultimo | Căn cứ |
|---|---|---|---|
| Search provider/listing | PP-SEARCH-S01 → S03, M01, M02 | Kafka request/response | PP-SEARCH-U02, INT-U01 → U03 |
| Tạo/hủy booking, kết quả | PP-BOOK-S01, PP-MONEY-S01 | Kafka request/response | INT-U01 (SRS không ghi kênh riêng cho booking) |
| Thống kê rating | PP-RATING-S01, M01 | Kafka request/response | PP-RATING-U01 |
| Gợi ý top 2 provider cho sự kiện | Payload của PP-EVENT-S02 | Publish lên Kafka topic do CP tạo | PP-EVENT-U01 |

Nghĩa là các ID Simplex/Medium ở cột thứ hai **vẫn hiệu lực về nội dung** (dữ liệu, bộ lọc, quy tắc), chỉ kênh truyền đổi sang Kafka. Riêng PP-EVENT-S02 và PP-EVENT-M01 chính **là** yêu cầu về kênh nên bị thay thế (xem §4).

## 2. Tổng hợp theo nhóm tính năng

| Nhóm (SRS) | Số ID | ✅ | ◐ | 🔁 | 🔀 | Cấp cao nhất có | Ghi chú |
|---|---|---|---|---|---|---|---|
| 2.1 Đăng ký | 10 | 10 | - | - | - | Ultimo | Cộng dồn: form → validate → SSO + shard |
| 2.2 Đăng nhập | 11 | 10 | - | 1 | - | Ultimo | JWS bị JWE thay; không có PP-LOGIN-U05 |
| 2.3 Hồ sơ | 4 | 4 | - | - | - | Ultimo | |
| 2.4 Phòng | 9 | 8 | - | - | 1 | Medium | Không có Ultimo; PP-ROOM-U02 nằm ở bảng 2.6 |
| 2.5 Tìm kiếm | 7 | 7 | - | - | - | Ultimo | Nội dung S/M giữ, kênh Kafka; PP-SEARCH-M01 🎁 |
| 2.6 Booking | 3 | 3 | - | - | - | Ultimo | PP-BOOK-U01 dự phòng là **bắt buộc** |
| 2.6 Tiền | 5 | 1 | 2 | 2 | - | Ultimo | Escrow thay thanh toán trực tiếp + payout; PP-MONEY-U01 🎁 |
| 2.7 Rating | 4 | 4 | - | - | - | Ultimo | |
| 2.8 Giảm giá | 2 | 2 | - | - | - | Simplex | Không có Medium/Ultimo |
| 2.9 PMS | 2 | 2 | - | - | - | Ultimo | PP-PMS-S02 mang hậu tố S nhưng nằm ở mục Ultimo |
| 2.10 Sự kiện | 5 | 3 | 1 | 1 | - | Ultimo | REST → Socket → Kafka; PP-EVENT-U01, U02 🎁 |
| **Tổng** | **62** | **54** | **3** | **4** | **1** | | |

```mermaid
pie showData
    title Hiệu lực của 62 ID PP-* khi nhắm Ultimo
    "Hiệu lực đầy đủ" : 54
    "Hiệu lực một phần" : 3
    "Bị thay thế" : 4
    "Gộp" : 1
```

## 3. Baseline chi tiết 62 ID

Cột "Tóm tắt" là tóm tắt ngắn để tra cứu; nội dung đầy đủ xem [[assignment-requirements/vi/03-provider-portal-srs-vi\|PP SRS (VI)]] hoặc PDF. Cột "Ghi chú thiết kế" là điểm cần nhớ khi đi D02 → D17.

### 3.1. Đăng ký (2.1)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-REG-S01 | S | Đăng ký với email, phone, country, company name, address, password + confirm; mọi trường bắt buộc | ✅ | Một tài khoản/provider, lễ tân dùng chung; chi tiết cơ sở nằm ở hồ sơ, không ở form |
| PP-REG-S02 | S | Từ chối email trùng trong subsystem | ✅ | Khi shard tài khoản (U03), kiểm tra trùng phải đúng trên **mọi** shard, không chỉ shard đích |
| PP-REG-S03 | S | Gửi email kích hoạt; chỉ cho login mật khẩu sau khi kích hoạt | ✅ | Chỉ áp cho tài khoản cục bộ; cần hệ thống email bên ngoài (D02) |
| PP-REG-S04 | S | Quốc gia cư trú là danh sách chọn, tách khỏi mã phone và quốc gia chỗ ở | ✅ | Tách `countryOfResidence` khỏi country của branch |
| PP-REG-M01 | M | Password ≥ 8 ký tự, 1 số, 1 ký tự đặc biệt, 1 chữ hoa | ✅ | Validate cả FE và BE (bằng chứng yêu cầu bypass FE) |
| PP-REG-M02 | M | Email `local@domain` < 255 ký tự, đúng một `@`, ký tự cho phép, domain có dấu chấm | ✅ | Không áp cho đăng ký SSO (PP-REG-U02) |
| PP-REG-M03 | M | Phone: mã quốc tế hợp lệ + < 13 chữ số; cùng định dạng cho login bằng phone | ✅ | Dùng chung validator cho REG và LOGIN |
| PP-REG-U01 | U | Đăng ký bằng **một** SSO provider (Google, Microsoft hoặc Facebook) | ✅ | Hệ thống ngoài: SSO provider (D02); chọn 1 provider |
| PP-REG-U02 | U | SSO hỏi bổ sung trường bắt buộc còn thiếu; không có quyền mật khẩu cục bộ; không cần validate email | ✅ | Entity tài khoản phải cho `passwordHash` rỗng + cờ loại tài khoản |
| PP-REG-U03 | U | Chọn và giải trình **shard key** cho tài khoản; lưu vào đúng shard; nhất quán với Login | ✅ | Chốt shard key ở D05; ràng buộc với PP-LOGIN-U03/U04, PP-PROFILE-U02 |

### 3.2. Đăng nhập (2.2)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-LOGIN-S01 | S | Login tài khoản đã kích hoạt bằng email **hoặc** phone + password | ✅ | |
| PP-LOGIN-S02 | S | Trả **JWS** đã ký chứa user ID + role | 🔁 | Bị PP-LOGIN-M01 thay (xem §4) |
| PP-LOGIN-M01 | M | Trả **JWE** thay JWS sau login cục bộ | ✅ | Ở Ultimo, JWE là Access Token (PP-LOGIN-U02) |
| PP-LOGIN-M02 | M | Khóa tài khoản sau 5 lần sai trong 60 giây; bộ đếm chung email + phone; ghi thời gian khóa và chính sách khôi phục | ✅ | Bộ đếm theo **account ID**, không theo định danh nhập vào |
| PP-LOGIN-M03 | M | Thu hồi JWE khi logout hoặc hết hạn; từ chối token đã thu hồi | ✅ | |
| PP-LOGIN-M04 | M | **Redis instance riêng** lưu/kiểm tra trạng thái thu hồi JWE non-SSO | ✅ | Xem bất thường A08 ở note 02 về phạm vi SSO |
| PP-LOGIN-U01 | U | SSO thành công → backend phát **JWE của ứng dụng** chứa danh tính từ provider + user ID + role | ✅ | |
| PP-LOGIN-U02 | U | Access Token ngắn hạn (JWE) + Refresh Token dài hạn cho cả cục bộ và SSO | ✅ | Entity/kho lưu Refresh Token (D04, D05) |
| PP-LOGIN-U03 | U | Định tuyến login email/phone tới **đúng shard**, không broadcast | ✅ | Login bằng phone cũng phải định tuyến được, kể cả cache miss |
| PP-LOGIN-U04 | U | Redis map email → shard ID; ánh xạ **không phải** xác thực | ✅ | Cần cách định tuyến khi cache miss (bằng chứng ghi rõ) |
| PP-LOGIN-U06 | U | Circuit breaker cho đích Login; trạng thái "tạm thời không khả dụng" có kiểm soát; phân biệt sai mật khẩu với service lỗi | ✅ | Trùng mục tiêu BE-U08; không có PP-LOGIN-U05 |

### 3.3. Hồ sơ (2.3)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-PROFILE-S01 | S | Xem/sửa thông tin tài khoản/liên hệ được phép, gồm quốc gia cư trú | ✅ | Hồ sơ công khai có 4 loại provider: Resort, Hotel, Motel/Hostel, Homestay |
| PP-PROFILE-M01 | M | Upload logo, tự resize + nén về kích thước chuẩn | ✅ | Cần kho lưu ảnh (D05) |
| PP-PROFILE-U01 | U | Lưu ngay thay đổi vào **shard phù hợp** | ✅ | |
| PP-PROFILE-U02 | U | Đổi shard key thực tế → **di chuyển toàn bộ bản ghi tài khoản**; login và hồ sơ vẫn tìm đúng | ✅ | Ảnh hưởng ranh giới service Identity vs Profile (xem note 03 §4) |

### 3.4. Phòng (2.4) và PP-ROOM-U02

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-ROOM-S01 | S | Nhiều branch; city + country của branch **thuộc tiểu vùng** của squad | ✅ | Danh sách city của squad chốt với CP (S1-14); ≥ 2 quốc gia (Forum D02 §1a). Đề xuất S1-02: **VN + TH**, city = đơn vị cấp 1 ([[design-rationales/geography-design-rationales/01-country-selection-rationale\|Geo Rationale G1-G8]]) |
| PP-ROOM-S02 | S | Listing phòng cho một branch; mỗi listing = một loại phòng + số lượng | ✅ | |
| PP-ROOM-S03 | S | Liệt kê, xem, sửa phòng và tình trạng trống | ✅ | |
| PP-ROOM-S04 | S | Xóa = chuyển bản ghi sang **bảng archive riêng**; giữ ID và tham chiếu; loại khỏi truy vấn active | ✅ | Entity archive riêng là yêu cầu data model, không phải cờ `deleted` |
| PP-ROOM-S05 | S | Nhiều ảnh mỗi phòng | ✅ | Kho lưu ảnh dùng chung với PP-PROFILE-M01 |
| PP-ROOM-S06 | S | 4 tiện nghi: Free Wifi, Kitchen, Washing Machine, Pets Allowed; giữ loại provider | ✅ | Danh mục tiện nghi lệch với search (bất thường A05) |
| PP-ROOM-M01 | M | Gán/bỏ tiện nghi theo **phân loại cố định của domain**, không tag tự do | ✅ | Enum/bảng tra cố định |
| PP-ROOM-M02 | M | Danh sách booking liên quan, **pending mới nhất lên đầu**; archive quy trình khác hủy booking và khác xóa phòng | ✅ | Thuộc dữ liệu Reservation dù nằm trong mục 2.4 |
| PP-ROOM-U02 | U | Kafka request từ CP → trả provider/listing trên kênh response gắn với request | 🔀 | Gộp vào PP-SEARCH-U02 (bất thường A02) |

### 3.5. Tìm kiếm (2.5)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-SEARCH-S01 | S | Provider có tên chứa từ khóa (không phân biệt hoa thường) + phòng theo city và loại provider; lọc dịch vụ ≥ 4 giá trị | ✅ | PP là bên search **authoritative** |
| PP-SEARCH-S02 | S | Trả tóm tắt + chi tiết provider cho **hai client** ([[assignment-requirements/clarifications/04-2026-11-30-room-search-requirement\|CL-04]]): CP (số lượng, icon, dịch vụ, loại phòng) và Accommodation Provider (thêm rating, bình luận); không lộ dữ liệu riêng tư | ✅ | Rating lấy từ CP (snapshot, API contract D3). Provider tìm qua `/search/**`; bình luận hỏi CP qua Rating khi mở một provider (Tran Dinh Hai sửa 2026-12-01) |
| PP-SEARCH-S03 | S | Listing phòng trống của một provider: tên, số lượng trống, giá/đêm, ảnh | ✅ | |
| PP-SEARCH-M01 | M | **FTS đa trường** + bộ lọc theo ngữ nghĩa **OR** | ✅ 🎁 | Ví dụ "Single Bed Free WiFi Homestay"; **bonus** (CL-01). Elasticsearch được phép theo [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]] |
| PP-SEARCH-M02 | M | Lazy load provider phù hợp | ✅ | Phân trang keyset (API contract) |
| PP-SEARCH-U01 | U | Chỉ truy vấn shard liên quan tới tiêu chí tìm kiếm | ✅ | "rating information" trong bản gốc (bất thường A03) |
| PP-SEARCH-U02 | U | CP gửi Kafka request → PP trả trên **kênh response khác**, có correlation | ✅ | Hỗ trợ CP là monolith hay microservices |

### 3.6. Reservation, booking và tiền (2.6)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-BOOK-S01 | S | Service tạo booking cho CP; lưu reservation authoritative; nhận thông tin khách + thành viên; cung cấp thời gian booking cho điều kiện review | ✅ | Kênh với CP là Kafka (§1.3); Reservation là **Primary Resource** của PP |
| PP-BOOK-S02 | S | Giữ phòng chờ lễ tân duyệt, **không tự hết hạn**; số phòng ≤ người lớn + trẻ em; phối hợp hủy với CP | ✅ | |
| PP-BOOK-U01 | U | ≥ 1 instance **dự phòng** của booking service; tự chuyển request từ **cả PP frontend và CP** qua điểm vào bình thường | ✅ | **Bắt buộc** ở Ultimo; vẽ multi-instance (MI-1 → MI-9) |
| PP-MONEY-S01 | S | Hoàn tất/hủy order **mô phỏng** của CP; duyệt chỉ cho lễ tân; khách/lễ tân hủy; báo CP khi đặt/hủy; trả kết quả cho email xác nhận | ◐ | Phần "order mô phỏng" bị escrow thay; phần duyệt/hủy/báo CP **giữ** (§4) |
| PP-MONEY-M01 | M | Thanh toán **trực tiếp** khách → provider qua sandbox; CP gửi order sau khi trả tiền | 🔁 | Bị PP-MONEY-U01 thay (§4) |
| PP-MONEY-M02 | M | Hủy booking đã trả → provider phát **payout riêng** cho khách, không dùng refund API | 🔁 | Bị PP-MONEY-U01 thay (§4) |
| PP-MONEY-M03 | M | Báo kết quả xác nhận/hủy và trạng thái hoàn tiền (pending/failed/succeeded), lý do lỗi, giữ tham chiếu | ◐ | Giữ cách báo kết quả, áp cho **refund của escrow** (§4) |
| PP-MONEY-U01 | U | **Escrow** 5 thao tác: Authorize, Capture, Release/Transfer, Payout, Refund; giữ tiền tới khi lễ tân duyệt; PP khởi tạo trả lại khi hủy | ✅ 🎁 | **Bonus** (CL-01, làm rõ A09); team chọn làm theo AGENTS §3b.1; cần CP làm CP-MONEY-U04 (cũng là bonus) |

### 3.7. Rating (2.7)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-RATING-S01 | S | Hiển thị thống kê Overall + bình luận do CP tính; PP **không** tự tính | ✅ | Kênh Kafka theo PP-RATING-U01 |
| PP-RATING-M01 | M | Thống kê Service, Friendliness, Room + số lượng/phần trăm lựa chọn soạn sẵn | ✅ | Kênh Kafka theo PP-RATING-U01 |
| PP-RATING-U01 | U | PP gửi **Kafka request on-demand** tới CP, nhận response trên kênh khác | ✅ | PP là bên **khởi tạo** request |
| PP-RATING-U02 | U | Hiển thị kết quả; **gửi lại** request thất bại; không cần push thời gian thực | ✅ | Trùng INT-U03 |

### 3.8. Giảm giá (2.8)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-DISCOUNT-S01 | S | Lễ tân định nghĩa **nhiều gói** giảm giá, chọn chính sách cho từng listing; áp cho khách **Premium**; hiệu lực tới khi hủy chương trình | ✅ | Cấp cao nhất có (Simplex) |
| PP-DISCOUNT-S02 | S | Lấy membership/order từ CP; cung cấp chính sách phòng cho booking; **ghi lại cách tính, thời điểm xét, ảnh hưởng khi đổi/hủy** | ✅ | Booking phải lưu **snapshot** chính sách đã áp (D04) |

### 3.9. PMS (2.9)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-PMS-S01 | S | Gói PMS **200 USD/năm** qua thanh toán bên thứ ba; lưu và hiển thị trạng thái + thời hạn trên trang hồ sơ | ✅ | Khác gói Premium của khách |
| PP-PMS-S02 | U* | Chỉ cho thao tác liên nền tảng khi gói còn hiệu lực | ✅ | Hậu tố S nhưng ở mục Ultimo (bất thường A04); Forum D02: PP **publish phòng** lên PMS |

### 3.10. Sự kiện (2.10)

| ID | Cấp | Tóm tắt | Hiệu lực | Ghi chú thiết kế |
|---|---|---|---|---|
| PP-EVENT-S01 | S | Dùng thông tin sự kiện/city đã thống nhất; PP **không** quản trị sự kiện hay favorite | ✅ | Ranh giới ownership với CP |
| PP-EVENT-S02 | S | Trả CP qua **REST** top 2 provider của city; mỗi provider có giá/đêm, URL logo, loại, tên, rating overall, tên provider | ◐ | Kênh REST bị thay; **bộ trường payload giữ** cho message Kafka (§4) |
| PP-EVENT-M01 | M | Trả top 2 qua **socket** thời gian thực | 🔁 | Bị PP-EVENT-U01 thay (§4) |
| PP-EVENT-U01 | U | **Publish** lên Kafka topic do CP tạo: thông tin sự kiện, địa điểm, top 2 provider | ✅ 🎁 | PP là producer, CP sở hữu topic; **bonus** (CL-01) |
| PP-EVENT-U02 | U | Thông báo ngay khi sự kiện đang diễn ra hoặc favorite trong 2 tháng trước; favorite sớm hơn thì báo ở mốc 2 tháng | ✅ 🎁 | Cần scheduler lưu due time (API contract D9); **bonus** (CL-01), cần CP làm CP-EVENT-U03 |

## 4. Giải thích các ID không còn hiệu lực đầy đủ

| ID | Hiệu lực | Bị thay bởi | Câu trong bản gốc | Phần **còn** phải làm | Cách nói trong report/phỏng vấn |
|---|---|---|---|---|---|
| PP-LOGIN-S02 | 🔁 | PP-LOGIN-M01 | *"JWE replaces JWS at Medium."* | Không còn (nội dung danh tính user ID + role chuyển vào JWE) | "Token dùng JWE (M01/U02); JWS của Simplex đã được thay thế" |
| PP-MONEY-S01 | ◐ | PP-MONEY-U01 (phần thanh toán) | Payment tiers là chuỗi thay thế mô phỏng → trực tiếp → escrow (Common §1, AGENTS §3b.1) | Duyệt **chỉ lễ tân**; khách và lễ tân đều hủy được; **báo CP** khi đặt/hủy; trả kết quả cho email xác nhận của CP | Escrow thay order mô phỏng; quy trình duyệt/hủy/thông báo giữ nguyên |
| PP-MONEY-M01 | 🔁 | PP-MONEY-U01 | *"This optional flow replaces Medium direct payments and separate return payouts for bookings using escrow."* | Không còn (nguyên tắc "duyệt không thu tiền lần hai" vẫn có trong U01) | Escrow thay thanh toán trực tiếp |
| PP-MONEY-M02 | 🔁 | PP-MONEY-U01 | Như trên | Không còn; khi hủy dùng **Refund** của escrow | Escrow Refund thay payout riêng của provider |
| PP-MONEY-M03 | ◐ | PP-MONEY-U01 (phần payout) | U01: *"PP initiates the return of the held payment to the customer and reports the actual outcome"* | Báo CP kết quả thực; **phân biệt** booking đã hủy với khoản trả lại pending/failed/succeeded; báo lý do lỗi của payment provider; giữ tham chiếu thanh toán gốc và khoản trả lại | Áp cách hiểu chặt hơn (AGENTS §3b.4): giữ đủ trạng thái kết quả cho refund của escrow |
| PP-EVENT-S02 | ◐ | PP-EVENT-U01 (phần kênh) | Bảng kênh REST → Socket → Kafka; Common §7 không làm bản REST trùng | Bộ trường mỗi provider: **giá/đêm, URL logo, loại, tên, rating overall, tên provider** - dùng làm payload của message Kafka | U01 chỉ nói "two top-rated providers" nên lấy trường từ S02 cho đủ |
| PP-EVENT-M01 | 🔁 | PP-EVENT-U01 | Như trên | Không còn | Kafka thay socket |
| PP-ROOM-U02 | 🔀 | Gộp với PP-SEARCH-U02 | Nội dung gần như trùng từng chữ | Trace chung với PP-SEARCH-U02 | "PP-ROOM-U02 và PP-SEARCH-U02 dùng chung kênh Kafka search request/response" |

## 5. Bonus feature theo CL-01

Theo [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]], 4 ID dưới đây là bonus. Team **làm cả 4** (AGENTS §3b) nên bảng §3 giữ nguyên hiệu lực. Bảng này ghi **hệ quả nếu sau này bỏ** một bonus - bỏ là hạ cấp, phải hỏi người dùng và ghi rationale (AGENTS §3b.3).

| ID bonus | Phụ thuộc CP | Nếu bỏ: ID quay lại ✅ đầy đủ | Nếu bỏ: thiết kế phải thêm | Nếu CP không làm phần bonus của CP |
|---|---|---|---|---|
| PP-MONEY-U01 | CP-MONEY-U04 (CP authorize + capture) | PP-MONEY-M01, M02, M03 (M01 khi đó thay phần order mô phỏng của S01) | Thanh toán trực tiếp khách → provider, payout riêng khi hủy (`payment_mode = DIRECT`, `operation_type` thêm payout) | Mock CP gửi `payment.status = CAPTURED_HELD` để demo escrow, hoặc người dùng quyết định bỏ bonus |
| PP-EVENT-U01 | CP-EVENT-U03 (CP tạo topic) | PP-EVENT-M01 (socket), PP-EVENT-S02 đầy đủ | Kênh socket thời gian thực trả top 2 provider | Mock consumer của CP đọc `rs.event.notification` (Forum D02: được dùng mock khi partner trễ) |
| PP-EVENT-U02 | CP-EVENT-U03 (CP gửi favorite) | - (không có ID cấp dưới tương ứng) | Bỏ scheduler `event_favorite_schedule` | Mock producer `rs.event.favorite` |
| PP-SEARCH-M01 | CP-SEARCH-M01 (CP dùng FTS của PP) | PP-SEARCH-S01 vẫn bắt buộc (tên chứa từ khóa, không phân biệt hoa thường) | Bỏ `search_vector`; dùng `ILIKE` / trigram | PP vẫn trả kết quả FTS qua cùng kênh Kafka; CP chỉ cần gửi từ khóa |

## 6. Việc cần team chốt

| # | Việc | Hướng đề xuất | Chốt ở |
|---|---|---|---|
| 1 | Duyệt 4 trạng thái hiệu lực ở §3, đặc biệt ◐ của PP-MONEY-S01, M03 và PP-EVENT-S02 | Giữ như đề xuất (cách hiểu chặt hơn) | Walkthrough D01 |
| 2 | Xác nhận chọn escrow dù bản gốc gọi là "optional" (CL-01: escrow là bonus) | Chọn escrow; nếu không làm escrow thì PP-MONEY-M01 → M03 quay lại ✅ đầy đủ (§5) | Walkthrough D01; ghi vào HO-M1-02 |
| 5 | Hỏi CP có làm CP-MONEY-U04, CP-EVENT-U03, CP-SEARCH-M01 (bonus) không | Ghi vào API contract; chưa có cam kết thì chuẩn bị mock (§5) | S1-14, S1-15 |
| 3 | API contract v0.2.0 còn trường của luồng Medium (`payment.payoutReceiver`) | Giữ như field tùy chọn hoặc ghi chú "không dùng khi escrow" - đối chiếu với CP | S1-15 / HO-M1-01 |
| 4 | Đưa các điểm bất thường vào email hỏi giảng viên | Xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling\|note 02 §3]] | S1-01, S1-11 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index|D01 Index]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|D01 - Xử lý điểm bất thường SRS]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|D01 - Traceability Matrix]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 Bonus Feature Announcement]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
