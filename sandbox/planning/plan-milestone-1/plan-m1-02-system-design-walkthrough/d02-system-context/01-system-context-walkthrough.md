---
id: PLAN-M1-02
design: D02
tags: [planning, milestone-1, design-walkthrough, c4, context, pps]
aliases: [D02 System Context Walkthrough, Walkthrough System Context]
status: Draft
created: 2026-11-24
---
# 🧭 D02 - Walkthrough System Context

> [!abstract] Tóm tắt
> Ghi lại đầu vào, các quyết định đề xuất và câu hỏi còn mở khi dựng System Context (C4 L1) của Provider Portal. Bản sơ đồ chính thức (Excalidraw) và phần giải thích đầy đủ (spec, traceability, 7 mục design discussion) nằm ở [[technical-documents/c4/01-context-provider-portal|C4 L1 - System Context]]. Đã đối chiếu với repo CP (`cps-customer-portal-master`) và repo API contract (`8knights-squad-room-scanner-api-contract`) ngày 2026-11-24. Trạng thái: **v0.3 đã duyệt 2026-11-24** (người dùng chốt N1, N2, N5, N6 - xem [[sandbox/handoffs/handoffs-milestone-1/ho-m1-04-d02-system-context-decisions/00-index|HO-M1-04]]); còn mở N3 (PR contract PMS) và N4 (PMS lưu bản sao hay forward). v0.3 (2026-11-24) sửa theo lượt rà requirement: thêm Cloudflare R2 làm kho ảnh, quan hệ Provider → PayPal và Shared PMS → squad đối tác, nhãn Kafka đủ hai chiều, viết lại rate limit, DLQ, replication trong design discussion, và sửa contract PMS theo Forum D02.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/00-index|D02 Index]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Quyết định đề xuất]] |
| 4 | [[#4. Đối chiếu với CP và API contract]] |
| 5 | [[#5. Câu hỏi mở và việc tiếp theo]] |

## 1. Đầu vào

Bước 1 của quy trình walkthrough ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#5. Quy trình walkthrough một design|Overview §5]]), lấy theo cột "Đầu vào" của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix#3. Bảng phụ thuộc - mỗi design cần gì trước|Dependency Matrix §3]].

| Đầu vào             | Nội dung dùng cho D02                                                                                                                                                                                    | Nguồn                                                                                                                                                                          |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A13 ✅               | Một tài khoản = một role `PROVIDER`; lễ tân dùng chung, không có tài khoản nhân viên@                                                                                                                    | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling#A13 - Actor và quyền duyệt booking\|D01 A13]] |
| A12 ✅               | CP gửi booking qua Kafka (failover bằng consumer group); PP frontend qua API Gateway                                                                                                                     | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling#A12 - Kênh tạo booking từ CP\|D01 A12]]       |
| G02                 | Phải chốt tên hệ thống ngoài: email, SSO provider, payment sandbox                                                                                                                                       | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#5. Lỗ hổng độ phủ và việc đề xuất\|D01 G02]]     |
| Ma trận ngược D02   | PP-REG-S03, PP-REG-U01, PP-LOGIN-U01, PP-MONEY-U01, PP-PMS-S01, PP-PMS-S02, PP-EVENT-S01 + CP, PMS, squad đối tác                                                                                        | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#6. Ma trận ngược: sơ đồ → ID\|D01 §6]]           |
| Forum D02           | Cả 4 team nối PMS; PP publish phòng lên PMS; CP lấy phòng squad kia từ PMS; quốc gia = nơi chỗ ở tọa lạc                                                                                                 | [[assignment-requirements/forum-qna/discussion-02/03-interpretation\|Forum D02]]                                                                                               |
| API contract v0.2.0 | Kafka topic `rs.*`; PP-API-01 và PP-API-09 là REST only; escrow dùng chung một tài khoản platform                                                                                                        | Repo `8knights-squad-room-scanner-api-contract`: `02-kafka-topics.md`, `pp-provided/01-search-catalogue.md`, `pp-provided/02-booking-payment.md`                               |
| Lập trường CP       | PayPal sandbox (K15), Kafka cho mọi tương tác trừ PP-API-01/09 (K17), CP nối PMS bằng search/order service (K36), PMS giữ bản sao + chuyển booking (K37), stack Spring Boot + PostgreSQL + Redis + Kafka | Repo `cps-customer-portal-master`: `design-rationales/01-decisions-log.md`, `integration-design-rationales/01-cp-pp-integration-and-payment-positions.md`                      |
| Clarifications      | Chưa có `CL-NN`                                                                                                                                                                                          | [[assignment-requirements/clarifications/00-index\|Clarifications]]                                                                                                            |

## 2. Sơ đồ

![[technical-documents/c4/01-context-provider-portal.excalidraw]]

Giải thích đầy đủ từng element, quan hệ, spec và design discussion: [[technical-documents/c4/01-context-provider-portal|C4 L1 - System Context]].

## 3. Quyết định đề xuất

| # | Câu hỏi | Phương án đã cân nhắc | Đề xuất | Lý do | Trạng thái |
|---|---|---|---|---|---|
| C1 | Actor của PP | (a) Một person "Accommodation Provider" · (b) Tách Provider Owner và Receptionist | **(a)**, mô tả ghi "also used by the receptionist" | A13 đã chốt: một tài khoản, một role; vẽ hai person sẽ gợi ý hai role không tồn tại | ✅ theo A13 |
| C2 | Có vẽ Guest không | (a) Có, nối với CP · (b) Không | **(a)** | Context cần cho thấy khách chỉ tới PP qua CP; giúp trace booking end-to-end (M1-P02). Guest không nối trực tiếp với PP | ✅ Duyệt 2026-11-24 (N1) |
| C3 | SSO provider | Google · Microsoft · Facebook | **Google** | Lý do kỹ thuật: OpenID Connect chuẩn (Facebook Login không phải OIDC đầy đủ), Spring Security có sẵn cấu hình `google`, đăng ký OAuth client miễn phí và test được với tài khoản Gmail của cả team; một nhà cung cấp là đủ (PP-REG-U01). Không dùng lý do "phổ biến ở hai nước" vì squad chưa chốt sub-region và quốc gia | ✅ Duyệt 2026-11-24 (N1, đóng G02) |
| C4 | Payment gateway | PayPal sandbox · Stripe test mode | **PayPal**, tài khoản platform dùng chung | CP đã chốt phía mình (K15) và PP đã đề nghị dùng chung tài khoản platform (R-03); PayPal có authorize/capture, Payouts và refund mà không cần Stripe Connect cho từng provider | ✅ PP xác nhận 2026-11-24 (N2) |
| C5 | Email | SMTP provider chung chung · tên sản phẩm cụ thể | **"Email Service [SMTP]"**, sản phẩm chốt sau | Ở level Context chỉ cần vai trò; tên sản phẩm là biến môi trường trong devops registry | ✅ Duyệt 2026-11-24 (N1, đóng G02) |
| C6 | Kênh CP → PP | Chỉ Kafka · Kafka + REST | **Hai quan hệ**: Kafka (search, quote, booking, cancel, eligibility) và REST (PP-API-01 cities, PP-API-09 booking status) | Đúng contract: hai API này REST only ở mọi level (CP K17) | ✅ theo contract |
| C7 | PMS ↔ PP | (a) PP chỉ publish · (b) PP publish + PMS chuyển booking của squad kia về PP | **(b)** | PP là chủ authoritative của reservation (PP SRS 2.6); khách squad kia đặt phòng của PP thì quyết định duyệt vẫn ở lễ tân PP. Khớp K37 của CP | ✅ Duyệt 2026-11-24 (N1); chi tiết lưu bản sao hay forward vẫn chờ PMS contract (N4, Q3) |
| C8 | CP ↔ PMS | (a) Không vẽ · (b) CP nối PMS trực tiếp | **(b)** | Forum D02: "the Customer Portal needs to get the rooms provided by the other Squad from your PMS" - câu trả lời giảng viên là requirement (AGENTS §3e) | ✅ theo forum |
| C9 | Vẽ Kafka / Gateway ở L1 | Có · Không | **Không** | Rule Context: không có container; ghi kênh bằng nhãn `[Kafka]` trên quan hệ | ✅ theo c4-rules |
| C10 | Boundary ở L1 | Không có boundary (c4-rules/02) · 3 boundary nhóm hệ sinh thái | **3 boundary**: Squad 9 (PP + CP), Third-party services, Cross-squad PMS network | Người dùng yêu cầu 2026-11-24; boundary chỉ nhóm software system (enterprise boundary), không phải container boundary - lệch chữ của c4-rules/02, đã ghi convention trong note C4 | ✅ người dùng yêu cầu |
| C11 | Quan hệ CP → PayPal | Giữ · Bỏ | **Bỏ** | Là trách nhiệm của CP; giữ lại buộc đường CP → PayPal cắt PP → PMS khi PayPal nằm trong boundary third-party | Đề xuất (v0.2) |
| C12 | Kho ảnh phòng và logo (G07) | File trên máy BE · MongoDB GridFS · AWS S3 · **Cloudflare R2** | **Cloudflare R2** (External System) | Người dùng chọn 2026-11-24. Không phí egress, API chuẩn S3 (đổi sang S3/MinIO chỉ đổi biến), trình duyệt tải ảnh thẳng từ R2 bằng URL công khai (bản đầu là URL có chữ ký, đổi 2026-11-24 theo CP P1) nên ảnh không đi qua ngrok. Là dịch vụ managed nên vẽ là External System ngoài boundary (c4-rules/01 "Database boundary") | Đề xuất (v0.3, SD11) |
| C13 | Provider duyệt thanh toán gói PMS | Chỉ PP → PayPal · thêm Provider → PayPal | **Thêm** quan hệ 10b | Order PayPal cần chủ tài khoản duyệt trên trang PayPal (D03 R3); thiếu quan hệ này thì luồng PP-PMS-S01 không trace được | Đề xuất (v0.3) |
| C14 | Chiều PMS → squad đối tác | Một chiều · hai chiều | **Hai chiều** (quan hệ 14, 15) | Squad đối tác vừa chia sẻ phòng của họ, vừa đọc phòng PP đã publish (Forum D02 §1b) | Đề xuất (v0.3) |
| C15 | Nhãn Kafka CP ↔ PP | Chỉ ghi request · ghi đủ request, response, event | **Ghi đủ** | INT-U02 chấm kênh gửi và kênh nhận riêng; nhãn cũ thiếu `rs.event.favorite`, response của search/booking và response rating. Chi tiết topic nằm ở bảng quan hệ của note C4 | Đề xuất (v0.3) |

## 4. Đối chiếu với CP và API contract

| Điểm | Phía CP / contract | Phía PP (D02) | Khớp? |
|---|---|---|---|
| Kênh tích hợp Ultimo | Kafka cho mọi tương tác trừ PP-API-01, 09 (K17) | Quan hệ 3, 4, 5 | ✅ |
| Escrow | CP authorize + capture vào tài khoản platform; PP release (payout tới `payee` của provider) và refund (I3) | PP → PayPal "Releases or refunds escrow" | ✅ |
| `payee` của provider | PP trả trong Quote PP-API-06 (K16) | Dữ liệu thuộc hồ sơ provider (xem D03) | ✅ |
| PMS | CP nối PMS bằng search-service và order-service (K36); PMS giữ bản sao, chuyển booking về PP sở hữu (K37) | Quan hệ 11, 12, 13 | ✅ với forum; ✅ contract đã sửa (draft 0.2.1, 2026-11-24, kèm `03-quality-attributes.md` §6), ⏳ chưa commit / PR (N3) |
| Contract PMS của PP | Bản 0.2.0 ghi "CP never connects to the PMS" | Đã sửa file thành draft 0.2.1 ngày 2026-11-24: CP đọc và đặt phòng squad đối tác qua PMS, PP publish phòng và nhận booking chuyển về | ✅ sửa xong ở working tree, ⏳ chờ PR + CP review |
| Tên team | Team 17 = PP, Team 18 = CP (K22) | Ghi trên sơ đồ | ✅ |
| SSO | CP chưa chọn | PP đề xuất Google | Không bắt buộc giống nhau; nên thống nhất để dùng chung client library |
| Bonus [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]] | CP-MONEY-U04 (escrow), CP-EVENT-U03 (thông báo favorite), CP-SEARCH-M01 (FTS) thành **tùy chọn** - CP chưa xác nhận có làm | Giữ nguyên quan hệ escrow (PP → PayPal release/refund), `rs.event.favorite` / `rs.event.notification`, search Kafka; ghi chú "bonus" trên nhãn quan hệ ở bản C4 chính thức | ✅ Chốt 2026-11-24 (N6): CP làm cả 3 bonus; mock CP chỉ là dự phòng nếu CP trễ |

## 5. Câu hỏi mở và việc tiếp theo

Không ghi câu hỏi ở note này. N1 → N6, C11 → C15, SSO: xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|bảng tra mã gốc → PQ]] trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|📋 Pending Questions]].

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/01-context-provider-portal|C4 L1 - System Context]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 - Service Decomposition Walkthrough]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]] - Bonus Feature Announcement
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|System Context and Service Decomposition Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|D01 - Traceability Matrix]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[c4-rules/00-index|C4 Rules]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-04-d02-system-context-decisions/00-index|HO-M1-04 - D02 System Context Decisions]]
