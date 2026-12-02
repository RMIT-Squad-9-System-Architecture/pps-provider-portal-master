---
id: PLAN-M1-02
design: D01
tags: [planning, milestone-1, design-walkthrough, traceability, matrix, pps]
aliases: [D01 Traceability Matrix, PP Traceability Matrix]
status: Draft
created: 2026-11-24
---
# 🧮 D01 - Traceability Matrix: ID → service → entity → sơ đồ

> [!abstract] Tóm tắt
> Khung ma trận trace cho **58 ID `PP-*` cần thể hiện** (54 ✅ + 3 ◐ + 1 🔀 trace chung; 4 🔁 chỉ nêu trong justification) và các ID kiến trúc/tích hợp liên quan. Cột service và entity là **ứng viên** lấy từ cụm service của PLAN-M1-01 - chưa phải quyết định: D03 chốt service, D04 chốt entity, sau mỗi design phải quay lại cập nhật ma trận này (bước 6 của quy trình walkthrough). §5 liệt kê 10 lỗ hổng độ phủ (G01 → G10) cần xử lý ở các design sau hoặc thêm task Sprint 2.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index|D01 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|Xử lý điểm bất thường SRS]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Cách đọc và cập nhật ma trận]] |
| 2 | [[#2. Service và entity ứng viên]] |
| 3 | [[#3. Ma trận ID PP-*]] |
| 4 | [[#4. ID kiến trúc và tích hợp]] |
| 5 | [[#5. Lỗ hổng độ phủ và việc đề xuất]] |
| 6 | [[#6. Ma trận ngược: sơ đồ → ID]] |

## 1. Cách đọc và cập nhật ma trận

| Cột | Nghĩa | Ai chốt |
|---|---|---|
| ID | ID trong baseline ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline\|note 01]]) | D01 |
| Service | Microservice **ứng viên** sở hữu hành vi (viết tắt ở §2.1) | D03 |
| Entity / kho | Entity hoặc kho dữ liệu **ứng viên** hỗ trợ ID (M1-P01) | D04, D05 |
| Kênh | REST qua Gateway, Kafka (topic chốt ở D06), Redis | D06, D07 |
| Sơ đồ | Design phải thể hiện ID: D02 context, D04 data model, D08 BE container, D09 FE container, D10/D11 BE component, D12/D13 FE component, D14 flow | Mỗi design |
| Phủ | ⚪ Mới đề xuất · 🟡 Đã có trong bản nháp design · 🟢 Đã có trong bản chính thức `technical-documents/` · ⚠ Có lỗ hổng (xem §5) | Cập nhật sau mỗi design |

Quy tắc cập nhật:

1. Mỗi design chốt xong (bước 6 trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#5. Quy trình walkthrough một design|Overview §5]]) → sửa cột tương ứng và đổi "Phủ".
2. Không xóa dòng; ID đổi hiệu lực (ví dụ có `CL-NN`) thì sửa ở note 01 trước, rồi ở đây.
3. Trước khi freeze sơ đồ (01/12/2026), mọi dòng phải 🟢 hoặc có ghi chú lý do (S2-14 Traceability cuối).

## 2. Service và entity ứng viên

### 2.1. Service ứng viên (từ PLAN-M1-01, chờ D03)

| Viết tắt | Service ứng viên | Cụm | Năng lực | Nguồn |
|---|---|---|---|---|
| IAM | Identity/Auth Service | A | Đăng ký, kích hoạt, login, token, SSO, khóa tài khoản | [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog\|PLAN-M1-01 Sprint 1]] |
| PRF | Provider Profile Service | A | Hồ sơ công khai, logo, hiển thị trạng thái PMS | như trên |
| CAT | Room Catalogue Service | B | Branch, listing, ảnh, tiện nghi, archive phòng, gói giảm giá | như trên |
| SRH | Search Service | B | FTS, lọc, lazy load, trả kết quả cho CP qua Kafka | như trên |
| PMS | PMS Integration Service | B | Gói PMS, publish phòng lên PMS, kiểm tra quyền lợi | như trên |
| RES | Reservation Service (+ instance dự phòng) | C | Reservation (Primary Resource), duyệt/hủy, danh sách quy trình | như trên |
| PAY | Payment/Escrow Service | C | Escrow 5 thao tác, thanh toán gói PMS | như trên |
| RAT | Rating Stats (service hoặc module) | C | Kafka request thống kê tới CP, resend, cache kết quả | như trên |
| EVT | Event Notification Service | C | Lịch thông báo, publish lên topic của CP | như trên |
| Hạ tầng | API Gateway (GW), Discovery Service (DSC), Kafka, Redis revocation, Redis routing/cache | - | BE-U02 → U08 | Common §5.3 |

### 2.2. Entity / kho ứng viên (chờ D04, D05)

| Service | Entity / kho ứng viên | Ghi chú |
|---|---|---|
| IAM | `ProviderAccount` (email, phone, phoneCountryCode, countryOfResidence, companyName, address, passwordHash nullable, accountType LOCAL/SSO, status, shardKey) · `ActivationToken` · `SsoIdentity` (provider, subject) · `LoginAttempt` / `AccountLock` · `RefreshToken` · `AccountDirectory` (email/phone → shard, bền vững) | Redis: `revoked-jwe` (instance riêng, PP-LOGIN-M04), `email→shard` cache (PP-LOGIN-U04) |
| PRF | `ProviderProfile` (providerCategory, displayName, contact, logoUrl) · `PmsSubscriptionView` (bản đọc trạng thái gói) | Có thể gộp với IAM - xem G03 |
| CAT | `Branch` (`BranchAddress`: countryCode, cityCode, subdivisionName, subdivisionLevel2Name, addressLine, postalCode - [[design-rationales/geography-design-rationales/03-administrative-division-model\|Geo Model]]) · `Country`, `City` (tham chiếu) · `RoomListing` (branchId, name, roomType, quantity, pricePerNight, capacity) · `RoomImage` · `Amenity` (enum cố định) · `RoomAmenity` · `ArchivedRoomListing` (bảng riêng) · `DiscountPackage` · `RoomDiscountPolicy` | Kho ảnh dùng chung với logo (G07) |
| SRH | `ProviderSearchDocument` (FTS: tên provider, providerCategory, city, roomType, tiện nghi) · `RatingSummarySnapshot` | Read model nạp từ CAT qua Kafka; shard theo country (API contract D2) |
| RES | `Reservation` (providerId, branchId, listingId, quantity, adults, children, stayDates, status, cpOrderRef, createdAt) · `ReservationGuest` / `ReservationMember` · `AppliedDiscountSnapshot` · `WorkflowArchive` (cờ/bảng cho PP-ROOM-M02) · `OutboxMessage` | Primary Resource, shard (BE-M07) |
| PAY | `EscrowTransaction` (authorizeRef, captureRef, status HELD/RELEASED/REFUNDING/REFUNDED/FAILED) · `PaymentOperation` (loại thao tác, ref, kết quả, failureReason) · `PmsSubscriptionPayment` | Tham chiếu payment gateway sandbox |
| RAT | `RatingStatsRequest` (correlationId, providerId, status, retryCount) · `RatingStatsResult` | |
| EVT | `EventNotificationSchedule` (favoriteId, eventId, cityCode, dueAt, publishedAt) | Due time bền vững (API contract D9) |
| PMS | `PmsSubscription` (providerId, validFrom, validTo, status) · `SharedRoomPublication` (listingId, sharedFlag, pmsRef, version) | Lưu bản sao hay forward: chờ PMS contract |

## 3. Ma trận ID PP-*

Cột "Phủ" hiện tất cả ⚪ (mới đề xuất) vì chưa có design nào chốt, trừ khi có lỗ hổng ⚠.

### 3.1. Đăng ký, đăng nhập, hồ sơ (cụm A - S1-17)

| ID | Hiệu lực | Service | Entity / kho | Kênh | Sơ đồ | Phủ |
|---|---|---|---|---|---|---|
| PP-REG-S01 | ✅ | IAM | `ProviderAccount` | REST qua GW | D04, D08, D09 | ⚪ |
| PP-REG-S02 | ✅ | IAM | `AccountDirectory` (unique email) | REST qua GW | D04, D05 | ⚠ G08 |
| PP-REG-S03 | ✅ | IAM | `ActivationToken`, `ProviderAccount.status` | REST + Email service ngoài | D02, D04, D08 | 🟡 (G02 đóng 2026-11-24) |
| PP-REG-S04 | ✅ | IAM | `ProviderAccount.countryOfResidence` | REST qua GW | D04, D09 | ⚪ |
| PP-REG-M01 | ✅ | IAM + FE | (quy tắc validate) | REST | D09, D12 | ⚪ |
| PP-REG-M02 | ✅ | IAM + FE | (quy tắc validate) | REST | D09, D12 | ⚪ |
| PP-REG-M03 | ✅ | IAM + FE | `ProviderAccount.phoneCountryCode` | REST | D04, D09 | ⚪ |
| PP-REG-U01 | ✅ | IAM | `SsoIdentity` | REST + SSO provider ngoài | D02, D04, D08 | 🟡 (G02 đóng: Google) |
| PP-REG-U02 | ✅ | IAM | `ProviderAccount.accountType`, `passwordHash` null | REST | D04, D14 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|WT-01: đăng ký SSO]]) | ⚪ |
| PP-REG-U03 | ✅ | IAM | `ProviderAccount.shardKey`, shard tài khoản | - | D04, D05, D08 | ⚠ G09 |
| PP-LOGIN-S01 | ✅ | IAM | `ProviderAccount`, `AccountDirectory` | REST qua GW | D08, D14 ([[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|S2 bước 1–4]]) | ⚪ |
| PP-LOGIN-M01 | ✅ | IAM | (JWE, không lưu) | REST | D07, D08 | ⚪ |
| PP-LOGIN-M02 | ✅ | IAM | `LoginAttempt`, `AccountLock` | REST | D04, D07 | ⚪ |
| PP-LOGIN-M03 | ✅ | IAM + GW | Redis `revoked-jwe` | REST | D07, D08 | ⚪ |
| PP-LOGIN-M04 | ✅ | IAM + GW | Redis instance riêng | Redis | D05, D08 | ⚪ |
| PP-LOGIN-U01 | ✅ | IAM | `SsoIdentity` | REST + SSO ngoài | D02, D08, D14 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|WT-01: Google SSO]]) | 🟡 (G02 đóng: Google) |
| PP-LOGIN-U02 | ✅ | IAM | `RefreshToken` | REST | D04, D07 | ⚪ |
| PP-LOGIN-U03 | ✅ | IAM | `AccountDirectory`, shard tài khoản | - | D05, D14 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|WT-02: login cache miss]]) | ⚠ G09 |
| PP-LOGIN-U04 | ✅ | IAM | Redis `email→shard` | Redis | D05, D08 | ⚪ |
| PP-LOGIN-U06 | ✅ | GW (+ DSC) | - | REST | D07, D08, D14 ([[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|S2 bước 2–3]]) | ⚪ |
| PP-PROFILE-S01 | ✅ | PRF (hoặc IAM) | `ProviderProfile`, `ProviderAccount` | REST qua GW | D04, D09 | ⚠ G03 |
| PP-PROFILE-M01 | ✅ | PRF | `ProviderProfile.logoKey` + bucket R2 `pp-provider-logos` | REST | D05, D08 | G07 có hướng xử lý: Cloudflare R2 (D03 R9, SD11) |
| PP-PROFILE-U01 | ✅ | PRF (hoặc IAM) | shard tài khoản | - | D05 | ⚠ G03 |
| PP-PROFILE-U02 | ✅ | PRF + IAM | shard tài khoản, `AccountDirectory` | Kafka nội bộ nếu tách service | D05, D14 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|WT-03: SM-04]]) | ⚠ G03 |

