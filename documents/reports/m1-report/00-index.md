---
tags: [moc, documents, reports, report, milestone-1, latex, pps]
aliases: [M1 Report LaTeX, M1 Report]
---
# M1 Report (LaTeX) - Mục lục

> [!abstract] Phạm vi
> Bộ LaTeX của report Milestone 1, tách từ `templates/05-milestone-1-report-template/m1-report-skeleton.tex` (giữ nguyên format). Làm theo [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index|PLAN-M1-04]]; nội dung chỉ lấy từ PLAN-M1-02 theo [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|quy tắc đồng bộ]]. Build: `latexmk` trong thư mục này.

**Điều hướng:** ⬆ [[documents/reports/00-index|Reports]]

## 📚 Danh sách

| File / thư mục | Nội dung |
|---|---|
| `main.tex` | File gốc, gọi các phần theo thứ tự template |
| `preamble.tex` | Package, format, macro `\tofill`, `\blocked`, `\reportfigure`. Không sửa |
| `metadata.tex` | Tên môn, team, squad, campus |
| `frontmatter/` | `titlepage.tex`, `declaration.tex`, `abstract.tex` |
| `chapters/` | `01-interpretation` → `10-teamwork`, mỗi chương một file |
| `backmatter/` | `rubric-checklist.tex`, `appendix.tex`, `references.tex` |
| `figures/` | PNG xuất theo sổ hình F01 → F16 |
| `media/` | Logo RMIT |
| `.latexmkrc`, `.gitignore` | Cấu hình XeLaTeX, bỏ qua `build/` |
| `export/` | PDF chốt để nộp |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/03-chapter-source-map|Chapter Source Map]]
- [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/04-build-and-export|Build & Export]]
- [[templates/05-milestone-1-report-template/00-index|Milestone 1 Report Template]]
