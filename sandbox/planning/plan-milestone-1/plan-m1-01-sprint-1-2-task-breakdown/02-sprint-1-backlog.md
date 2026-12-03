---
id: PLAN-M1-01
tags: [planning, milestone-1, sprint-1, backlog, pps]
aliases: [Sprint 1 Backlog, PLAN-M1-01 Sprint 1]
sprint: Sprint 1
sprint-start: 2026-11-22
sprint-end: 2026-11-28
---
# 🏃 Sprint 1 Backlog - 22/11 → 28/11/2026

> [!abstract] Tóm tắt
> Sprint 1 gồm 34 task (22 mã task + 3 task con wireframe ban đầu; thêm S1-24, S1-25 ngày 24/11 và S1-26 → S1-32 theo [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up|Daily Stand-up 24/11]]: chia design D05 → D18 thành 3 batch cho Minh, Hải + clear pending questions): triển khai **toàn bộ** biên bản Sprint Planning 22/11 (6 action item giữ nguyên owner/deadline, 5 quyết định, 2 mục hậu kiểm, 2 blocker - đối chiếu ở §3), thêm việc quy trình (GitHub Project, Project Charter, stand-up, retro), tích hợp squad (notation ERD, API/PMS contract) và thiết kế v1 (data model 3 cụm, 2 container diagram, wireframe, traceability matrix). Sprint goal: **có bản thiết kế v1 đầy đủ để Sprint 2 chỉ còn chi tiết hóa và viết report**.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|🏠 PLAN-M1-01]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/01-overview|Overview]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|Sprint 2 Backlog]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sprint goal]] |
| 2 | [[#2. Cụm data model và service đề xuất]] |
| 3 | [[#3. Backlog]] (§3.0 đối chiếu biên bản Sprint Planning; §3.5 design task từ Stand-up 24/11; §3.6 task sơ đồ chuyển từ Sprint 2) |
| 4 | [[#4. Phụ thuộc giữa các task]] |
| 5 | [[#5. DoD riêng từng task]] |
| 6 | [[#6. Issue trên GitHub Project]] |

## 1. Sprint goal

| # | Kết quả cuối Sprint 1 | Requirement |
|---|---|---|
| G1 | Service decomposition (bounded context, DB per service, Kafka topic outline) được cả team review | BE-U01 → BE-U03 |
| G2 | Data model v1 cho cả 3 cụm, dùng **một** ký hiệu ERD đã chốt với CP, chia boundary theo service | M1-D01, M1-P01, Forum D01 |
| G3 | BE + FE container diagram v1 bằng Excalidraw, qua mandatory checks L1/L2 | ARCH-D01, AGENTS §3a |
| G4 | Project Charter đã duyệt, sẵn sàng nộp trước M1 | M1-D02, TW-E04, P4 |
| G5 | Toàn bộ task nằm trên GitHub Project với DoD; có 2 biên bản stand-up + 1 biên bản retro | TW-S01, TW-S03, TW-S04, TW-S05, Forum D02 |

## 2. Cụm data model và service đề xuất

Chia data model theo nhóm tính năng PP SRS để 3 người làm song song; ranh giới service chính thức chốt ở `S1-06` và các cụm map lại theo đó.

| Cụm | Nhóm tính năng PP SRS | Service dự kiến | Owner |
|---|---|---|---|
| A - Identity & Provider | 2.1 Đăng ký, 2.2 Đăng nhập/phiên, 2.3 Hồ sơ provider | Identity/Auth Service, Provider Profile Service | Luong Chi Bach |
| B - Catalogue & PMS | 2.4 Phòng/ảnh/phân loại, 2.5 Tìm kiếm, 2.8 Giảm giá Premium, 2.9 Gói PMS | Room Catalogue Service, Search Service, PMS Integration Service | Tran Nhat Minh |
| C - Booking & Engagement | 2.6 Reservation/duyệt booking/escrow, 2.7 Rating, 2.10 Thông báo sự kiện | Reservation Service (+ dự phòng), Payment/Escrow Service, Rating Stats, Event Notification Service | Tran Dinh Hai |

## 3. Backlog

### 3.0. Đối chiếu biên bản Sprint Planning 22/11 → task

Mọi mục của [[meeting-minutes/sprint-1-22-11-2026/01-2026-11-22-sprint-planning|biên bản Sprint 1 Planning]] đều có task tương ứng. Action item giữ nguyên owner và deadline như biên bản; trạng thái thực tế (đã xong hay chưa) theo dõi trên GitHub Project, plan không tự ghi tiến độ.

| Mục trong biên bản | Nội dung (raw) | Task | Ghi chú triển khai |
|---|---|---|---|
| Action #1 | Check xem chọn nước nào có phân chia hành chính tương đồng nhau | S1-02 | Forum D02 §1a: "≥ 2 quốc gia" = nơi chỗ ở tọa lạc; kết quả chuyển tiếp sang S1-14 (city list với CP) |
| Action #2 | Tìm VPS Provider để sau này deploy (gợi ý Oracle Cloud) | S1-03 | Forum D02 §4: không có tài trợ → ưu tiên free-tier / laptop + ngrok / Docker image |
| Action #3a | Code nhanh 2 service mock để luyện Kubernetes, transfer codebase cho Bách | S1-04 | Đầu vào của S1-05 |
| Action #3b | Tìm hiểu Kubernetes, report findings | S1-05 | Deadline "trước buổi Sprint Retro + Planning tiếp theo" → trình bày ở S1-12 |
| Action #4 | Draft bản Design + Data Modeling etc. đầu tiên (toàn bộ design) | S1-06 | Đường găng; các cụm data model S1-17 → S1-19 và container S1-20, S1-21 chi tiết hóa từ bản draft này |
| Action #5 | Draft mail các vấn đề cần gửi thầy (ambiguity requirement, tài trợ VPS, …) | S1-01 | Bỏ câu đã có đáp án trong Forum D01/D02; reply của thầy → S1-11 |
| Quyết định #1 | Sprint Planning / Sprint Meeting vào mỗi cuối sprint; gần cuối tuần hẹn lịch, rsvp | S1-12, S1-13 | Chốt giờ Retro S1 + Planning S2 (28 hay 29/11) |
| Quyết định #2 | Draft diagrams bằng Excalidraw; recommend Obsidian | S1-20, S1-21 (và mọi task sơ đồ) | Có trong DoD: Excalidraw theo `c4-rules/` |
| Quyết định #3 | Các điểm ambiguity (PMS, level Ultimo, …) còn cần chốt - đang ở task Microsoft Teams | S1-01, S1-11, S1-16 | Level Ultimo đã chốt (AGENTS §3b); PMS đã có Forum D02 §1b, phần còn mở chốt trong PMS contract S1-16 |
| Quyết định #4 | Mail thầy hỏi tài trợ VPS; song song tìm dịch vụ VPS | S1-01, S1-03 | Như Action #2, #5 |
| Quyết định #5 | A Minh code 2 mock codebase để Bách luyện Kubernetes | S1-04, S1-05 | Như Action #3a, #3b |
| Stand-up 24/11 | Chia design D05 → D18 (trừ D16) thành 3 batch; Hải clear pending questions 01 → 04; Bách đẩy biên bản + record, check prompt design | S1-26 → S1-32, S1-09 | Xem §3.5 và [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up\|biên bản Stand-up 24/11]]; D09 → Hải (người dùng xác nhận) |
| Hậu kiểm 1 | Upload tasks lên Microsoft Teams (assignee, deadline, effort) | S1-07 | Forum D02 §3c bắt buộc giao task qua **GitHub Project** → upload lên GitHub Project (có thể giữ bản thông báo trên Teams) |
| Hậu kiểm 2 | Ghi rationale khi chốt quyết định kỹ thuật (hosting/VPS, Kubernetes, quốc gia) | S1-02, S1-03, S1-05 | Mục rationale nằm trong DoD riêng của từng task |
| Blocker 1 | Ambiguity requirement cần hỏi Lecturer qua mail | S1-01 → S1-11 | - |
| Blocker 2 | Course có tài trợ VPS không | S1-01, S1-03 | Đã có câu trả lời ở Forum D02 §4 (không tài trợ) |

### 3.1. Action item từ Sprint Planning 22/11 (giữ nguyên owner và deadline)

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S1-01 | Draft mail gửi thầy: các điểm ambiguity còn mở (bỏ câu đã có trong Forum D01/D02) | Tran Dinh Hai | Luong Chi Bach | 22/11 22:00 | 2 h | AGENTS §3d.3 |
| S1-02 | Chọn ≥ 2 quốc gia trong cùng sub-region có phân cấp hành chính tương đồng | Tran Nhat Minh | Tran Dinh Hai | 24/11 22:00 | 3 h | Common Req (≥ 2 quốc gia), Forum D02 §1a |
| S1-03 | Tìm phương án hosting cho M2 (Oracle Cloud free-tier, laptop + ngrok, Docker image) | Tran Nhat Minh | Luong Chi Bach | 25/11 23:00 | 3 h | DEP-U01, DEP-U04, Forum D02 §4 |
| S1-04 | Code nhanh 2 mock service để luyện Kubernetes, bàn giao codebase | Tran Nhat Minh | Luong Chi Bach | 23/11 23:00 | 4 h | DEP-U* (chuẩn bị M2) |
| S1-05 | Tìm hiểu Kubernetes, report findings | Luong Chi Bach | Tran Nhat Minh | 28/11 (trước retro) | 6 h | DEP-U* (điểm cộng K8s) |
| S1-06 | Draft Design đầu tiên: service decomposition, DB per service, Kafka topic outline, data model khung | Luong Chi Bach | Tran Nhat Minh, Tran Dinh Hai | 25/11 22:00 | 8 h | BE-U01 → BE-U03, BE-U09, M1-D01 |

### 3.2. Quy trình và teamwork

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S1-07 | Setup GitHub Project: tạo cột "Retrospective Meeting", field Reviewer/Deadline/Effort, issue template DoD, chuyển mọi task từ Microsoft Teams sang issue | Tran Dinh Hai | Luong Chi Bach | 24/11 22:00 | 3 h | TW-S01, TW-S03, TW-U01, TW-U03, Forum D02 §3c |
| S1-08 | Project Charter: draft Markdown → duyệt → chuyển `.docx` | Tran Dinh Hai | Tran Nhat Minh | Draft 26/11 · duyệt 27/11 | 5 h | M1-D02, TW-E04, P4 |
| S1-09 | Biên bản Stand-up 1 (họp sớm 24/11 thay vì 25/11), đăng cột Documentation trong 24 h; đẩy biên bản + record cho Hải, Minh | Luong Chi Bach (đổi từ Tran Nhat Minh theo Stand-up 24/11) | Tran Dinh Hai | 25/11 22:00 | 1 h | TW-S04 |
| S1-10 | Biên bản Stand-up 2 (27/11), đăng cột Documentation trong 24 h | Tran Dinh Hai | Luong Chi Bach | 28/11 22:00 | 1 h | TW-S04 |
| S1-11 | Ghi clarification `CL-NN` khi thầy trả lời mail + cập nhật tài liệu bị ảnh hưởng | Tran Dinh Hai | Luong Chi Bach | 24 h sau khi có reply | 2 h | AGENTS §3d.4-5 |
| S1-12 | Chủ trì Sprint 1 Review & Retrospective + Sprint 2 Planning (demo thiết kế v1) | Luong Chi Bach | Tran Nhat Minh | 28-29/11 | 2 h | TW-S05 |
| S1-13 | Biên bản Retro + Planning, đăng cột "Retrospective Meeting"; tạo folder `sprint-2-…` | Tran Nhat Minh | Tran Dinh Hai | 24 h sau buổi họp | 1 h | TW-S05, Forum D02 §3d |

### 3.3. Tích hợp squad

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S1-14 | Chốt với CP: ký hiệu ERD chung, quy ước tham chiếu liên service, danh sách city, payment gateway | Tran Nhat Minh | Luong Chi Bach | 25/11 22:00 | 2 h | Forum D01 Q1/Q3, HO-M1-01 #4 |
| S1-15 | API contract follow-up: ghi review R-01 → R-12 của CP, cập nhật README version, tạo task Documentation | Tran Dinh Hai | Tran Nhat Minh | 26/11 22:00 | 2 h | TW-S06, TW-M02, HO-M1-01 #2/#3/#6 |
| S1-16 | Draft PMS contract với squad partner (publish phòng, dữ liệu được phân quyền, topic Kafka) | Tran Nhat Minh | Luong Chi Bach | 28/11 22:00 | 3 h | BE-U09, PP-PMS-S01/S02, Forum D02 §1b |

### 3.4. Thiết kế v1

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S1-17 | Data model v1 - cụm A (Identity & Provider) | Luong Chi Bach | Tran Dinh Hai | 27/11 22:00 | 5 h | M1-D01, M1-P01, PP-REG-*, PP-LOGIN-*, PP-PROFILE-* |
| S1-18 | Data model v1 - cụm B (Catalogue & PMS) | Tran Nhat Minh | Luong Chi Bach | 27/11 22:00 | 6 h | M1-D01, M1-P01, PP-ROOM-*, PP-SEARCH-*, PP-DISCOUNT-*, PP-PMS-* |
| S1-19 | Data model v1 - cụm C (Booking & Engagement) | Tran Dinh Hai | Tran Nhat Minh | 27/11 22:00 | 6 h | M1-D01, M1-P01, PP-BOOK-*, PP-MONEY-*, PP-RATING-*, PP-EVENT-* |
| S1-20 | Backend container diagram v1 (Excalidraw) | Luong Chi Bach | Tran Nhat Minh | 28/11 22:00 | 6 h | ARCH-D01, ARCH-D05, BE-U01 → BE-U09, M1-P02 |
| S1-21 | Frontend container diagram v1 + rationale kiến trúc FE (headless, tầng UI/hook/service/state) | Tran Dinh Hai | Luong Chi Bach | 28/11 22:00 | 5 h | ARCH-D01, FE-U01, FE-U02, FE-L01 → FE-L05 |
| S1-22 | Traceability matrix: mọi ID `PP-*` (Ultimo + cấp dưới còn hiệu lực) → service → entity → sơ đồ | Tran Nhat Minh | Tran Dinh Hai | 28/11 22:00 | 4 h | AGENTS §3b.2, M1-P01 |
| S1-23a | Wireframe v1 - đăng ký, đăng nhập, hồ sơ provider (2.1-2.3) | Luong Chi Bach | Tran Dinh Hai | 28/11 22:00 | 2 h | TW-S07 (3), FE-M01 ⚫ Bỏ 2026-12-02 (người dùng quyết định; issue đóng not planned, archive khỏi board) |
| S1-23b | Wireframe v1 - gói PMS, thông báo sự kiện (2.9, 2.10) | Tran Nhat Minh | Luong Chi Bach | 28/11 22:00 | 2 h | TW-S07 (3), FE-M01 ⚫ Bỏ 2026-12-02 (người dùng quyết định; issue đóng not planned, archive khỏi board) |
| S1-23c | Wireframe v1 - quản lý phòng, duyệt booking, giảm giá (2.4, 2.6, 2.8) | Tran Dinh Hai | Tran Nhat Minh | 28/11 22:00 | 3 h | TW-S07 (3), FE-M01 ⚫ Bỏ 2026-12-02 (người dùng quyết định; issue đóng not planned, archive khỏi board) |
| S1-24 | Gửi tin nhắn hỏi giảng viên về điểm bất thường PP SRS (A04, A09; thêm 2026-11-24 từ walkthrough D01) | Luong Chi Bach | Tran Dinh Hai | 26/11 22:00 | 1 h | AGENTS §3d, §3e |
| S1-25 | Thiết kế branding kit chung cho cả squad RoomScanner (CP + PP): logo, bảng màu, font hỗ trợ tiếng Việt + tiếng Thái, design token, hướng dẫn dùng (thêm 2026-11-24 theo yêu cầu người dùng) | [CẦN ĐIỀN] | [CẦN ĐIỀN] (1 PP + 1 CP) | [CẦN ĐIỀN] (nên trước S1-23a/b/c) | [CẦN ĐIỀN] | FE-M01, TW-S07 (3) |

### 3.5. Design task từ Stand-up 24/11

Theo [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up|Daily Stand-up 24/11]]: Bách đã design xong D01 → D04; các design còn lại của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] chia 3 batch. Reviewer mọi batch là Bách (check prompt trước khi implement). Design task là issue **mới**; issue vẽ sơ đồ chính thức liên quan (cột cuối) giữ nguyên owner/hạn (người dùng xác nhận 2026-11-24). D16 (squad design CP + PP) chưa giao trong buổi họp → giữ S2-04.

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement | Issue sơ đồ liên quan |
|---|---|---|---|---|---|---|---|
| S1-26 | Design Batch 1: D05 Data storage strategy, D06 Messaging & integration (Kafka) | Tran Nhat Minh | Luong Chi Bach | 25/11 21:00 | [CẦN ĐIỀN] | BE-U02, BE-U03, BE-U09, BE-M07, BE-M08, INT-U01 → INT-U03 | S1-15, S1-16 |
| S1-27 | Design Batch 2: D08 BE container, D10 BE component Reservation & Payment, D11 BE component PMS Integration, D14 Feature flow traces | Tran Nhat Minh | Luong Chi Bach | 26/11 22:00 | [CẦN ĐIỀN] | ARCH-D01, ARCH-D02, ARCH-D04 → D06, BE-U01 → BE-U09, M1-P02 | S1-20, S2-05, S2-06, S2-09, S2-12a/b/c |
| S1-28 | Design Batch 3: D17 Quality attribute justification | Tran Nhat Minh | Luong Chi Bach | 27/11 22:00 | [CẦN ĐIỀN] | M1-P03 | S2-13a/b/c |
| S1-29 | Design Batch 1: D07 Edge, security & resilience, D09 FE architecture & container, D12 FE component nghiệp vụ, D13 FE component headless | Tran Dinh Hai | Luong Chi Bach | 25/11 21:00 | [CẦN ĐIỀN] | BE-U04 → BE-U08, ARCH-D01, ARCH-D03, FE-U01, FE-U02, FE-L01 → FE-L05 | S1-21, S2-07, S2-08, S2-10 |
| S1-30 | Design Batch 2: D15 Deployment view (chuẩn bị M2) | Tran Dinh Hai | Luong Chi Bach | 26/11 21:00 | [CẦN ĐIỀN] | DEP-U01 → DEP-U06 | S1-03, S1-05 |
| S1-31 | Design Batch 3: D18 PMS shared design (PP tự design PMS rồi handoff cho team khác - quyết định #1 Stand-up 24/11) | Tran Dinh Hai | Luong Chi Bach | 27/11 21:00 | [CẦN ĐIỀN] | BE-U09, PP-PMS-S01, PP-PMS-S02, INT-U01 → INT-U03, TW-S06 | S1-16, S2-11 |
| S1-32 | Clear pending questions tồn đọng của PLAN-M1-02 (chỉ note 01 → 04), PP team tự quyết, push `main`; ping thầy qua Teams về discussion đang chờ | Tran Dinh Hai | Luong Chi Bach | 25/11 09:00 | [CẦN ĐIỀN] | AGENTS §3c.7-8, §3d, §3e | - |

Quy ước làm design task (Stand-up 24/11): branch `feature/<tên>/d01-d02 <mã-task-design>`; discussion/requirement mới push `main` rồi rebase branch đang làm; câu hỏi cần thầy log ngay cho Bách (urgent thì ping thầy qua Teams); câu hỏi mới trong `03-pending-questions/` người làm tự clear và update.

> Tiền tố ID theo [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS]]: `PP-REG`, `PP-LOGIN`, `PP-PROFILE`, `PP-ROOM`, `PP-SEARCH`, `PP-BOOK`, `PP-MONEY`, `PP-RATING`, `PP-DISCOUNT`, `PP-PMS`, `PP-EVENT`. Khi tạo issue, liệt kê ID cụ thể (ví dụ `PP-LOGIN-U04`).

### 3.6. Task sơ đồ chuyển từ Sprint 2 (2026-11-30)

Người dùng chốt 2026-11-30: mọi design D01 → D18 của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|PLAN-M1-02 §3]] thuộc Sprint 1. Các issue sơ đồ gắn với design dưới đây đổi field Sprint sang **Sprint 1** trên board; nội dung, owner, reviewer và DoD giữ như [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog#3.1. Chốt thiết kế|Sprint 2 Backlog §3.1, §3.2]].

| ID | Issue | Design |
|---|---|---|
| S2-04 | [#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/33) | D16 |
| S2-05 | [#34](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/34) | D10 |
| S2-06 | [#35](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/35) | D11 |
| S2-07 | [#36](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/36) | D12 |
| S2-08 | [#37](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/37) | D13 |
| S2-09 | [#38](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/38) | D08 |
| S2-10 | [#39](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/39) | D09 |
| S2-11 | [#40](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/40) | D18 |
| S2-12a | [#42](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/42) | D14 |
| S2-12b | [#43](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/43) | D14 |
| S2-12c | [#44](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/44) | D14 |
| S2-13a | [#45](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/45) | D17 |
| S2-13b | [#46](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/46) | D17 |
| S2-13c | [#47](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/47) | D17 |

### 3.7. Kết thúc Sprint 1: chuyển việc chưa xong (2026-11-30)

Theo [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/05-2026-11-30-sprint-retrospective|Sprint 1 Retro 30/11]]: mọi task Sprint 1 chưa **Done** (kể cả S2-04 → S2-13c ở §3.6) đổi field Sprint sang **Sprint 2** trên board, giữ nguyên Status, owner và DoD. Danh sách task carry-over ghi ở [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog#3.5. Task carry-over và task mới (2026-11-30)|Sprint 2 Backlog §3.5]]. S1-12, S1-13 Done theo buổi họp gộp 30/11.

## 4. Phụ thuộc giữa các task

```mermaid
flowchart LR
    S01["S1-01 Mail thầy"] --> S11["S1-11 Ghi CL-NN"]
    S02["S1-02 Chọn quốc gia"] --> S14["S1-14 Chốt với CP"]
    S06["S1-06 Design draft"] --> S17["S1-17 DM cụm A"] & S18["S1-18 DM cụm B"] & S19["S1-19 DM cụm C"]
    S14 --> S17 & S18 & S19
    S06 --> S20["S1-20 BE container v1"] & S21["S1-21 FE container v1"]
    S17 & S18 & S19 --> S22["S1-22 Traceability"]
    S20 & S21 & S22 --> S12["S1-12 Retro + Planning S2"]
    S22 -. "điểm bất thường D01" .-> S24["S1-24 Tin nhắn hỏi thầy"]
    S24 -. "câu trả lời" .-> S22
    S07["S1-07 Setup board"] --> S09["S1-09 Stand-up 1"]
    S32["S1-32 Clear pending questions"] --> S26["S1-26 Design B1 Minh"] & S29["S1-29 Design B1 Hai"]
    S26 --> S27["S1-27 Design B2 Minh"] --> S28["S1-28 Design B3 Minh"]
    S29 --> S27
    S29 --> S30["S1-30 Design B2 Hai"] --> S31["S1-31 Design B3 Hai"]
    S26 --> S31
    S04["S1-04 Mock K8s"] --> S05["S1-05 Tìm hiểu K8s"]
    style S06 fill:#922B21,stroke:#641E16,color:#ffffff
    style S12 fill:#1E8449,stroke:#145A32,color:#ffffff
```

`S1-06` nằm trên đường găng (critical path): trễ task này thì toàn bộ nhóm thiết kế v1 trễ theo.

## 5. DoD riêng từng task

Mỗi task tick **DoD chung D1-D5** ([[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/01-overview#5. Definition of Done chung|Overview §5]]) cộng các mục dưới đây.

### S1-01 - Draft mail gửi thầy
- [ ] Đã đối chiếu Forum D01, D02: bỏ câu VPS (đã trả lời: không tài trợ) và các câu PMS/Ultimo đã có đáp án
- [ ] Mỗi câu hỏi gắn requirement ID và cách hiểu dự phòng của nhóm
- [ ] Mail đã gửi; ngày gửi ghi vào issue

### S1-02 - Chọn quốc gia
- [x] Bảng so sánh ≥ 2 phương án (cấp hành chính, nguồn dữ liệu city, cùng sub-region) - [[design-rationales/geography-design-rationales/02-southeast-asia-administrative-division-research|Research]]
- [x] Quốc gia đã chọn ghi vào rationale mới trong `design-rationales/` - [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (đề xuất VN + TH, chờ duyệt)
- [ ] Đã báo team CP để dùng chung danh sách city

### S1-03 - Phương án hosting
- [ ] So sánh ≥ 3 phương án (chi phí, số máy, RAM/disk cho Kafka, giới hạn mạng RMIT)
- [ ] Đề xuất phân bổ Máy 1-5 khớp DEP-U01/U04
- [ ] Ghi rationale đề xuất (trạng thái: Đề xuất) trong `design-rationales/`

### S1-04 - Mock service Kubernetes
- [ ] 2 service build được bằng Docker, có README chạy local
- [ ] Repo/branch đã bàn giao cho Bach

### S1-05 - Tìm hiểu Kubernetes
- [ ] Deploy được 2 mock service lên cluster local (minikube/kind/k3s)
- [ ] Findings (khái niệm, lệnh, khó khăn, áp dụng cho M2) ghi vào `knowledge/` hoặc `technical-documents/devops/`
- [ ] Nếu đề xuất dùng Kubernetes cho M2: ghi rationale (trạng thái Đề xuất) trong `design-rationales/` (hậu kiểm 2 của biên bản)
- [ ] Trình bày ngắn ở buổi retro

### S1-06 - Design draft
- [ ] Danh sách service + bounded context + trách nhiệm, trace tới nhóm tính năng SRS
- [ ] Mỗi service có DB riêng và connection string riêng (BE-U03)
- [ ] Outline Kafka topic giữa service và với CP/PMS khớp API contract v0.2.0
- [ ] Cả Minh và Hai đã review (D3)

### S1-07 - Setup GitHub Project
- [ ] Cột "Retrospective Meeting" đã tạo cạnh Documentation
- [ ] Field Reviewer, Deadline, Effort có trên board
- [ ] Issue template chứa DoD chung D1-D5
- [ ] Toàn bộ task Sprint 1 có issue + assignee + deadline + effort (không còn task chỉ nằm trên Microsoft Teams)

### S1-08 - Project Charter
- [ ] Draft tại `group-contract/01-project-charter-milestone-1.md`, đúng cấu trúc template, nội dung tiếng Anh; đã thêm vào `group-contract/00-index.md`
- [ ] Không còn `[CẦN ĐIỀN]` ở các trường bắt buộc
- [ ] Đủ chữ ký/duyệt của mọi thành viên
- [ ] File `.docx` final sẵn sàng nộp trước M1

### S1-09, S1-10 - Biên bản stand-up
- [ ] Tạo từ template; có did/do/blocks cho **từng** thành viên (S1-09: đã tạo, còn `[CẦN ĐIỀN]` giờ họp, chủ trì, Did của Hải)
- [ ] Đăng lên cột Documentation trong 24 h; `github-board-uploaded: true` (S1-09: [#82](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/82))
- [ ] Đã thêm vào index sprint
- [ ] S1-09: đẩy biên bản + record cho Hải, Minh

### S1-11 - Ghi clarification
- [ ] Note `NN-YYYY-MM-DD-<chu-de>.md`, `id: CL-NN`, câu hỏi/đáp nguyên văn
- [ ] Tài liệu bị ảnh hưởng đã cập nhật, trạng thái 🔁 Đã áp dụng

### S1-12, S1-13 - Retro + Planning
- [ ] Demo thiết kế v1; đánh giá: làm tốt, rào cản, rủi ro, cải tiến
- [ ] Biên bản đăng cột "Retrospective Meeting" trong 24 h
- [ ] Folder `meeting-minutes/sprint-2-DD-MM-2026/` + index đã tạo
- [ ] Task Sprint 2 đã chuyển sang Sprint Backlog với đủ field

### S1-14 - Chốt với CP
- [ ] Ký hiệu ERD + quy ước tham chiếu liên service đã thống nhất, có bằng chứng (issue/biên bản squad)
- [ ] City list + payment gateway đã chốt và ghi vào repo API contract

### S1-15 - API contract follow-up
- [ ] R-01 → R-12: mỗi mục ghi feedback của CP và cách PP xử lý
- [ ] README version và checklist mục 7, 8 cập nhật đúng trạng thái
- [ ] Task "API contract" có trên cột Documentation

### S1-16 - Draft PMS contract
- [ ] Operation, trường dữ liệu, định danh, topic, ai sở hữu dữ liệu (lưu bản sao hay forward - Forum D02 để nhóm tự chốt)
- [ ] Ví dụ JSON cho mỗi message (TW-U04)
- [ ] Đã gửi squad partner; một bản lưu trong repo của team

### S1-17, S1-18, S1-19 - Data model v1 từng cụm
- [ ] Dùng đúng ký hiệu ERD đã chốt ở S1-14; boundary theo service
- [ ] Mọi entity có khóa, thuộc tính chính, kiểu dữ liệu; quan hệ có cardinality
- [ ] Tham chiếu sang service khác vẽ theo quy ước đã chốt
- [ ] Mỗi ID tính năng của cụm được ít nhất một entity hỗ trợ (đối chiếu S1-22)

### S1-20 - BE container v1
- [ ] Vẽ bằng Excalidraw theo `c4-rules/` (không emoji); lưu `technical-documents/c4/`
- [ ] Có API Gateway, Discovery Service có credential, Kafka, DB mỗi service, rate limit, circuit breaker, CP, PMS, payment gateway
- [ ] Container nhiều instance vẽ theo MI-1 → MI-9 (ví dụ Reservation dự phòng)
- [ ] Mandatory check L1, L2 đạt; note giải thích có spec + traceability + design discussion 7 mục

### S1-21 - FE container v1
- [ ] Thể hiện SPA, tầng UI/hook/service/state, kết nối API Gateway
- [ ] Rationale FE (headless + chọn 2 phần tử UI chung, 2 component nghiệp vụ cho FE-U01) trong `design-rationales/frontend-design-rationales/`
- [ ] Các mục Excalidraw/L1/L2 như S1-20

### S1-22 - Traceability matrix
- [ ] Đủ ID Ultimo **và** ID cấp dưới còn hiệu lực (AGENTS §3b.1)
- [ ] Đánh dấu ID chưa được service/entity/sơ đồ nào bao phủ → tạo task bổ sung cho Sprint 2

### S1-23a, S1-23b, S1-23c - Wireframe v1
- [ ] Wireframe các màn chính, theo [[design-rationales/frontend-design-rationales/01-ui-styles-rationale|UI Styles Rationale]]
- [ ] Đánh dấu phần tử dùng headless component
- [ ] Lưu ảnh/link Figma trong `technical-documents/` và link trong issue


### S1-24 - Tin nhắn hỏi giảng viên
- [ ] Chốt danh sách câu hỏi (A08, A10 thêm hoặc bỏ); reviewer duyệt trước khi gửi
- [ ] Đã gửi; ghi kênh và ngày gửi trong issue
- [ ] Nhận phản hồi của giảng viên; ghi nguyên văn vào `assignment-requirements/forum-qna/discussion-NN/` + cập nhật index (AGENTS §3e.3)
- [ ] Cập nhật note D01 và S1-22 theo câu trả lời

### S1-25 - Branding kit cho squad
- [ ] Logo (chính, icon, favicon; nền sáng và tối) dạng SVG + PNG trong `documents/system-branding/media-assets/`
- [ ] Bảng màu có mã hex và bảng kiểm tra tương phản WCAG AA
- [ ] Font có license miễn phí, đã thử chữ tiếng Việt và tiếng Thái ([[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]])
- [ ] File design token chia sẻ với team CP; CP đồng ý (có bằng chứng)
- [ ] Hướng dẫn dùng trong `documents/system-branding/`, cập nhật `00-index.md`; báo các task wireframe S1-23a/b/c

### S1-26 → S1-31 - Design batch
- [ ] Mỗi design D-NN của batch có note walkthrough trong folder tương ứng của [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]], trace được ID requirement (Ultimo + cấp dưới còn hiệu lực)
- [ ] Prompt implement đã được Bách check trước khi chạy
- [ ] Câu hỏi mở đưa vào `03-pending-questions/` (PQ-NN) và tự clear/update; câu hỏi cần thầy đã log cho Bách
- [ ] Cập nhật trạng thái design trong `02-dependency-matrix.md` và [[sandbox/status-tracking|Status Tracking]]
- [ ] Làm trên branch `feature/<tên>/...`, rebase theo `main` mới nhất, PR link vào issue
- [ ] PR có bảng **Thay đổi truy vết** (ID · Service/Entity · Phủ · lỗ hổng `G-NN` mới); ma trận D01 được người tổng hợp cập nhật khi merge, người làm design không tự sửa ma trận (PQ-30, chờ Bách xác nhận)

### S1-32 - Clear pending questions
- [ ] Rà mọi mục mở trong note 01 (thầy), 02 (team PP), 03 (team CP); mục của team PP do Hải chốt kèm lý do ngắn
- [ ] Mục đã chốt chuyển sang 04 (lịch sử) kèm nguồn chốt; dashboard `03-pending-questions/00-index.md` cập nhật
- [ ] Push `main` trước 09:00 25/11, báo team rebase branch design
- [ ] Đã ping thầy qua Teams về discussion đang chờ; ghi ngày vào issue

## 6. Issue trên GitHub Project

Đã log lên [Provider-Portal-Board](https://github.com/orgs/RMIT-Squad-9-System-Architecture/projects/1) ngày 2026-11-23: issue trong repo `pps-provider-portal-master`, milestone "Milestone 1", Status **Sprint Backlog**, field Sprint / Deadline / Effort (h) / Task Reviewer đã điền. Tiêu đề và nội dung issue viết tiếng Anh; DoD chung D1-D5 + DoD riêng nằm trong body. S1-26 → S1-32 log ngày 2026-11-24 (issue #75 → #81, Sprint Backlog, reviewer Luong Chi Bach), Effort (h) để trống chờ owner ước lượng.

| ID | Issue | Tiêu đề trên board |
|---|---|---|
| S1-01 | [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/5) | Draft email of open questions to the lecturer |
| S1-02 | [#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/6) | Choose >= 2 countries in one sub-region with similar administrative divisions |
| S1-03 | [#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/7) | Research hosting options for M2 (free-tier, laptop + ngrok, Docker image) |
| S1-04 | [#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/8) | Code 2 mock services for Kubernetes practice and hand over |
| S1-05 | [#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/9) | Study Kubernetes and report findings |
| S1-06 | [#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/10) | Draft first design: service decomposition, DB per service, Kafka topic outline |
| S1-07 | [#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/11) | Set up GitHub Project: Retrospective Meeting column, DoD issue template, move all tasks from Teams |
| S1-08 | [#12](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/12) | Project Charter: Markdown draft → approval → .docx |
| S1-09 | [#13](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/13) | Stand-up 1 minutes (24/11) - đổi owner sang Bach, hạn 25/11, In-Progress (2026-11-24); biên bản đăng tại [#82](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/82) |
| S1-10 | [#14](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/14) | Stand-up 2 minutes (27/11) |
| S1-11 | [#15](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/15) | Record lecturer clarifications (CL-NN) and update affected docs |
| S1-12 | [#16](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/16) | Facilitate Sprint 1 Review & Retrospective + Sprint 2 Planning |
| S1-13 | [#17](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/17) | Sprint 1 Retro + Sprint 2 Planning minutes |
| S1-14 | [#18](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/18) | Agree with CP: shared ERD notation, cross-service reference convention, city list, payment gateway |
| S1-15 | [#19](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/19) | API contract follow-up: log CP review R-01..R-12, update README version |
| S1-16 | [#20](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/20) | Draft PMS contract with the partner squad |
| S1-17 | [#21](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/21) | Data model v1 - cluster A (Identity & Provider: SRS 2.1-2.3) |
| S1-18 | [#22](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/22) | Data model v1 - cluster B (Catalogue & PMS: SRS 2.4, 2.5, 2.8, 2.9) |
| S1-19 | [#23](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/23) | Data model v1 - cluster C (Booking & Engagement: SRS 2.6, 2.7, 2.10) |
| S1-20 | [#24](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/24) | Backend container diagram v1 (Excalidraw) |
| S1-21 | [#25](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/25) | Frontend container diagram v1 + FE architecture rationale (headless, UI/hook/service/state) |
| S1-22 | [#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/26) | Traceability matrix: every PP-* ID → service → entity → diagram |
| S1-23a | [#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/27) | Wireframes v1 - registration, login, provider profile (SRS 2.1-2.3) ⚫ Bỏ 2026-12-02 (người dùng quyết định; issue đóng not planned, archive khỏi board) |
| S1-23b | [#28](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/28) | Wireframes v1 - PMS package, event announcements (SRS 2.9, 2.10) ⚫ Bỏ 2026-12-02 (người dùng quyết định; issue đóng not planned, archive khỏi board) |
| S1-23c | [#29](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/29) | Wireframes v1 - room management, booking approval, discounts (SRS 2.4, 2.6, 2.8) ⚫ Bỏ 2026-12-02 (người dùng quyết định; issue đóng not planned, archive khỏi board) |
| S1-24 | [#71](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/71) | Send SRS clarification message to the lecturer (PMS subscription, escrow) |
| S1-25 | [#72](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/72) | Design squad-wide branding kit for RoomScanner (CP + PP) |
| S1-26 | [#75](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/75) | Design Batch 1 - D05, D06 (Data storage strategy; Messaging & integration (Kafka)) |
| S1-27 | [#76](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/76) | Design Batch 2 - D08, D10, D11, D14 |
| S1-28 | [#77](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/77) | Design Batch 3 - D17 (Quality attribute justification) |
| S1-29 | [#78](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/78) | Design Batch 1 - D07, D09, D12, D13 |
| S1-30 | [#79](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/79) | Design Batch 2 - D15 (Deployment view (M2 preparation)) |
| S1-31 | [#80](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/80) | Design Batch 3 - D18 (PMS shared design) |
| S1-32 | [#81](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/81) | Clear pending questions 01-04 of PLAN-M1-02 and push to main |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/01-overview|PLAN-M1-01 Overview]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/04-workload-and-coverage|Workload & Coverage]]
- [[meeting-minutes/sprint-1-22-11-2026/01-2026-11-22-sprint-planning|Sprint 1 Planning - 2026-11-22]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|Provider Portal SRS (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 - Interpretation]]
- [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]
- [[templates/01-meeting-minutes/01-meeting-minutes-template|Meeting Minutes Template]]
- [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up|Daily Stand-up - 2026-11-24]]
