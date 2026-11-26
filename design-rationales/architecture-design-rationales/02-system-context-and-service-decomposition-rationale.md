---
tags: [design-rationale, architecture, c4, microservices, milestone-1, pps]
aliases: [System Context and Service Decomposition Rationale, Rationale D02 D03]
status: proposed
created: 2026-11-24
---
# 🧱 System Context và Service Decomposition - Design Rationale

> [!abstract] Tóm tắt
> Ghi lại các quyết định **đề xuất** của walkthrough D02 (System Context) và D03 (Service Decomposition) ngày 2026-11-24: ranh giới hệ thống và 7 hệ thống ngoài/đối tác; backend gồm 7 microservice nghiệp vụ + API Gateway, Discovery Service x 2, 1 Kafka broker dùng chung CP, 4 Redis (từ 2026-11-25 thêm Elasticsearch 1 node 🎁, [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Rationale 06]]); escrow nằm trong Booking Service để đáp ứng ARCH-D02; ảnh lưu ở Cloudflare R2. Bản cập nhật cùng ngày (SD11 → SD16) xử lý các điểm yếu tìm thấy khi rà requirement. Trạng thái: **phần D02 (SD2) đã duyệt 2026-11-24** (người dùng chốt, [[sandbox/handoffs/handoffs-milestone-1/ho-m1-04-d02-system-context-decisions/00-index|HO-M1-04]]); phần D03 vẫn là đề xuất, chưa được team PP duyệt; còn phụ thuộc squad đối tác (Q3).

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · [[technical-documents/c4/01-context-provider-portal|C4 L1 Context]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Walkthrough]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định đề xuất]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Tác động tới quality attributes]] |
| 5 | [[#5. Trạng thái và việc còn mở]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | ARCH-D01, ARCH-D02, BE-U01 → BE-U09, INT-U01 → U03, PP SRS §1, §3; ma trận ngược D01 §6; lỗ hổng G02 → G05, A11 |
| Requirement từ forum | Forum D02 §1b: cả 4 team nối PMS, PP publish phòng, CP lấy phòng squad kia từ PMS |
| Đối chiếu | Repo CP (`cps-customer-portal-master`: K06, K15, K17, K32, K36, K37) và repo API contract v0.2.0 (`02-kafka-topics.md`, `00-conventions.md` §8, `pp-provided/*`) |
| Chi tiết | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough\|D02 Walkthrough]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03 Walkthrough]] |

## 2. Quyết định đề xuất