### 3.2. Phòng, tìm kiếm, giảm giá, PMS (cụm B - S1-18)

| ID | Hiệu lực | Service | Entity / kho | Kênh | Sơ đồ | Phủ |
|---|---|---|---|---|---|---|
| PP-ROOM-S01 | ✅ | CAT | `Branch` (cityCode, countryCode; `CountryPolicyRegistry` từ chối nước ngoài VN/TH) | REST qua GW | D04, D11 | ⚪ |
| PP-ROOM-S02 | ✅ | CAT | `RoomListing` | REST qua GW | D04, D11 | ⚪ |
| PP-ROOM-S03 | ✅ | CAT | `RoomListing` | REST qua GW | D04, D11 | ⚪ |
| PP-ROOM-S04 | ✅ | CAT | `ArchivedRoomListing` | REST + Kafka (báo SRH/PMS gỡ) | D04, D11 | ⚪ |
| PP-ROOM-S05 | ✅ | CAT | `RoomImage` (object key) + bucket R2 `pp-room-images` | REST | D04, D05, D11 | G07 có hướng xử lý: Cloudflare R2 (D03 R9, SD11) |
| PP-ROOM-S06 | ✅ | CAT | `Amenity`, `ProviderProfile.providerCategory` | REST | D04 | ⚪ |
| PP-ROOM-M01 | ✅ | CAT | `RoomAmenity` | REST | D04, D11 | ⚪ |
| PP-ROOM-M02 | ✅ | RES + FE | `Reservation`, `WorkflowArchive` | REST qua GW | D04, D10, D12 | ⚪ |
| PP-ROOM-U02 | 🔀 | SRH | như PP-SEARCH-U02 | Kafka | D06, D11 | ⚪ |
| PP-SEARCH-S01 | ✅ | SRH | `ProviderSearchDocument` | Kafka (CP) | D05, D06, D11 | ⚪ |
| PP-SEARCH-S02 | ✅ | SRH | `ProviderSearchDocument`, `RatingSummarySnapshot` | Kafka (CP); REST `/search/**` (provider, CL-04) | D04, D07, D09, D11 | ⚪ |
| PP-SEARCH-S03 | ✅ | SRH | `RoomListing` (read model) | Kafka (CP) | D11 | ⚪ |
| PP-SEARCH-M01 | ✅ 🎁 | SRH | FTS index (`search_vector TSVECTOR`) | Kafka (CP) | D05, D11 | ⚪ bonus CL-01 · G11 |
| PP-SEARCH-M02 | ✅ | SRH | (keyset cursor) | Kafka (CP) | D06 | ⚪ |
| PP-SEARCH-U01 | ✅ | SRH | shard theo country (`vn`, `th` - S1-02) | - | D05, D14 ([[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw\|S4 bước 1–5, 10]]) | ⚪ |
| PP-SEARCH-U02 | ✅ | SRH | - | Kafka request/response + correlation | D06, D08, D11 | ⚪ |
| PP-DISCOUNT-S01 | ✅ | CAT | `DiscountPackage`, `RoomDiscountPolicy` | REST qua GW | D04, D11 | ⚪ |
| PP-DISCOUNT-S02 | ✅ | CAT + RES | `AppliedDiscountSnapshot` | Kafka (CP gửi membership) | D04, D10 | ⚠ G06 |
| PP-PMS-S01 | ✅ | PMS + PAY + PRF | `PmsSubscription`, `PmsSubscriptionPayment` | REST + Payment sandbox ngoài | D02, D04, D11 | ⚠ G05 |
| PP-PMS-S02 | ✅ | PMS | `SharedRoomPublication`, `PmsSubscription` | Kafka tới PMS | D02, D06, D11 | 🟡 |

