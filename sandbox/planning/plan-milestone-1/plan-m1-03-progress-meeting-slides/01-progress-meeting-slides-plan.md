---
id: PLAN-M1-03
tags: [planning, milestone-1, progress-meeting, slides, agent-workflow, pps]
aliases: [Progress Meeting Slides Plan, Kế hoạch slide progress meeting]
status: done
---
# 🎤 Progress Meeting Slides Plan

> [!abstract] Tóm tắt
> Kế hoạch làm hai file HTML cho buổi progress meeting tuần 5: **slide** (nền tối, chữ trắng, font Inter, logo RMIT, ít chữ, nhiều sơ đồ, từng element hiện dần) và **script nói** dài 5 - 10 phút. Nội dung gồm ba khối: (A) tiến độ và quản lý teamwork theo yêu cầu giảng viên, (B) workflow và cách bố trí repo master để agent làm các việc tốn công như vẽ sơ đồ, (C) mục riêng ở cuối cho design đang làm dở, chỉ trình bày nếu thầy cho phép. Plan đã thực hiện (🟢), điều chỉnh sau review ở mục 11.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-03-progress-meeting-slides/00-index|PLAN-M1-03]] · [[sandbox/planning/plan-milestone-1/00-index|Milestone 1 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📦 Output

| Đầu ra | Link |
|---|---|
| Mục lục bài trình bày | [[documents/presentations/m1-progress-meeting/00-index\|M1 Progress Meeting]] |
| Slide HTML (mở bằng Chrome) | [slides.html](../../../../documents/presentations/m1-progress-meeting/slides.html) |
| Script nói | [script.html](../../../../documents/presentations/m1-progress-meeting/script.html) |
| PPTX cách 1 (ảnh xếp lớp) | [slides-image-layers.pptx](../../../../documents/presentations/m1-progress-meeting/slides-image-layers.pptx) |
| PPTX cách 2 (shape gốc) | [slides-native-shapes.pptx](../../../../documents/presentations/m1-progress-meeting/slides-native-shapes.pptx) |
| Cây repo (Excalidraw) | [[documents/presentations/m1-progress-meeting/assets/diagrams/repo-tree.excalidraw\|Repo Tree View]] |

## Mục lục
1. Mục tiêu và nguồn yêu cầu
2. Ràng buộc từ người dùng
3. Output và vị trí file
4. Thiết kế giao diện và animation
5. Dàn ý slide
6. Script nói
7. Ảnh cần người dùng chụp
8. Các bước thực hiện
9. Checklist nghiệm thu
10. Câu hỏi chờ người dùng chốt
11. Điều chỉnh sau review 2026-11-27
12. Phản hồi của giảng viên 2026-11-27

## 1. Mục tiêu và nguồn yêu cầu

| Mục tiêu | Nguồn | Slide đáp ứng |
|---|---|---|
| Thể hiện tiến độ của team | [[assignment-requirements/milestone-1/02-milestone-1-progress-meeting\|Thông báo progress meeting]] | Khối A: timeline sprint, bảng trạng thái D01 → D18 |
| Thể hiện quản lý teamwork | Thông báo progress meeting; rubric Teamwork 3.5 điểm ([[assignment-requirements/milestone-1/01-milestone-1-overview\|Overview]]: Contribution Document, hoạt động đều, dùng tốt GitHub và Project Management Tool) | Khối A: GitHub Project board, stand-up, PR review, kênh liên lạc |
| Trình bày workflow và bố trí repo master cho agent | Yêu cầu của người dùng | Khối B |
| Chuẩn bị cho phần vấn đáp (Presentation: giải thích lý do kiến trúc) | Rubric Presentation | Khối C, chỉ khi được phép |

```mermaid
flowchart LR
    A["Khối A<br/>Tiến độ + Teamwork<br/>(bắt buộc)"] --> B["Khối B<br/>Workflow + Agent<br/>(người dùng muốn)"] --> C["Khối C<br/>Design đang làm<br/>(nếu thầy cho)"]
    style A fill:#1F618D,stroke:#154360,color:#ffffff
    style B fill:#117A65,stroke:#0B5345,color:#ffffff
    style C fill:#7D6608,stroke:#4D3F05,color:#ffffff
```

## 2. Ràng buộc từ người dùng

| # | Ràng buộc | Cách kiểm |
|---|---|---|
| R1 | Không có em dash (U+2014); thêm cả en dash (U+2013) cho chắc | `grep` cả hai ký tự trên hai file output, kết quả phải rỗng |
| R2 | Hình nhiều hơn chữ; cần ảnh thật thì để placeholder cho người dùng chụp | Mỗi slide có ít nhất một hình, sơ đồ hoặc placeholder |
| R3 | Ít chữ: mỗi slide một tiêu đề, tối đa khoảng 3 nhãn ngắn (≤ 6 từ); lời giải thích nằm trong script | Đếm chữ thủ công khi review |
| R4 | Slide và script đều là `.html` | Hai file riêng |
| R5 | Design đang làm dở tách thành mục cuối, có màn ngăn cách | Khối C sau slide "Next steps" |
| R6 | Không dồn nhiều element một lúc; element hiện dần theo bước | Mỗi slide ≤ 5 nhóm element, mỗi nhóm một bước bấm |
| R7 | Font Inter, nền tối, chữ trắng, phong cách đơn giản | Kiểm bằng trình duyệt |
| R8 | Có logo RMIT copy từ `templates/05-milestone-1-report-template/media/RMIT-Logo.png` | Logo ở slide tiêu đề và góc nhỏ mỗi slide |

Ngoài ra vẫn theo quy tắc dự án: không tự bịa tên, ngày, số liệu đóng góp; chỗ chưa có căn cứ ghi `[TO FILL]` trên slide và `[CẦN ĐIỀN]` trong plan (AGENTS.md §1, §3).

## 3. Output và vị trí file

Đề xuất đặt ở `documents/` (tài liệu phi kỹ thuật) để không lẫn với `technical-documents/`:

```
documents/presentations/m1-progress-meeting/
├── 00-index.md            (MOC, theo obsidian-skills)
├── slides.html            (bộ slide)
├── script.html            (script nói, có thời lượng từng slide)
└── assets/
    ├── rmit-logo.png      (copy từ templates/.../media/RMIT-Logo.png)
    ├── diagrams/          (copy các .excalidraw.svg đang có)
    └── photos/            (ảnh người dùng chụp, tên file theo mục 7)
```

- Hai file HTML **tự chứa**, chỉ tải Inter từ Google Fonts; không dùng framework, không CDN script, mở trực tiếp bằng trình duyệt là chạy.
- Sơ đồ C4 dùng lại SVG đã có (không vẽ lại): `technical-documents/c4/01`, `02`, `03`, `04`, `06` và các SVG trong sandbox (ERD v02, Edge Security View, Headless view, Service decomposition view). Copy vào `assets/diagrams/`, không sửa file gốc.
- Sơ đồ mới cho khối A, B (timeline, cây repo, vòng agent workflow) vẽ bằng **SVG inline** trong `slides.html`. Đây không phải sơ đồ C4 nên không thuộc quy tắc Excalidraw của §3a.

## 4. Thiết kế giao diện và animation

### 4.1. Màu và chữ

| Token | Giá trị đề xuất | Dùng cho |
|---|---|---|
| `--bg` | `#0B1E3F` (xanh cobalt tối, đổi 2026-11-27) | Nền slide |
| `--surface` | `#132B55` | Thẻ, khung sơ đồ |
| `--text` | `#FFFFFF` | Chữ chính |
| `--muted` | `#C9D6EE` (sáng hơn để đủ tương phản) | Chú thích |
| `--accent` | `#E60028` (đỏ RMIT) | Nhấn mạnh, dùng ít |
| `--ok` / `--wip` / `--todo` | xanh lá / vàng / xám | Trạng thái design |
| Font | Inter 400 / 600 / 800 | Tiêu đề 48 - 56 px, nhãn 22 - 28 px |

- SVG Excalidraw có nền trắng, nên đặt trên thẻ sáng bo góc thay vì đảo màu, để giữ đúng màu sơ đồ.
- Logo RMIT trên nền tối: đặt trên một nền trắng nhỏ bo góc (logo gốc là chữ tối), không đổi màu logo.

### 4.2. Khung trình chiếu

- Sân khấu cố định 16:9 (1920 x 1080), tự co theo cửa sổ; bấm `F` để toàn màn hình.
- Phím: `→`, `Space` hiện element kế tiếp, hết element thì sang slide; `←` lùi; `Home` về đầu; số trang ở góc phải dưới.
- URL hash `#7` để mở thẳng slide 7 (tiện khi thầy hỏi lại).

### 4.3. Animation từng bước

```mermaid
flowchart LR
    K["Bấm →"] --> Q{"Slide còn element<br/>data-step chưa hiện?"}
    Q -- "Có" --> R["Hiện element bước kế<br/>(fade + trượt 16px, 400ms)"]
    Q -- "Không" --> N["Sang slide sau<br/>(fade 300ms)"]
    style R fill:#117A65,stroke:#0B5345,color:#ffffff
    style N fill:#1F618D,stroke:#154360,color:#ffffff
```

- Mỗi element đánh `data-step="1..n"`; cùng số thì hiện cùng lúc.
- Với sơ đồ SVG inline, từng node và từng mũi tên có `data-step` riêng để "vẽ" sơ đồ theo lời nói (mũi tên dùng hiệu ứng `stroke-dashoffset`).
- Với SVG C4 lớn: hiện cả sơ đồ, rồi các bước sau là **khung highlight** khoanh vùng đang nói (overlay tuyệt đối), không cắt SVG.
- Tôn trọng `prefers-reduced-motion`: chỉ đổi opacity, không trượt.

## 5. Dàn ý slide

Tổng khoảng 15 slide cho khối A, B (8 - 9 phút) và 6 - 7 slide khối C (ngoài thời lượng, chỉ khi được phép). "Bước" là số lần bấm để hiện hết element.

### Khối A: Tiến độ và teamwork

| # | Slide | Hình chính | Bước | Chữ trên slide |
|---|---|---|---|---|
| 1 | Tiêu đề | Logo RMIT, tên course EEET2582, Squad và team Provider Portal | 2 | Tên dự án, `[TO FILL: Squad số, ngày họp]` |
| 2 | Team | 3 avatar placeholder (Bach, Minh, Hai) + vai trò chính | 3 | Tên + 1 vai trò mỗi người (lấy từ phân công đã có, chờ người dùng xác nhận) |
| 3 | Lộ trình M1 | Timeline SVG: Sprint 1 (22/11) → Sprint 2 (29/11) → freeze sơ đồ (01/12) → nộp (04/12 18:00), chấm "hôm nay" | 4 | Chỉ ngày và tên mốc |
| 4 | Tiến độ design | Lưới 18 ô D01 → D18 tô màu theo trạng thái (✅ / 🟡 / ⚪) lấy từ AGENTS.md §1 và Dependency Matrix tại thời điểm làm slide | 3 | Chú thích màu |
| 5 | GitHub Project | Ảnh chụp board (placeholder P1) + 2 số lớn: tổng issue, số Done (đếm bằng `gh` lúc làm) | 3 | 2 con số |
| 6 | Nhịp làm việc | Vòng Scrum SVG: Planning → Stand-up → Review PR → Retro; ảnh stand-up trên cột Documentation (P2) | 4 | Tên nghi thức |
| 7 | Git workflow | Sơ đồ nhánh SVG: `feature/<tên>/...` → PR → review → `main`; ảnh một PR có review (P3, ví dụ PR #84 hoặc #86) | 4 | Tên nhánh mẫu |
| 8 | Phối hợp với CP và squad | Sơ đồ PP ↔ CP ↔ PMS, contract qua PR #3, kênh liên lạc theo `communications-chanel/` | 3 | Tên kênh |

### Khối B: Workflow và agent

| # | Slide | Hình chính | Bước | Chữ trên slide |
|---|---|---|---|---|
| 9 | Vấn đề | Hai cột hình: "việc giá trị" (quyết định kiến trúc, trade-off) vs "việc tốn công" (vẽ lại sơ đồ, đồng bộ tài liệu, tra requirement) | 2 | Hai nhãn |
| 10 | Bố trí repo master | Cây thư mục SVG, mỗi nhánh một màu theo vai trò: nguồn yêu cầu (`assignment-requirements/`, `clarifications/`, `forum-qna/`) → luật (`AGENTS.md`, `c4-rules/`, `obsidian-skills/`) → quyết định (`design-rationales/`) → kết quả (`technical-documents/`) → theo dõi (`sandbox/`, `meeting-minutes/`) | 5 | Tên thư mục |
| 11 | AGENTS.md là "bộ não" | Sơ đồ: AGENTS.md ở giữa, các mũi tên ra rules, trạng thái, thứ tự làm việc tuyến tính (§6) | 3 | 3 nhãn |
| 12 | Vòng làm việc của agent | Vòng tròn SVG 6 bước theo AGENTS.md §6.1: Đồng bộ → Đọc đầu vào → Kiểm đã có chưa → Làm → Ghi cùng đợt → PR | 6 | Tên bước |
| 13 | Sơ đồ sinh tự động | Pipeline: spec JSON → script → Excalidraw + SVG, minh họa bằng D10 Booking Service (đặc tả §5 có spec JSON); ảnh trước / sau (P4) | 4 | 3 nhãn pipeline |
| 14 | Truy vết và chống sai | Chuỗi Requirement ID → Design → Rationale → Pending Question → Status Tracking; người vẫn duyệt mọi quyết định | 4 | Tên mắt xích |
| 15 | Kết quả và bước kế | Các con số có căn cứ (số design đã có sơ đồ, số PR, số PQ đã đóng; đếm lúc làm) + 3 việc kế tiếp từ AGENTS.md §6.3 | 3 | Con số + 3 việc |

### Khối C: Design đang làm (chỉ khi thầy cho phép)

Mở bằng một slide ngăn cách "Design in progress", ghi rõ là bản làm việc, chưa duyệt. Mỗi slide một sơ đồ, highlight theo bước, không thêm chữ ngoài tiêu đề và nhãn trạng thái.

| # | Slide | Sơ đồ (đã có) | Trạng thái ghi trên slide |
|---|---|---|---|
| C0 | Ngăn cách | Không | "Work in progress" |
| C1 | System Context (D02) | `01-context-provider-portal.excalidraw.svg` | v0.3 đã duyệt |
| C2 | Backend Container (D08) | `02-container-provider-portal.excalidraw.svg` | v2, chờ review |
| C3 | Frontend Container (D09) | `03-container-frontend.excalidraw.svg` | v1, chờ review |
| C4 | Booking Service Component (D10) | `04-component-booking-service.excalidraw.svg` | v1, chờ review |
| C5 | Booking Components FE (D12) | `06-component-booking-components.excalidraw.svg` | v1, chờ review |
| C6 | Data model (D04) | ERD v02 SVG | Bản nháp, ERD v03 sắp làm |

Cuối cùng: slide "Q&A" có logo RMIT.

## 6. Script nói

- `script.html`: mỗi slide một thẻ gồm số slide, thời lượng, người nói `[CẦN ĐIỀN]`, lời nói theo từng bước bấm (đánh `▶ 1`, `▶ 2` khớp `data-step`), và câu hỏi thầy có thể hỏi kèm ý trả lời ngắn.
- Thanh tổng thời gian ở đầu trang; mục tiêu khối A + B khoảng **8 phút** (trần 10 phút). Khối C có thời lượng riêng, không cộng vào.
- Cùng nền tối và font Inter như slide; in được (CSS `@media print` chuyển nền trắng).

| Khối | Slide | Thời lượng dự kiến |
|---|---|---|
| A | 1 - 8 | 4 phút |
| B | 9 - 15 | 4 phút |
| C | C0 - C6 | 3 - 5 phút nếu được phép |

## 7. Ảnh cần người dùng chụp

Placeholder trên slide là khung nét đứt có nhãn mã ảnh và mô tả; khi có ảnh, chỉ cần lưu đúng tên vào `assets/photos/` là slide tự hiện (thẻ `<img>` có `onerror` quay về placeholder).

| Mã | Tên file | Chụp gì |
|---|---|---|
| P1 | `p1-github-project-board.png` | GitHub Project #1, view board, thấy đủ cột Todo / In Progress / Done |
| P2 | `p2-standup-documentation.png` | Một biên bản stand-up trên cột Documentation |
| P3 | `p3-pr-review.png` | Một PR có comment review và approve (gợi ý PR #84 hoặc #86) |
| P4 | `p4-agent-session.png` | Màn hình phiên agent đang sinh sơ đồ hoặc cập nhật tài liệu |
| P5 | `p5-obsidian-graph.png` | Graph view của vault trong Obsidian (minh họa tài liệu liên kết) |
| P6 | `p6-member-<tên>.png` (3 file) | Ảnh đại diện từng thành viên, hoặc bỏ để dùng chữ cái đầu |

## 8. Các bước thực hiện

| Bước | Việc | Xong khi |
|---|---|---|
| 0 | Người dùng duyệt plan này, trả lời mục 10 | Có xác nhận |
| 1 | Tạo `documents/presentations/m1-progress-meeting/`, copy logo và SVG; tạo `00-index.md`, cập nhật `documents/00-index.md` | File đúng vị trí, index đủ |
| 2 | Thu số liệu có căn cứ: đếm issue bằng `gh`, trạng thái D01 → D18 từ AGENTS.md §1 và Dependency Matrix, danh sách PR | Mỗi con số có nguồn ghi trong script |
| 3 | Dựng khung `slides.html`: token màu, sân khấu 16:9, điều hướng phím, engine `data-step` | Chạy được với 2 slide thử |
| 4 | Làm slide 1 - 15 (khối A, B) và các SVG inline | Mỗi slide ≤ 5 nhóm element |
| 5 | Làm khối C (C0 - C6) với overlay highlight | SVG hiển thị đúng trên thẻ sáng |
| 6 | Viết `script.html` khớp từng bước | Tổng khối A + B 8 - 10 phút |
| 7 | Kiểm theo mục 9, mở bằng Chrome xem toàn bộ | Đạt checklist |
| 8 | Tạo handoff `HO-M1-08` (mã kế tiếp, kiểm lại status-tracking lúc tạo), cập nhật status-tracking, đổi plan sang 🟢 | Handoff có link tới slide, script, danh sách ảnh còn thiếu |

## 9. Checklist nghiệm thu

- [ ] `grep` U+2014 và U+2013 trên `slides.html`, `script.html` trả về rỗng
- [ ] Font Inter tải được; nền tối, chữ trắng, độ tương phản đủ đọc
- [ ] Logo RMIT ở slide tiêu đề, Q&A và góc mỗi slide
- [ ] Mọi slide có hình; không slide nào quá khoảng 3 nhãn chữ ngắn
- [ ] Mọi element hiện dần theo `data-step`; `←` lùi đúng từng bước
- [ ] Khối C nằm sau slide 15, có slide ngăn cách, ghi trạng thái chưa duyệt
- [ ] Không có tên, ngày, số liệu bịa; chỗ thiếu ghi `[TO FILL]`
- [ ] Placeholder ảnh hiện rõ mã P1 → P6; thay ảnh không phải sửa HTML
- [ ] Script đọc thử 8 - 10 phút cho khối A + B
- [ ] Không sửa file gốc trong `templates/` và `technical-documents/c4/`

## 10. Câu hỏi chờ người dùng chốt
11. Điều chỉnh sau review 2026-11-27

| # | Câu hỏi | Đề xuất mặc định |
|---|---|---|
| Q1 | Ngôn ngữ chữ trên slide và script? | Slide tiếng Anh (khớp report); script tiếng Anh, kèm ghi chú tiếng Việt ngắn |
| Q2 | Ai nói phần nào? | Mỗi thành viên một khối để thể hiện teamwork, chờ người dùng phân |
| Q3 | Squad số và slot đã đặt? | `[CẦN ĐIỀN]` (AGENTS.md §1 đang trống) |
| Q4 | Vị trí `documents/presentations/` có ổn không? | Giữ như mục 3 |
| Q5 | Khối B có nêu tên công cụ agent cụ thể không? | Nêu chung "AI agent" và nhấn mạnh người duyệt mọi quyết định |

## 11. Điều chỉnh sau review 2026-11-27

Người dùng review bản đầu; triết lý mục 2 và 4 giữ nguyên, chỉ đổi các điểm sau.

| # | Góp ý | Đã đổi |
|---|---|---|
| 1 | Có ảnh board | P1 (Board view) và P1b (Table view) chồng lên nhau, hiện theo bước |
| 2 | Nền xanh cobalt tối, chữ sáng hơn | Token mục 4.1; chữ phụ `#C9D6EE` |
| 3 | Biên bản ở cột Documentation | P2 dùng ảnh cột Documentation |
| 4 | Không cần ảnh PR | Slide Git chỉ còn sơ đồ động, phóng to |
| 5 | Repo phải kể theo luồng: bố trí, codebase clone vào sau, AGENTS là đầu mối | Thay slide "five roles" bằng cây phả hệ vẽ bằng Excalidraw (`assets/diagrams/repo-tree.excalidraw.md`, sinh bằng script, id text 8 ký tự, đã kiểm regex) |
| 6 | Sơ đồ gộp quá nhỏ | Khối C bỏ container gộp và ERD gộp; dùng view theo từng service: ERD Booking, ERD Account (D04 per-service), Headless view (D13) và giữ Context |
| 7 | "Questions?" | Đổi thành "QnA" |
| 8 | Chia section, có mục lục | Slide Agenda, ba slide mở section 01, 02, 03, nhãn section ở góc mỗi slide |
| 9 | Khối C thêm D08, D09, D10, D12 (2026-11-27), thứ tự D02 → hai ERD → D09 → D12 → D13 → D08 → D10 | Thêm 4 slide (deck thành 28 slide), copy SVG `02`, `03`, `06` từ `technical-documents/c4/` vào `assets/diagrams/`; nhãn: D08 v2, D09 v1, D10 v1, D12 v1 "in review". Script nói thêm thẻ 23, 24, 26, 27, khối C khoảng 5 phút. `export_native.py` đã thêm vào danh sách; hai file PPTX chưa xuất lại vì script export dùng đường dẫn `D:/RMIT/...` |
| 10 | Thêm D11, lấy D10 và D11 bản mới từ nhánh `feature/minh/d11-d14` (2026-11-27) | SVG `04` (D10, layout mới có khung tầng) và `05` (D11 PMS Integration v1, chờ review) lấy từ commit `cfa8f81`, chưa vào `main`; khi PR D11/D14 vào `main` thì so lại. Slide D11 đặt sau D10, deck thành 29 slide; script thêm thẻ 28, khối C khoảng 5:40 |
| 11 | Thêm section về việc làm rõ đề với giảng viên (2026-11-27) | Section mới **02 Clarifying the brief** đặt sau section 01 (Workflow thành 03, Design thành 04, QnA thành 05; deck 34 slide). Bốn slide: quy trình 5 bước Spot → Check → Ask → Record → Apply và trạng thái ⏳ → ✅ → 🔁; thứ tự ưu tiên nguồn theo AGENTS §3d.2 và §3e; số liệu (2 clarification, 4 thread forum: 2 đã trả lời, 2 chờ) và ví dụ CL-02 trích nguyên văn câu trả lời; nhánh khi chưa có trả lời (Forum D03, D04). Script thêm thẻ 11 → 15 (khoảng 1:45), đánh số lại các thẻ sau. Agenda 5 mục, `export_native.py` có bản shape tương ứng. Số liệu phải đếm lại sáng ngày họp |
| 12 | Ví dụ CL-02 dùng ảnh chụp Teams (2026-11-27) | Slide 14 thay hai thẻ Q, A bằng ảnh `assets/photos/asking-for-clarification.png` (người dùng cung cấp), giữ thẻ tác động; script và `export_native.py` cập nhật theo |

## 12. Phản hồi của giảng viên 2026-11-27

Nguồn: [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/03-2026-11-27-lecturer-progress-meeting|Lecturer Progress Meeting 2026-11-27]].

| # | Nhận xét của thầy | Việc tiếp theo |
|---|---|---|
| 1 | Bố trí, quản lý công việc của team oke | Giữ cách làm hiện tại (board, stand-up, PR review) |
| 2 | Cần xem lại các trình bày | Làm lại slide và script theo nội dung thầy yêu cầu ([CẦN ĐIỀN: 21 dòng yêu cầu, xem §4 biên bản]) |
| 3 | Nguyên nhân: không biết nội dung trước nên chuẩn bị chưa đúng, dù đã có chuẩn bị | Lần sau hỏi trước thầy cần trình bày gì, đối chiếu với thông báo và rubric trước khi làm slide |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-08-progress-meeting-slides/00-index|HO-M1-08 Progress Meeting Slides Handoff]]
- [[documents/presentations/m1-progress-meeting/00-index|M1 Progress Meeting (slide, script)]]
- [[assignment-requirements/milestone-1/02-milestone-1-progress-meeting|Milestone 1 Progress Meeting (Week 5)]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[AGENTS|Project Rules and State]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]]
- [[technical-documents/c4/00-index|C4 Diagrams]]
- [[communications-chanel/00-index|Communications Channel]]
- [[sandbox/status-tracking|Sandbox Status Tracking]]
