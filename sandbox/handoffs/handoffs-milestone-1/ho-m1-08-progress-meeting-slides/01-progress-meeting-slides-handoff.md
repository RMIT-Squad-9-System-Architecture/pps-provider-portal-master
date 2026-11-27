---
id: HO-M1-08
tags: [handoffs, milestone-1, progress-meeting, slides, pps]
aliases: [Progress Meeting Slides Handoff]
---
# 🎤 Progress Meeting Slides Handoff

> [!abstract] Tóm tắt
> Đã làm xong `slides.html` (34 slide, bản 2 sau review 2026-11-27, thêm D08 → D12 vào khối design và section 02 "Clarifying the brief" cùng ngày; D10, D11 lấy từ nhánh `feature/minh/d11-d14`; xem PLAN-M1-03 §11 #9 → #11) và `script.html` (section 01 → 03 khoảng 10 phút) theo PLAN-M1-03, tại [[documents/presentations/m1-progress-meeting/00-index|M1 Progress Meeting]]. Câu hỏi Q1 - Q5 của plan chưa được trả lời nên dùng mặc định: slide và script tiếng Anh, chưa phân người nói, nêu chung "agent". Còn thiếu ảnh P1 - P6 và phân người nói.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-08-progress-meeting-slides/00-index|HO-M1-08]] · [[sandbox/planning/plan-milestone-1/plan-m1-03-progress-meeting-slides/01-progress-meeting-slides-plan|PLAN-M1-03 Plan]]

## 📦 Output

| Đầu ra | Link |
|---|---|
| Mục lục bài trình bày | [[documents/presentations/m1-progress-meeting/00-index\|M1 Progress Meeting]] |
| Slide HTML (mở bằng Chrome) | [slides.html](../../../../documents/presentations/m1-progress-meeting/slides.html) |
| Script nói | [script.html](../../../../documents/presentations/m1-progress-meeting/script.html) |
| PPTX cách 1 (ảnh xếp lớp) | [slides-image-layers.pptx](../../../../documents/presentations/m1-progress-meeting/slides-image-layers.pptx) |
| PPTX cách 2 (shape gốc) | [slides-native-shapes.pptx](../../../../documents/presentations/m1-progress-meeting/slides-native-shapes.pptx) |
| Cây repo (Excalidraw) | [[documents/presentations/m1-progress-meeting/assets/diagrams/repo-tree.excalidraw\|Repo Tree View]] |

## 1. Đã làm

| Hạng mục | Kết quả |
|---|---|
| Slide | 23 slide, mọi element có `data-step`, sơ đồ khối A, B vẽ bằng SVG inline để "vẽ dần" (Excalidraw không animate từng phần được); khối C dùng lại SVG C4 đã có |
| Script | Mỗi slide có thời lượng, lời nói theo `▶ n`, câu hỏi có thể gặp |
| Logo | `assets/rmit-logo.png` copy từ template report |
| Kiểm | `grep` em dash và en dash: 0 trên cả hai file; chụp thử slide 12, 13, 18 bằng Chrome headless |

## 1b. Bản PPTX (2026-11-27)

| File | Cách làm | Đánh đổi |
|---|---|---|
| `slides-image-layers.pptx` | Chụp từng `data-step` thành PNG trong suốt (hook `?render=` trong `slides.html`), mỗi lớp một hiệu ứng Fade | Giống HTML; chữ là ảnh |
| `slides-native-shapes.pptx` | Dựng lại bằng shape python-pptx, nhóm theo bước, Fade | Sửa được; font Inter cần cài trên máy chiếu; ERD và Context vẫn là ảnh |

Cả hai có Speaker Notes lấy từ `script.html`; đã mở bằng PowerPoint qua COM để kiểm (24 slide, 69 và 220 hiệu ứng). Sửa HTML hoặc script thì chạy lại `export/`. **Hai PPTX hiện còn là bản 24 slide**, cần chạy lại sau khi thêm 5 slide khối design và section 02 (2026-11-27).

## 2. Số liệu và nguồn (đếm 2026-11-26, đếm lại sáng ngày họp)

| Số trên slide | Nguồn |
|---|---|
| 78 issues, 11 PR, 8 PR merged | `gh issue list`, `gh pr list` |
| 5 sơ đồ C4 | `technical-documents/c4/` (01, 02, 03, 04, 06) |
| 39 câu hỏi đã đóng | Số dòng `PQ-` trong `04-closed-history.md` của PLAN-M1-02 |
| Lưới D01 - D18 | AGENTS.md §1 và §6.3: D02 duyệt; D01, D03 - D10, D12, D13 có bản nháp; còn lại chưa làm. Sửa mảng `s` trong script cuối `slides.html` khi đổi |
| Squad 9, Team 17 | Tiêu đề sơ đồ D08 |
| Vai trò thành viên | Phân công design ở AGENTS.md §6.3; **chờ người dùng xác nhận** |

## 3. Ảnh cần chụp

Đã có P1, P1b (board, table), P2 (cột Documentation); P3, P4 bỏ. Còn thiếu, lưu vào `documents/presentations/m1-progress-meeting/assets/photos/` đúng tên: `p6-member-bach.png`, `p6-member-minh.png`, `p6-member-hai.png`. P5 (graph Obsidian) chưa dùng trên slide nào.

## 4. Việc còn lại

- [ ] Trả lời Q1 - Q5 của plan, điền người nói `[TO FILL]` trong script
- [ ] Chụp ảnh mục 3
- [ ] Đếm lại số liệu mục 2 trước buổi họp
- [ ] Ghi slot đã đặt vào AGENTS.md §1
- [ ] Đọc thử, chỉnh thời lượng

## 🔗 Liên kết kiến thức
- [[assignment-requirements/milestone-1/02-milestone-1-progress-meeting|Milestone 1 Progress Meeting (Week 5)]]
- [[sandbox/status-tracking|Sandbox Status Tracking]]
