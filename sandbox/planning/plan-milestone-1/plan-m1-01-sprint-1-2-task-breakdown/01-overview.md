---
id: PLAN-M1-01
tags: [planning, milestone-1, sprint-1, sprint-2, task-breakdown, pps]
aliases: [PLAN-M1-01 Overview, Sprint 1-2 Plan Overview]
status: Draft
created: 2026-11-23
---
# 🗺️ PLAN-M1-01 - Tổng quan breakdown Sprint 1 & 2

> [!abstract] Tóm tắt
> Milestone 1 còn 2 sprint (1 sprint = 1 tuần): **Sprint 1 (22/11 → 28/11)** chốt yêu cầu, Project Charter, service decomposition, data model v1, container diagram v1 và wireframe; **Sprint 2 (29/11 → 05/12)** hoàn thiện component diagram, squad data model gộp CP + PP, report LaTeX, nộp bài 04/12 18:00 và peer review. Mỗi thành viên có ~29 h ở Sprint 1 và ~40 h ở Sprint 2, và có sản phẩm ở cả 5 nhóm việc của TW-S07.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|🏠 PLAN-M1-01]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|Sprint 1 Backlog]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Mục tiêu và căn cứ]] |
| 2 | [[#2. Timeline và mốc quan trọng]] |
| 3 | [[#3. Thành viên và vai trò đề xuất]] |
| 4 | [[#4. Quy ước task]] |
| 5 | [[#5. Definition of Done chung]] |
| 6 | [[#6. Sản phẩm nộp ↔ task]] |
| 7 | [[#7. Rủi ro và cách xử lý]] |
| 8 | [[#8. Việc cần làm để plan có hiệu lực]] |

## 1. Mục tiêu và căn cứ

| Hạng mục       | Nội dung                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Mục tiêu       | Nộp đủ deliverable M1 ở mức **Ultimo** (AGENTS §3b) để đạt dải Excellent của cả 4 tiêu chí rubric (15 điểm) và không dính phạt P1-P4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Hạn nộp        | **18:00 thứ Sáu 04/12/2026** - mục tiêu nội bộ: chốt zip lúc **12:00 04/12**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Cấp độ         | Ultimo cho Backend, Frontend, Tích hợp, Teamwork; Deployment chỉ là chuẩn bị cho M2 (miễn stage Deployment ở M1)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Phạm vi        | Report (data model + C4 + justification), squad data model + squad system design, Project Charter, Contribution Declaration, hồ sơ teamwork trên GitHub Project, chuẩn bị phỏng vấn kiến trúc                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Căn cứ         | Biên bản [[meeting-minutes/sprint-1-22-11-2026/01-2026-11-22-sprint-planning\|Sprint 1 Planning]] (6 action item giữ nguyên owner/deadline), [[assignment-requirements/vi/01-common-requirements-vi\|Common Requirements]] §2 + §4, [[assignment-requirements/forum-qna/discussion-01/03-interpretation\|Forum D01]], [[assignment-requirements/forum-qna/discussion-02/03-interpretation\|Forum D02]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/01-api-contract-pp-side-handoff\|HO-M1-01]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/02-ultimo-target-tier-handoff\|HO-M1-02]] |
| Clarifications | Chưa có `CL-NN` nào ([[assignment-requirements/clarifications/00-index\|Clarifications]]); Forum D01, D02 là requirement đang có hiệu lực                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

> [!warning] Hai điểm Forum D02 tác động trực tiếp lên plan
> 1. **Mọi task phải giao qua GitHub Project** (link với issue), không dùng nền tảng khác (Forum D02 §3c). Biên bản Sprint 1 ghi link task ở Microsoft Teams → task `S1-07` chuyển toàn bộ task sang GitHub Project.
> 2. **Course không tài trợ VPS** (Forum D02 §4) → câu hỏi VPS trong mail gửi thầy (`S1-01`) đã có câu trả lời; `S1-03` chỉ tìm phương án free-tier / laptop + ngrok / Docker image.

## 2. Timeline và mốc quan trọng

```mermaid
flowchart TB
    subgraph SP1["Sprint 1 - 22/11 → 28/11"]
        A1["22/11 Sprint Planning"] --> A0["24/11 Stand-up 1: chia design batch"] --> A2["25/11 Design batch 1 (21:00)"]
        A2 --> A3["27/11 Data model v1 + Charter duyệt + Stand-up 2"]
        A3 --> A4["28/11 Container v1 + Wireframe + Traceability"]
    end
    subgraph SP2["Sprint 2 - 29/11 → 05/12"]
        B0["28-29/11 Retro S1 + Planning S2"] --> B1["01/12 Freeze toàn bộ sơ đồ + Stand-up 3"]
        B1 --> B2["02/12 Report draft đủ chương"]
        B2 --> B3["03/12 Cross-review + Contribution + Mock interview + Stand-up 4"]
        B3 --> B4["04/12 12:00 chốt zip · 18:00 HẠN NỘP"]
        B4 --> B5["05/12 Retro Sprint 2"]
    end
    A4 --> B0
    B5 --> C1["06/12 18:00 hạn peer review"]
    style SP1 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style SP2 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style B4 fill:#922B21,stroke:#641E16,color:#ffffff
    style C1 fill:#935116,stroke:#6E2C00,color:#ffffff
```

| Ngày       | Mốc                                                                                                                 | Requirement            | Task                        |
| ---------- | ------------------------------------------------------------------------------------------------------------------- | ---------------------- | --------------------------- |
| 22/11 (CN) | Sprint 1 Planning                                                                                                   | TW-S05                 | Đã họp                      |
| 24/11 (T3) | Stand-up 1 (họp sớm hơn dự kiến 25/11): chia design D05 → D18 thành 3 batch cho Minh, Hải | TW-S04 | S1-09, S1-26 → S1-32 |
| 25/11 (T4) | 09:00 clear pending questions 01 → 04; 21:00 design batch 1 (D05, D06, D07, D09, D12, D13) | - | S1-26, S1-29, S1-32 |
| 26/11 (T5) | Design batch 2 (D08, D10, D11, D14 - 22:00; D15 - 21:00) | - | S1-27, S1-30 |
| 27/11 (T6) | Data model v1 cả 3 cụm; Project Charter đã duyệt; Stand-up 2; design batch 3 (D17 - 22:00, D18 - 21:00)               | M1-D01, M1-D02, TW-E04 | S1-08, S1-10, S1-17 → S1-19, S1-28, S1-31 |
| 28/11 (T7) | Container diagram v1, wireframe v1, traceability matrix                                                             | ARCH-D01, TW-S07       | S1-20 → S1-23               |
| 28-29/11   | Sprint 1 Review & Retrospective + Sprint 2 Planning (giờ hẹn cụ thể gần cuối tuần, theo quyết định #1 của biên bản) | TW-S05                 | S1-12, S1-13                |
| 01/12 (T3) | **Freeze sơ đồ**: 2 container + 4 component + squad data model; Stand-up 3                                          | ARCH-D01…D06           | S2-04 → S2-11, S2-23        |
| 02/12 (T4) | Report đủ chương (bản draft)                                                                                        | M1-D01, M1-P02, M1-P03 | S2-12 → S2-18               |
| 03/12 (T5) | Cross-review report, Contribution Declaration, mock interview; Stand-up 4; từ 18:00 được public repo                | TW-S09, TW-E01, TW-E02 | S2-19 → S2-27               |
| 04/12 (T6) | 12:00 chốt zip nội bộ · **18:00 hạn nộp**                                                                           | M1-D01, M1-D02, TW-E03 | S2-28                       |
| 05/12 (T7) | Sprint 2 Review & Retrospective                                                                                     | TW-S05                 | S2-29                       |
| 06/12 (CN) | 18:00 hạn peer review (48 h sau hạn nộp)                                                                            | TW-S08                 | S2-31                       |
| TBA        | Phỏng vấn kiến trúc; buổi retrospective cả squad với giảng viên ("tuần trước hạn nộp")                              | Presentation, TW-S05   | S2-26, S2-27, S2-30         |

## 3. Thành viên và vai trò đề xuất

Danh sách thành viên lấy từ biên bản Sprint 1 Planning (3 người có mặt, vắng: Không). Vai trò dưới đây là **đề xuất** để chia việc, chưa phải quyết định đã duyệt.

| Thành viên | MSSV | Vai trò chính đề xuất | Chuyên môn TW-S07 (5) | Liên lạc squad |
|---|---|---|---|---|
| Luong Chi Bach | s4029308 | Architecture lead: service decomposition, BE container, BE component #2, squad data model, report integrator | Backend | Đầu mối ERD gộp với CP |
| Tran Nhat Minh | s3977767 | Integration & DevOps: chọn quốc gia, VPS, PMS contract, BE component #1, FE headless component, traceability, nộp bài | Backend + Frontend (Full Stack) | Đầu mối PMS contract, city list, payment gateway |
| Tran Dinh Hai | s4041605 | Frontend & Process lead: FE container, FE component #1, UX/UI, Project Charter, GitHub Project, Contribution Declaration | Frontend | Đầu mối API contract follow-up, clarifications |

> [!note] Nếu team có thêm thành viên
> Team chuẩn 4-5 người. Nếu có thành viên thứ 4/5 chưa có trong biên bản, chia lại theo [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/04-workload-and-coverage#5. Cách chia lại khi có thêm thành viên|Workload §5]] - không tự thêm tên khi chưa có xác nhận.

## 4. Quy ước task

| Hạng mục | Quy ước |
|---|---|
| ID | `S<sprint>-<NN>`, task con chia theo người dùng hậu tố `a/b/c` (ví dụ `S2-13a`). ID dùng làm tiền tố tiêu đề issue: `[S1-17] Data model v1 - cụm A` |
| Assignee | Một owner chịu trách nhiệm; task chung cả team ghi "Cả team" và tách effort từng người |
| Reviewer | Bắt buộc ≠ owner (TW-M02); xoay vòng Bach → Minh → Hai → Bach để ai cũng review đủ mảng |
| Deadline | `DD/MM HH:mm` (mặc định 22:00 nếu không ghi giờ) |
| Effort | Giờ công ước lượng (h) của owner; không tính thời gian dự họp stand-up |
| Requirement | ID trong Common Requirements / PP SRS / Forum; mọi task phải trace được (AGENTS §3b.2) |
| Cột board | Product Backlog → Sprint Backlog → In-Progress → Review → Staging → Done; biên bản stand-up ở **Documentation**, retro ở **Retrospective Meeting** (Forum D02 §3d) |
| Staging với tài liệu | Sản phẩm đã merge vào `main` và gắn vào report/index tương ứng |

## 5. Definition of Done chung

Mọi task phải tick đủ **DoD chung** dưới đây cộng với DoD riêng ghi trong backlog. Đây là nội dung copy vào issue template trên GitHub Project (TW-U01).

| Mã | Điều kiện | Requirement |
|---|---|---|
| D1 | Issue có assignee, reviewer, deadline, effort và nằm trên GitHub Project | TW-S03, TW-M02 |
| D2 | Sản phẩm đã commit/PR lên repo, link commit/PR trong issue | TW-S01, P1 |
| D3 | Reviewer đã review; feedback **và** cách owner xử lý được ghi trong comment issue/PR | TW-M02 |
| D4 | Tài liệu liên quan cập nhật: `00-index.md`, `technical-documents/`, `design-rationales/` nếu có quyết định kỹ thuật (AGENTS §4) | - |
| D5 | Đi đủ In-Progress → Review → Staging → Done, không nhảy cột (Deployment miễn ở M1) | TW-U02 |

Mẫu checkbox để dán vào issue:

```md
### Definition of Done
- [ ] D1 Assignee, reviewer, deadline, effort đã điền
- [ ] D2 Link commit/PR
- [ ] D3 Review xong, feedback + cách xử lý đã ghi
- [ ] D4 Index / technical-documents / rationale đã cập nhật
- [ ] D5 Đi đủ các cột trước khi Done
- [ ] (DoD riêng của task - copy từ backlog)
```

## 6. Sản phẩm nộp ↔ task

| Sản phẩm nộp | Requirement | Task chính |
|---|---|---|
| Report: data model + C4 FE/BE + justification | M1-D01, M1-P01…P03 | S1-17 → S1-21, S2-01 → S2-20 |
| 1 BE container + 1 FE container | ARCH-D01 | S1-20, S1-21, S2-09, S2-10 |
| 2 BE component | ARCH-D02 | S2-05, S2-06 |
| 2 FE component (business + headless) | ARCH-D03, FE-U01 | S2-07, S2-08 |
| Squad data model + squad system design (gộp CP + PP) | M1-D01, Forum D01 Q4 | S2-04 |
| Project Charter | M1-D02, TW-E04, P4 | S1-08 |
| Contribution Declaration | TW-S09, TW-E01, P2 | S2-21 |
| API contract (CP) + PMS contract (squad partner) | TW-S06, TW-M01, TW-U04, Forum D02 §1b | S1-15, S1-16, S2-11 |
| Stand-up ≥ 2/tuần, retro mỗi sprint | TW-S04, TW-S05 | S1-09, S1-10, S1-12, S1-13, S2-23, S2-24, S2-29 |
| Zip squad trên GitHub + Canvas | TW-E03, P3 | S2-28 |
| Peer review | TW-S08 | S2-31 |
| Phỏng vấn kiến trúc | Presentation (4 điểm), M1-P04 | S2-25 → S2-27 |

## 7. Rủi ro và cách xử lý

| # | Rủi ro | Tác động | Cách xử lý |
|---|---|---|---|
| R1 | `S1-06` (design draft) trễ → data model và container bị chặn | Cả Sprint 1 trễ | Cutoff cứng 25/11 22:00; nếu trễ, các cụm data model bắt đầu theo nhóm tính năng SRS rồi map lại vào service sau |
| R2 | Team CP chậm chốt ký hiệu ERD / squad data model | Mất điểm M1-D01 phần squad | Chốt notation ngay `S1-14` (25/11); `S2-04` có buffer tới 01/12; nếu CP trễ, nộp bản gộp với phần CP mới nhất + ghi chú |
| R3 | Squad partner PMS chưa phản hồi | Thiếu bằng chứng BE-U09, PMS contract | Forum D02 cho phép mock; ghi giả định trong contract, vẫn lưu một bản trong repo |
| R4 | Lịch phỏng vấn TBA, có thể sớm | Thiếu chuẩn bị Q&A | Q&A bank `S2-26` làm song song với report, không đợi report xong |
| R5 | Thành viên không trả lời được câu hỏi về phần người khác làm | Trừ điểm cá nhân (rubric Presentation) | Reviewer phải hiểu phần mình review; mock interview hỏi chéo `S2-27` |
| R6 | Task Done thiếu DoD vượt 10% | Trượt TW-U02 | Audit `S2-22` trước khi nộp; không kéo task sang Done khi chưa tick D1-D5 |
| R7 | Team chỉ 3 người so với chuẩn 4-5 | Mỗi người ~70 h trong 2 tuần | Ưu tiên deliverable bắt buộc; Kubernetes (`S1-04`, `S1-05`) là chuẩn bị M2, có thể lùi nếu Sprint 1 trễ |

## 8. Việc cần làm để plan có hiệu lực

- [ ] Team xác nhận phân công và effort ở Stand-up 25/11 (hoặc sớm hơn trên Microsoft Teams) → đổi trạng thái plan sang 🟡 In Progress trong [[sandbox/status-tracking|Status Tracking]]
- [ ] Tạo issue cho từng task trên GitHub Project với DoD chung + DoD riêng (`S1-07`)
- [ ] Xác nhận lịch Sprint 1 Retro + Sprint 2 Planning (28 hay 29/11) và giờ các stand-up

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|Sprint 1 Backlog]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|Sprint 2 Backlog]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/04-workload-and-coverage|Workload & Coverage]]
- [[AGENTS|Project Rules and State]]
- [[assignment-requirements/vi/04-milestone-1-overview-vi|Milestone 1 Overview (VI)]]
- [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]]
- [[c4-rules/00-index|C4 Rules]]
- [[templates/05-milestone-1-report-template/00-index|Milestone 1 Report Template]]
