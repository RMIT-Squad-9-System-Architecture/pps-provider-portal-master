---
id: CL-01
tags: [clarifications, assignment-requirements, bonus-feature, escrow, event-notification, full-text-search, pps]
aliases: [CL-01, Bonus Feature Announcement, Thông báo chuyển requirement thành bonus]
status: 🔁 Đã áp dụng
recorded: 2026-11-24
---
# 🎁 CL-01 - Chuyển escrow, thông báo sự kiện favorite và FTS thành bonus feature

> [!abstract] Tóm tắt
> Giảng viên thông báo chuyển **3 nhóm requirement** thành **bonus feature**: làm thì được cộng điểm, không làm thì **không bị trừ**. Phía Provider Portal gồm 4 ID: **PP-MONEY-U01** (escrow), **PP-EVENT-U01**, **PP-EVENT-U02** (thông báo sự kiện favorite trong 2 tháng) và **PP-SEARCH-M01** (Full Text Search). Team vẫn nhắm Ultimo (AGENTS §3b) nên **giữ nguyên thiết kế cả 4 ID**, chỉ gắn nhãn 🎁 bonus và bổ sung phương án dự phòng khi team CP không làm phần bonus tương ứng của họ.

**Điều hướng:** ⬆ [[assignment-requirements/clarifications/00-index|Clarifications]] · [[AGENTS|Project Rules]] · [[assignment-requirements/forum-qna/00-index|Forum Q&A]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh và requirement liên quan]] |
| 2 | [[#2. Câu hỏi]] |
| 3 | [[#3. Kênh, ngày và người thông báo]] |
| 4 | [[#4. Nội dung thông báo (nguyên văn)]] |
| 5 | [[#5. Cách hiểu đã chốt]] |
| 6 | [[#6. Tác động]] |

## 1. Bối cảnh và requirement liên quan

| Nhóm bonus                                                  | ID Customer Portal | ID Provider Portal         | Cấp gốc trong SRS | Nội dung PP (tóm tắt)                                                                                                                             |
| ----------------------------------------------------------- | ------------------ | -------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Escrow Payment                                              | CP-MONEY-U04       | PP-MONEY-U01               | Ultimo            | Escrow 5 thao tác Authorize, Capture, Release/Transfer, Payout, Refund; giữ tiền tới khi lễ tân duyệt                                             |
| Notification of Favorited Event within the two-month period | CP-EVENT-U03       | PP-EVENT-U01, PP-EVENT-U02 | Ultimo            | Publish thông báo sự kiện + top 2 provider lên Kafka topic do CP tạo; báo ngay nếu favorite trong 2 tháng, favorite sớm hơn thì báo ở mốc 2 tháng |
| Full Text Search                                            | CP-SEARCH-M01      | PP-SEARCH-M01              | Medium            | FTS đa trường + bộ lọc phòng và dịch vụ theo ngữ nghĩa OR                                                                                         |

Nguồn đối chiếu nội dung ID: [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]], [[assignment-requirements/vi/02-customer-portal-srs-vi|CP SRS (VI)]].

## 2. Câu hỏi

Không có - đây là **thông báo chủ động** của giảng viên, không phải câu trả lời cho câu hỏi của nhóm. Thông báo này trả lời **một phần** câu Q-03 (A09 - escrow bắt buộc hay tùy chọn) trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/04-lecturer-messages/01-srs-clarification-message|tin nhắn hỏi giảng viên]], xem §5.

## 3. Kênh, ngày và người thông báo

| Hạng mục                | Giá trị                                                                                             |
| ----------------------- | --------------------------------------------------------------------------------------------------- |
| Người thông báo         | Giảng viên khóa học (thư gửi "Dear Students")                                                       |
| Kênh                    | [CẦN ĐIỀN: Canvas Announcement / email / forum]                                                     |
| Ngày giảng viên đăng    | [CẦN ĐIỀN]                                                                                          |
| Ngày nhóm ghi nhận      | 2026-11-24 (ngày dùng trong tên file)                                                               |
| Bản requirement sửa đổi | Giảng viên báo *"will be uploaded to Canvas soon"* - **chưa có**; khi có thì đối chiếu lại note này |

## 4. Nội dung thông báo (nguyên văn)

Giữ nguyên chữ; chỉ sửa định dạng Markdown (gộp dòng in đậm bị ngắt ở gạch đầu dòng thứ hai).

> Dear Students,
>
> Due to the late group finalization, I would like to convert the following requirements to bonus features. That is, if you implement them, you get a bonus, but if not, no penalty is applied. Note the CP is for requirement in Customer Portal and PP is for Provider Portal.
>
> - **Escrow Payment (CP-MONEY-U04, PP-MONEY-U01)**
> - **Notification of Favorited Event within the two-month period (CP-EVENT-U03, PP-EVENT-U01, PP-EVENT-U02)**
> - **Full Text Search (CP-SEARCH-M01, PP-SEARCH-M01)**
>
> The amended requirements will be uploaded to Canvas soon.
>
> Wishing you good luck on the project.
>
> Warm Regards,

## 5. Cách hiểu đã chốt

Phần này là diễn giải của nhóm, không phải lời giảng viên.

| # | Điểm | Cách hiểu | Căn cứ |
|---|---|---|---|
| I1 | Ý nghĩa "bonus" | 4 ID PP trên **không còn bắt buộc** để đạt cấp tương ứng: không làm thì không bị trừ, làm thì được cộng | Nguyên văn *"if you implement them, you get a bonus, but if not, no penalty is applied"* |
| I2 | Team PP có làm không | **Có, làm cả 4 ID.** AGENTS §3b nhắm Ultimo cho mọi mảng; thiết kế D01 → D04 đã có đủ (xem §6.1). Bỏ một bonus = hạ cấp một mảng → phải hỏi người dùng (AGENTS §3b.3) | [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale\|Ultimo Rationale]] |
| I3 | Quan hệ thay thế khi **làm** bonus | Không đổi so với bản gốc: escrow (PP-MONEY-U01) **thay** thanh toán trực tiếp và payout riêng (PP-MONEY-M01, M02); Kafka (PP-EVENT-U01) **thay** socket (PP-EVENT-M01) và REST (kênh của PP-EVENT-S02) | AGENTS §3b.1; PP-MONEY-U01 *"This optional flow replaces Medium direct payments..."* |
| I4 | Nếu **bỏ** một bonus | ID cấp dưới bị thay thế quay lại hiệu lực đầy đủ: bỏ escrow → PP-MONEY-M01, M02 ✅ và M03 ✅ đầy đủ; bỏ PP-EVENT-U01 → PP-EVENT-M01 (socket) ✅; bỏ FTS → PP-SEARCH-S01 (tên chứa từ khóa, không phân biệt hoa thường) vẫn phải đáp ứng (D05: chạy bằng `pg_trgm`, không phụ thuộc Elasticsearch) | Cách hiểu chặt hơn (AGENTS §3b.4) |
| I5 | A09 (escrow bắt buộc hay tùy chọn) | **Đã rõ:** escrow là tùy chọn có thưởng. Phần còn mở của Q-03: khi làm escrow thì có cần demo **thêm** thanh toán trực tiếp không - ✅ nhóm chốt **không** ngày 2026-11-25 (PQ-03, theo CP); đã hỏi ở [[assignment-requirements/forum-qna/discussion-03/00-index\|Forum D03]], thầy chưa trả lời | Forum D03 |
| I6 | Phụ thuộc team CP | Bonus phía CP (CP-MONEY-U04, CP-EVENT-U03, CP-SEARCH-M01) cũng thành tùy chọn → CP **có thể không làm**. Escrow và thông báo sự kiện cần CP tham gia (CP authorize + capture; CP tạo topic và gửi favorite), nên phải chốt với CP và có mock dự phòng | Forum D02 (được dùng mock app cho partner nếu partner trễ) |
| I7 | Bản requirement sửa đổi | Cách hiểu trên là tạm thời tới khi bản sửa đổi lên Canvas; nếu bản sửa đổi khác thì cập nhật note này và tài liệu ở §6 | *"The amended requirements will be uploaded to Canvas soon"* |

## 6. Tác động

### 6.1. Kiểm tra độ phủ trong PLAN-M1-02 (D01 → D04)

| ID | D01 Baseline / Matrix | D02 System Context | D03 Service Decomposition | D04 Data Model | Kết luận |
|---|---|---|---|---|---|
| PP-MONEY-U01 | ✅ hiệu lực, trace PAY + RES, A09 | PayPal "Releases or refunds escrow"; CP authorize + capture | Escrow nằm trong Booking (R3-B), `PaymentOperation` idempotent (R14) | `escrow_transaction`, `payment_operation`, `reservation.payment_mode = ESCROW`, SM-09 → SM-11 | **Đã có** |
| PP-EVENT-U01 | ✅, Kafka publish lên topic CP | CP là chủ topic | Event Notification Service, topic `rs.event.notification` | `event_suggestion`, `suggested_provider` (top 2) | **Đã có** |
| PP-EVENT-U02 | ✅, `EventNotificationSchedule`, G01 | - | Event Notification Service, scheduler | `event_favorite_schedule` (`notify_rule`, `due_at`), SM-13 | **Đã có** |
| PP-SEARCH-M01 | ✅, FTS index | - | Search Service (read model FTS) | `*_search_doc.search_vector TSVECTOR`; từ 2026-11-25 đường chính là Elasticsearch, cột này là đường lùi ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]]) | **Đã có** |

Thiếu duy nhất: **nhãn bonus** và **phương án khi CP không làm bonus**. Đã bổ sung cùng đợt (2026-11-24):

| Tài liệu | Cập nhật |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline\|D01 Baseline]] | §1.1 thêm CL-01; nhãn 🎁 cho 4 ID; §4b hệ quả nếu bỏ bonus |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling\|D01 Anomalies]] | A09 đã rõ một phần theo CL-01; Q-03 rút gọn |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|D01 Matrix]] | Nhãn 🎁 và lỗ hổng G11 (phụ thuộc CP làm bonus) |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/04-lecturer-messages/01-srs-clarification-message\|Lecturer Message]] | Q-03 ghi nhận CL-01 |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough\|D02 System Context]] | Mục tác động CL-01: tương tác CP nào là bonus, mock dự phòng |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03 Service Decomposition]] | Mục tác động CL-01: service/thành phần nào phục vụ bonus, cách tắt bằng cấu hình |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough\|D04 Walkthrough]] | §6 gắn nhãn 🎁 cho bảng/cột phục vụ bonus |
| [[AGENTS\|AGENTS.md]] §3b | Ghi CL-01 đang hiệu lực |

### 6.2. Việc cần làm tiếp

| # | Việc | Ai | Ở đâu |
|---|---|---|---|
| 1 | Hỏi team CP có làm CP-MONEY-U04 và CP-EVENT-U03 không; ghi vào API contract | [CẦN ĐIỀN] | S1-14, S1-15, HO-M1-01 |
| 2 | Nếu CP không làm escrow: PP dùng mock CP gửi `payment.status = CAPTURED_HELD` để demo, hoặc người dùng quyết định bỏ bonus (ghi rationale) | Người dùng quyết định | D10, D14 |
| 3 | Khi bản requirement sửa đổi lên Canvas: đối chiếu và cập nhật note này | [CẦN ĐIỀN] | Note này |
| 4 | Report M1: ghi rõ 4 ID là bonus đã làm, trích `CL-01` | [CẦN ĐIỀN] | Report M1, D17 |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/vi/02-customer-portal-srs-vi|CP SRS (VI)]]
- [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 Requirement Baseline]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/01-escrow-vs-direct-payment|Term - Escrow vs Direct Payment]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
