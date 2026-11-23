---
tags: [design-rationale, integration, api-contract, milestone-1, pps]
aliases: [API Contract PP Side Rationale, PP Contract Rationale]
status: approved
---
# 🔌 API Contract phía PP — Design Rationale

> [!abstract] Tóm tắt
> PP bổ sung phần của mình vào repo `8knights-squad-room-scanner-api-contract` (v0.2.0; draft 0.2.1 sửa PMS và cache city đang chờ CP review): 13 API PP cung cấp (`pp-provided/`), 6 mục PP cần từ CP (`pp-expected/`), tài liệu 6 quality attributes và bản review gửi CP. Trạng thái: **đã duyệt và nộp**. PR #1 được thành viên CP merge lúc 13:07 ngày 2026-11-20 (giờ VN), trước hạn TW-S06; người dùng xác nhận đã nộp.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/integration-design-rationales/00-index|Integration Rationale Index]] · [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Rubric]]

## Mục lục
1. Bối cảnh
2. Các quyết định đề xuất
3. Lựa chọn thay thế đã cân nhắc
4. Tác động tới quality attributes
5. Trạng thái và việc còn mở

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | TW-S06 (contract trước 18:00 ngày 2026-11-20), TW-M01 (field có kiểu), TW-U04 (ví dụ JSON), INT-S01 đến INT-U03, PP SRS mục 3 |
| Hiện trạng trước thay đổi | CP đã viết conventions, shared types, Kafka topics, `cp-provided/`, `cp-expected/`; `pp-provided/` và `pp-expected/` chưa bắt đầu |
| Nguồn đối chiếu | ProviderPortalSRS v1.0, CustomerPortalSRS v1.0, CommonRequirements v1.0, rubric Milestone 1 |

## 2. Các quyết định đề xuất

| # | Quyết định | Lý do | Requirement |
|---|---|---|---|
| D1 | Chấp nhận conventions của CP (REST + API key ở Simplex/Medium, Kafka request/response có `correlationId` và resend ở Ultimo) | Đã đáp ứng INT-*; tránh làm lại, giữ một chuẩn chung cho cả squad | INT-M03, INT-U02, INT-U03 |
| D2 | `cityCode` có dạng `{countryCode}-{XXX}`; shard dữ liệu primary resource theo country của branch | Tiền tố country cho phép định tuyến search tới đúng shard mà không cần lookup, không quét shard khác | PP-SEARCH-U01, BE-M07 |
| D3 | Lưu snapshot `RatingSummary` (copy từ CP-API-02) cạnh provider trong cùng shard, refresh 10 phút | Search không gọi CP mỗi request và không đọc shard không liên quan để lấy rating; vẫn không tự tính rating | PP-SEARCH-U01, PP-RATING-S01 |
| D4 | Thêm PP-API-03 Provider details | PP-SEARCH-S02 yêu cầu cả "detailed data", draft CP chưa có | PP-SEARCH-S02 |
| D5 | Thêm `payment.payoutReceiver` và `payment.capturedAt` vào create booking | Medium cấm dùng refund API của payment gốc nên PP cần biết nơi nhận payout; `capturedAt` loại bỏ race khi quote hết hạn sau lúc khách đã trả tiền | PP-MONEY-M01, PP-MONEY-M02 |
| D6 | Mọi thao tác thay đổi state đều idempotent; hủy lặp lại trả kết quả đã lưu thay vì `409` | Kafka giao at-least-once và có resend; lỗi giả sau timeout làm sai trạng thái hiển thị cho khách | INT-U03 |
| D7 | Outcome gửi qua transactional outbox + retry | Không mất outcome khi CP hoặc broker tạm lỗi | PP-MONEY-S01, PP-MONEY-M03 |
| D8 | Booking service chạy ≥ 2 instance trong một consumer group; REST qua API Gateway + service discovery | Failover tự động qua entry point bình thường của cả CP và PP frontend | PP-BOOK-U01, BE-U05 đến BE-U07 |
| D9 | Event scheduler lưu due time trong DB, publish đúng 1 lần mỗi `favoriteId` | Restart/failover không mất thông báo; đúng mốc 60 ngày | PP-EVENT-U02 |
| D10 | PMS thêm bằng field tùy chọn `origin` và envelope `version` 2 | Mở rộng không phá consumer phiên bản 1 | PP-PMS-S02, BE-U09 |
| D11 | Rate limit theo partner key: search 50/s, booking 10/s, event 5/s, trả `429` + `Retry-After` | Định nghĩa đủ scope, ngưỡng, cửa sổ, phản hồi | BE-U04 |
| D12 | **Draft 0.2.1 (đề xuất 2026-11-24, thay D10):** CP nối PMS trực tiếp để đọc và đặt phòng của squad đối tác; PP chỉ publish phòng và nhận booking PMS chuyển về; `origin` không còn thêm vào response của PP | Forum D02 (23/11): "the Customer Portal needs to get the rooms provided by the other Squad from your PMS" - câu trả lời giảng viên là requirement và mới hơn contract 0.2.0 (AGENTS §3e.2); khớp CP K36 | BE-U09, PP-PMS-S02 |
| D13 | **Draft 0.2.1:** danh sách city cache trong bộ nhớ 24 h, trang search vẫn cache Redis 60 s | City list là dữ liệu tham chiếu gần như không đổi; tránh thêm một Redis chỉ cho một API (D03 R12) | BE-M08 |