| # | Quyết định | Lý do | Requirement |
|---|---|---|---|
| SD1 | Context: 1 person Accommodation Provider (lễ tân dùng chung), Guest chỉ nối CP | A13 đã chốt; trace booking end-to-end | PP SRS 2.1, 2.6, M1-P02 |
| SD2 | Hệ thống ngoài: Customer Portal, Shared PMS, Partner Squad, Google Identity, Email Service (SMTP), PayPal Sandbox | Đóng G02; PayPal khớp CP K15 và đề nghị R-03 dùng chung tài khoản platform | PP-REG-S03, PP-REG-U01, PP-LOGIN-U01, PP-MONEY-U01, PP-PMS-S01 |
| SD3 | CP nối PMS trực tiếp; PMS chuyển booking của squad đối tác về PP sở hữu phòng | Forum D02 (requirement); K37 của CP | BE-U09, PP-PMS-S02 |
| SD4 | 7 microservice: Account, Catalogue, Search, Booking, Rating, Event Notification, PMS Integration; mỗi service có PostgreSQL riêng (4 service có shard dùng 3 instance, tổng 15 - [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]]) | Một ràng buộc nghiệp vụ = một service, một transaction; mỗi topic `rs.*` có một owner | BE-U01, BE-U03 |
| SD5 | Gộp IAM + Profile thành Account Service; shard theo `countryOfResidence` | Chuyển shard khi đổi hồ sơ nằm trong một service, không có saga giữa hai service (đóng G03). Sửa 2026-11-25: theo PQ-22 hai shard là hai instance (PQ-44: `global` là instance thứ ba) nên chạy theo bước SM-04, không còn là một transaction ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]]) | PP-PROFILE-U02, PP-REG-U03 |
| SD6 | Escrow (release, payout, refund) trong Booking; phí gói PMS trong PMS Integration; không có Payment Service riêng | Booking thỏa ARCH-D02 (nội bộ + CP + PayPal); đóng G05 | ARCH-D02, PP-MONEY-U01, PP-PMS-S01 |
| SD7 | Booking giữ tồn kho đang giữ/đã xác nhận; Catalogue giữ tổng số lượng | Giữ phòng không cần saga | PP-BOOK-S02, PP-ROOM-S04 |
| SD8 | Event Notification hỏi Search top 2 qua Kafka nội bộ | Search đã có rating snapshot và giá trong cùng shard (đóng G04) | PP-EVENT-S02, U01 |
| SD9 | Instance tối thiểu: Account x 2, Booking x 2, Search x 2, còn lại x 1 | PP-LOGIN-U06 cần đích khỏe; PP-BOOK-U01; contract §8.4 (≥ 2 instance cho bên phản hồi request topic) | PP-BOOK-U01, BE-U08 |
| SD10 | Giao tiếp: REST qua Gateway (FE, PP-API-01, PP-API-09); Kafka `rs.*` với CP; Kafka `pp.*` giữa service (tên theo event) | Đúng contract và BE-U02. PP-API-01 là dữ liệu tham chiếu, PP-API-09 là đường sửa lỗi khi CP lỡ mất outcome nên phải chạy được cả khi Kafka hỏng; không phải bản REST trùng một tương tác Kafka | BE-U02, BE-U05, INT-U01 |
| SD11 | Ảnh phòng và logo lưu ở **Cloudflare R2** (External System, S3 API); hai bucket, hai access key riêng cho Catalogue và Account; trình duyệt và CP tải ảnh bằng URL công khai không hết hạn (domain public của bucket, CP P1 2026-11-24); chỉ ghi cần access key | Người dùng chọn 2026-11-24. Không phí egress, đổi nhà cung cấp chỉ đổi biến, ảnh không đi qua ngrok; đóng G07 | PP-ROOM-S05, PP-PROFILE-M01 |
| SD12 | Định tuyến `bookingId` → shard bằng Booking Routing Cache (Redis) + bảng `BookingDirectory` ghi **trước** shard, có bù trừ (2026-11-25, [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]] G4); search không có city truy vấn song song shard của 2 quốc gia (CP luôn gửi city nên không xảy ra) | Theo đúng contract mục "Shard routing at Ultimo"; không bao giờ quét shard ngoài tiêu chí | BE-M07, PP-SEARCH-U01 |
| SD13 | Search Cache (Redis) cho trang kết quả TTL 60 s và map provider → shard, vô hiệu hóa bằng **phiên bản city** khi có event thay đổi (Q5, [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]]) | Bằng chứng BE-M08 rõ ràng, khớp con số contract | BE-M08 |
| SD14 | Discovery 2 peer; **Kafka giữ 1 broker** dùng chung CP (người dùng chốt 2026-11-24); Gateway giữ 1 instance stateless | Máy 4 dùng chung CP nên 3 broker tốn gấp ba tài nguyên mà vẫn chết cùng máy; giảm thiệt hại bằng outbox + Docker volume + offset đã commit nên broker sập chỉ làm chậm luồng async, không mất outcome. Gateway thứ 2 cần thêm load balancer mà không chống được lỗi cấp máy (DEP-U04) | PP-BOOK-U01, rubric "resistant to failure" |
| SD15 | Rate limit ở hai cửa: REST tại Gateway (partner key theo contract, user, IP login); Kafka bằng quota cho principal SASL của CP + consumer có giới hạn; DLT `<topic>.dlt` cho mọi consumer | Request của CP qua Kafka không đi qua Gateway, nên rate limit chỉ ở Gateway là không đủ | BE-U04, INT-U03 |
| SD16 | Thao tác tiền với PayPal theo state machine `PaymentOperation` + khóa idempotency (`PayPal-Request-Id`) + job đối soát | Gọi PayPal và đổi trạng thái không cùng transaction; tránh chuyển tiền hai lần | PP-MONEY-U01, PP-MONEY-M03 |

## 3. Lựa chọn thay thế đã cân nhắc

