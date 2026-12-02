---
id: HO-M1-14
design: D17
tags: [handoff, milestone-1, quality-attributes, pps]
aliases: [HO-M1-14 D17, Quality Attributes Handoff]
updated: 2026-11-29
---
# HO-M1-14 - Bàn giao D17 quality attributes

> [!abstract] Tóm tắt
> D17 v1 có 24 điểm làm đề xuất cho phần report S2-13a/b/c. Người viết report được đổi điểm, miễn đủ 2 ưu và 2 hạn chế mỗi thuộc tính và không mâu thuẫn tài liệu quality của contract. Chưa có review.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-14-d17-quality-attributes/00-index|HO-M1-14]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/01-quality-attributes-walkthrough|D17 Walkthrough]] · [[sandbox/status-tracking|Status Tracking]]

## 1. Ai lấy phần nào

| Task | Người (theo PLAN-M1-01) | Thuộc tính | Hạn |
|---|---|---|---|
| S2-13a | Luong Chi Bach | Maintainability, Extensibility | 02/12 22:00 |
| S2-13b | Tran Nhat Minh | Resilience, Scalability | 02/12 22:00 |
| S2-13c | Tran Dinh Hai | Security, Performance | 02/12 22:00 |

Report viết bằng tiếng Anh theo mẫu M1; bảng `Quality Attributes and Trade-offs` của mẫu chỉ có hai cột, nên lấy câu nhận định làm ô và đưa ví dụ vào đoạn giải thích.

## 2. Chỉ mục cơ chế (không lặp giữa hai thuộc tính)

| Điểm | Cơ chế | Thành phần |
|---|---|---|
| Maintainability S1 | sở hữu dữ liệu theo service | 15 PostgreSQL |
| Maintainability S2 | tách tầng trong gói frontend | Provider Web App |
| Maintainability L1 | số đơn vị phát hành | 7 service |
| Maintainability L2 | migration và đồng bộ chỉ mục | datasource, Elasticsearch |
| Extensibility S1 | adapter chống lan thay đổi | PMS Integration Service |
| Extensibility S2 | mở rộng bằng cấu hình và consumer mới | country_shard_map, Kafka |
| Extensibility L1 | thêm shard địa lý | shard và contract |
| Extensibility L2 | giới hạn cấu trúc lọc | search read model |
| Resilience S1 | instance dự phòng hai cửa | Booking Service |
| Resilience S2 | đường lùi chức năng | Search Service, Elasticsearch |
| Resilience L1 | điểm lỗi đơn của kho dữ liệu | Máy 6 |
| Resilience L2 | broker không nhân bản | Kafka Broker |
| Scalability S1 | phân vùng ngang theo khóa | shard vn, th |
| Scalability S2 | tách service theo tải | Search Service |
| Scalability L1 | trần năng lực của máy dùng chung | Máy 6 |
| Scalability L2 | trạng thái cục bộ ở cửa vào | API Gateway |
| Security S1 | phát hành và thu hồi token | Account, Token Revocation Store |
| Security S2 | cô lập bằng credential | database credential |
| Security L1 | nội dung công khai ngoài kiểm soát truy cập | Cloudflare R2 |
| Security L2 | xác thực partner bằng bí mật dùng chung | partner key |
| Performance S1 | cache và vô hiệu hóa theo phiên bản | Search Cache |
| Performance S2 | chia nhỏ mã tải về | Provider Web App |
| Performance L1 | nhất quán trễ của bản đọc | search read model |
| Performance L2 | chi phí xác thực mỗi request | API Gateway |

Ngoại lệ được Tran Nhat Minh duyệt ngày 2026-11-29: Máy 6 xuất hiện ở Resilience L1 (mất máy, không standby) và Scalability L1 (năng lực dùng chung). Read model xuất hiện với ba cơ chế khác nhau: tách service (Scalability S2), nhất quán trễ (Performance L1), thêm consumer (Extensibility S2).

## 3. Điểm trùng chủ đề với contract

| Điểm | Mục trong `03-quality-attributes.md` |
|---|---|
| Extensibility S1 | §6 (PMS thêm vào mà không đổi API squad) |
| Resilience S1 | §5 Advantage 1 |
| Scalability S1 | §2 Advantage 1 |
| Security L2 | §4 Limitation 1 |
| Performance L1 | §3 Limitation 1 |

## 4. Câu nguồn để đối chiếu từng nhận định

Câu trích nguyên văn từ file nguồn. Reviewer kiểm nhận định không rộng hơn câu trích.