## 3. Lựa chọn thay thế đã cân nhắc

| Lựa chọn | Vì sao không chọn |
|---|---|
| PP gọi CP-API-01 cho từng provider trong kết quả search | 20 lời gọi mỗi trang, phụ thuộc trực tiếp vào độ sẵn sàng của CP |
| Shard theo `providerId` | Search theo city phải quét mọi shard, vi phạm PP-SEARCH-U01 |
| Dùng refund API của payment gốc cho Medium | SRS cấm rõ ở PP-MONEY-M02 |
| Viết OpenAPI/AsyncAPI thay cho Markdown | CP đã chọn Markdown; đổi định dạng sát hạn nộp gây rủi ro lớn hơn lợi ích. Ghi nhận là limitation về maintainability |
| Không viết `pp-expected/` | TW-S06 không bắt buộc, nhưng quy trình matching của repo yêu cầu và cần để chứng minh các request Kafka do PP khởi tạo (PP-RATING-U01) |

## 4. Tác động tới quality attributes

Chi tiết hai ưu điểm và hai hạn chế cho mỗi thuộc tính nằm trong `03-quality-attributes.md` của repo contract. Tóm tắt:

| Thuộc tính | Tác động chính |
|---|---|
| Maintainability | Một error object, một envelope, một payload cho mọi level; trace bằng `correlationId`. Hạn chế: thay đổi cần review chéo team |
| Scalability | Shard theo country, consumer group 3 partition, keyset pagination. Hạn chế: hot shard nếu một nước chiếm đa số |
| Performance | Redis cache, rating snapshot, batch summaries. Hạn chế: dữ liệu cache có thể cũ tới 60 giây/10 phút |
| Security | API key partner, ACL Kafka, kiểm tra chủ sở hữu, data minimisation. Hạn chế: key tĩnh, PP tin membership do CP gửi |
| Resilience | Idempotency, outbox, redundant booking service, saga có bước bù trừ. Hạn chế: eventual consistency |
| Extensibility | Version envelope, field tùy chọn, enum chung. Hạn chế: thêm giá trị enum cần hai team deploy trước |

## 5. Trạng thái và việc còn mở

| Hạng mục | Trạng thái |
|---|---|
| Phê duyệt | Đã duyệt: thành viên CP (`ddl0620`) merge PR #1; người dùng xác nhận đã nộp (2026-11-21) |
| Commit/PR | PR #1 `feature/bach/provide-and-expect-pps-v1` merge 2026-11-20 13:07 (VN), **trước hạn 18:00**. PR #2 `update-group-indexing` merge 2026-11-21 00:27 (VN), chỉ sửa index |
| Lưu ý bằng chứng | Cả hai PR không có review/comment chính thức trên GitHub. TW-M02 yêu cầu ghi cách xử lý feedback, nên bổ sung trong PR hoặc task trên board |
| Xác nhận lại D8 (2026-11-24) | Người dùng chốt trong walkthrough D01 (A12): CP gửi booking qua **Kafka** (failover bằng consumer group), PP frontend qua **API Gateway** (failover bằng discovery); không hỏi giảng viên. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling#A12 - Kênh tạo booking từ CP\|D01 - A12]] |
| Draft 0.2.1 (2026-11-24) | D12, D13 đã sửa ở working tree của repo contract (`pp-provided/04-cross-ecosystem-pms.md`, `pp-provided/01-search-catalogue.md`, `README.md`, `01-shared-types.md`); **chưa commit, chưa có PR**, cần CP review trước khi coi là đã duyệt. Nguồn: [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale\|Rationale D02/D03]] |
| Mở | Danh sách city của squad, chọn Stripe hay PayPal, contract PMS với squad đối tác |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/01-api-contract-pp-side-handoff|Handoff: API Contract PP Side]]
- [[knowledge/w7/07-kafka/05-pub-sub-with-kafka|Kafka request/reply với correlation ID]]
- [[knowledge/w8/03-saga/02-saga-concerns|Saga và idempotency]]
