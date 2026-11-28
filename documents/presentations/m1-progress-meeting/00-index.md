---
tags: [moc, documents, presentations, progress-meeting, milestone-1, pps]
aliases: [M1 Progress Meeting Slides]
---
# M1 Progress Meeting - Mục lục

> [!abstract] Phạm vi
> Bộ slide HTML (nền tối, Inter, từng element hiện dần) và script nói khoảng 8 phút cho progress meeting tuần 5. Làm theo [[sandbox/planning/plan-milestone-1/plan-m1-03-progress-meeting-slides/00-index|PLAN-M1-03]], bàn giao ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-08-progress-meeting-slides/00-index|HO-M1-08]].

**Điều hướng:** ⬆ [[documents/presentations/00-index|Presentations]]

## 📚 Danh sách

| File | Nội dung |
|---|---|
| `slides.html` | 34 slide: Agenda, section 01 tiến độ và teamwork (3 - 10), section 02 làm rõ đề với giảng viên (11 - 15: quy trình, thứ tự ưu tiên, số liệu và ví dụ CL-02, khi chưa có trả lời), section 03 workflow và agent (16 - 23), section 04 design đang làm (24 - 33: D02, ERD Booking, ERD Account, D09, D12, D13, D08, D10, D11), QnA. SVG D10, D11 lấy từ nhánh `feature/minh/d11-d14` (`cfa8f81`), chưa vào `main`. Mở bằng Chrome, `→` hiện bước kế, `F` toàn màn hình, `#n` mở slide n |
| `script.html` | Lời nói theo từng bước bấm, thời lượng, câu hỏi có thể gặp |
| [[documents/presentations/m1-progress-meeting/assets/diagrams/repo-tree.excalidraw\|Repo Tree View]] | Cây phả hệ repo master (Excalidraw), dùng ở slide 18 |
| `slides-image-layers.pptx` | ⚠️ Còn là bản 24 slide, chưa xuất lại sau khi thêm D08, D09, D10, D11, D12 (2026-11-27). PPTX cách 1: mỗi bước là một lớp ảnh PNG chụp từ HTML, hiệu ứng Fade theo click. Giống hệt HTML, không sửa được chữ |
| `slides-native-shapes.pptx` | ⚠️ Còn là bản 24 slide; danh sách slide trong `export_native.py` đã cập nhật, chưa chạy lại. PPTX cách 2: shape và chữ gốc PowerPoint, Fade theo click. Sửa được, bố cục gần giống; máy không có font Inter sẽ thay font khác |
| `export/` | Script xuất PPTX (Python, python-pptx, Chrome headless). Sửa HTML rồi chạy lại; cách 2 phải sửa tay trong `export_native.py` |
| `assets/` | Logo RMIT, SVG sơ đồ copy từ `technical-documents/c4/` và ERD v02, `photos/` cho ảnh P1 - P6 |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/milestone-1/02-milestone-1-progress-meeting|Milestone 1 Progress Meeting (Week 5)]]