### 3.3. Booking, tiền, rating, sự kiện (cụm C - S1-19)

| ID | Hiệu lực | Service | Entity / kho | Kênh | Sơ đồ | Phủ |
|---|---|---|---|---|---|---|
| PP-BOOK-S01 | ✅ | RES | `Reservation`, `ReservationGuest`, `ReservationMember` | Kafka (CP) | D04, D06, D10 | ⚪ |
| PP-BOOK-S02 | ✅ | RES | `Reservation.status`, tồn kho `RoomListing` | Kafka (CP) + Kafka nội bộ tới CAT | D04, D10 | ⚪ |
| PP-BOOK-U01 | ✅ | RES × ≥ 2 | - | Kafka consumer group (CP) + GW/DSC (FE) | D07, D08, D10, D14 ([[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3 bước 1–12]]) | ⚪ |
| PP-MONEY-S01 | ◐ | RES + FE | `Reservation.status`, `OutboxMessage` | Kafka (CP) | D10, D12 | ⚪ |
| PP-MONEY-M03 | ◐ | RES + PAY | `PaymentOperation` (failureReason, refs) | Kafka (CP) | D04, D10 | ⚪ |
| PP-MONEY-U01 | ✅ 🎁 | PAY + RES | `EscrowTransaction`, `PaymentOperation` | Kafka (CP) + Payment sandbox ngoài | D02, D04, D10, D14 ([[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw\|S1 bước 1–5, 9, 13–14]]) | 🟡 (G02 đóng: PayPal · G11 đóng: CP làm bonus) |
| PP-RATING-S01 | ✅ | RAT + FE | `RatingStatsResult` | Kafka (PP → CP) | D06, D09 | ⚪ |
| PP-RATING-M01 | ✅ | RAT + FE | `RatingStatsResult` | Kafka (PP → CP) | D04, D09 | ⚪ |
| PP-RATING-U01 | ✅ | RAT | `RatingStatsRequest` | Kafka request/response | D06, D08 | ⚪ |
| PP-RATING-U02 | ✅ | RAT | `RatingStatsRequest.retryCount` | Kafka resend | D06 | ⚪ |
| PP-EVENT-S01 | ✅ | EVT | - (CP sở hữu sự kiện) | Kafka | D02, D06 | 🟡 |
| PP-EVENT-S02 | ◐ | EVT + SRH | payload message | Kafka | D06 | ⚠ G04 |
| PP-EVENT-U01 | ✅ 🎁 | EVT | `event_suggestion`, `suggested_provider` | Kafka publish lên topic của CP | D06, D08 | ⚪ bonus CL-01 · G11 |
| PP-EVENT-U02 | ✅ 🎁 | EVT | `EventNotificationSchedule` | Kafka | D04, D14 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|WT-06: thông báo favorite]]) | 🟡 G01 đã có trace (WT-06) · G11 đã đóng (bonus CL-01) |