| Lựa chọn | Vì sao không chọn |
|---|---|
| IAM và Provider Profile là hai service | Đổi quốc gia cư trú thành saga hai DB; login có thể tìm sai shard trong lúc chuyển |
| Payment Service riêng cho mọi lời gọi PayPal | Booking và PMS Integration không còn gọi hệ thống ngoài → khó đáp ứng ARCH-D02; escrow thành saga 3 bước |
| Catalogue giữ tồn kho | Mỗi booking là saga hai service; failover booking phụ thuộc thêm Catalogue |
| Gộp Event, Rating vào Search | Trộn lịch hẹn giờ và request/response với CP vào read model; Search khó scale riêng |
| Stripe test mode | Cần Stripe Connect cho từng provider và từng khách nhận tiền; CP đã chọn PayPal |
| Vẽ Kafka/Gateway ở Context | Sai level C4 (Context không có container) |
| Lưu ảnh trên đĩa máy BE hoặc MongoDB GridFS | Hai instance không thấy file của nhau; ảnh đi qua ngrok; GridFS thêm một loại database chỉ để chứa ảnh |
| Nhét mã quốc gia vào `bookingId` | Contract đã chốt `bookingId` là UUID và CP đang dùng |
| Kafka 3 broker (replication factor 3) | Máy 4 dùng chung CP; tốn gấp ba RAM và đĩa mà không chống được lỗi cả máy; người dùng chốt giữ 1 broker |
| Gateway x 2 sau một load balancer | Load balancer lại là điểm lỗi đơn; cả hai vẫn nằm trên Máy 4 |

## 4. Tác động tới quality attributes

| Thuộc tính | Ưu điểm | Hạn chế |
|---|---|---|
| Maintainability | Mỗi bounded context một service, một owner; topic `rs.*` có một service sở hữu | 7 service + hạ tầng: nhiều repo/pipeline cho 3 người |
| Extensibility | Thêm consumer cho event `pp.*` không sửa producer | Đổi payload event phải deploy nhiều service |
| Resilience | Booking và Search 2 instance cùng consumer group; Account 2 instance cho circuit breaker; outbox cho outcome; Discovery 2 peer; PayPal idempotent | Bản sao đọc nhất quán sau một khoảng trễ (eventual consistency); Kafka broker, Gateway và Máy 4 là điểm lỗi đơn (chấp nhận, có giảm thiểu) |
| Scalability | Search scale độc lập với Booking; shard theo country | Hot shard nếu một nước chiếm đa số |
| Security | Credential PayPal chỉ ở 2 service; Gateway kiểm JWE + revocation | Gateway đọc Redis của Account (ngoại lệ có chủ đích, chốt ở D07) |
| Performance | Search không gọi CP khi trả kết quả (rating snapshot); Search Cache 60 s; ảnh tải thẳng từ R2 | Quote/booking qua Kafka chậm hơn REST; ảnh phụ thuộc mạng Internet tới R2 |

## 5. Trạng thái và việc còn mở

| Hạng mục | Trạng thái |
|---|---|
| Phê duyệt | **D02 / SD2 đã duyệt 2026-11-24** (người dùng chốt N1, N2 - [[sandbox/handoffs/handoffs-milestone-1/ho-m1-04-d02-system-context-decisions/00-index\|HO-M1-04]]). **D03 (SD1, SD3 → SD16) chưa duyệt**: chờ team PP review (S1-06, issue #10) |
| Phụ thuộc CP | ✅ PayPal + tài khoản platform dùng chung: PP xác nhận 2026-11-24 (còn ghi vào contract S1-14) · ✅ CP làm cả 3 bonus CL-01 (chốt 2026-11-24) |
| Phụ thuộc squad đối tác | PMS lưu bản sao + chuyển booking (Q3, PMS contract S1-16, S2-11) |
| Contract cần sửa | `pp-provided/04-cross-ecosystem-pms.md` đã sửa thành draft 0.2.1 ngày 2026-11-24 (CP nối PMS trực tiếp), kèm `README.md` và `01-shared-types.md`; **chưa commit**, cần PR và CP duyệt |
| Kafka | Đã chốt giữ 1 broker dùng chung CP (SD14), không cần CP đồng ý thêm |
| Tài khoản bên ngoài | Tài khoản Cloudflare R2 cho M2; biến khai báo ở [[technical-documents/devops/00-index\|DevOps registry]] |
| Design bị ảnh hưởng | D01 (cột service), D04 → D08, D10, D11 (đổi trọng tâm D11 sang PMS Integration nếu team đồng ý) |

D08 hợp nhất hai view làm việc của D03 vào một sơ đồ C4 Container, áp dụng kho dữ liệu từ D05 và kết nối Kafka từ D06. Gateway và Discovery dùng topology của D03. Bản v2 (2026-11-26) đưa D07 vào bằng mô tả box và nhãn, không đổi topology; phần D07 ngoài E1, E2 là đề xuất (PQ-61, E11 ở PQ-53). [[technical-documents/c4/02-container-provider-portal|D08 Backend Container]]

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/01-context-provider-portal|C4 L1 - System Context]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough|D02 Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Walkthrough]]
- [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/02-ultimo-target-tier-handoff|HO-M1-02 Handoff]]
