---
design: D14
tags: [design-rationale, architecture, c4, sequence, milestone-1, pps]
aliases: [D14 Feature Flow Traces Rationale, Rationale 10]
updated: 2026-11-28
---
# D14 - Feature Flow Traces Rationale

> [!abstract] Tóm tắt
> D14 dùng sáu sơ đồ Excalidraw, mỗi sơ đồ tập trung vào một luồng. S1 là luồng đầu cuối chính cho M1-P02. Bảng thông điệp ghi nguồn và mức duyệt cho từng bước để D17 sử dụng sơ đồ và D18 rà lại phần PMS.

**Điều hướng:** ⬆ [[design-rationales/architecture-design-rationales/00-index|Architecture Design Rationales]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index|D14]] · [[technical-documents/c4/09-sequence-feature-flows|Đặc tả 09]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]]

## 1. Bối cảnh

Yêu cầu M1-P02 cần bằng chứng truy vết luồng trong phần trình bày. [[c4-rules/02-c4-level-rules#2. Rule theo level|C4 Level Rules §2]] ưu tiên một luồng đầu cuối quan trọng với khoảng 12 thông điệp. D14 áp dụng quy tắc theo từng sơ đồ, giới hạn 14 thông điệp kể cả nhánh lỗi và chọn S1 làm luồng chính của cả bộ. S2 và S3 bổ sung kiểm tra phiên đăng nhập và failover. S4 trình bày đường lùi tìm kiếm. S5 và S6 làm rõ hai chiều tích hợp PMS mà [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02]] yêu cầu.

## 2. Quyết định Q0 → Q5

| Mã | Quyết định | Lựa chọn đã loại và lý do |
|---|---|---|
| Q0 | Bàn giao sơ đồ kèm đặc tả, walkthrough, rationale, handoff và cập nhật theo dõi cùng đợt | Đánh số bước trên D08/D09 hoặc hoãn rationale và handoff làm vết truy từ thiết kế nguồn tới tài liệu nhận khó theo dõi |
| Q1 | Vẽ S1 booking và escrow 🎁, S2 login/refresh/logout, S3 failover booking, S4 Elasticsearch → B1, S5 PMS tạo booking, S6 publish phòng. Đưa các luồng ứng viên còn lại vào walkthrough | Một sơ đồ thiếu vết cho các tình huống phục hồi và tích hợp PMS. Vẽ mọi ứng viên làm loãng phần trình bày |
| Q2 | Danh sách lifeline phẳng. Dùng container D08/D09, hệ thống ngoài và 2–4 component của service trọng tâm khi cần | Chỉ dùng container sẽ che trách nhiệm Listener, Service và Controller. Vẽ mọi component dài hơn giới hạn thông điệp |
| Q3 | Một khung `alt` cho mỗi sơ đồ, tối đa hai nhánh và 14 thông điệp. S3 và S4 tập trung vào tình huống lỗi | Chỉ vẽ luồng thuận bỏ mất hành vi cần kiểm chứng. Nhiều khung điều kiện làm khó đọc khi trình chiếu |
| Q4 | Một note 09 có sáu cặp Excalidraw/SVG `09-1` → `09-6`. Giữ số 07 cho S2-08 | Nhiều note sẽ lặp khung và phân tán vết truy. Một canvas gom sáu luồng khó đọc ở chiều rộng report |
| Q5 | Số thứ tự và động từ ngắn trên mũi tên. Nét liền là gọi đồng bộ, nét đứt là reply hoặc Kafka. Bảng thông điệp giữ topic, requirement, nguồn và trạng thái | Ghi toàn bộ tên topic và trạng thái trên mũi tên làm sơ đồ quá dày |
Số của Q4 đổi từ 08 sang 09 ngày 2026-11-28 theo yêu cầu người dùng, sau review PR #92 của Luong Chi Bach: `08` đã thuộc sơ đồ Deployment của D15 ([PR #89](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/89)). Không dùng `07` vì đã dành cho S2-08. Đổi số bên D14 (13 file) thay vì đổi D15 để không sửa nhánh của PR #89. Tên và nội dung bên trong hình không đổi.

## 3. Cách sinh và kiểm tra sơ đồ

| Phương án đã chọn | Lựa chọn đã cân nhắc | Đánh đổi |
|---|---|---|
| **G1** dùng generator bố cục cố định cho lifeline, phase và `alt` | G2 sửa router của D10, G3 vẽ thủ công | Thời gian đọc theo trục dọc và có thể sinh lại cả bộ từ đặc tả. Nếu luồng đổi nhiều, thứ tự lifeline và độ dài nhãn cần rà lại bằng bản render |
| **K1, rút gọn Kafka ở S4** | K1 vẽ broker ở mọi pha, K2 giấu broker ở mọi luồng | S3 cần broker để thấy rebalance. S4 giữ Kafka trong pha request/reply đầu để dành đủ thông điệp cho breaker, cờ `SLOW` và phục hồi |
| **J1** sáu khối JSON độc lập trong note 09, chọn theo `diagram` | J2 một object bọc `sequences` | Mỗi khối theo shape C4 và có thể kiểm riêng. Bảng diễn giải vẫn cần đồng bộ số và nội dung sau khi sửa JSON |

Lượt rà Obsidian cập nhật AC-26(h) và quy ước xuống dòng của kế hoạch. Trình đọc Excalidraw nhận ID 8 ký tự trong `Text Elements`, nên generator sinh ID ổn định từ tên nhãn. Checker đối chiếu ID và nội dung nhãn với JSON của scene. ID lifeline tiếp tục lấy từ đặc tả C4. Git giữ LF khi checkout sáu tệp `.excalidraw.md` của D14 để trình đọc nhận đúng `Drawing` và `Text Elements` trên Windows. [Trình đọc nhãn](https://github.com/zsviczian/obsidian-excalidraw-plugin/blob/master/src/shared/ExcalidrawData.ts#L951-L961) · [Trình đọc `Drawing`](https://github.com/zsviczian/obsidian-excalidraw-plugin/blob/master/src/shared/excalidrawMarkdownParsing.ts#L17-L24)

## 4. Quy ước và khác biệt N1 → N10

| Mã | Cách xử lý và căn cứ |
|---|---|
| N1 | Mỗi sơ đồ có một luồng, tối đa 14 thông điệp, S1 là luồng chính theo M1-P02. Sáu tệp cho phép từng luồng có phạm vi riêng. |
| N2 | Kiểm tra điểm đầu/cuối mũi tên nằm trên trục x của lifeline với sai số ±2 px. Đây là cách kiểm tra hình học thay cho binding mà AC-12 nêu vì lifeline là đường kẻ trong Excalidraw. Khi đổi bố cục, sinh lại sơ đồ và chạy checker. |
| N3 | Account và Search dùng cấp container. S2 và S3 có lifeline cho từng instance để thấy bên từ chối và bên tiếp quản. Hai cặp id instance ánh xạ lại `account_service`, `booking_service` của D08, ghi ngoại lệ U1 trong đặc tả. |
| N4 | Kafka xuất hiện trong S1, S3, S5, S6 và pha đầu S4. S2 đi qua frontend, Gateway, Account và kho thu hồi. |
| N5 | S4 bắt đầu từ CP qua `rs.search.providers.request` theo D06 §2 dòng 33 và PP-API-02. Consumer group ở D06 §3 dòng 77. |
| N6 | Theo D10 §3, lễ tân duyệt trước ngày check-in thì escrow giữ `HELD`. Booking Scheduler kích hoạt release đầu ngày check-in theo giờ branch. Nếu duyệt từ ngày check-in, Reservation Service kích hoạt release ngay. S1 dùng self-message để thể hiện lần kích hoạt này trong ngân sách 14 message, nên Escrow Service và PayPal tạo một nhóm riêng trên sơ đồ (ngoại lệ U6). Bảng S1 ghi các component kích hoạt, Shard Booking Repository và PayPal Client. |
| N7 | S5 dùng `pp.pms.booking-create.request` cho chặng nội bộ PMS Integration → Booking theo D10 §5 và catalog Kafka. Tên rút gọn `pp.pms.create.request` trong spec AC-09 là lỗi tên topic. Chặng partner `pms.reservation.create.request` vẫn là PP đề xuất theo PQ-42. |
| N8 | Lifeline `provider_web_app` ánh xạ Page → gói → HttpUtil theo D09 §7, §9. Cách tổ chức frontend đã duyệt (PQ-58, 2026-11-28). |
| N9 | Mọi participant có `external: false` trong JSON theo quy tắc Sequence. Head của Customer Portal, Shared PMS và PayPal vẫn ghi loại `External System` để đọc đúng vai trò ở C4. |
| N10 | Mỗi luồng D05 đã nêu và mỗi ID gắn D14 trong traceability có địa chỉ S1–S6 hoặc walkthrough §7. Liên kết được ghi lại trong index D14 và ma trận D01. |

## 5. Trade-off theo quality attribute

| Thuộc tính | Hai điểm mạnh | Hai hạn chế |
|---|---|---|
| Maintainability | Spec JSON cho phép sinh lại cả bộ. Bảng theo bước giữ đường dẫn về nguồn quyết định. | Thay đổi thứ tự bước phải sửa cả bảng walkthrough. Đổi bố cục cần chạy lại checker và xem render. |
| Extensibility | Có thể cập nhật từng sơ đồ khi một PQ chốt. Có thể bổ sung luồng ứng viên dưới dạng bảng mà không mở rộng sơ đồ đang dùng. | Luồng nhiều nhánh phải đưa nhánh phụ ra walkthrough. Thay đổi topology phải sửa thiết kế nguồn trước khi đưa vào D14. |
| Resilience | S3 làm rõ hai cơ chế tiếp quản. S4 phân biệt breaker theo instance và cờ `SLOW` trên hai shard. | Một broker vẫn là điểm lỗi đơn. Mất Máy 6 làm cả ES lẫn B1 không phục vụ được. |
| Scalability | Các lifeline instance giải thích cách Booking và Account tận dụng hai instance. Đường Kafka dùng cùng nhóm consumer để chuyển partition khi một consumer mất heartbeat. | Số liệu rebalance và khả năng chịu tải cần đo ở D15/GĐ2. Bố trí Máy 6 khiến ES và PostgreSQL cạnh tranh tài nguyên. |
| Security | S2 cho thấy chủ đích fail-closed khi kho thu hồi lỗi. Vai trò access token trong bộ nhớ và refresh cookie HttpOnly được thể hiện riêng. | Chi tiết thu hồi family và xử lý logout pending đã duyệt (PQ-61, 2026-11-28). Quyền Kafka theo partner đã chốt (PQ-53, K75). |
| Performance | S4 cho thấy cache theo trang trước khi query ES. Đường lùi B1 cho phép tiếp tục tìm kiếm khi ES lỗi hoặc chậm. | B1 vẫn dùng tài nguyên Máy 6 và cần giới hạn tải. Ngưỡng breaker, `SLOW` và điều kiện phục hồi team PP duyệt 2026-11-30 (PQ-62), chưa có số đo (GĐ2). |

## 6. Trạng thái phê duyệt

| Phần | Trạng thái |
|---|---|
| D14 Q0 → Q5 | ✅ Tran Nhat Minh chốt 2026-11-27 về cách vẽ và phạm vi bàn giao. |
| N2, N6, N7 | Áp dụng theo kế hoạch thực hiện v3 và ghi trong đặc tả. |
| Nội dung mỗi thông điệp | Kế thừa trạng thái nguồn. E1, E2 và các quyết định đã có căn cứ giữ ✅. Các đề xuất giữ 📝 hoặc 🤝 cùng mã PQ tương ứng. |
| Giao thức partner và thông số vận hành | Chờ các quyết định trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|Pending Questions]]. |
| Review D14 | 🟡 Có tài liệu và sơ đồ v1 trên nhánh `feature/minh/d11-d14`, chờ review. |

## 7. Chữ trên sơ đồ (2026-11-30)

**Quyết định (người dùng, 2026-11-30):** sáu sequence bỏ dòng "Open proposals: PQ-…" và không ghi mã nội bộ trong nhãn (bước 10 của S4 đổi thành "Run PostgreSQL search").

- **Lý do:** người đọc report không hiểu mã nội bộ.
- **Đổi lại:** nhìn sơ đồ không còn biết phần nào là đề xuất; bảng message của note 09 giữ trạng thái, và report phải tự ghi *proposed* cho phần còn mở.

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/09-sequence-feature-flows|C4 09 - Feature Flow Traces]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]]
- [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale D10]]
- [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|Rationale D11]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 - Bonus]]
- [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts|CL-02 - Elasticsearch]]
