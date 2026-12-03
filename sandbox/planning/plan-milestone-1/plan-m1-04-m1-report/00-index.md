---
id: PLAN-M1-04
tags: [moc, planning, milestone-1, report, pps]
aliases: [PLAN-M1-04, M1 Report Plan]
---
# PLAN-M1-04 M1 Report - Mục lục

> [!abstract] Phạm vi
> Plan viết và xuất report Milestone 1 (M1-D01) bằng bộ LaTeX tách từ template. **Quy tắc bắt buộc:** nội dung kỹ thuật của report chỉ lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] và phải đồng bộ với nó (AGENTS §3g). **Strictly follow (người dùng chốt 2026-12-03):** (1) bỏ D11 PMS Integration, dùng D20 Catalogue Service làm BE component diagram thứ hai và thay mọi chỗ trích D11 (R17); (2) pending questions của PLAN-M1-02 đã clear hết, report viết như quyết định đã chốt, không ghi *proposed* hay `\blocked{}` vì PQ (R18); (3) report là tài liệu độc lập (chốt 2026-12-03): chữ in trong PDF không nhắc tới thư mục, file hay đường dẫn trên repo và không dẫn mã nguồn nội bộ như "Forum D06" trong câu văn; mọi nội dung người đọc cần phải nằm trong report hoặc Appendix; tài liệu (biên bản họp...) và backlog task thì ghi vị trí là GitHub Project board (ví dụ cột Documentation), không phải repository (AGENTS §3g.9). Tạo 2026-11-29; bộ LaTeX đã build thử được, chưa chương nào được viết.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/00-index|Milestone 1 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/01-overview\|Overview]] | Mục tiêu, phạm vi, lịch theo Sprint 2, đầu vào còn thiếu, cách làm |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules\|🔒 Source Sync Rules]] | **R1 → R18**: chỉ lấy nội dung từ PLAN-M1-02, upstream trước, chỉ từ `main`, mốc đồng bộ, cổng xuất bản, văn phong dễ hiểu, bỏ D11 dùng D20 (R17), PQ đã clear (R18) |
| 03 | [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/03-chapter-source-map\|Chapter Source Map]] | Bảng chương ↔ note nguồn ↔ người viết ↔ trạng thái, sổ hình F01 → F16 |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/04-build-and-export\|Build & Export]] | Cấu trúc bộ LaTeX, build, xuất hình, lệnh kiểm lệch nguồn, checklist nộp |
| 05 | [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/05-pending-questions/00-index\|📁 Pending Questions]] | PQ-201 → PQ-205 |

## 📦 Output

| Đầu ra | Link |
|---|---|
| Mục lục bộ LaTeX | [[documents/reports/m1-report/00-index\|M1 Report (LaTeX)]] |
| File gốc | [main.tex](../../../../documents/reports/m1-report/main.tex) |
| PDF build gần nhất (không commit) | [build/main.pdf](../../../../documents/reports/m1-report/build/main.pdf) |
| PDF nộp (sau cổng R12) | [export/](../../../../documents/reports/m1-report/export/) |

```mermaid
flowchart LR
    W["PLAN-M1-02<br/>D01 → D18 + sổ PQ"] -- "R1 - R8" --> T["documents/reports/m1-report<br/>.tex theo chương"]
    C["technical-documents/c4<br/>Excalidraw"] -- "xuất PNG (R6)" --> T
    T --> P["build/main.pdf"] -- "cổng R12" --> E["export/ PDF nộp"]
    style W fill:#1F618D,stroke:#154360,color:#ffffff
    style T fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style E fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01 Sprint 1 & 2 Task Breakdown]]: S2-15 → S2-20
- [[templates/05-milestone-1-report-template/00-index|Milestone 1 Report Template]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
