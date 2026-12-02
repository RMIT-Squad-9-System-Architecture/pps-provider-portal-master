---
tags: [moc, templates, report, milestone-1, pps]
aliases: [Milestone 1 Report Template, M1 Report Template]
---
# Milestone 1 Report Template — Mục lục

> [!abstract] Phạm vi
> Mẫu định dạng cho report Milestone 1. Report phải theo **y hệt format** của `report.tex` (bản tham chiếu của 3Knights-Branch-1): cùng preamble LaTeX, trang bìa, Declaration, Abstract, TOC/LOF/LOT, bảng booktabs, khối hình + "Explanatory note", Pre-submission Checklist, Appendix và References. Bắt đầu viết từ `m1-report-skeleton.tex`.

**Điều hướng:** ⬆ [[templates/00-index|Templates]]

## 📚 Danh sách

| # | File | Vai trò |
|---|---|---|
| 01 | `m1-report-skeleton.tex` | **Skeleton để viết report M1** — copy preamble/format từ `report.tex`, đổi sang EEET2582/ISYS3461, mục theo deliverables M1; mọi chỗ trống đánh dấu `[TO FILL: ...]` |
| 02 | `report.tex` + `report.pdf` | Bản tham chiếu format gốc (môn EEET2588). **Không sửa**; chỉ đọc để đối chiếu |
| 03 | `3Knights-Branch-1-Group-Report-Initial-Design.pdf` | Bản PDF đã nộp của report tham chiếu — xem cách trình bày thực tế |
| 04 | `contribution-form.tex` + `.pdf` | Tham chiếu format contribution form dạng LaTeX. M1 vẫn nộp Contribution Declaration bằng `templates/04-milestone-1-contribution-forms/TeamworkContribution.xlsx` |
| 05 | `media/` | Logo RMIT và ảnh dùng trong report (`RMIT-Logo.png`) |
| 06 | `fonts/` | Font Inter đi kèm bản tham chiếu |
| — | `*.aux, *.log, *.lof, *.lot, *.out, *.toc` | File build LaTeX của bản tham chiếu; không cần chỉnh |

## 📐 Quy tắc format bắt buộc

| Hạng mục | Quy tắc (giữ như `report.tex`) |
|---|---|
| Biên dịch | `xelatex m1-report-skeleton.tex` chạy **2 lần** (để TOC/LOF/LOT đúng) |
| Trang | A4, 11pt, lề trên/dưới 22 mm, trái/phải 20 mm, font `newtxtext/newtxmath`, không thụt đầu dòng |
| Header/footer | Trái: mã + tên môn (in nghiêng); phải: tên report; giữa footer: số trang |
| Thứ tự phần đầu | Title page (logo RMIT, trường, môn, assessment, team) → Declaration of Originality and Authorship → Abstract → TOC + List of Figures + List of Tables |
| Bảng | `table[H]` + `tabularx` + `booktabs` (`\toprule/\midrule/\bottomrule`), `\small`, caption **đặt trên** bảng, có `\label{tab:...}` |
| Hình | `figure[H]`, caption **dưới** hình, `\label{fig:...}`; ngay sau mỗi hình có đoạn `\noindent\textbf{Explanatory note.} ...` |
| Caption | Nhỏ, label đậm-nghiêng, text nghiêng (`\captionsetup`) |
| Phần cuối | `Pre-submission Checklist (Rubric)` (bảng Criterion / Evidence / Status) → `Appendix` (bằng chứng làm rõ của giảng viên trước) → `thebibliography` (IEEE) |
| Trích dẫn | `\cite{}` tới brief, SRS, clarifications/forum; mọi giả định có cột Source |
| Sơ đồ C4 | Export PNG từ Excalidraw trong `technical-documents/c4/` (theo AGENTS §3a) rồi đặt vào `figures/` |

> [!info] Bản đang viết
> Skeleton đã được tách thành bộ LaTeX nhiều file tại [[documents/reports/m1-report/00-index|documents/reports/m1-report]] (2026-11-29, [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index|PLAN-M1-04]]). Viết report ở đó, không viết vào skeleton.

> [!warning] Không sửa file tham chiếu
> Giữ nguyên `report.tex`, các PDF và `contribution-form.tex`. Report thật của nhóm nên được copy từ `m1-report-skeleton.tex` sang vị trí soạn report (ví dụ `documents/` hoặc thư mục submission) — khi tạo, cập nhật index tương ứng.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[c4-rules/00-index|C4 Rules]]
- [[AGENTS|Project Rules and State]]