### 3.4. ID bị thay thế (không vẽ, chỉ giải trình)

| ID | Thay bởi | Nơi giải trình |
|---|---|---|
| PP-LOGIN-S02 | PP-LOGIN-M01, U02 | Report - mục security; D17 |
| PP-MONEY-M01 | PP-MONEY-U01 | Report - mục booking/payment; D10 note |
| PP-MONEY-M02 | PP-MONEY-U01 | như trên |
| PP-EVENT-M01 | PP-EVENT-U01 | Report - mục tích hợp; D06 |

## 4. ID kiến trúc và tích hợp

AGENTS §3b.2 yêu cầu mỗi thành phần trace được tới ID; bảng này nối ID kiến trúc với design phụ trách. ID TW-*, DEP-* không nằm trong phạm vi D01 (thuộc PLAN-M1-01 và D15).

| ID | Nội dung ngắn | Hiệu lực | Design | Ghi chú |
|---|---|---|---|---|
| ARCH-D01 → D06 | Đúng 1 + 1 container, 2 + 2 component, trừu tượng nhất quán, ghi trách nhiệm/công nghệ/kênh | ✅ | D08 → D13 | Xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#4. Độ phủ deliverable Milestone 1\|Overview §4]] |
| M1-D01, M1-P01 | Data model hoàn chỉnh, hỗ trợ mọi tính năng | ✅ | D04, D16 | Cột "Entity" ở §3 là bằng chứng P01 |
| M1-P02 | Trace luồng qua container | ✅ | D08, D14 ([[technical-documents/c4/09-sequence-feature-flows\|S1–S6 trong C4 Note 09]]) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|WT-01 → WT-11]] bổ sung các luồng ngoài sơ đồ |
| M1-P03 | 2 ưu + 2 nhược × 6 thuộc tính | ✅ | D17 | v1: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/01-quality-attributes-walkthrough\|Walkthrough D17]], chờ review |
| BE-U01 | Microservices, bounded context | ✅ | D03 | |
| BE-U02 | Giao tiếp giữa service qua Kafka | ✅ | D06 | Ví dụ: CAT → SRH, RES ↔ PAY, RES → CAT (tồn kho) |
| BE-U03 | DB riêng mỗi service | ✅ | D04, D05 | Forum D01 Q2 |
| BE-U04 | Rate limit | ✅ | D07 | API contract D11: 50/10/5 rps theo partner key |
| BE-U05 → U07 | Gateway, discovery có credential, xử lý khi hết instance | ✅ | D07, D08 | |
| BE-U08 | Circuit breaker login | ✅ | D07 | Cùng PP-LOGIN-U06 |
| BE-U09 | Giao tiếp PMS qua Kafka | ✅ | D06, D11 | Forum D02 §1b |
| BE-M01 → M06 | Bên trong service theo module/tầng, DTO | ✅ | D10, D11 | Qua BE-U01 |
| BE-M07, BE-M08 | Shard Primary Resource, Redis cache | ✅ (giả định A10) | D05 | Chờ Q-04 (Forum D04); hướng xử lý ở D03 R10 - R12 (BookingDirectory + routing cache, search fan-out 2 shard, Search Cache) |
| BE-S01 → S04 | N-Tier, REST | 🔁 trừ phần tách tầng + repository (check L1) | D10, D11 | Microservices thay N-Tier (Common §5) |
| INT-U01 → U03 | Kafka với partner thật, correlation, resend | ✅ | D06 | Thay REST của INT-M01 → M03 cho cùng tương tác |
| INT-M03 | Xác thực partner | ✅ | D06, D07 | Ở Kafka: ACL/credential theo API contract |
| FE-L01 → L05 | Tầng UI / hook / service / state | ✅ | D09, D12 | |
| FE-U01, FE-U02 | Headless cho ≥ 2 phần tử UI chung + 2 component nghiệp vụ | ✅ | D12, D13 | |
| FE-M01 → M03 | Component tái sử dụng có cấu hình | ✅ | D09, D12 | FE-U01 dẫn chiếu FE-M01, M02 nên không bị thay |