| Điểm | Nhận định | Câu trong nguồn |
|---|---|---|
| Maintainability S1 | Mỗi dữ liệu có đúng một service sở hữu | 01-service-decomposition-walkthrough: "Mỗi dữ liệu có **một** service sở hữu authoritative"<br>01-service-decomposition-walkthrough: "không đọc database của nhau" |
| Maintainability S2 | Frontend chia gói theo tính năng, tách UI, hook và service, có lớp headless | 02-frontend-architecture-rationale: "Gói theo tính năng (UI + hook + service) và lớp headless"<br>02-frontend-architecture-rationale: "Headless không import service, State hay gói nghiệp vụ"<br>03-booking-and-headless-components-rationale: "Đổi API chỉ sửa service và mapper"<br>03-booking-and-headless-components-rationale: "Nhiều file hơn cho một màn hình" |
| Maintainability L1 | Bảy service cộng hạ tầng tạo nhiều repository và pipeline cho ba người | 02-system-context-and-service-decomposition-rationale: "7 service + hạ tầng: nhiều repo/pipeline cho 3 người"<br>11-deployment-view-rationale: "Một mẫu tên biến, một file Compose mỗi máy" |
| Maintainability L2 | Dữ liệu tách nhỏ kéo theo nhiều bộ migration và chỉ mục phải đồng bộ | 01-data-storage-strategy-walkthrough: "15 migration Flyway, thêm Elasticsearch phải đồng bộ, thêm thư viện ICU4J"<br>01-data-storage-strategy-walkthrough: "một `SearchTermParser` cho cả hai engine"<br>01-data-storage-strategy-walkthrough: "Một kiểu vận hành, không runbook promote" |
| Extensibility S1 | Provider Portal chỉ nói chuyện với Shared PMS qua PMS Integration Service | 01-service-decomposition-walkthrough: "PMS Integration giữ vai trò adapter"<br>01-service-decomposition-walkthrough: "Booking sở hữu tồn kho và hiệu ứng đặt/hủy"<br>01-messaging-integration-walkthrough: "PMS chỉ qua PMS Integration" |
| Extensibility S2 | Thêm nước cư trú hoặc thêm bản sao đọc không đụng service nguồn | 01-data-storage-strategy-walkthrough: "Nước **cư trú** mới: thêm dòng `country_shard_map`, dùng shard sẵn có. Bản sao đọc mới: thêm một consumer group, không sửa service nguồn"<br>01-data-storage-strategy-walkthrough: "đổi `country_shard_map` phải chạy SM-04" |
| Extensibility L1 | Thêm một nước có chỗ ở là thay đổi lớn trên nhiều thành phần | 01-data-storage-strategy-walkthrough: "Nước **có chỗ ở** mới: thêm shard cho Catalogue, Search, Booking, index ES, consumer group, seed city, luật địa chỉ và sửa contract"<br>01-country-selection-rationale: "`CountryAddressPolicy` (Strategy)" |
| Extensibility L2 | Bitmask lọc tìm kiếm đã dùng hết 64 bit | 01-data-storage-strategy-walkthrough: "bitmask đã dùng đủ 64 bit nên thêm giá trị lọc phải hạ trần term hoặc đổi bitmask" |
| Resilience S1 | Booking vẫn chạy khi một instance chết, ở cả hai cửa vào | 01-edge-security-resilience-walkthrough: "Partition gán lại cho `booking-2` trong cùng group"<br>01-edge-security-resilience-walkthrough: "VM chết: tối đa 500 ms kết nối cho mỗi lần chọn trúng"<br>01-edge-security-resilience-walkthrough: "Tối đa 10 s `session.timeout`, cộng rebalance"<br>01-edge-security-resilience-walkthrough: "Business key `orderId`"<br>01-edge-security-resilience-walkthrough: "Duyệt, hủy kiểm trạng thái và `version`"<br>08-risks-and-drills: "booking-2 tiếp tục, không mất và không trùng booking" |
| Resilience S2 | Tìm kiếm lùi về PostgreSQL khi Elasticsearch lỗi hoặc chậm | 01-data-storage-strategy-walkthrough: "B1 và ES cho cùng điểm khi dữ liệu đã đồng bộ"<br>01-data-storage-strategy-walkthrough: "50% lỗi hoặc 50% chậm hơn 200 ms"<br>01-data-storage-strategy-walkthrough: "B1 tạm 30 s"<br>01-data-storage-strategy-walkthrough: "B1 luôn ít hơn trần này một chỗ" |
| Resilience L1 | Không có standby: mất Máy 6 thì Provider Portal dừng | 01-deployment-view-walkthrough: "M2 không có quy trình dựng lại Máy 6"<br>01-deployment-view-walkthrough: "API cần dữ liệu trả `503` kèm `Retry-After`"<br>04-physical-shard-and-booking-standby-rationale: "tắt Máy 1 hoặc 2 không mất DB"<br>01-deployment-view-walkthrough: "`pg_dump`" |
| Resilience L2 | Kafka chỉ có một broker, replication factor 1 | 01-messaging-integration-walkthrough: "Một broker RF 1 có `acks=all`, nhưng chỉ một replica xác nhận"<br>01-messaging-integration-walkthrough: "outbox nghiệp vụ giữ record chưa ack"<br>01-messaging-integration-walkthrough: "broker lên lại, consumer đọc từ offset commit"<br>01-messaging-integration-walkthrough: "mất cả Kafka volume, không bảo đảm có lại lịch sử" |
| Scalability S1 | Shard theo nước, có directory định tuyến, nên đường nóng chỉ đụng một shard | 01-data-storage-strategy-walkthrough: "Search theo city, giữ phòng chỉ đụng 1 shard"<br>01-data-storage-strategy-walkthrough: "Cả 2 shard song song (PQ-24)"<br>01-data-storage-strategy-walkthrough: "một nước đông vẫn là hot shard"<br>01-data-storage-strategy-walkthrough: "2 ký tự đầu" |
| Scalability S2 | Ở tầng service, Search tăng quy mô tách khỏi Booking nhờ read model riêng | 02-system-context-and-service-decomposition-rationale: "Search scale độc lập với Booking"<br>01-service-decomposition-walkthrough: "Search (document FTS)" |
| Scalability L1 | Tầng dữ liệu không tăng riêng được: mọi kho nằm trên một VM không nâng được | 01-data-storage-strategy-walkthrough: "Hiện cùng một VM nên **chưa** tách tải thật"<br>01-data-storage-strategy-walkthrough: "Tài khoản B đã dùng hết 8 vCPU"<br>02-pp-team: "CPU 18% ở demo, 50% ở trần contract, mức cao 111%"<br>01-data-storage-strategy-walkthrough: "trần contract 50 search/s vượt 2 vCPU"<br>01-data-storage-strategy-walkthrough: "3 truy vấn tìm kiếm cùng lúc mỗi shard mỗi instance"<br>01-data-storage-strategy-walkthrough: "(3) chuyển Elasticsearch sang máy khác" |
| Scalability L2 | Một API Gateway giữ bộ đếm rate limit trong bộ nhớ | 07-edge-security-resilience-rationale: "Thêm Gateway thứ hai phải chuyển bộ đếm sang Redis"<br>07-edge-security-resilience-rationale: "Gateway không giữ phiên"<br>07-edge-security-resilience-rationale: "Bộ đếm rate limit mất khi Gateway khởi động lại"<br>07-edge-security-resilience-rationale: "khóa tài khoản nằm ở Redis và DB" |
| Security S1 | Chỉ Account phát token, token tách nơi giữ và việc thu hồi fail-closed | 07-edge-security-resilience-rationale: "Chỉ Account phát token; XSS không lấy được refresh token"<br>01-edge-security-resilience-walkthrough: "15 phút"<br>01-edge-security-resilience-walkthrough: "7 ngày"<br>01-edge-security-resilience-walkthrough: "Bộ nhớ JavaScript, mất khi tải lại trang"<br>01-edge-security-resilience-walkthrough: "Cookie `HttpOnly`, JavaScript không đọc được"<br>07-edge-security-resilience-rationale: "Token Revocation Store thành điểm phụ thuộc của mọi API cần đăng nhập"<br>07-edge-security-resilience-rationale: "trả `503`" |
| Security S2 | Quyền tối thiểu: mỗi service một credential database riêng | 01-data-storage-strategy-walkthrough: "Credential riêng mỗi service, key Redis băm PII"<br>01-data-storage-strategy-walkthrough: "Nhiều credential phải quản lý"<br>01-edge-security-resilience: "mở rộng TLS cho mọi kết nối giữa các VM của PP" |
| Security L1 | Bucket ảnh phòng và logo đọc công khai, URL không hết hạn | 01-service-decomposition-walkthrough: "bucket **public-read** qua domain công khai: trình duyệt và CP tải ảnh bằng URL không hết hạn"<br>01-service-decomposition-walkthrough: "mỗi service một access key chỉ có quyền trên bucket của mình"<br>01-service-decomposition-walkthrough: "bản cũ dùng URL có chữ ký 1 h" |
| Security L2 | Partner được xác thực bằng một API key tĩnh dùng chung | contract: "A static shared API key has no expiry; rotation needs a coordinated redeploy of both teams"<br>01-edge-security-resilience: "lưu hash SHA-256, so sánh thời gian cố định, cho phép hai key cùng lúc khi xoay"<br>01-edge-security-resilience: "`401`" |
| Performance S1 | Trang kết quả tìm kiếm được cache và vô hiệu hóa theo phiên bản city | 01-data-storage-strategy-walkthrough: "đổi phiên bản, trang cũ không còn ai đọc và tự hết hạn sau 60 s"<br>01-data-storage-strategy-walkthrough: "Cache search vô hiệu hóa theo **phiên bản city**" |
| Performance S2 | Frontend tải code theo route | 02-frontend-architecture-rationale: "Tải theo route"<br>02-frontend-architecture-rationale: "Thêm một lượt refresh khi mở trang" |
| Performance L1 | Cái giá của read model có cache: kết quả có thể trễ, lặp hoặc sót giữa các trang | 01-data-storage-strategy-walkthrough: "một provider chuyển qua ranh giới cursor có thể bị lặp hoặc bỏ sót"<br>01-data-storage-strategy-walkthrough: "Tải lại từ trang đầu để lấy thứ tự theo dữ liệu hiện tại"<br>contract: "Cached search pages and rating snapshots can be up to 60 seconds and 10 minutes stale" |
| Performance L2 | Mỗi request cần đăng nhập tốn hai lớp mật mã và một lượt đi tới kho thu hồi | 07-edge-security-resilience-rationale: "Hai lớp mật mã và một vòng mạng Máy 4 ↔ Máy 6 mỗi request"<br>07-edge-security-resilience-rationale: "Gateway kiểm token không gọi Account"<br>01-edge-security-resilience: "timeout 100 ms, breaker riêng" |

