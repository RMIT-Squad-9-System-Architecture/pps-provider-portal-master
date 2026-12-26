---
tags: [design-rationale, architecture, data-storage, sharding, full-text-search, redis, milestone-1, pps]
aliases: [Data Storage Strategy Rationale, Rationale D05]
status: approved
created: 2026-11-25
---
# 🗄️ Data Storage Strategy (D05) - Design Rationale

> [!abstract] Tóm tắt
> Ghi lý do của D05: 15 PostgreSQL tách theo shard và `global`, không hot standby, mọi kho ở Máy 6 (Q1, Q2, Q4, Q8 - **đã chốt 2026-11-25**, PS1 và PS2 ở rationale 04 sửa theo); Elasticsearch chỉ cho FTS `ANY` kèm đường lùi PostgreSQL (Q7); tên nhận chữ Latin và chữ Thái (Q3, sửa 2026-11-25); cache search theo phiên bản city (Q5). Các **giao thức ghi, đồng bộ và cache** (G1 → G11, PQ-48) và ngân sách CPU Máy 6, ngưỡng chuyển ES → B1 (G12, PQ-62) được **team PP duyệt theo đề xuất ngày 2026-11-30**; số CPU và ngưỡng vẫn là ước tính, đo ở GĐ2.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · ← Prev [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định]] |
| 3 | [[#3. Giao thức (đề xuất, team duyệt 2026-11-30)]] |
| 4 | [[#4. Lựa chọn thay thế đã cân nhắc]] |
| 5 | [[#5. Trade-off và rủi ro]] |
| 6 | [[#6. Tác động tới quality attributes]] |
| 7 | [[#7. Trạng thái phê duyệt]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | BE-U03, BE-M07, BE-M08, PP-REG-U03, PP-LOGIN-U03, U04, M04, PP-PROFILE-U01, U02, PP-SEARCH-*, PP-BOOK-*, INT-U02, U03 |
| Đầu vào | [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]] (PQ-22, PQ-27), PQ-43, [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Rationale 05]] (Máy 6), CL-01, [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]] |
| Vấn đề | (1) Rationale 04 đặt DB ở Máy 1, 2 còn phương án A đặt ở Máy 6 (PQ-119). (2) `global` chung instance `vn` nên mất `vn` thì `th` không tạo mới được. (3) D03 R10 và ERD v0.2 giả định ghi directory **cùng transaction** với shard, không còn đúng. (4) `ALL` là tìm chuỗi con, `TSVECTOR` không phục vụ được. (5) Key cache là hash nên không xóa được theo city. (6) Search thiếu đường tra `roomId` → shard, Catalogue thiếu `branchId` → shard, Account thiếu đường tra cho SSO và refresh token. (7) Provider Thái cần ghi tên bằng chữ Thái, mà chữ Thái viết liền không có dấu cách |
| Nguồn | Trao đổi từng câu với Tran Nhat Minh ngày 2026-11-25 (S1-26); plan qua hai lượt review kiến trúc |

Chi tiết thiết kế: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Walkthrough]].

## 2. Quyết định

| # | Quyết định | Vì sao | Trạng thái |
|---|---|---|---|
| Q1 | Shard `vn`, `th` là hai instance PostgreSQL | Một process chết chỉ mất một nước; chuyển máy bằng đổi connection string | ✅ (PQ-22) |
| Q2 | `global` là instance riêng; tổng **15 PostgreSQL** | `vn` chết không kéo theo `th`; directory nhẹ, sao lưu riêng | ✅ PQ-44: Tran Nhat Minh đề xuất, Tran Dinh Hai xác nhận 2026-11-25 (trực tiếp). Sửa PS1 |
| Q3 | Giữ VN + TH; tên provider / branch / phòng bằng chữ **Latin hoặc Thái**; `q` tiếng Thái tách từ bằng **ICU4J trong Search Service**; PostgreSQL là Search DB và phục vụ `ALL` bằng `pg_trgm` | Provider Thái dùng được tên thật; `ALL` là chuỗi con nên không cần tách từ; tách ở Search Service nên ES và B1 dùng cùng luật tính điểm trên dữ liệu đã đồng bộ, không cần plugin ES | ✅ Tran Nhat Minh 2026-11-25 (PQ-51), thay bản đầu (§2.1); báo CP, không phản đối (PQ-47 đóng 2026-12-02) |
| Q4 | **Không hot standby**; volume + WAL, tự khởi động lại, backup ngoài Máy 6 | Tránh promote thủ công và split-brain; PP-BOOK-U01 chỉ đòi dự phòng **service** | ✅ PQ-44 như Q2. Sửa PS2. **Là hạ mức so với PS2 bản đầu**, do người dùng quyết định (AGENTS §3b.3); không có ID Ultimo nào đòi standby DB |
| Q5 | Cache search vô hiệu hóa bằng `ver:{cityCode}` | Key chứa hash nên không xóa từng trang được; chặn luôn race "ghi lại trang cũ" | ✅ Tran Nhat Minh 2026-11-25 |
| Q6 | D05 = walkthrough + rationale + đồng bộ note; **SDD và ERD v03 làm sau** | Kịp hạn 21:00; ERD v03 chỉ sinh một lần (PQ-38) | ✅ Tran Nhat Minh 2026-11-25 |
| Q7 | `ANY` dùng Elasticsearch 1 node; lỗi thì FTS PostgreSQL (B1) | Tách phần khớp chữ khỏi Search DB; mất ES vẫn phục vụ bằng B1; đổi engine giữa trang có thể lặp hoặc sót provider khi index còn trễ | ✅ Tran Nhat Minh 2026-11-25 |
| Q8 | Mọi DB, Redis, ES ở **Máy 6** | Hệ quả của Q2 + Q4 và phương án A; tắt Máy 1 / 2 không mất DB | ✅ PQ-119 phương án (d), như Q2 |

**Ngoại lệ AGENTS §4.2:** `technical-documents/sdd/` **không** cập nhật cùng đợt theo Q6; viết sau ở [[technical-documents/sdd/02-data-storage\|SDD Data Storage]] (PQ-49, 2026-12-02).

### 2.1. Lịch sử Q3

| Bản | Nội dung nguyên văn | Trạng thái |
|---|---|---|
| Đầu (2026-11-25) | "Giữ VN + TH; tên chữ Latin; PostgreSQL là Search DB và phục vụ `ALL` bằng `pg_trgm`" - vì sao: "Một cách chuẩn hóa tên cho hai nước; không cần tách từ tiếng Thái" | ♻ Thay cùng ngày |
| Hiện tại (2026-11-25) | Như dòng Q3 ở trên. Tran Nhat Minh nêu vì FTS đã có Elasticsearch; khi phân tích thấy ES chưa đủ (`ALL` và B1 vẫn ở PostgreSQL) nên chọn tách từ ở Search Service | ✅ |

## 3. Giao thức (đề xuất, team duyệt 2026-11-30)

| # | Giao thức | Mục D05 |
|---|---|---|
| G1 | Directory ghi trước với `PENDING` + `lease_until`; finalize đọc lại; job **kiểm shard trước khi xóa**; reconciler mặc định **dựng lại**, không xóa | §5.1 |
| G2 | Token mang `providerId`; `sso_subject` UK trong directory → không broadcast | §5.1 |
| G3 | SM-04 chỉ mở khi không còn lần chuyển chưa xong (partial unique index); lease + `transaction_timeout` chặn worker chậm; đóng băng bằng `migrating_to` + khóa dòng cho **mọi ghi**; rollback và switch loại trừ nhau bằng CAS `shard_migration`; `ROLLING_BACK` giữ quyền độc chiếm qua cleanup, TX-G cuối mới khôi phục directory và đặt `ROLLED_BACK`; switch directory và outbox cùng transaction global | §5.2 |
| G4 | `bookingId` sinh từ khóa của nguồn và thao tác; TX-G đầu tiên cố định shard và `request_fingerprint`. Retry khớp payload dùng lại shard, còn request xung đột bị từ chối. Giữ directory trong lúc đối soát vì đổi shard dựa vào timeout có thể tạo hai hold khi giao dịch cũ commit muộn. Kiểm chứng binding trước khi mở ghi sau restore | §5.3 |
| G5 | `request_response` lưu `OK` và lỗi nghiệp vụ terminal. D06 đề xuất claim khóa theo nguồn, operation và ID nghiệp vụ trong TX-S, kiểm payload, lưu kết quả cùng hiệu ứng và bọc lại theo correlation hiện tại. Semantics cùng khóa hoặc đổi correlation: phía PP đã duyệt (PQ-52, 2026-11-30), phía CP đã đồng ý (PQ-53, 2026-12-03) | §5.3 |
| G6 | Bảng dẫn xuất ở global chỉ đi qua outbox của shard | §5.4 |
| G7 | Projection dùng group riêng mỗi shard, `provider-changed` upsert mọi shard, cha chưa đến ghi `parked_event`; request/response dùng group chung theo service. D06 đề xuất năm topic full-state compact, thứ tự append qua canonical publisher có fencing và quy trình dựng lại theo watermark hoặc generation mới (PQ-52) | §6.1–6.3 |
| G8 | `ANY` = hợp phòng ES và phòng khớp bộ lọc, `bit_or` theo provider, không cắt | §7.3 |
| G9 | Cursor không gắn engine; `description` bỏ khỏi FTS ở cả hai engine | §7.4, §7.5 |
| G10 | ES đồng bộ bằng đọc lại PostgreSQL + `external_gte`; tăng phiên bản hai lần | §7.6, §8.2 |
| G11 | Luật ký tự chi tiết của tên; chuẩn hóa chỉ bỏ U+0300 → U+036F; ICU4J chỉ tách phần Thái của `q`, khớp chuỗi con trên `name_normalized` ở cả ES (`wildcard`) và B1 (`LIKE`); tối đa 50 term; sắp xếp tên theo `COLLATE "C"` | §7.1, §7.3, §7.4 |

### 3.1. Dựng lại bản sao theo D06

Khi DB đọc mất và nguồn/log lành, replay từ đầu đến watermark trên projection trống hoặc đã chứng minh đủ tập key, với inbox phù hợp và kiểm phiên bản. Khi nguồn rollback hoặc mất Kafka, đề xuất fence writer/routing cũ, đối soát dữ liệu ngoài RPO, phát snapshot nguồn vào topic generation mới, dựng staging và kiểm key, phiên bản cùng watermark trước cutover. Phạm vi M2: khi mất Máy 6 thì không dựng lại (D15 V11, PQ-63, 2026-11-28). Dùng trạng thái đối tượng để biểu diễn xóa. Luồng trạng thái booking PMS là sự kiện giữ theo thời gian. Hiệu ứng bên ngoài và lịch sử request/outcome được đối soát riêng. PQ-52 giữ phần giao thức này ở trạng thái đề xuất. RPO và runbook triển khai thuộc PQ-50/D15.

### 3.2. G12 - Ngưỡng chuyển ES → B1 và ngân sách CPU (đề xuất 2026-11-26, duyệt 2026-11-30, PQ-62)

Nguồn: Tran Nhat Minh yêu cầu (trao đổi trực tiếp, 2026-11-25) tính CPU cho Máy 6 (trước đó D05 chỉ có RAM) và đặt ngưỡng để ES quá chậm thì **đổi hẳn** sang B1. Con số cụ thể là đề xuất của D05.

| Điểm | Đề xuất | Vì sao | Mục D05 |
|---|---|---|---|
| CPU Máy 6 | 0.35 vCPU ở tải demo, 1.0 / 2 vCPU ở trần contract (mức cơ sở); mức cao 2.21 vượt máy | Có công thức và giả định riêng từng thao tác nên đo xong chỉ thay số | §3.2 |
| `cpus`, `cpu_shares` | ES 256, DB của Search và các service khác 512, DB của Booking / Account và Redis 1024 | Thiếu CPU thì phần có đường lùi chậm trước, giữ phòng và tiền chậm sau cùng | §3.2 |
| Ba mức | Từng request → breaker tạm 30 s → cờ B1 hẳn trong bảng `search_engine_flag` của shard | Chờ ES hết giờ rồi mới B1 tốn hơn B1 khoảng 36% CPU, nên không thể để request nào cũng thử ES | §7.8 |
| Ngưỡng vào | 50% lỗi hoặc chậm > 200 ms trong 20 lần gọi; mở 3 lần / 10 phút hoặc ≥ 20% chậm suốt 5 phút; outbox indexer trễ > 45 s | Bắt được "chậm mà không lỗi" và "nhanh mà dữ liệu cũ" | §7.8 |
| Ngưỡng ra | ≥ 15 phút, 20 lần thử < 100 ms; chuyển lần hai trong 60 phút thì người vận hành gỡ | Không nhảy qua lại giữa hai engine | §7.8 |
| Bảo vệ B1 | Trần bulkhead tìm kiếm trừ 1 (3 → 2) mỗi shard mỗi instance, vượt thì `SEARCH_UNAVAILABLE` `retryable` | B1 không rẻ hơn ES và chung PostgreSQL với `ALL` | §7.8 |

## 4. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án | Vì sao không chọn |
|---|---|---|
| Bố trí | (a) `vn` Máy 1, `th` Máy 2, `global` chung `vn`, standby chéo (PS1, PS2 bản đầu) | Tắt Máy 1 thì Account, Catalogue, Search của `vn` và `global` ngừng; promote thủ công. **Ưu điểm mất đi:** cô lập máy thật, Booking có standby |
| Bố trí | (b) bản chính Máy 6, standby Booking ở Máy 1, 2 (khuyến nghị cũ của PQ-119) | Cứu được Booking khi mất Máy 6, nhưng thêm promote thủ công và split-brain cho một service trong khi Account, Redis vẫn mất |
| Bố trí | (c) bỏ Máy 6 | Trái phương án A (PQ-104) |
| `global` | Schema chung instance `vn`; thêm bản sao đọc ở `th` | `vn` chết thì `th` không ghi được; bản sao đọc vẫn không cho tạo mới |
| `ANY` | FTS PostgreSQL là đường chính | Không trễ, ít thành phần hơn; người dùng chọn ES, giữ phương án này làm B1 |
| `ANY` | ES tự lọc còn phòng | Reindex mỗi lần đặt phòng |
| `ANY` | ES 2 node | Cụm 2 node không chịu được mất node bất kỳ (tài liệu Elasticsearch 8.19); 3 node không đủ RAM |
| ES chậm | Chỉ có timeout + breaker (bản trước) | Breaker thử lại ES mỗi 30 s mãi mãi; ES chậm kéo dài thì vẫn có request phải chờ |
| ES chậm | Quyết định theo CPU của Máy 6 | Service không tự đo được, và B1 không rẻ hơn nên CPU cao không có nghĩa là nên đổi engine |
| ES chậm | `FORCED_OPEN` của Resilience4j | Chỉ có hiệu lực trong một process; hai instance Search có thể lệch nhau |
| ES chậm | Cờ B1 chỉ để ở Redis | Redis mất dữ liệu thì mất `REBUILD`, `MANUAL`; ES phục vụ index dựng dở |
| ES chậm | p95 > 200 ms trong 10 phút | 5% lần gọi chậm đã đủ, ES khựng khoảng 30 s là khóa B1 15 phút |
| ES chậm | Tự quay lại ES không giới hạn số lần | Lần thử chạy lúc ES rỗi nên đạt, có tải lại chậm: nhảy qua lại |
| ES chậm | Cắt bớt term hoặc kết quả khi B1 quá tải | Sai kết quả; D05 chọn chậm hoặc trả lỗi `retryable` thay vì sai |
| Cache | Set các key theo city rồi xóa | Race: người đọc ghi lại trang cũ sau khi xóa |
| Cache | Chỉ TTL 60 s | Trái contract "evicts the cached pages of its city" |
| Ghi hai nơi | Two-phase commit (`PREPARE TRANSACTION`) | Global hoặc shard treo thì giữ khóa vô hạn, cần transaction manager |
| Ghi hai nơi | Shard trước, directory sau | Crash giữa chừng thì có booking không ai tìm được |
| Quốc gia | VN + SG | Chỉ lợi phần tách từ; ICU4J đã lo phần này |
| Tên tiếng Thái | Chỉ cho chữ Latin (Q3 bản đầu) | Provider Thái phải phiên âm tên, khách Thái không tìm được bằng chữ Thái |
| Tên tiếng Thái | Tokenizer `thai` có sẵn của ES | Dùng thuật toán của Java: thử JDK 21, `รีสอร์ท` bị cắt thành 3 mảnh; B1 không có bộ tách này nên lệch điểm, cursor (G9) hỏng. Ngoài ra thuật toán này cần module `jdk.localedata`, ICU4J mang sẵn từ điển |
| Tên tiếng Thái | Plugin `analysis-icu` trong ES | Thêm plugin vào image ES; B1 vẫn không tách được từ Thái |
| Tên tiếng Thái | ICU4J tách cả tên lẫn `q`, so từ bằng nhau | Thử 32 lượt chỉ ra 26; từ mượn trong tên bị cắt sai; nâng ICU4J phải dựng lại index |
| Tên tiếng Thái | Bắt nhập thêm tên Latin ở cột riêng | Thêm cột và sửa contract; chỉ để FE gợi ý ghi cả hai trong một tên |

## 5. Trade-off và rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Máy 6 là điểm lỗi đơn của toàn PP | Volume + backup ngoài máy + snapshot; nói thẳng khi vấn đáp; PQ-50 chốt chu kỳ backup |
| `global` của một service chết thì hai nước không tạo mới được | Redis che phần đọc; instance nhỏ, khởi động nhanh |
| `vn`, `th` chung VM nên **mất luận điểm "tách máy thật"** của PS1 bản đầu | Chuyển shard chỉ đổi connection string; ghi đúng sự thật ở D17 |
| 20 container trên 2 vCPU (hai luồng của một core) | Ước tính ~6.6 / 8 GB, chưa gồm Ops Agent; CPU 0.35 vCPU ở demo, 1.0 ở trần contract, **mức cao vượt máy** (D05 §3.2). **Phải đo ở GĐ2**; giới hạn RAM / CPU, pool nhỏ, bulkhead Search. Máy 6 không nâng tại chỗ được vì tài khoản B hết 8 vCPU |
| ES cùng Máy 6 nên gần như không giảm tổng CPU (13 so với 14 ms ở mức cơ sở) | Nói thẳng khi vấn đáp; ES chuyển sang máy khác chỉ đổi cấu hình. Đo thấy B1 nhanh bằng ES thì báo người dùng xem lại Q7 |
| Ngưỡng ES → B1 đặt trước khi có số đo | Mọi ngưỡng là cấu hình, hiệu chỉnh ở GĐ2 (D05 §7.8) |
| Đổi quốc gia chạy lâu hơn timeout 5 s của Gateway (Tran Nhat Minh chốt hướng 2026-12-25; số 4 s là 📝 giá trị cài đặt) | Request chờ tối đa 4 s rồi trả `503`, việc chuyển chạy tiếp trên worker riêng (D05 §5.2); đổi lại người dùng phải đọc lại hồ sơ để biết kết quả. Đã loại: chỉ ghi nợ (người dùng nhận `504` của Gateway), tăng timeout Gateway (lệch SDD) |
| Job chạy tiếp một lần chuyển chưa đóng băng thì đổi nước mà mất các trường mới khác (tái hiện 2026-12-25; Tran Nhat Minh chốt cùng ngày) | Job rollback lần chuyển đó, người dùng lưu lại (D05 §5.2). Đã loại: chỉ ghi nợ; lưu giá trị mới ngay ở bước 1 (thêm cột) |
| Giao thức nhiều bước dễ sai | Từng điểm lỗi ghi ở D05 §5; test crash giữa các bước ở M2 |
| Giải thích lựa chọn công nghệ FTS | Giảng viên xác nhận được dùng Elasticsearch cho PP-SEARCH-M01. Trình bày cách Elasticsearch xử lý khớp chữ cho `ANY`, cách dựng lại chỉ mục từ PostgreSQL và đường lùi B1. [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]] |
| ERD v03 nở phạm vi | PQ-46 báo Bách trước khi sinh lại hình |
| Khớp chuỗi con tiếng Thái cho thêm kết quả gần đúng (`ตา` khớp trong từ dài hơn) | Bỏ mảnh vụn, sắp theo `matchScore`; chấp nhận vì `ALL` vốn cũng là chuỗi con |
| Mẫu thử tách từ nhỏ (12 tên, nhóm tự soạn) | Đo lại bằng dữ liệu seed ở GĐ2; không đạt thì chỉ sửa `SearchTermParser` |
| Tên Thái và phiên âm Latin không tìm chéo được | FE gợi ý ghi cả hai, ví dụ `Baan Suan (บ้านสวน)` |

## 6. Tác động tới quality attributes

| Thuộc tính | Tác động |
|---|---|
| Performance | Tốt: một shard mỗi request, cache theo phiên bản, ES tách khớp chữ khỏi process PostgreSQL. Xấu: tranh tài nguyên một VM, ES gần như không giảm tổng CPU |
| Scalability | Mỗi shard là datasource riêng; chưa tách tải máy ở M2 |
| Availability | Cô lập process theo nước, có đường lùi ES / Redis và ngưỡng chuyển hẳn khi ES chậm; mất Máy 6 thì dừng |
| Reliability | Bù trừ, reconciler, kết quả terminal theo khóa nghiệp vụ có phạm vi và correlation để ghép response; bản sao có quy trình dựng lại theo tình huống (PQ-52) |
| Security | Credential theo service, key cache băm PII, backup ở nơi private |
| Maintainability | Một kiểu vận hành, một bộ tách term cho hai engine; đổi lại nhiều instance, đồng bộ ES, thêm ICU4J |
| Usability | Nhập và tìm được tên tiếng Thái; không tìm chéo chữ Thái với phiên âm |

## 7. Trạng thái phê duyệt

| Hạng mục | Trạng thái |
|---|---|
| Q1, Q2, Q4, Q8 | ✅ 2026-11-25 (PQ-22, PQ-44, PQ-119) |
| Q3, Q5, Q6, Q7 | ✅ Tran Nhat Minh 2026-11-25 (Q3 sửa cùng ngày, PQ-51) |
| Dùng Elasticsearch cho PP-SEARCH-M01 | ✅ Giảng viên xác nhận ([[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]], PQ-56). Nhóm cần giải thích lựa chọn |
| G1 → G11 | ✅ Team PP duyệt 2026-11-30 theo đề xuất (PQ-48); reviewer PR: Luong Chi Bach |
| G12, ngân sách CPU, ngưỡng vận hành | ✅ Team PP duyệt 2026-11-30 theo đề xuất (PQ-62) · 📝 số ước tính, đo ở GĐ2 |
| Giao thức bổ sung từ D06 | ✅ PQ-52 (PP, 2026-11-30), PQ-54 (ERD, 2026-12-02) · ✅ PQ-53 (CP đồng ý 2026-12-03) |
| SDD, ERD v03 | ✅ PQ-49 (SDD, 2026-12-02) · ✅ PQ-46 (2026-12-02; vẽ ERD ở #13) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06]]: thay đổi giao thức phục hồi và idempotency đề xuất
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Walkthrough]]
- [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Physical Shard Rationale]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service Rationale]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/01-d04-data-model-handoff|HO-M1-03]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]]
