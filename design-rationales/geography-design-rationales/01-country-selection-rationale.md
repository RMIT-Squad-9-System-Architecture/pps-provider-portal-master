---
tags: [design-rationale, geography, country-selection, sharding, milestone-1, pps]
aliases: [Country Selection Rationale, Rationale chọn quốc gia, S1-02 Rationale]
status: proposed
created: 2026-11-24
updated: 2026-11-25
---
# 🌏 Chọn sub-region và quốc gia - Design Rationale

> [!abstract] Tóm tắt
> Đề xuất squad phục vụ sub-region **Đông Nam Á** (UN M49 - 035) với hai quốc gia **Việt Nam (VN)** và **Thái Lan (TH)**. Hai nước cùng là nhà nước đơn nhất, cấp 1 là tỉnh với thủ đô ngang cấp tỉnh, cùng múi giờ UTC+7, nên PP dùng **một** mô hình city/địa chỉ và **một** quy tắc shard theo quốc gia; khác biệt duy nhất (VN 2 cấp, TH 3 cấp) đóng gói trong Strategy theo quốc gia. Phương án 3 nước (thêm Campuchia) đã được cân nhắc; người dùng chốt giữ **2 nước** (2026-11-24). Trạng thái: **đề xuất - chưa được team PP và CP duyệt**.

