---
id: PLAN-M1-04
tags: [planning, milestone-1, report, latex, export, pps]
aliases: [PLAN-M1-04 Build and Export, Build và xuất report M1]
---
# 🛠️ PLAN-M1-04 - Build, kiểm đồng bộ và xuất report

> [!abstract] Tóm tắt
> Cách build bộ LaTeX ở `documents/reports/m1-report/` bằng XeLaTeX (latexmk), cách xuất hình từ Excalidraw, lệnh kiểm chương nào lệch nguồn, và checklist trước khi xuất PDF nộp bài. Build thử ngày 2026-11-29 bằng MiKTeX (latexmk) trên máy local: thành công, PDF 14 trang, mọi hình hiện khung "FIGURE PENDING".

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index|🏠 PLAN-M1-04]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/03-chapter-source-map|Chapter Source Map]]

## 1. Cấu trúc bộ LaTeX

| Đường dẫn trong `documents/reports/m1-report/` | Vai trò | Được sửa? |
|---|---|---|
| `main.tex` | Gọi các phần theo thứ tự cố định của template | Chỉ thêm/bớt `\input` khi plan đổi |
| `preamble.tex` | Package, lề, font, caption, header/footer, macro `\tofill`, `\blocked`, `\reportfigure` | Không (R11) |
| `metadata.tex` | Tên môn, trường, team, squad, campus | Chỉ điền dữ liệu đã xác nhận |
| `frontmatter/` | Trang bìa, Declaration, Abstract | Declaration giữ nguyên chữ |
| `chapters/01 → 10` | Nội dung, mỗi chương một file | Theo bảng chương |
| `backmatter/` | Rubric checklist, Appendix, References | Theo bảng chương |
| `figures/` | PNG xuất từ nguồn, tên theo sổ hình | Chỉ thêm bản xuất |
| `media/RMIT-Logo.png` | Logo copy từ template | Không |
| `build/` | Đầu ra latexmk (bị Git ignore) | - |
| `export/` | PDF chốt để nộp | Chỉ khi qua cổng R12 |

So với `m1-report-skeleton.tex`: preamble, trang bìa, Declaration, thứ tự phần và bảng giữ nguyên. Thay đổi: tách file; `example-image` đổi thành `\reportfigure` (thiếu file thì hiện khung, vẫn build được); thêm mục 3.2, 4.3, 5.2, 5.4, 6.1, 7.1 và hình cho mọi sơ đồ đã có; thêm `\blocked` cho phần nguồn chưa có.

## 2. Build

| Cách | Lệnh (chạy trong `documents/reports/m1-report/`) |
|---|---|
| Khuyến nghị | `latexmk` (đọc `.latexmkrc`: XeLaTeX, ra `build/main.pdf`) |
| Thủ công | `xelatex main.tex` chạy **2 lần** để TOC, LOF, LOT đúng |
| Dọn | `latexmk -c` |

Xuất hình: mở file Excalidraw nguồn trong Obsidian → Export PNG, scale 2, nền trắng, không padding thừa → lưu đúng tên trong sổ hình vào `figures/` → ghi commit nguồn vào cột "Xuất từ commit". Máy chưa có Inkscape hay `rsvg-convert` nên không chuyển SVG bằng lệnh được.

## 3. Kiểm lệch nguồn (R7)

Lấy commit cuối của nguồn rồi so với cột "Đồng bộ tại" trong bảng chương:

```bash
cd pps-provider-portal-master
M=sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough
for d in $M/d0* $M/d1* $M/03-pending-questions technical-documents/c4; do
  echo "$(git log -1 --format='%cs %h' -- "$d")  $d"
done
```

Nguồn có ngày hoặc commit mới hơn mốc của chương thì đổi chương sang 🟠 và đồng bộ lại.

## 4. Checklist trước khi xuất PDF nộp (R12)

- [ ] `grep -rn "tofill{" chapters frontmatter backmatter metadata.tex` không còn kết quả (trừ dòng định nghĩa trong `preamble.tex`)
- [ ] `grep -rn "blocked{" chapters` không còn kết quả
- [ ] Không còn hình "FIGURE PENDING": mọi file được gọi đều có trong `figures/`, kiểm bằng `grep -ho "reportfigure{[^}]*}" chapters/*.tex | sed 's/reportfigure{//;s/}//' | while read f; do [ -f "figures/$f" ] || echo "THIẾU $f"; done`
- [ ] Mọi chương trong bảng ở trạng thái 🟢, mốc đồng bộ mới hơn commit cuối của nguồn (§3)
- [ ] Mọi hình có đoạn "Explanatory note"; mọi bảng có caption
- [ ] Văn phong theo R13: mỗi mục mở bằng câu dễ hiểu, không còn chi tiết low level ngoài ba trường hợp được phép (Source Sync Rules §3)
- [ ] Hình squad data model giống hệt bản của CP (Forum D06), report ghi deadline tích hợp
- [ ] Rubric checklist trỏ đúng số mục
- [ ] Cross-review S2-20a, S2-20b xong
- [ ] Copy `build/main.pdf` sang `export/` với tên chốt ở PQ-205

## 🔗 Liên kết kiến thức
- [[templates/05-milestone-1-report-template/00-index|Milestone 1 Report Template]]
- [[documents/reports/m1-report/00-index|M1 Report (LaTeX)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/02-source-sync-rules|Source Sync Rules]]