## 5. Lỗ hổng độ phủ và việc đề xuất

Bằng chứng độ phủ S1-22 (chuyển lại về đây 2026-11-24 khi gọn sổ câu hỏi). Việc còn mở theo dõi ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|Việc của team PP]].

| Mã | ID bị ảnh hưởng | Lỗ hổng | Đề xuất xử lý | Ở đâu | Cần task mới? | PQ / trạng thái |
|---|---|---|---|---|---|---|
| G01 | PP-EVENT-U02, PP-BOOK-U01, PP-LOGIN-U03/U06, PP-PROFILE-U02 | Cần truy vết hành vi theo thời gian và failover | [[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|S2]] cho breaker theo instance, [[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3]] cho hai cửa failover, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|WT-02, WT-03, WT-06]] cho login cache miss, đổi shard và lịch thông báo favorite | D14 | S1-27 (#76, PQ-28) | ✅ Đã có truy vết D14 v1 (2026-11-27). Các đề xuất ở nguồn chờ review |
| G02 | PP-REG-S03, PP-REG-U01, PP-LOGIN-U01, PP-MONEY-U01, PP-PMS-S01 | Chưa chốt hệ thống ngoài: email service, **SSO provider nào**, payment sandbox (Stripe hay PayPal) | ✅ **Đóng 2026-11-24** (D02 C3 → C5, N1, N2): Google SSO, Email Service [SMTP], PayPal sandbox tài khoản platform dùng chung | D02 (+ S1-14 cho payment) | Không | Đã đóng |
| G03 | PP-PROFILE-S01, U01, U02 | PP-PROFILE-U02 đòi "di chuyển **toàn bộ bản ghi tài khoản**" khi shard key đổi → nếu IAM và PRF là hai service với hai DB thì migration thành giao dịch phân tán | Cân nhắc gộp IAM + PRF thành một "Provider Account Service" hoặc chọn shard key không nằm trong trường hồ sơ sửa được | D03 | Không - câu hỏi chính của D03 | ✅ PQ-17 (gộp Account) |
| G04 | PP-EVENT-S02 ◐, PP-EVENT-U01 | Top 2 provider cần rating (snapshot ở SRH) + giá/đêm (CAT) → EVT phải lấy dữ liệu từ service khác | EVT hỏi SRH qua Kafka hoặc SRH cung cấp read model "top-rated by city" | D03, D06 | Không | ✅ PQ-17 (EVT hỏi SRH) |
| G05 | PP-PMS-S01 | Thanh toán gói PMS do PAY hay PMS sở hữu; trang hồ sơ (PRF) hiển thị trạng thái | Chốt owner thanh toán; PRF đọc trạng thái qua event | D03 | Không | ✅ PQ-17 (PMS Integration sở hữu) |
| G06 | PP-DISCOUNT-S02 | SRS bắt **ghi lại** cách tính, thời điểm xét điều kiện, ảnh hưởng khi đổi/hủy chính sách - chưa có tài liệu nào | Viết quy tắc trong API contract + snapshot chính sách trong `Reservation` | D04, API contract | **Có** - task nhỏ gắn S1-15 hoặc S2 | ✅ PQ-29 (contract `pp-provided/02`) |
| G07 | PP-PROFILE-M01, PP-ROOM-S05 | Kho lưu ảnh chưa xác định; Common chỉ cho MySQL/MongoDB/PostgreSQL làm database | Đề xuất 2026-11-24: **Cloudflare R2**, 2 bucket riêng cho Catalogue và Account; resize/nén trong service sở hữu trước khi upload (D03 R9, SD11). ✅ Chốt 2026-11-24 (URL công khai theo CP P1) | D05 | Không | ✅ PQ-19 |
| G08 | PP-REG-S02 | Email phải duy nhất **toàn subsystem** dù tài khoản nằm ở nhiều shard | `AccountDirectory` (bảng tra bền vững, unique email/phone) | D04, D05 | Không | ✅ đã vẽ `account_directory` (D04); ✅ vật lý PQ-22 (2 instance) |
| G09 | PP-REG-U03, PP-LOGIN-U03 | Login bằng **phone** phải tới đúng shard kể cả khi cache miss; Redis chỉ có email → shard (U04) | `AccountDirectory` lưu cả email và phone → shard; Redis là cache của nó | D05 | Không | ✅ đã vẽ `account_directory` (D04); ✅ vật lý PQ-22 (2 instance) |
| G10 | Toàn bộ ma trận | Ma trận phải được cập nhật sau mỗi design; S2-14 là bản cuối | Gắn bước "cập nhật D01" vào DoD của mỗi task design | PLAN-M1-01 | Không - sửa DoD | ✅ PQ-30 (một người tổng hợp khi merge PR, Bách; duyệt 2026-12-02) |
| G11 | PP-MONEY-U01, PP-EVENT-U01, PP-EVENT-U02, PP-SEARCH-M01 (🎁 [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]]) | Phần bonus của CP (CP-MONEY-U04, CP-EVENT-U03, CP-SEARCH-M01) cũng thành tùy chọn → CP có thể không làm, khi đó luồng escrow và thông báo sự kiện của PP không có đối tác để demo | ✅ **Đóng 2026-11-24** (D02 N6): CP làm cả 3 bonus; ghi vào API contract; mock CP (Forum D02) chỉ dự phòng nếu CP trễ | S1-14, S1-15, D10, D14 | Không - thêm vào DoD S1-15 | Đã đóng |