**Điều hướng:** [[design-rationales/geography-design-rationales/00-index|🏠 Geography Rationales]] · ← Prev [[design-rationales/geography-design-rationales/02-southeast-asia-administrative-division-research|Research]] · Next → [[design-rationales/geography-design-rationales/03-administrative-division-model|Model]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định đề xuất]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Tác động tới quality attributes]] |
| 5 | [[#5. Tác động tới thiết kế hiện có]] |
| 6 | [[#6. Trạng thái và việc còn mở]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Ticket | S1-02 ([#6](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/issues/6)) - Choose >= 2 countries in one sub-region with similar administrative divisions. Owner theo plan: Tran Nhat Minh, reviewer Tran Dinh Hai ([[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog\|Sprint 1 Backlog]]) |
| Nguồn gốc | Action #1 của [[meeting-minutes/sprint-1-22-11-2026/01-2026-11-22-sprint-planning\|Sprint 1 Planning]]: "Check xem chọn nước nào có phân chia hành chính tương đồng nhau" |
| Requirement | Common Req. §1 (≥ 2 quốc gia, một sub-region); PP-ROOM-S01 (city và country của branch thuộc sub-region); PP-SEARCH-S01, PP-SEARCH-U01 (search theo city, chỉ shard liên quan); PP-REG-U03, PP-PROFILE-U02 (shard tài khoản); PP-EVENT-* (top 2 provider theo city sự kiện) |
| Forum / thông báo | Forum D02 §1a: quốc gia = nơi chỗ ở tọa lạc; sub-region để giới hạn phạm vi. Canvas 19/11/2026: giảng viên không giao quốc gia, squad tự chọn hai nước |
| Clarifications | Chưa có `CL-NN` liên quan |
| Hiện trạng | Contract v0.2.0 đã chốt `cityCode` `^[A-Z]{2}-[A-Z]{3}$` có tiền tố ISO alpha-2, `CityRef.timeZone`, giá bằng USD, ví dụ `VN-SGN`; D03 đề xuất shard Catalogue/Search/Booking theo country của branch và Account theo `countryOfResidence` |
| Ý định người dùng | (1) "Chọn vùng Đông Nam Á và các nước có đơn vị hành chính tương tự nhau để tiện trong design patterns"; (2) thử phương án 3 nước; (3) "thế về 2 nước đi" - chốt giữ 2 nước (cùng ngày 2026-11-24) |

## 2. Quyết định đề xuất

| # | Quyết định | Lý do | Requirement |
|---|---|---|---|
| G1 | Sub-region = **South-eastern Asia** theo định nghĩa UN M49 (mã 035) | Phạm vi có định nghĩa chính thức để trình bày; 4 nước lục địa cùng UTC+7 | Common Req. §1, Forum D02 §1a |
| G2 | Hai quốc gia: **VN** và **TH** | Điểm cao nhất (28/30) trong [[design-rationales/geography-design-rationales/02-southeast-asia-administrative-division-research#5. Chấm điểm các cặp ứng viên\|bảng chấm]]: cùng cấu trúc, cùng múi giờ, thị trường lưu trú lớn, dữ liệu ổn định | Common Req. §1, PP-ROOM-S01 |
| G3 | `cityCode` = một **đơn vị hành chính cấp 1** (tỉnh / thành phố trực thuộc TW của VN; changwat / Bangkok của TH), đặt tên theo điểm đến du lịch | Mỗi city có ranh giới pháp lý rõ; VN đã bỏ cấp huyện nên "thành phố Nha Trang, Đà Lạt" không còn là đơn vị hành chính → dùng cấp tỉnh là cách duy nhất ổn định ở cả hai nước | PP-ROOM-S01, PP-SEARCH-S01 |
| G4 | Phần `XXX` của `cityCode` lấy **mã IATA của sân bay/thành phố chính** khi có (`VN-SGN`, `TH-BKK`), nếu không có thì team tự đặt và ghi rõ | Dễ nhận biết, khớp ví dụ `VN-SGN` đã có trong contract | Contract R-04 |
| G5 | Danh sách city khởi đầu: 6 city mỗi nước ([[design-rationales/geography-design-rationales/03-administrative-division-model#3. Danh sách city đề xuất\|note 03 §3]]) | Đủ để demo search, top 2 provider theo city, sự kiện khu vực (gồm Phú Thọ của ví dụ SRS) | PP-SEARCH-S01, PP-EVENT-S02, CP-EVENT-M02 |
| G6 | Địa chỉ branch lưu **cấp 1 chung** (`cityCode`) + **cấp dưới theo quốc gia**; kiểm tra bằng `CountryAddressPolicy` (Strategy) lấy từ `CountryPolicyRegistry` | VN 2 cấp, TH 3 cấp là khác biệt duy nhất → đóng gói một chỗ, thêm nước mới = thêm một policy (Open/Closed) | PP-ROOM-S01, FE/BE validate |
| G7 | Shard dữ liệu primary resource theo country của branch: **2 shard** `vn`, `th` | Giữ đúng contract D2; số shard cố định bằng số quốc gia → fan-out tối đa 2 (với CP, search luôn có `cityCode` nên chỉ 1 shard; fan-out chỉ còn khi tra theo `providerId` - D05 §4.2) | PP-SEARCH-U01, BE-M07 |
| G8 | Shard tài khoản theo `countryOfResidence` qua **bảng ánh xạ cố định** `country_shard_map`: VN → `vn`, TH → `th`, các nước khác ánh xạ cố định vào một trong hai shard | Quốc gia cư trú là danh sách chọn mọi nước (PP-REG-S04), không giới hạn ở VN/TH; cần quy tắc rõ cho nước ngoài sub-region. Thống nhất với CP (CP decision B8) | PP-REG-U03, PP-PROFILE-U02, PP-LOGIN-U03 |

## 3. Lựa chọn thay thế đã cân nhắc

| Phương án | Lý do không chọn |
|---|---|
| VN + TH + Campuchia (3 nước) | Đã soạn đầy đủ rồi bỏ theo quyết định người dùng (2026-11-24). Lợi ích: search có city đọc 1/3 shard, Strategy có ví dụ 1/2/3 cấp. Nhưng rubric không chấm số quốc gia, requirement và giảng viên chỉ đòi 2, trong khi M2 phải thêm 1 shard DB mỗi service có shard, dữ liệu seed và font Khmer. Phân tích KH vs Lào giữ ở [[design-rationales/geography-design-rationales/02-southeast-asia-administrative-division-research#6. Nước thứ ba (đã cân nhắc, không chọn)\|Research §6]] để thêm sau nếu cần |
| VN + Malaysia (ví dụ của giảng viên) | Malaysia là liên bang, 13 bang + 3 lãnh thổ liên bang, Sabah/Sarawak có cấp division riêng; UTC+8 lệch VN 1 giờ → cần hai nhánh xử lý địa chỉ và ngày. Giảng viên chỉ dùng làm ví dụ, không bắt buộc |
| VN + Campuchia | Cấu trúc rất giống, nhưng nguồn cung lưu trú nhỏ hơn TH nhiều (6,7 triệu so với 35,5 triệu lượt khách quốc tế 2024). **Giữ làm phương án dự phòng** nếu squad đối tác PMS đã chọn Thái Lan |
| VN + Indonesia / Philippines | 4 cấp, nhiều múi giờ (ID), thành phố độc lập không thuộc tỉnh (PH) → city không map 1-1 với cấp 1 |
| City = đơn vị cấp 2 (huyện / thành phố thuộc tỉnh) | VN đã bỏ cấp huyện từ 01/07/2025 → không có đơn vị cấp 2 tương ứng với TH |
| Dùng mã ISO 3166-2 làm `cityCode` (`VN-xx`, `TH-xx`) | Contract đã chốt 3 chữ cái sau dấu gạch; danh mục cấp tỉnh VN vừa đổi năm 2025 nên mã cũ không còn khớp |

## 4. Tác động tới quality attributes

| Thuộc tính | Tác động |
|---|---|
| Maintainability | Tăng: một mô hình địa lý, khác biệt quốc gia nằm trong một Strategy; thêm nước = thêm policy + dòng dữ liệu, không sửa service |
| Scalability | Shard theo country chia tải theo nước; hạn chế: chỉ 2 shard, nếu một nước chiếm đa số listing thì vẫn có hot shard (đã ghi ở Rationale D02/D03) |
| Performance | Search có `cityCode` chỉ đọc 1 shard; tra theo `providerId` fan-out tối đa 2 shard song song |
| Usability | Tên city theo điểm đến quen thuộc (Phuket, Đà Lạt qua Lâm Đồng); cần hiển thị tên điểm đến kèm tên tỉnh vì một số điểm đến chỉ còn là phường/xã ở VN |
| Reliability | Cùng UTC+7, không giờ mùa hè → mốc 60 ngày của Event Scheduler và cutoff ngày không có trường hợp lệch giờ |
| Security | Không đổi |

## 5. Tác động tới thiết kế hiện có

| Tài liệu | Cần làm |
|---|---|
| API contract (`01-shared-types.md`, EXP-PP-01) | Seed danh sách `CityRef` theo note 03 §3; thêm ví dụ `TH-BKK` cạnh `VN-SGN`. Thay đổi contract phải qua PR và CP review (TW-M02) |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index\|PLAN-M1-02]] D04 | `BranchAddress` có `countryCode`, `cityCode`, `subdivisionName`, `subdivisionLevel2Name`, `addressLine`, `postalCode`; bảng tham chiếu `Country`, `City` |
| PLAN-M1-02 D05 | Shard `vn`, `th`; bảng `country_shard_map` cho account (G8) |
| PLAN-M1-02 D03 R11 | Ghi rõ 2 shard là `vn`, `th` |
| Rationale D02/D03 SD5 | Bổ sung quy tắc ánh xạ nước ngoài sub-region (G8) |
| S1-25 Branding (#72) | Font phải hỗ trợ tiếng Việt và tiếng Thái (tên provider, branch, phòng có thể là chữ Thái: [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]] Q3) |

## 6. Trạng thái và việc còn mở

| Hạng mục | Trạng thái |
|---|---|
| Phê duyệt | ⚪ Đề xuất; người dùng đã chốt số nước = 2, chờ team PP duyệt |
| DoD S1-02 | ✅ Bảng so sánh ≥ 2 phương án · ✅ Rationale trong `design-rationales/` · ✅ Báo team CP để dùng chung danh sách city (S1-14) - CP duyệt 12 mã 2026-11-24 |
| Mở 1 | Hỏi squad đối tác PMS sub-region của họ trước khi chốt (R6, CP K27) |
| Mở 2 | ✅ Đóng 2026-11-24: CP duyệt đủ 12 city (G5, CP C5); `country_shard_map` không cần dùng chung - mỗi portal shard tài khoản của mình (G8, CP C8) |
| Mở 3 | Tải thủ công văn bản Nghị quyết 202/2025/QH15 vào `references/` nếu cần đính kèm report |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/02-southeast-asia-administrative-division-research|SEA Administrative Division Research]]
- [[design-rationales/geography-design-rationales/03-administrative-division-model|Administrative Division Model]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|Rationale D02/D03]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 - Cách hiểu]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|Sprint 1 Backlog]]
