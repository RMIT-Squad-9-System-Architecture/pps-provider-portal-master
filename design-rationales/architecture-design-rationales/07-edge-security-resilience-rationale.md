---
tags: [design-rationale, architecture, api-gateway, service-discovery, security, resilience, milestone-1, pps]
aliases: [Edge Security Resilience Rationale, Rationale D07]
status: approved
created: 2026-11-25
---
# 🛡️ Edge, Security & Resilience (D07) - Design Rationale

> [!abstract] Tóm tắt
> Ghi lý do của D07. **Đã chốt** (Tran Dinh Hai, 2026-11-25): E1 - Token Revocation Store lỗi thì từ chối, trả `503`; E2 - access JWE 15 phút trong bộ nhớ, refresh token 7 ngày trong cookie HttpOnly. **Team duyệt 2026-11-28** (PQ-61): E3 → E13 theo đề xuất (JWE có chữ ký, thu hồi theo phiên, refresh, rate limit, breaker theo instance, gửi lại, Eureka, readiness, quota, partner, khóa tài khoản). CP đồng ý quota E11 (K75) và mã `503` cho PP-API-01 (K74) ngày 2026-11-28. Con số cấu hình chưa đo.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · ← Prev [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Data Storage Strategy]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định và đề xuất]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái phê duyệt]] |
| 7 | [[#7. Sửa sơ đồ 2026-11-30]] |
| 8 | [[#8. Route cho Search 2026-12-01]] |
| 9 | [[#9. Timeout của client web 2026-12-25]] |
| 10 | [[#10. Thứ tự đếm RL-8 và breaker theo instance 2026-12-25]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | BE-U04 → BE-U08, PP-LOGIN-S01, M01 → M04, U01 → U04, U06, PP-BOOK-U01, INT-M03, BE-S03, BE-M05 |
| Đầu vào | D03 R7, R13; D04 R11, R12; D05 §8, §9 và PQ-44; D06 §3, §8; contract PR #3 `05b3393` |
| Vấn đề | (1) D03 R7 và D05 §8 để D07 chốt cách Gateway dùng Token Revocation Store khi nó lỗi. (2) Chưa có thời hạn và nơi giữ token. (3) Breaker theo route của tutorial chặn nhầm instance khỏe. (4) Eureka self-preservation giữ instance chết trong cluster nhỏ. (5) Một shard lỗi có thể làm cả service bị coi là hỏng. (6) D06 tách 7 principal nên quota 5 MiB/s phải chia lại |
| Nguồn quyết định | Trao đổi với Tran Dinh Hai ngày 2026-11-25 (S1-29, issue #78) |

Giải thích và sơ đồ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Walkthrough]]. Con số: [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]].

## 2. Quyết định và đề xuất

| # | Nội dung | Vì sao | Trạng thái |
|---|---|---|---|
| E1 | Token Revocation Store lỗi thì **fail-closed**: request mang JWE nhận `503 AUTH_STATE_UNAVAILABLE` | PP-LOGIN-M03 bắt từ chối token đã thu hồi; không kiểm được thì không hứa được | ✅ Tran Dinh Hai 2026-11-25 |
| E2 | Access JWE **15 phút** trong bộ nhớ FE; refresh token **7 ngày** trong cookie HttpOnly; FE và Gateway cùng domain gốc, có CORS | XSS không đọc được refresh token; PP-LOGIN-U02 | ✅ Tran Dinh Hai 2026-11-25 |
| E3 | JWE bọc một JWT ký ES256 (sign-then-encrypt); chỉ Account giữ khóa ký | Có khóa giải mã đối xứng là tạo được token; chữ ký chặn việc đó | ✅ Team PP 2026-11-28 (PQ-61) |
| E4 | Logout **luôn thu hồi cả phiên**: ghi `revoked:{jti}` và `revoked:sid:{familyId}`; key `revoked:ready` báo store đã sẵn sàng; Account ghi lại `sid` từ DB | Một phiên có nhiều access token còn hạn; Redis rỗng không được hiểu là "chưa ai bị thu hồi" | ✅ Team PP 2026-11-28 (PQ-61). Bách, Minh đề nghị chỉ xóa token ở client; Tran Dinh Hai giữ E4 vì PP-LOGIN-M03, M04 (Medium) bắt thu hồi JWE bằng một Redis riêng khi logout. Frontend vẫn bỏ token khỏi bộ nhớ khi logout (E2) |
| E5 | Refresh xoay vòng, hạn 7 ngày tính từ lúc đăng nhập; dùng lại trong 10 s trả `409`, quá 10 s thu hồi family | Hai tab cùng refresh không được làm mất phiên, mà vẫn phát hiện token bị đánh cắp | ✅ Team PP 2026-11-28 (PQ-61), theo đề xuất: xoay vòng refresh token và phát hiện dùng lại, đúng thực hành tốt của OAuth 2.0 Security BCP (RFC 9700) |
| E6 | Rate limit REST bằng cửa sổ trượt **trong bộ nhớ** Gateway; Kafka dùng quota broker | Một Gateway nên chính xác; giữ đúng 4 Redis đã chốt; giống cách CP hiểu BE-U04 | ✅ Team PP 2026-11-28 (PQ-61) |
| E7 | Circuit breaker **theo từng instance** | PP-LOGIN-U06 đòi tiếp tục phục vụ qua đích khỏe | ✅ Team PP 2026-11-28 (PQ-61) |
| E8 | Gateway chỉ gửi lại thao tác ghi khi **chắc chắn chưa tới** | Không nhân đôi hiệu ứng | ✅ Team PP 2026-11-28 (PQ-61) |
| E9 | Eureka credential theo tên ứng dụng; tắt self-preservation | Service bị chiếm không giả được service khác; cluster 10 instance | ✅ Team PP 2026-11-28 (PQ-61) |
| E10 | Readiness không gồm DB; `503` do phụ thuộc không tính vào breaker | Một shard chết không kéo theo nước kia | ✅ Team PP 2026-11-28 (PQ-61) |
| E11 | Chia 5 MiB/s cho 7 principal, tổng không vượt trần | Kafka tính quota riêng từng principal | ✅ CP K75 (2026-11-28) |
| E12 | API partner: kiểm key ở Gateway, Gateway chứng minh mình với service bằng secret riêng | Service không tin header partner từ nguồn khác Gateway | ✅ Team PP 2026-11-28 (PQ-61) |
| E13 | Khóa tài khoản **không** thu hồi phiên đang mở | Tránh biến PP-LOGIN-M02 thành công cụ đá người khác ra | ✅ Team PP 2026-11-28 (PQ-61) |

## 3. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án | Vì sao không chọn |
|---|---|---|
| E1 | Fail-open tới khi access token hết hạn | Token đã logout vẫn dùng được, trái PP-LOGIN-M03 |
| E1 | Đọc cho qua, ghi chặn | Vẫn vi phạm M03 ở phần đọc, thêm luật khó giải trình |
| E1 | Gateway gọi Account khi Redis lỗi | Account thành điểm nghẽn của mọi request (D03 R7 đã loại) |
| E2 | Cả hai token ở `localStorage` | Một lỗi XSS lấy được phiên 7 ngày |
| E2 | Cả hai token ở cookie HttpOnly | Mọi API phải chống CSRF; Gateway phải đọc JWE từ cookie |
| E3 | JWE đối xứng không chữ ký | 6 thành phần giữ khóa đều tạo được token |
| E3 | JWE bất đối xứng (RSA-OAEP) không chữ ký | Ai có khóa **công khai** cũng tạo được token |
| E3 | Chỉ Gateway giải mã, gửi danh tính bằng header | Trái CP K32, D03 R7; vào được mạng nội bộ là giả được |
| E4 | Chỉ `revoked:{jti}` | Token cũ hơn cùng phiên vẫn dùng được |
| E4 | Mất dữ liệu Redis thì xoay khóa JWE | Đăng xuất mọi người, cần thao tác tay |
| E5 | Thu hồi family ngay khi token cũ được dùng lại | Hai tab cùng refresh là mất phiên |
| E5 | Gia hạn 7 ngày mỗi lần refresh | Phiên sống vô hạn |
| E6 | Redis riêng cho rate limit | Thêm instance, thêm phụ thuộc cho mọi request; chỉ cần khi có Gateway thứ hai |
| E6 | Token bucket | Contract ghi cửa sổ trượt |
| E7 | Một breaker mỗi route (tutorial W8) | Một instance treo chặn cả instance khỏe |
| E7 | Chỉ dựa vào Eureka | Eureka phát hiện chậm hàng chục giây, và không phát hiện instance treo mà vẫn heartbeat |
| E8 | Gửi lại mọi lỗi | Đếm login sai hai lần, duyệt hai lần |
| E9 | Một mật khẩu Eureka chung | Một service bị chiếm đăng ký được tên service khác |
| E9 | Giữ self-preservation | Tắt một máy là mất 50% heartbeat, Eureka giữ instance chết |
| E10 | Readiness kiểm mọi DB | `booking_vn` chết làm cả hai instance bị loại |
| E11 | Mỗi principal 5 MiB/s | Tổng 35 MiB/s, vượt ý định của contract |
| E11 | Một principal PP chung | Giữ làm đường lùi nếu CP yêu cầu; một credential lộ là mất quyền của cả PP |
| E4, Forum D04 | Chép `jti`, `sid` ra protected header của JWE để tra thu hồi trước khi giải mã | Đúng nghĩa đen câu "You shall not decrypt a token if you know it is already logged out", nhưng phải sửa E3 đã duyệt, lộ hai UUID và token rác cũng gây một lần tra Redis. Tran Dinh Hai chọn giữ thiết kế ngày 2026-11-29 |
| E4, Forum D04 | Tra thu hồi theo SHA-256 của chuỗi token | Thu hồi cả phiên không có chuỗi token trong tay, phải lưu hash của mọi token đã cấp |

**Redis mất dữ liệu (E4).** Key `revoked:{jti}` mất và không dựng lại được vì DB không lưu `jti`. Không có khe hở: không có thao tác nào chỉ thu hồi một `jti`, mọi lần thu hồi đều ghi `refresh_token.revoked_at` cho cả family trong DB, nên `revoked:sid:{familyId}` dựng lại được và token mang `sid` đó vẫn bị từ chối. Trong lúc chưa dựng xong, thiếu `revoked:ready` nên Gateway trả `503`.

## 4. Trade-off và rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Token Revocation Store thành điểm phụ thuộc của mọi API cần đăng nhập | AOF, Docker tự khởi động lại, timeout ngắn và breaker để trả `503` nhanh; nói thẳng khi vấn đáp |
| Logout lúc Redis lỗi có khe hở tối đa 10 s sau khi Redis chạy lại | Trả `503`, không báo thành công; refresh token đã chết trong DB |
| Cần domain thật cho cookie (PQ-106) | Domain vốn đã bắt buộc cho Google SSO |
| Token lớn hơn JWE thường vì bọc hai lớp | Ít claim; giới hạn header 8 KB; đo ở GĐ2 |
| Nhiều khóa và secret phải quản lý | Khai báo tên ở DevOps registry; hai `kid` song song khi xoay |
| Breaker theo instance phải tự viết filter | Dùng Resilience4j registry; test instance treo và instance tắt |
| Bộ đếm rate limit mất khi Gateway khởi động lại | Chấp nhận; khóa tài khoản nằm ở Redis và DB nên không mất |
| `423 ACCOUNT_LOCKED` cho biết tài khoản tồn tại | Chấp nhận để provider biết vì sao không vào được; chỉ lộ sau 5 lần sai |
| Gateway, Máy 4 là điểm lỗi đơn | Trade-off đã ghi ở D03 R13, DEP-U04 |
| Con số (timeout, ngưỡng, quota) chưa đo | Đặt thành cấu hình; đo ở GĐ2 |

## 5. Tác động tới quality attributes

| Thuộc tính | Tốt | Xấu |
|---|---|---|
| Security | Chỉ Account phát token; XSS không lấy được refresh token; credential theo từng service | Nhiều khóa phải bảo vệ và xoay |
| Resilience | Instance treo, shard chết, Eureka chết đều được cô lập | Fail-closed phụ thuộc Redis; Gateway x 1 |
| Performance | Gateway kiểm token không gọi Account; một lượt Redis mỗi request | Hai lớp mật mã và một vòng mạng Máy 4 ↔ Máy 6 mỗi request |
| Scalability | Gateway không giữ phiên | Thêm Gateway thứ hai phải chuyển bộ đếm sang Redis |
| Maintainability | Một chỗ định nghĩa route, mã lỗi, ngưỡng | Filter breaker và readiness tự viết |
| Extensibility | Thêm service là thêm route và user Eureka | Service mới phải xin khóa giải mã |

## 6. Trạng thái phê duyệt

| Mục | Trạng thái |
|---|---|
| E1, E2 | ✅ Tran Dinh Hai 2026-11-25 |
| E3 → E10, E12, E13 | ✅ Team PP 2026-11-28 (PQ-61): theo đề xuất; E4 giữ nguyên (PP-LOGIN-M03, M04). Con số là mặc định, đo ở GĐ2 |
| E11 và quota chiều CP → PP | ✅ CP đồng ý 2026-11-28 (K75): 5 MiB/s là trần tổng mọi topic của PP; các principal của CP tổng 1 MiB/s, tính cả `cp.*`, `pms.*` |
| Mã `503` cho PP-API-01 | ✅ CP đồng ý 2026-11-28 (K74): `LOCATIONS_UNAVAILABLE` ở cả PP-API-01 và EXP-PP-01; contract PR #3 commit `bdbe8b7`, chờ merge |
| Forum D04: thu hồi JWE sau SSO (PP-LOGIN-M04) | ✅ Giảng viên xác nhận đúng giả định (ghi nhận 2026-11-29). Câu về giải mã token đã logout: nhóm giữ E3, E4; cách hiểu ở [[assignment-requirements/forum-qna/discussion-04/03-interpretation\|Forum D04]] §2 (Tran Dinh Hai 2026-11-29) |
| Prompt được Bách xem trước (DoD #78) | [CẦN ĐIỀN] |

## 7. Sửa sơ đồ 2026-11-30

Tran Dinh Hai sửa [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/02-edge-security-view.excalidraw\|Edge Security View]] thành v2, chờ team review. Không đổi quyết định E1 → E13.

| Thay đổi | Vì sao |
|---|---|
| Một trang dọc, chữ 16 px; bỏ khung luật E1 → E13 khỏi hình | Hình vào Phụ lục C của report: chữ còn khoảng 6,4 pt thay vì 1,8 pt. Luật đã có ở §2 |
| Loại, công nghệ và kênh ghi như D08 | Một thứ một tên ở mọi sơ đồ (ARCH-D06). TLS mọi chặng (D15 V5) nên không còn `[HTTP]` |
| Quota Kafka bỏ chữ "proposed" | E11 đã được CP đồng ý ngày 2026-11-28 (K75); report ghi "agreed with the CP" |
| Nhãn quan hệ dưới 6 từ; mũi tên vào giữa cạnh hộp | C4 Level Rules §1; cùng chuẩn với D09 v2 |

## 8. Route cho Search 2026-12-01

Tran Dinh Hai thêm theo [[assignment-requirements/clarifications/04-2026-11-30-room-search-requirement|CL-04]] (thầy sửa PP-SEARCH-S02: provider cũng tìm phòng, kèm rating và comment), chờ team review. Không đổi E1 → E13.

| Thay đổi | Vì sao |
|---|---|
| Gateway có route `/search/**` → Search, kiểm JWE, 5 s, chỉ đọc | Provider tìm phòng qua frontend; mọi lời gọi REST của frontend đi qua Gateway (BE-U05) |
| Search được cấp khóa giải mã JWE và kiểm chữ ký như 5 service có REST khác | Ba lớp phân quyền của §2 áp cho mọi service có route |
| Rate limit theo provider, breaker theo instance (D15 V6) dùng như các route khác | Search có 2 instance; một instance treo không chặn instance còn lại |
| Comment không đi qua Search mà qua `/ratings/**` có sẵn | Comment là dữ liệu của CP; Rating đã hỏi CP qua `rs.rating.reviews.*` |
| Lựa chọn đã loại: cho Search trả cả comment | Search phải gọi CP mỗi lần tìm, chậm và tăng tải Kafka; comment chỉ cần khi mở một provider |

## 9. Timeout của client web 2026-12-25

Tran Nhat Minh chốt: client web chờ lâu hơn Gateway, upload logo chờ 35 s khi Gateway chờ 30 s ([[technical-documents/sdd/01-edge-security-resilience#2. Route|SDD §2]]). Lý do: client tự cắt trước thì không nhận được câu trả lời của Gateway (kết quả hoặc `504 OUTCOME_UNKNOWN`), trong khi thao tác ghi có thể vẫn đang chạy và người dùng gửi lại lần nữa.

## 10. Thứ tự đếm RL-8 và breaker theo instance 2026-12-25

Theo cài đặt trong PR [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) (chưa merge), chờ team review. Không đổi E6, E7, E10. Cấu hình ở [[technical-documents/sdd/01-edge-security-resilience#10. Breaker, health check, Discovery|SDD §10]].

Tran Nhat Minh chấp nhận ngày 2026-12-25 hai cách hiểu: câu trả lời chậm của `/auth/sso/**`, `/ratings/**`, `/pms/**` không tính vào breaker, và `503` không có `X-Dependency-Failure` tính là lỗi. Cùng ngày, Tran Nhat Minh duyệt sửa hai chỗ tài liệu lệch code: khóa partner được kiểm **trước** giới hạn partner ([[technical-documents/sdd/01-edge-security-resilience#3. Filter và danh tính|SDD §3]]), và `GET` được gửi lại cả khi đứt kết nối (SDD §10).

| Điểm | Vì sao |
|---|---|
| RL-8 đếm sau cùng, chỉ request đã qua mọi bước kiểm riêng | Request bị từ chối của một client không dùng hết hạn mức chung của cả Gateway |
| `503` không có `X-Dependency-Failure` tính là lỗi instance | E10 chỉ miễn `503` do phụ thuộc, và header là cách service nói ra điều đó |
| `/auth/sso/**`, `/ratings/**`, `/pms/**`, hai route upload ảnh và mọi `503` có `X-Dependency-Failure` không tính độ chậm | Chờ Google, CP, PayPal, R2 hay một phụ thuộc không nói gì về instance, mà breaker mở thì chặn mọi route của instance đó. Trước khi sửa (2026-12-25), R2 chậm hoặc hàng đợi upload logo đủ để mở breaker của Account và chặn đăng nhập |
| Hết lượt gọi thử thì chuyển instance khác | Request chưa được gửi nên chuyển an toàn, kể cả thao tác ghi (E8) |

Đánh đổi của RL-8 đếm sau cùng: request sai token hoặc sai partner key không tính vào giới hạn nào (các route đó không giới hạn theo IP), nên client gửi sai liên tục chỉ nhận `401` mà không bị `429`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Walkthrough]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|System Context and Service Decomposition Rationale]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service Rationale]]
- [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Data Storage Strategy Rationale]]
- [[design-rationales/integration-design-rationales/03-messaging-integration-rationale|Messaging Integration Rationale]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]]