```mermaid
flowchart LR
    G02["G02 Hệ thống ngoài"] --> D02["D02 Context"]
    G03["G03 IAM vs PRF"] --> D03["D03 Service"]
    G04["G04 Dữ liệu top 2"] --> D03
    G05["G05 Owner thanh toán PMS"] --> D03
    G06["G06 Quy tắc giảm giá"] --> D04["D04 Data model"]
    G08["G08 Email duy nhất"] --> D05["D05 Storage"]
    G09["G09 Định tuyến phone"] --> D05
    G07["G07 Kho ảnh"] --> D05
    G01["G01 Luồng thời gian/failover"] --> D14["D14 Flow traces"]
    style G01 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style G06 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style D03 fill:#1F618D,stroke:#154360,color:#ffffff
    style D05 fill:#1F618D,stroke:#154360,color:#ffffff
```

Ô màu cam là lỗ hổng cần **task mới** trên GitHub Project.

## 6. Ma trận ngược: sơ đồ → ID

Dùng khi review một sơ đồ: kiểm tra sơ đồ đó thể hiện đủ các ID sau.

| Design | ID phải thấy được |
|---|---|
| D02 System Context | PP-REG-S03, PP-REG-U01, PP-LOGIN-U01, PP-MONEY-U01, PP-PMS-S01, PP-PMS-S02, PP-EVENT-S01 + CP, PMS, squad partner |
| D08 BE container | Mọi service §2.1; PP-BOOK-U01 (multi-instance), PP-LOGIN-M04 (Redis riêng), PP-LOGIN-U06, PP-SEARCH-U02, PP-RATING-U01, PP-EVENT-U01, PP-PMS-S02 + BE-U01 → U09 |
| D09 FE container | PP-REG-M01 → M03 (validate FE), PP-ROOM-M02, PP-RATING-S01/M01 (hiển thị) + FE-L01 → L05 |
| D10 BE component #1 | PP-BOOK-S01, S02, U01, PP-MONEY-S01 ◐, M03 ◐, U01, PP-ROOM-M02, PP-DISCOUNT-S02 |
| D11 BE component #2 | PP-ROOM-S01 → S05, M01, PP-SEARCH-* (nếu search nằm trong CAT, nếu không thì chỉ đường tới SRH), PP-ROOM-U02, PP-DISCOUNT-S01, PP-PMS-S01, S02 |
| D12 / D13 FE component | PP-ROOM-M02 + duyệt/hủy booking (PP-MONEY-S01) nếu chọn component "duyệt booking" như đề xuất |
| D14 Flow traces | PP-LOGIN-S01/U06 ([[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw\|S2]]), PP-BOOK-U01 ([[technical-documents/c4/09-3-sequence-booking-failover.excalidraw\|S3]]), PP-MONEY-U01 ([[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw\|S1]]), PP-SEARCH-U01 ([[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw\|S4]]), PP-REG-U02, PP-LOGIN-U01/U03, PP-PROFILE-U02, PP-EVENT-U02 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|WT-01, WT-02, WT-03, WT-06]]), M1-P02 ([[technical-documents/c4/09-sequence-feature-flows\|C4 Note 09]]) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index|D01 Index]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 - Requirement Baseline]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|D01 - Xử lý điểm bất thường SRS]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|PLAN-M1-01 Sprint 1 Backlog]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
- [[c4-rules/00-index|C4 Rules]]
