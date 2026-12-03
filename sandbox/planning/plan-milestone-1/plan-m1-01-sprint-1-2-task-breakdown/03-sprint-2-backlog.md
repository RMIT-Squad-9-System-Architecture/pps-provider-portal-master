---
id: PLAN-M1-01
tags: [planning, milestone-1, sprint-2, backlog, pps]
aliases: [Sprint 2 Backlog, PLAN-M1-01 Sprint 2]
sprint: Sprint 2
sprint-start: 2026-11-29
sprint-end: 2026-12-05
---
# 🏁 Sprint 2 Backlog - 29/11 → 05/12/2026

> [!abstract] Tóm tắt
> Sprint 2 là sprint nộp bài: 33 mã task (41 dòng kể cả task con; 119.5 h, mỗi người ~40 h) chia 4 nhóm - chốt thiết kế (data model v2, squad data model, 4 component diagram, container v2, PMS contract), giải trình (feature trace M1-P02, quality attribute M1-P03, traceability Ultimo), report LaTeX, và nộp bài + teamwork (Contribution Declaration, phỏng vấn, zip, peer review). **Freeze sơ đồ 01/12, report draft 02/12, chốt zip 12:00 04/12.**

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|🏠 PLAN-M1-01]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|Sprint 1 Backlog]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/04-workload-and-coverage|Workload & Coverage]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sprint goal]] |
| 2 | [[#2. Component diagram đề xuất]] |
| 3 | [[#3. Backlog]] |
| 4 | [[#4. Phụ thuộc và đường găng]] |
| 5 | [[#5. DoD riêng từng task]] |
| 6 | [[#6. Issue trên GitHub Project]] |

## 1. Sprint goal

| # | Kết quả cuối Sprint 2 | Requirement |
|---|---|---|
| G1 | Đúng 1 BE container, 1 FE container, 2 BE component, 2 FE component - nhất quán, qua L1/L2 | ARCH-D01 → ARCH-D06 |
| G2 | Data model team hoàn chỉnh + squad data model gộp CP + PP một ký hiệu | M1-D01, M1-P01, Forum D01 |
| G3 | Report LaTeX đúng template, có feature trace và 6 thuộc tính chất lượng × (2 ưu + 2 hạn chế) | M1-D01, M1-P02, M1-P03 |
| G4 | Nộp đủ: report, squad design, Contribution Declaration, Project Charter, zip GitHub - trước 18:00 04/12 | M1-D02, TW-S09, TW-E01 → TW-E04 |
| G5 | Mỗi thành viên trả lời được câu hỏi về kiến trúc, data model, feature, quality của cả team | Presentation, M1-P04 |

## 2. Component diagram đề xuất

Lựa chọn dưới đây thỏa ARCH-D02 (component bên trong giao tiếp với nhau, **và** với subsystem partner, **và** với hệ thống bên ngoài) và ARCH-D03 (headless: một component nghiệp vụ + headless component của nó). Chốt lại ở Sprint 2 Planning dựa trên container v1.

| Sơ đồ | Phạm vi đề xuất | Partner | Hệ thống bên ngoài | Owner |
|---|---|---|---|---|
| BE component #1 | Reservation & Payment/Escrow Service (gồm instance dự phòng) | CP - booking request/response qua Kafka | Payment gateway sandbox | Tran Nhat Minh |
| BE component #2 | Room Catalogue Service (gồm publish phòng lên PMS) | CP - search/catalogue request qua Kafka | PMS dùng chung giữa các squad | Luong Chi Bach |
| FE component #1 | Component nghiệp vụ "Duyệt booking" (front-desk approval) | - | - | Tran Dinh Hai |
| FE component #2 | Headless component của #1 (ví dụ headless list/table + confirm action) | - | - | Tran Nhat Minh |

## 3. Backlog

Chuyển Sprint (2026-11-30): S2-04 → S2-13c gắn với design PLAN-M1-02 nên được tính là việc của Sprint 1 (Sprint 1 Backlog §3.6); vì chưa xong khi Sprint 1 kết thúc, chúng carry-over về Sprint 2 cùng các task S1 chưa Done, xem §3.5.

### 3.1. Chốt thiết kế

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S2-01 | Data model v2 - cụm A (xử lý feedback, khớp traceability) | Luong Chi Bach | Tran Dinh Hai | 30/11 22:00 | 2 h | M1-D01, M1-P01 |
| S2-02 | Data model v2 - cụm B | Tran Nhat Minh | Luong Chi Bach | 30/11 22:00 | 2 h | M1-D01, M1-P01 |
| S2-03 | Data model v2 - cụm C | Tran Dinh Hai | Tran Nhat Minh | 30/11 22:00 | 2 h | M1-D01, M1-P01 |
| S2-04 | Squad data model gộp CP + PP (một ký hiệu, boundary theo service; ảnh lớn thì hyperlink) | Luong Chi Bach | Tran Nhat Minh + đại diện CP | 01/12 22:00 | 5 h | M1-D01, Forum D01 Q4 |
| S2-05 | BE component diagram #1 - Reservation & Payment/Escrow | Tran Nhat Minh | Luong Chi Bach | 01/12 22:00 | 6 h | ARCH-D02, ARCH-D04, ARCH-D05, PP-BOOK-*, PP-MONEY-* |
| S2-06 | BE component diagram #2 - Room Catalogue + publish PMS | Luong Chi Bach | Tran Dinh Hai | 01/12 22:00 | 6 h | ARCH-D02, ARCH-D04, ARCH-D05, PP-ROOM-*, PP-PMS-*, BE-U09 |
| S2-07 | FE component diagram #1 - component nghiệp vụ | Tran Dinh Hai | Tran Nhat Minh | 01/12 22:00 | 5 h | ARCH-D03, FE-U01, FE-L01 → FE-L05 |
| S2-08 | FE component diagram #2 - headless component | Tran Nhat Minh | Tran Dinh Hai | 01/12 22:00 | 5 h | ARCH-D03, FE-U01, FE-U02 |
| S2-09 | BE container diagram v2 (khớp component + data model v2) | Luong Chi Bach | Tran Nhat Minh | 01/12 22:00 | 2 h | ARCH-D01, ARCH-D06 |
| S2-10 | FE container diagram v2 | Tran Dinh Hai | Luong Chi Bach | 01/12 22:00 | 2 h | ARCH-D01, ARCH-D06 |
| S2-11 | Chốt PMS contract với squad partner, mỗi bên giữ một bản trong repo | Tran Nhat Minh | Luong Chi Bach | 01/12 22:00 | 3 h | BE-U09, TW-S06, Forum D02 §1b |
| S2-33 | Wireframe v2 thống nhất style (gộp 3 phần của S1-23) | Tran Dinh Hai | Luong Chi Bach | 01/12 22:00 | 3 h | TW-S07 (3), FE-M01, FE-M02 ⚫ Bỏ 2026-12-02 (người dùng quyết định; issue đóng not planned, archive khỏi board) |

### 3.2. Giải trình

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S2-12a | Feature trace: tạo phòng → lưu → publish PMS | Luong Chi Bach | Tran Dinh Hai | 02/12 22:00 | 2 h | M1-P02 |
| S2-12b | Feature trace: CP gửi booking → PP duyệt → escrow → kết quả | Tran Nhat Minh | Luong Chi Bach | 02/12 22:00 | 2 h | M1-P02 |
| S2-12c | Feature trace: CP search → PP trả kết quả; PP thông báo sự kiện | Tran Dinh Hai | Tran Nhat Minh | 02/12 22:00 | 2 h | M1-P02 |
| S2-13a | Quality: Maintainability + Extensibility (mỗi cái 2 ưu, 2 hạn chế, ví dụ cụ thể) | Luong Chi Bach | Tran Nhat Minh | 02/12 22:00 | 3 h | M1-P03 |
| S2-13b | Quality: Resilience + Scalability | Tran Nhat Minh | Tran Dinh Hai | 02/12 22:00 | 3 h | M1-P03 |
| S2-13c | Quality: Security + Performance | Tran Dinh Hai | Luong Chi Bach | 02/12 22:00 | 3 h | M1-P03 |
| S2-14 | Kiểm tra traceability cuối: đủ mọi ID Ultimo + cấp dưới còn hiệu lực trên sơ đồ/data model | Tran Nhat Minh | Luong Chi Bach | 02/12 22:00 | 3 h | AGENTS §3b.2, M1-P01 |

### 3.3. Report LaTeX

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S2-15 | Setup report: copy `m1-report-skeleton.tex`, build XeLaTeX, chia file chương | Luong Chi Bach | Tran Dinh Hai | 30/11 22:00 | 2 h | M1-D01, AGENTS §3 (report) |
| S2-16 | Chương: Introduction, system overview, Backend architecture (container + 2 component) | Luong Chi Bach | Tran Nhat Minh | 02/12 22:00 | 5 h | M1-D01, ARCH-D01, ARCH-D02 |
| S2-17 | Chương: Data model (team + squad, entity, quan hệ, độ bao phủ tính năng) | Tran Nhat Minh | Tran Dinh Hai | 02/12 22:00 | 5 h | M1-D01, M1-P01 |
| S2-18 | Chương: Frontend architecture, UX/UI, Teamwork process | Tran Dinh Hai | Luong Chi Bach | 02/12 22:00 | 5 h | M1-D01, ARCH-D03, TW-S* |
| S2-19 | Pre-submission checklist (rubric), Appendix, References, rà caption + Explanatory note | Tran Dinh Hai | Tran Nhat Minh | 03/12 18:00 | 2 h | M1-P04, report template |
| S2-20a | Cross-review chương FE/UX/Teamwork (S2-18) | Luong Chi Bach | - | 03/12 12:00 | 1.5 h | TW-M02 |
| S2-20b | Cross-review chương Intro/BE (S2-16) | Tran Nhat Minh | - | 03/12 12:00 | 1.5 h | TW-M02 |
| S2-20c | Cross-review chương Data model (S2-17) | Tran Dinh Hai | - | 03/12 12:00 | 1.5 h | TW-M02 |

### 3.4. Nộp bài, phỏng vấn và teamwork

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S2-21 | Contribution Declaration (`TeamworkContribution.xlsx`) + bằng chứng GitHub, map họ tên ↔ username | Tran Dinh Hai | Luong Chi Bach + Tran Nhat Minh xác nhận | 03/12 22:00 | 3 h | TW-S09, TW-E01, P2 |
| S2-22 | Teamwork evidence pack + audit DoD (tỷ lệ Done không hợp lệ < 10%) | Tran Dinh Hai | Tran Nhat Minh | 03/12 22:00 | 3 h | TW-U01 → TW-U03, TW-M02 |
| S2-23 | Biên bản Stand-up 3 (01/12), đăng cột Documentation trong 24 h | Luong Chi Bach | Tran Dinh Hai | 02/12 22:00 | 1 h | TW-S04 |
| S2-24 | Biên bản Stand-up 4 (03/12), đăng cột Documentation trong 24 h | Tran Nhat Minh | Luong Chi Bach | 04/12 12:00 | 1 h | TW-S04 |
| S2-25 | Bộ trình bày phỏng vấn: slide (nếu dùng) + bản đồ mở file nhanh | Luong Chi Bach | Tran Dinh Hai | 03/12 18:00 | 3 h | M1-P04, Presentation |
| S2-26a | Q&A bank: kiến trúc BE, data model cụm A, squad model, maintainability/extensibility | Luong Chi Bach | Tran Nhat Minh | 03/12 18:00 | 2 h | Presentation (1)(3)(4) |
| S2-26b | Q&A bank: Reservation/escrow, PMS, data model cụm B, resilience/scalability, headless | Tran Nhat Minh | Tran Dinh Hai | 03/12 18:00 | 2 h | Presentation (1)(2)(4) |
| S2-26c | Q&A bank: FE architecture, UX, data model cụm C, security/performance | Tran Dinh Hai | Luong Chi Bach | 03/12 18:00 | 2 h | Presentation (2)(3)(4) |
| S2-27 | Mock interview hỏi chéo (mỗi người trả lời câu về phần người khác) | Cả team (1.5 h/người) | - | 03/12 tối | 4.5 h | Presentation, R5 |
| S2-28 | Nộp bài: public repo (không sớm hơn 18:00 03/12), zip squad trên GitHub, nộp Canvas cùng CP | Tran Nhat Minh | Luong Chi Bach | 04/12 12:00 (hạn 18:00) | 2 h | M1-D01, M1-D02, TW-E02, TW-E03, P3 |
| S2-29 | Sprint 2 Review & Retrospective, biên bản đăng cột "Retrospective Meeting" | Tran Dinh Hai | Luong Chi Bach | 05/12 22:00 | 2 h | TW-S05 |
| S2-30 | Buổi retrospective cả squad với giảng viên | Cả team (1.5 h/người) | - | TBA | 4.5 h | TW-S05 |
| S2-31 | Peer review A4, chấm 1-5 từng thành viên kèm giải thích | Cả team (1 h/người) | - | 06/12 18:00 | 3 h | TW-S08 |
| S2-32 | Ước lượng khối lượng M2 theo Ultimo (HO-M1-02 #4) | Luong Chi Bach | Tran Nhat Minh | 05/12 22:00 | 2 h | HO-M1-02, AGENTS §3b |

### 3.5. Task carry-over và task mới (2026-11-30)

Nguồn: [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/05-2026-11-30-sprint-retrospective|Sprint 1 Retro 30/11]] và [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning|Sprint 2 Planning 30/11]].

| Nhóm | Task |
|---|---|
| Carry-over từ Sprint 1 (giữ Status, owner, DoD) | S1-03 (#7), S1-05 (#9), S1-08 (#12), S1-10 (#14), S1-14 → S1-22 (#18 → #26), S1-23a → S1-23c (#27 → #29), S1-24 (#71), S1-25 (#72), S1-27 (#76), S1-28 (#77), S1-30 (#79), S1-31 (#80), S1-32 (#81), S1-33 (#94), S1-35 (#97), S2-04 → S2-11 (#33 → #40), S2-12a → S2-13c (#42 → #47) |

| ID | Task | Assignee | Reviewer | Deadline | Effort | Requirement |
|---|---|---|---|---|---|---|
| S2-35 | Thiết kế luồng upload, lưu trữ, chia sẻ tham chiếu ảnh/logo (có diagram Excalidraw); ghi lại và kiểm tra luồng hiện tại, không chọn lại kiến trúc upload | Luong Chi Bach | [CẦN ĐIỀN] | 01/12 23:59 | [CẦN ĐIỀN] | PP-PROFILE-M01, PP-ROOM-S05, PP-SEARCH-S03 |
| S2-36 | Report onboarding: hướng dẫn làm report trong repo, plan report + link ở `documents/reports/`, rebase report, cài LaTeX | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | PLAN-M1-04 |

Dọn board 2026-11-30 (người dùng duyệt): đóng Done S1-17 → S1-21 (#21 → #25), S1-10 (#14); đóng duplicate rồi archive S2-05, S2-06, S2-07, S2-09 (#34, #35, #36, #38), S2-12a → S2-13c (#42 → #47) vì trùng batch S1-27 (#76), S1-28 (#77), S1-29 (#78); đóng not planned rồi archive S2-01 → S2-03 (#30 → #32, D04 đã gộp ERD v0.2.1), S1-16 (#20, gộp vào S2-11 #40), S1-25 (#72), S1-35 (#97), #1. Giữ mở S2-08 (#37) và S2-10 (#39) vì #78 đã đóng mà sơ đồ chính thức D13 và FE container v2 chưa xong. Trace event announcement (từ S2-12c) chuyển về #76.

Phân công khác từ Sprint 2 Planning: S2-04 (D16) chờ CP, Tran Nhat Minh giục Lam (hạn 02/12 12:00) (Forum D06: ghi deadline tích hợp và CP block trong stand-up); S2-11 (PMS integration) do Tran Dinh Hai phụ trách cùng team Vinh, Tran Nhat Minh hỗ trợ.

### 3.6. Service owner cho Milestone 2 (2026-12-03)

Nguồn: [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning|Sprint 2 Planning]], quyết định #5, #6 (bổ sung 2026-12-03, Luong Chi Bach chốt). Mỗi service có một owner chịu trách nhiệm code, test và tài liệu ở M2; task con theo sprint tạo ở từng buổi Sprint Planning M2 và link về issue owner. Ghi nhận M1 (task, Contribution Declaration M1) **không đổi**, vẫn theo bằng chứng GitHub.

| ID | Service / phần việc | Owner | Hạn | Issue | Design nguồn |
|---|---|---|---|---|---|
| M2-01 | API Gateway | Luong Chi Bach | 13/01/2027 | [#145](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/145) | D07, D08 |
| M2-02 | Account Service | Luong Chi Bach | 13/01/2027 | [#146](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/146) | D04 cụm A, D08, D19 |
| M2-03 | i18n `en`/`vi`/`th` trên Web App (triển khai design F11; design M1 của Tran Dinh Hai, PR #125) | Luong Chi Bach | 13/01/2027 | [#147](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/147) | D09 F11 |
| M2-04 | PMS Integration Service | Tran Dinh Hai + Tran Nhat Minh | 13/01/2027 | [#148](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/148) | D11, D18 |
| M2-05 | Room Catalogue Service | Tran Nhat Minh | 13/01/2027 | [#149](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/149) | D20, D04 cụm B, D19 |
| M2-06 | Search Service | Tran Nhat Minh | 13/01/2027 | [#150](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/150) | D05 §7, D06 |
| M2-07 | Booking Service (Reservation + Payment/Escrow) | Tran Nhat Minh | 13/01/2027 | [#151](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/151) | D10, D04 cụm C |
| M2-08 | Rating Service | Tran Dinh Hai | 13/01/2027 | [#152](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/152) | D04 cụm C, D06 |
| M2-09 | Event Notification Service | Tran Dinh Hai | 13/01/2027 | [#153](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/153) | D04 cụm C, D06 |
| M2-10 | Discovery Service | Tran Dinh Hai | 13/01/2027 | [#154](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/154) | D07 §4, D08 |

Cách chia: Bách giữ cửa vào và danh tính (Gateway, Account) cùng i18n; PMS Integration chung hai người vì phụ thuộc Squad 10; sáu service còn lại chia 3-3 theo phần đã thiết kế ở M1 (Minh: cụm B và D10; Hải: Rating, Event Notification thuộc cụm C và Discovery). Reviewer, effort và sprint điền ở Sprint Planning M2. Ngày 2026-12-04 các issue này thành **Epic** và được tách User Story ở [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/00-index|PLAN-M2-02]].

## 4. Phụ thuộc và đường găng

```mermaid
flowchart TB
    P["Sprint 2 Planning"] --> DM2["S2-01..03 Data model v2"] --> SQ["S2-04 Squad data model"]
    P --> CMP["S2-05..08 Component diagrams"] --> CT2["S2-09, S2-10 Container v2"]
    CT2 --> FREEZE["01/12 FREEZE sơ đồ"]
    SQ --> FREEZE
    FREEZE --> TR["S2-12 Feature trace"] & QA["S2-13 Quality"] & TC["S2-14 Traceability"]
    SETUP["S2-15 Setup report"] --> CH["S2-16..18 Chương report"]
    TR & QA & TC --> CH
    CH --> RV["S2-19, S2-20 Checklist + Cross-review"]
    RV --> SUB["S2-28 Nộp 04/12"]
    CON["S2-21 Contribution"] --> SUB
    QB["S2-26 Q&A bank"] --> MOCK["S2-27 Mock interview"]
    style FREEZE fill:#922B21,stroke:#641E16,color:#ffffff
    style SUB fill:#1E8449,stroke:#145A32,color:#ffffff
```

Đường găng: component diagram → freeze 01/12 → chương report → cross-review → nộp. Q&A bank và Contribution Declaration chạy song song, không chờ report.

## 5. DoD riêng từng task

Mỗi task tick **DoD chung D1-D5** ([[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/01-overview#5. Definition of Done chung|Overview §5]]) cộng các mục dưới đây.

### S2-01, S2-02, S2-03 - Data model v2
- [ ] Đã xử lý mọi feedback của reviewer Sprint 1 (ghi cách xử lý - TW-M02)
- [ ] Không còn ID tính năng của cụm bị đánh dấu "chưa bao phủ" ở traceability
- [ ] Entity tên tiếng Anh, thống nhất với API contract và sơ đồ

### S2-04 - Squad data model
- [ ] Một ký hiệu duy nhất cho cả CP và PP; boundary theo service của cả hai team
- [ ] Tham chiếu liên service/liên team theo quy ước đã chốt
- [ ] Có bằng chứng CP đã review (issue/comment)
- [ ] Ảnh lớn → file trong submission folder + hyperlink trong report

### S2-05, S2-06 - BE component diagram
- [ ] Đủ L1: Controller → Service → Domain Model ← Repository → database
- [ ] Component nội bộ giao tiếp với nhau, với partner (CP) **và** với hệ thống bên ngoài, có đường đi và phần tử nhận
- [ ] Container/partner/hệ thống ngoài vẽ dạng hộp trừu tượng (ARCH-D04); mỗi component ghi trách nhiệm, công nghệ, kênh REST/Kafka (ARCH-D05)
- [ ] Note giải thích (spec, traceability, design discussion 7 mục) trong `technical-documents/c4/` + index

### S2-07, S2-08 - FE component diagram
- [ ] #1 là component nghiệp vụ, #2 là headless component **của chính nó** (ARCH-D03)
- [ ] Thấy rõ tầng UI / hook / service / state; UI không gọi backend trực tiếp (FE-L02)
- [ ] Thể hiện phần trình bày tùy biến theo page (FE-U01) và hành vi tái sử dụng tách khỏi render (FE-U02)
- [ ] Note giải thích + index như S2-05

### S2-09, S2-10 - Container v2
- [ ] Khớp tên/kênh/topic với component diagram, data model v2 và API/PMS contract
- [ ] Trace được các luồng ở S2-12 (M1-P02)

### S2-11 - PMS contract
- [ ] Squad partner đã xác nhận (hoặc ghi rõ giả định + dùng mock theo Forum D02)
- [ ] Một bản trong repo của team; link trong report

### S2-33 - Wireframe v2
- [ ] Một style thống nhất; đánh dấu phần tử headless khớp S2-07/S2-08
- [ ] Ảnh export dùng được trong chương UX/UI của report

### S2-12a, S2-12b, S2-12c - Feature trace
- [ ] Mỗi luồng đi qua: FE tầng → API Gateway → service → Kafka/DB → partner/hệ thống ngoài (nếu có)
- [ ] Có sơ đồ hoặc bảng bước, dùng đúng tên trên container diagram

### S2-13a, S2-13b, S2-13c - Quality attributes
- [ ] Mỗi thuộc tính đúng 2 ưu điểm + 2 hạn chế, ví dụ cụ thể từ hệ thống PP
- [ ] Tận dụng `03-quality-attributes.md` của repo API contract, không mâu thuẫn

### S2-14 - Traceability cuối
- [ ] 100% ID Ultimo và ID cấp dưới còn hiệu lực có service + entity + sơ đồ
- [ ] ID còn thiếu → báo owner trước 02/12 12:00

### S2-15 → S2-20 - Report
- [ ] Giữ nguyên preamble và thứ tự Title → Declaration → Abstract → TOC/LOF/LOT → nội dung → Pre-submission Checklist → Appendix → References
- [ ] Mọi hình có caption + "Explanatory note"; mọi bảng booktabs có caption
- [ ] Nội dung tiếng Anh; không còn `[TO FILL]`
- [ ] Build XeLaTeX không lỗi; PDF mới nhất commit lên repo
- [ ] Cross-review: reviewer ghi feedback, owner ghi cách xử lý (S2-20)

### S2-21 - Contribution Declaration
- [ ] Mỗi thành viên có deliverable/feedback cho đủ 5 nhóm việc TW-S07, kèm link GitHub
- [ ] Ghi họ tên đầy đủ nếu username không chứa cả tên và họ
- [ ] Cả 3 thành viên xác nhận số liệu

### S2-22 - Teamwork evidence + audit
- [ ] Đếm task Done thiếu DoD/field → tỷ lệ < 10%; sửa trước khi nộp
- [ ] Đủ ≥ 2 stand-up/tuần × 2 tuần trên cột Documentation, retro trên cột Retrospective Meeting
- [ ] Ảnh chụp board + link biên bản đưa vào chương Teamwork/Appendix

### S2-23, S2-24 - Stand-up
- [ ] Như S1-09: template, did/do/blocks từng người, đăng Documentation trong 24 h, cập nhật index sprint

### S2-25, S2-26, S2-27 - Phỏng vấn
- [ ] Bản đồ file: thứ tự mở report, sơ đồ, data model, contract (M1-P04)
- [ ] Q&A bank phủ 4 mục rubric Presentation cho phần của mình **và** phần mình đã review
- [ ] Mock interview: mỗi người trả lời ít nhất 3 câu về phần người khác; câu trả lời yếu được ghi lại và bổ sung

### S2-28 - Nộp bài
- [ ] Zip đúng cấu trúc 2 folder (CP, PP), folder PP có report, squad design, squad data model, Contribution Declaration, Project Charter
- [ ] Repo public trong cửa sổ ≤ 24 h trước hạn (TW-E02)
- [ ] Zip squad trên GitHub (TW-E03); xác nhận Canvas đã nhận trước 18:00

### S2-29, S2-30 - Retro
- [ ] Biên bản đăng cột "Retrospective Meeting" trong 24 h; cập nhật index sprint
- [ ] Ghi bài học chuyển sang plan M2

### S2-31 - Peer review
- [ ] ≤ 1 trang A4, chấm 1-5 từng người, có giải thích; nộp trước 18:00 06/12

### S2-32 - Ước lượng M2
- [ ] Ước lượng theo service/feature Ultimo, ghi vào plan M2 mới (`PLAN-M2-NN`) và cập nhật HO-M1-02

## 6. Issue trên GitHub Project

Đã log lên [Provider-Portal-Board](https://github.com/orgs/RMIT-Squad-9-System-Architecture/projects/1) ngày 2026-11-23: issue trong repo `pps-provider-portal-master`, milestone "Milestone 1", Status **Product Backlog**, field Sprint / Deadline / Effort (h) / Task Reviewer đã điền. Tiêu đề và nội dung issue viết tiếng Anh; DoD chung D1-D5 + DoD riêng nằm trong body.

| ID | Issue | Tiêu đề trên board |
|---|---|---|
| S2-01 | [#30](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/30) | Data model v2 - cluster A |
| S2-02 | [#31](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/31) | Data model v2 - cluster B |
| S2-03 | [#32](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/32) | Data model v2 - cluster C |
| S2-04 | [#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/33) | Squad data model merged CP + PP |
| S2-05 | [#34](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/34) | BE component diagram #1 - Reservation & Payment/Escrow Service |
| S2-06 | [#35](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/35) | BE component diagram #2 - Room Catalogue Service (incl. publishing to PMS) |
| S2-07 | [#36](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/36) | FE component diagram #1 - business component (booking approval) |
| S2-08 | [#37](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/37) | FE component diagram #2 - headless component of #1 |
| S2-09 | [#38](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/38) | Backend container diagram v2 |
| S2-10 | [#39](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/39) | Frontend container diagram v2 |
| S2-11 | [#40](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/40) | Finalise PMS contract with the partner squad |
| S2-33 | [#41](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/41) | Wireframes v2 - unify style across the three wireframe parts ⚫ Bỏ 2026-12-02 (người dùng quyết định; issue đóng not planned, archive khỏi board) |
| S2-12a | [#42](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/42) | Feature trace: create room → store → publish to PMS |
| S2-12b | [#43](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/43) | Feature trace: CP booking → PP approval → escrow → result |
| S2-12c | [#44](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/44) | Feature trace: CP search → PP results; PP event announcement |
| S2-13a | [#45](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/45) | Quality attributes: Maintainability + Extensibility |
| S2-13b | [#46](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/46) | Quality attributes: Resilience + Scalability |
| S2-13c | [#47](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/47) | Quality attributes: Security + Performance |
| S2-14 | [#48](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/48) | Final traceability check: all Ultimo + valid lower-level IDs covered |
| S2-15 | [#49](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/49) | Set up the M1 report (copy LaTeX skeleton, XeLaTeX build, chapter files) |
| S2-16 | [#50](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/50) | Report chapter: Introduction, system overview, Backend architecture |
| S2-17 | [#51](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/51) | Report chapter: Data model (team + squad, entities, relationships, feature coverage) |
| S2-18 | [#52](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/52) | Report chapter: Frontend architecture, UX/UI, Teamwork process |
| S2-19 | [#53](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/53) | Report: Pre-submission checklist (rubric), Appendix, References, caption pass |
| S2-20a | [#54](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/54) | Cross-review report chapter FE/UX/Teamwork (S2-18) |
| S2-20b | [#55](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/55) | Cross-review report chapter Intro/Backend (S2-16) |
| S2-20c | [#56](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/56) | Cross-review report chapter Data model (S2-17) |
| S2-21 | [#57](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/57) | Contribution Declaration (TeamworkContribution.xlsx) with GitHub evidence |
| S2-22 | [#58](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/58) | Teamwork evidence pack + DoD audit (invalid Done < 10%) |
| S2-23 | [#59](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/59) | Stand-up 3 minutes (01/12) |
| S2-24 | [#60](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/60) | Stand-up 4 minutes (03/12) |
| S2-25 | [#61](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/61) | Interview material: slides (if used) + quick file-navigation map |
| S2-26a | [#62](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/62) | Q&A bank: BE architecture, data model cluster A, squad model, maintainability/extensibility |
| S2-26b | [#63](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/63) | Q&A bank: Reservation/escrow, PMS, data model cluster B, resilience/scalability, headless |
| S2-26c | [#64](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/64) | Q&A bank: FE architecture, UX, data model cluster C, security/performance |
| S2-27 | [#65](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/65) | Mock interview with cross-questions (whole team, 1.5 h each) |
| S2-28 | [#66](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/66) | Submission: make repos public (not before 18:00 03/12), squad zip on GitHub, Canvas with CP |
| S2-29 | [#67](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/67) | Sprint 2 Review & Retrospective + minutes |
| S2-30 | [#68](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/68) | Squad retrospective session with the lecturer (whole team, 1.5 h each) |
| S2-31 | [#69](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/69) | Peer review (max 1 A4 page, rate each member 1-5 with reasons) |
| S2-32 | [#70](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/70) | Estimate M2 workload for Ultimo (HO-M1-02 #4) |
| S2-35 | [#111](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/111) | Design image flow: logo and room image upload, storage and references |
| S2-36 | [#112](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/112) | Report onboarding: repo workflow guide, report plan, LaTeX install |
| M2-01 → M2-10 | [#145](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/145) → [#154](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/154) | `[EPIC M2-NN] <Service>` (đổi tên 2026-12-04; milestone "Milestone 2", Status Product Backlog, Deadline 13/01/2027; US con ở PLAN-M2-02; xem §3.6) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/01-overview|PLAN-M1-01 Overview]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/04-workload-and-coverage|Workload & Coverage]]
- [[assignment-requirements/vi/01-common-requirements-vi#2.1. Sơ đồ C4|Common Requirements §2.1 - Sơ đồ C4]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 - Interpretation]]
- [[templates/05-milestone-1-report-template/00-index|Milestone 1 Report Template]]
- [[c4-rules/02-c4-level-rules|C4 Level Rules]]
