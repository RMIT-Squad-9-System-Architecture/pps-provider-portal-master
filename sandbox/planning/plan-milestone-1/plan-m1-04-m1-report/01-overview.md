---
id: PLAN-M1-04
tags: [planning, milestone-1, report, pps]
aliases: [PLAN-M1-04 Overview, M1 Report Plan Overview]
---
# 📝 PLAN-M1-04 - Viết và xuất report Milestone 1 - Tổng quan

> [!abstract] Tóm tắt
> Plan viết report M1 (M1-D01) bằng bộ LaTeX tách từ `m1-report-skeleton.tex`, đặt ở `documents/reports/m1-report/`. Nội dung kỹ thuật chỉ lấy từ PLAN-M1-02 theo [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|quy tắc đồng bộ]]. Hạn nộp 18:00 ngày 04/12/2026. Ngày 2026-11-29 mới xong phần dựng bộ LaTeX; chương 4.4, 6 (F15), 7.1, 9 bị chặn vì D16, D13 chính thức, D18, D17 chưa có.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index|🏠 PLAN-M1-04]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|Source Sync Rules]]

## 1. Mục tiêu và phạm vi

| Hạng mục | Nội dung |
|---|---|
| Deliverable | Report của team PP: data model, kiến trúc frontend và backend bằng C4, justification, kèm squad system design và data model (M1-D01, M1-P01 → M1-P03) |
| Rubric | Functional Requirements 3.5, Architecture Design 4, Teamwork 3.5, Presentation 4 ([[assignment-requirements/milestone-1/01-milestone-1-overview\|M1 Overview]]) |
| Ngoài phạm vi | Project Charter (M1-D02), Contribution Declaration (TW-S09). Hai việc này có plan hoặc task riêng; chương 10 chỉ trích dẫn |
| Cấp độ | Ultimo mọi mảng (AGENTS §3b); bonus ghi nhãn 🎁 theo CL-01; PMS là bắt buộc (Forum D05) |
| Format | Y hệt template ([[templates/05-milestone-1-report-template/00-index\|Report Template]]); viết tiếng Anh |

## 2. Lịch

Theo [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|Sprint 2 Backlog]]:

| Mốc | Việc | Task |
|---|---|---|
| 30/11 22:00 | Dựng bộ LaTeX, build được, chia file theo chương | S2-15 (bộ LaTeX tạo 2026-11-29, chờ xác nhận đóng) |
| 01/12 | D16 squad data model với CP; sơ đồ headless S2-08 | Đầu vào cho chương 4.4, F15 |
| 02/12 22:00 | Bản nháp đủ chương | S2-16, S2-17, S2-18 |
| 03/12 12:00 | Cross-review chéo | S2-20a, S2-20b |
| 03/12 18:00 | Rubric checklist, Appendix, References, rà caption | S2-19 |
| 04/12 18:00 | Nộp (một đại diện squad nộp zip hai folder) | - |

## 3. Đầu vào còn thiếu (chặn report)

| Thiếu | Chặn | Nơi xử lý |
|---|---|---|
| D16 squad data model, deadline tích hợp với CP | Chương 4.4, F03 | PLAN-M1-02 D16; Forum D06 yêu cầu ghi deadline và biên bản stand-up |
| D17 quality attributes | Chương 9 | PLAN-M1-02 D17 |
| D18 PMS shared design | Chương 7.1 | PLAN-M1-02 D18, PQ-42, PQ-55, PQ-64 |
| Sơ đồ headless chính thức `c4/07` | F15 | S2-08 |
| D01 review | Chương 1, 2 viết được nhưng phải đồng bộ lại sau review | PLAN-M1-02 D01 |

## 4. Cách làm

1. Trước mỗi phiên viết: đọc AGENTS, `clarifications/`, `forum-qna/` (§3d, §3e), rồi [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/03-chapter-source-map|bảng chương]].
2. Chọn một chương có nguồn đủ, viết theo [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|quy tắc đồng bộ]] R1 → R11 và văn phong R13 (dễ hiểu trước, low level chỉ khi thật cần).
3. Ghi mốc đồng bộ, đổi trạng thái chương, cập nhật [[sandbox/status-tracking|Status Tracking]] khi plan đổi trạng thái.
4. Xuất PDF theo [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/04-build-and-export|Build & Export]] khi qua cổng R12.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01 Sprint 1 & 2 Task Breakdown]]
- [[assignment-requirements/forum-qna/discussion-06/03-interpretation|Forum D06 - Squad data model]]