### Câu nguồn cho đoạn D16

Nguồn ở repo CP, script kiểm của D17 không đọc được nên reviewer đối chiếu tay.

| Điểm | Câu trong nguồn |
|---|---|
| Maintainability S1, Extensibility S2 | [CP issue #6](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/6): "No other table is shared: every link between CP and PP is a reference by ID (BE-U03)"<br>[CP issue #6](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/6): "CP's stubs of PP tables are confirmed: `provider_account` (`provider_id`), `reservation` (`booking_id`), `room_listing` (`room_id`), and also `booking_quote` (`quote_id`)" |
| Scalability S1 | [CP SDD identity](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/blob/main/technical-documents/sdd/14-identity-service-data-model.md): "Yes, by `country_code` through `country_shard_map`"<br>[CP SDD review](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/blob/main/technical-documents/sdd/01-review-service-data-model.md): "Reviews are sharded by `providerId` across three PostgreSQL shard databases" |

Năm tên bảng trùng ở Maintainability S1 lấy bằng cách so tên bảng giữa file gộp nháp của CP và ERD gộp của PP.

## 5. Còn lại

| Việc | Trạng thái |
|---|---|
| Bách review D17 (DoD D3) | ⏳ Đã yêu cầu review ở [PR #101](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/101) ngày 2026-11-29 |
| DoD #77 "kiểm prompt với Bách trước khi làm" | ⚪ **Chưa thực hiện**; làm theo quyết định của Tran Nhat Minh ngày 2026-11-29 |
| Commit, PR, link vào issue #77 | ✅ [PR #101](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/101) (base `main` từ khi PR #92 merge, nhắc #77); 2026-12-02 merge `main` vào nhánh, gỡ 5 conflict |
| Bổ sung ví dụ D16 | 🟡 2026-11-29 thêm ví dụ ở Maintainability S1, Extensibility S2, Scalability S1 từ bản đang gộp; ✅ [CP PR #126](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/pull/126) merge 2026-12-01; 2026-12-02 đã đối chiếu ba đoạn với bản gộp đã merge |
| Câu hỏi mở mới | Không phát sinh câu mới; các phụ thuộc đã có mã trong sổ PQ |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/00-index|D17]] · [[design-rationales/architecture-design-rationales/13-quality-attribute-justification-rationale|Rationale 13]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]]
