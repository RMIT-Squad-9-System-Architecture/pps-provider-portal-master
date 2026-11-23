---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, dependency, impact-analysis, pps]
aliases: [PLAN-M1-02 Dependency Matrix, Bảng phụ thuộc walkthrough, Design Dependency Matrix]
status: Draft
created: 2026-11-24
---
# 🔗 PLAN-M1-02 - Bảng phụ thuộc và tác động giữa các design D01 → D17

> [!abstract] Tóm tắt
> Với mỗi design D01 → D17: **phụ thuộc vào gì** (design phải chốt trước, điểm bất thường/lỗ hổng từ D01, câu hỏi giảng viên đang chờ, đầu vào từ team khác) và **khi nó thay đổi thì phải xem lại / sửa gì** ở phía sau. Phụ thuộc gốc lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#2. Thứ tự walkthrough|Overview §2]]; các cạnh "bổ sung" và mục §5 là **đề xuất** khi rà soát ngày 2026-11-24, chưa được team duyệt.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|🏠 PLAN-M1-02]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|Overview]] · [[sandbox/status-tracking|Status Tracking]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Cách đọc]] |
| 2 | [[#2. Sơ đồ phụ thuộc]] |
| 3 | [[#3. Bảng phụ thuộc - mỗi design cần gì trước]] |
| 4 | [[#4. Bảng tác động - design đổi thì xem lại gì]] |
| 5 | [[#5. Những chỗ cần sửa trong tài liệu hiện có]] |
| 6 | [[#6. Đường găng và việc đang chặn]] |

## 1. Cách đọc

| Cột / ký hiệu | Nghĩa |
|---|---|
| Phụ thuộc gốc | Cạnh "phải chốt trước" đã có trong Overview §2 |
| Phụ thuộc bổ sung | Cạnh **đề xuất thêm** vì design thực sự dùng đầu ra của design đó nhưng Overview chưa vẽ |
| A-NN | Điểm bất thường SRS trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling\|D01 note 02]] |
| G-NN | Lỗ hổng độ phủ trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix#5. Lỗ hổng độ phủ và việc đề xuất\|D01 note 03 §5]] |
| Q-NN | Câu hỏi gửi giảng viên còn chờ (Q-01 → Q-04); Q-05, Q-06 đã bỏ. Chưa có `CL-NN` nào trong [[assignment-requirements/clarifications/00-index\|Clarifications]] |
| Q1 → Q5 | Câu hỏi mở trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#6. Câu hỏi mở cần chốt trong walkthrough\|Overview §6]] |
| ⏳ / ✅ | Đầu vào còn chờ / đã chốt |

## 2. Sơ đồ phụ thuộc

Nét liền = phụ thuộc gốc (Overview §2). Nét đứt = phụ thuộc bổ sung đề xuất. Box cam = đầu vào ngoài team PP.

```mermaid
flowchart TB
    D01["D01 Requirement baseline"] --> D02["D02 System Context"]
    D02 --> D03["D03 Service decomposition"]
    D03 --> D04["D04 Data model"]
    D04 --> D05["D05 Storage"]
    D03 --> D06["D06 Messaging"]
    D03 --> D07["D07 Edge & security"]
    D05 & D06 & D07 --> D08["D08 BE container"]
    D07 --> D09["D09 FE container"]
    D08 --> D10["D10 BE comp. Reservation"]
    D08 --> D11["D11 BE comp. Room + PMS"]
    D09 --> D12["D12 FE comp. business"]
    D12 --> D13["D13 FE comp. headless"]
    D10 & D11 --> D14["D14 Flow traces"]
    D08 & D09 --> D15["D15 Deployment"]
    D04 & D08 --> D16["D16 Squad design"]
    D14 & D16 --> D17["D17 QA justification"]
    D10 -. "bổ sung" .-> D12
    D12 -. "bổ sung" .-> D14
    D15 -. "bổ sung" .-> D17
    D13 -. "bổ sung" .-> D17
    CP["Data model + API contract team CP"] -.-> D04
    CP -.-> D16
    PMS["PMS contract squad partner"] -.-> D06
    PMS -.-> D11
    LEC["Trả lời giảng viên Q-01 → Q-04"] -.-> D05
    LEC -.-> D06
    LEC -.-> D07
    style D01 fill:#1F618D,stroke:#154360,color:#ffffff
    style D03 fill:#1F618D,stroke:#154360,color:#ffffff
    style D08 fill:#7D3C98,stroke:#4A235A,color:#ffffff
    style D09 fill:#7D3C98,stroke:#4A235A,color:#ffffff
    style D17 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style CP fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style PMS fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style LEC fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 3. Bảng phụ thuộc - mỗi design cần gì trước

| ID | Design | Phụ thuộc gốc | Phụ thuộc bổ sung | Đầu vào từ D01 phải xử lý | Đầu vào ngoài / câu hỏi chờ | Task | Trạng thái |
|---|---|---|---|---|---|---|---|
| D01 | Requirement baseline & traceability | - | - | Tự sinh A01 → A13, G01 → G10 | ⏳ Q-01 → Q-04 (email S1-01) | S1-22 | 🟡 In Progress |
| D02 | System Context | D01 | - | ✅ A13 (một role `PROVIDER`, đóng Q5) · G02 (chốt email service, SSO provider, payment sandbox) | ⏳ Tên payment sandbox (S1-14) | S1-06 | 🟡 In Progress |
| D03 | Service decomposition | D01, D02 | - | G03 (gộp IAM + PRF?) · G04 (EVT lấy top 2 từ SRH) · G05 (owner thanh toán gói PMS) · A11 (PP-ROOM-M02 thuộc Reservation) | - | S1-06 | 🟡 In Progress |
| D04 | Data model per service | D03 | - | A05 (enum 7 tiện nghi) · A06 (`providerType` vs `roomType`) · A07 (`countryOfResidence`) · ✅ A13 · A11 (trạng thái archive quy trình) · G06 (snapshot giảm giá) · G08 (`AccountDirectory`) | ⏳ CP đồng ý ký hiệu ERD + enum (Forum D01, Q4) · S1-02: `Country`, `City`, `BranchAddress`, `country_shard_map` ([[design-rationales/geography-design-rationales/03-administrative-division-model\|Geo Model]] §2) · API contract [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index\|HO-M1-01]] | S1-17 → S1-19 | ⚪ Draft |
| D05 | Data storage strategy | D04 | - | A10 (giữ shard + Redis, đóng Q1) · A03 (rating snapshot trong shard search) · G07 (kho ảnh) · G08, G09 (định tuyến email/phone → shard) | ⏳ Q-04 (BE-M07, BE-M08) · S1-02: 2 shard `vn`, `th`; account theo `country_shard_map` ([[design-rationales/geography-design-rationales/03-administrative-division-model\|Geo Model]] §5) | S1-06 | ⚪ Draft |
| D06 | Messaging & integration | D03 | - | A02 (gộp PP-ROOM-U02 với PP-SEARCH-U02, đóng Q2) · A04 (gói PMS) · A09 (escrow) · ✅ A12 (CP → PP booking qua Kafka) · G04 | ⏳ Q-01, Q-03 · ⏳ Q3 PMS lưu bản sao hay forward (PMS contract S1-16, S2-11) | S1-06, S1-15, S1-16, S2-11 | ⚪ Draft |
| D07 | Edge, security & resilience | D03 | - | A08 (thu hồi mọi JWE kể cả sau SSO) · ✅ A12 (hai cơ chế failover: Gateway + consumer group) | ⏳ Q-02 | S1-20 | ⚪ Draft |
| D08 | BE container | D05, D06, D07 | - | Kiểm tra lại ma trận ngược D01 §6 cho cột D08 | C4 rules L2, MI-1 → MI-9 | S1-20, S2-09 | ⚪ Draft |
| D09 | FE container | D07 | - | - | C4 rules | S1-21, S2-10 | ⚪ Draft |
| D10 | BE comp. Reservation & Payment-Escrow | D08 | - | A09 (escrow) · ✅ A12 · G06 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/01-escrow-vs-direct-payment\|Term escrow]] | ⏳ Q-03 · CP phải làm Authorize + Capture | S2-05 | ⚪ Draft |
| D11 | BE comp. Room Catalogue + PMS | D08 | - | A02 · A04 · A05, A06 · G07 | ⏳ Q-01 · ⏳ Q3 PMS contract | S2-06 | ⚪ Draft |
| D12 | FE comp. business | D09 | **D10** - component duyệt booking gọi API Reservation; A11 đặt màn hình PP-ROOM-M02 cạnh đây | A11 | - | S2-07 | ⚪ Draft |
| D13 | FE comp. headless | D12 | - | - | - | S2-08 | ⚪ Draft |
| D14 | Feature flow traces | D10, D11 | **D12** - luồng bắt đầu từ FE (đăng nhập, duyệt booking) | G01 (luồng thời gian/failover) · ✅ A12 (demo cả hai cơ chế failover) | **Chưa có task** (G01) | - | ⚪ Draft |
| D15 | Deployment view (M2 prep) | D08, D09 | - | - | Forum D02 §4 (Máy 4 dùng chung Kafka + Gateway + Discovery) | S1-03 → S1-05 | ⚪ Draft |
| D16 | Squad design + data model | D04, D08 | - | - | ⏳ Data model + system design của team CP (Forum D01 Q4) | S1-14, S2-04 | ⚪ Draft |
| D17 | QA justification | D14, D16 | **D13** (ví dụ maintainability/extensibility) · **D15** (ví dụ scalability/resilience) | A09, A10 (giải trình ID 🔁 bị thay thế) | - | S2-12 → S2-18 | ⚪ Draft |

## 4. Bảng tác động - design đổi thì xem lại gì

Dùng khi một design đã chốt bị sửa lại: phải mở lại các design ở cột "Phải xem lại" và kiểm tra đúng mục ở cột "Cần kiểm tra / sửa".

| ID đổi | Phải xem lại | Cần kiểm tra / sửa |
|---|---|---|
| D01 | **Tất cả** D02 → D17 | Cột service/entity/sơ đồ trong ma trận; ID nào mới thêm/bỏ hiệu lực thì design tương ứng thêm/bỏ phần thể hiện; cập nhật D01 sau mỗi design (G10) |
| D02 | D03, D08, D10, D11, D14, D16 | Danh sách actor và hệ thống ngoài (email, SSO, payment, PMS) phải xuất hiện giống nhau trên container, component, flow và bản squad |
| D03 | D04, D06, D07, D08, D09, D16, D17, D01 | Đổi/gộp/tách service → đổi boundary ERD, danh mục topic, route Gateway, box container, FE service layer, cột "Service" trong ma trận; justification maintainability/scalability |
| D04 | D05, D10, D11, D16, D01, API contract | Entity đổi → kiểm tra shard key, cache key; Domain Model + Repository trong check L1 của component; ERD squad; payload trong API contract |
| D05 | D08, D15, D17 | DB / Redis / shard / kho ảnh trên container; máy đặt DB ở deployment; ví dụ performance/scalability |
| D06 | D08, D10, D11, D14, API contract, PMS contract | Tên topic, cặp request/response, correlation ID, resend trên container, component, sequence; bản contract mỗi bên giữ trong repo (Forum D02) |
| D07 | D08, D09, D14, D15 | Gateway, Discovery có credential, rate limit, circuit breaker trên container BE và FE; luồng failover; Máy 4 trong deployment |
| D08 | D10, D11, D14, D15, D16 | Component phải nằm trong đúng container; flow đi đúng container; mapping container → máy; system design squad |
| D09 | D12, D13, D15 | Tầng UI / hook / service / state của 2 FE component; container FE trên máy |
| D10 | D12, D14, D17 | API Reservation mà FE business component gọi; luồng booking → duyệt → escrow; ví dụ resilience |
| D11 | D14, D17 | Luồng tạo phòng → publish PMS, search từ CP |
| D12 | D13, D14 | Headless component phải là của đúng D12; luồng FE đầu tiên trong sequence |
| D13 | D17 | Ví dụ maintainability/extensibility |
| D14 | D17, report | Ví dụ trace trong report và phỏng vấn (M1-P02) |
| D15 | D17, `technical-documents/devops/` | Ví dụ scalability/resilience; variable registry trước khi deploy (AGENTS §4.4) |
| D16 | D17, report | Hình squad data model + system design trong report |
| D17 | Report M1 | Mục justification (M1-P03) |

## 5. Những chỗ cần sửa trong tài liệu hiện có

Phát hiện khi rà soát ngày 2026-11-24. Đây là **đề xuất sửa**, chưa áp dụng vào các note gốc.

| # | Vị trí | Vấn đề | Đề xuất sửa | Ưu tiên |
|---|---|---|---|---|
| F01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#6. Câu hỏi mở cần chốt trong walkthrough\|Overview §6]] | Q5 vẫn ghi "đối chiếu trong D01" nhưng D01 note 02 §4 đã **đóng** (A13, người dùng chốt 2026-11-24); Q2 đã đề xuất đóng, Q1 và Q4 đã có hướng | Cập nhật cột "Hướng xử lý" của Q1, Q2, Q4, Q5 theo D01 note 02 §4 | Cao |
| F02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design\|Overview §3]] dòng D14 | D14 không có task trong PLAN-M1-01 (G01) | Thêm task "Feature flow traces (sequence)" vào PLAN-M1-01 Sprint 2 rồi điền cột Task | Cao |
| F03 | Overview §2 và §3 dòng D17 | Abstract của D17 ghi dẫn chứng "từ D03 → D16" nhưng phụ thuộc chỉ ghi D14, D16 | Thêm D13, D15 vào cột Phụ thuộc của D17 (hoặc thu hẹp abstract của D17) | Trung bình |
| F04 | Overview §2 và §3 dòng D12, D14 | D12 (duyệt booking) dùng API của D10; D14 có luồng bắt đầu từ FE nhưng không phụ thuộc D12 | Thêm cạnh D10 → D12 và D12 → D14 | Trung bình |
| F05 | Overview §3 dòng D04, D16 | Không thể hiện phụ thuộc vào team CP (ký hiệu ERD, enum tiện nghi, data model CP) | Ghi "team CP" vào cột Phụ thuộc hoặc Câu hỏi chính của D04, D16 | Trung bình |
| F06 | Overview §3 dòng D02 | G02 yêu cầu chốt tên hệ thống ngoài nhưng câu hỏi chính của D02 chưa nêu rõ | Thêm "chốt tên email service, SSO provider, payment sandbox (G02)" | Trung bình |
| F07 | Overview §3 dòng D03 | Câu hỏi chính chưa nhắc G03, G04, G05 dù đây là câu hỏi lõi của D03 | Thêm G03, G04, G05 vào cột Câu hỏi chính | Trung bình |
| F08 | DoD các task design trong PLAN-M1-01 | G10: chưa có bước "cập nhật ma trận D01" | Thêm checkbox "Đã cập nhật D01 traceability matrix" vào DoD mỗi task S1-06 → S2-18 liên quan | Trung bình |
| F09 | Folder D02 → D17 | Mọi folder chỉ có `00-index.md` rỗng; chưa có note đầu vào (bước 1 quy trình Overview §5) | Khi bắt đầu mỗi design, tạo note đầu vào liệt kê đúng các mục ở cột "Đầu vào từ D01" và "Đầu vào ngoài" của bảng §3 | Thấp |

## 6. Đường găng và việc đang chặn

Đường dài nhất trước hạn freeze **01/12/2026**: D01 → D02 → D03 → D04 → D05 → D08 → D10 / D11 → D14 → D17. Trễ ở D03 kéo trễ gần như toàn bộ plan.

| Đang chặn | Chặn design nào | Việc cần làm | Ai / ở đâu |
|---|---|---|---|
| Q-01 → Q-04 chưa gửi / chưa có trả lời | D05, D06, D07, D10, D11 | Gửi email S1-01; khi có trả lời ghi `CL-NN` (AGENTS §3d.4). Trong lúc chờ, thiết kế theo cách hiểu đề xuất ở D01 note 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/04-lecturer-messages/00-index\|Lecturer Messages]] |
| G03, G04, G05 | D03 → toàn bộ phía sau | Chốt trong walkthrough D03 trước tiên | D03 |
| PMS lưu bản sao hay forward (Q3) | D06, D11 | Chốt trong PMS contract với squad partner | S1-16, S2-11 |
| Ký hiệu ERD + enum với CP | D04, D16 | Thống nhất với team CP | S1-14, S1-15 |
| Danh sách city + `country_shard_map` chưa chốt với CP; sub-region squad đối tác PMS chưa biết | D04, D05, D11 | Gửi đề xuất VN + TH ([[design-rationales/geography-design-rationales/01-country-selection-rationale\|Geo Rationale G1-G8]]) cho CP và hỏi squad đối tác | S1-02, S1-14 |
| D14 chưa có task | D14, D17 | Bổ sung task (F02) | PLAN-M1-01 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 Index]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|D01 - Xử lý điểm bất thường SRS]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|D01 - Traceability Matrix]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01 - Sprint 1 & 2 Task Breakdown]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[sandbox/status-tracking|Sandbox Status Tracking]]
