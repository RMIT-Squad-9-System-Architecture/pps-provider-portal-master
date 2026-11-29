---
id: PLAN-M1-04
tags: [planning, milestone-1, report, sync-rules, pps]
aliases: [PLAN-M1-04 Source Sync Rules, Quy tắc đồng bộ report M1]
---
# 🔒 PLAN-M1-04 - Quy tắc đồng bộ nguồn cho report M1

> [!abstract] Tóm tắt
> **Strictly follow, không có ngoại lệ.** Nội dung kỹ thuật của report M1 (chương 1 → 9, abstract, appendix phần contract) **chỉ được lấy từ** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]] (D01 → D18 và sổ câu hỏi `03-pending-questions/`). Report không bao giờ đi trước walkthrough: thiếu hoặc sai thì sửa walkthrough trước, report sau. Quy tắc này được dẫn lại ở AGENTS.md §3g.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index|🏠 PLAN-M1-04]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/01-overview|Overview]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/03-chapter-source-map|Chapter Source Map]]

## 1. Nguồn được phép

| Loại nội dung | Nguồn duy nhất | Ghi chú |
|---|---|---|
| Lập luận, quyết định, trade-off, danh sách service/component/topic | Note walkthrough trong `plan-m1-02-system-design-walkthrough/dNN-*/` | Theo bảng ánh xạ ở [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/03-chapter-source-map\|Chapter Source Map]] |
| Trạng thái một quyết định (đã chốt hay còn đề xuất) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|Sổ PQ của PLAN-M1-02]] | Mục ở "Đã chốt" mới được viết như quyết định |
| Hình | File chính thức mà walkthrough trỏ tới (`technical-documents/c4/`, ERD D04 v02, D16) | Không vẽ lại riêng cho report |
| Yêu cầu, cách hiểu yêu cầu | `clarifications/`, `forum-qna/` (thread ✅), PDF gốc theo AGENTS §3d, §3e | Walkthrough phải đã phản ánh; xem R4 |
| Teamwork (chương 10) | GitHub Project, `meeting-minutes/`, `communications-chanel/`, `group-contract/` | Ngoại lệ duy nhất: chương này không phải design |

`technical-documents/`, `design-rationales/` là bản chính thức **của** walkthrough. Được trích dẫn, nhưng nếu khác walkthrough thì walkthrough cộng sổ PQ quyết định và phải sửa chỗ lệch trước (R2).

## 2. Quy tắc

| # | Quy tắc | Cách kiểm |
|---|---|---|
| R1 | **Một nguồn.** Mỗi câu kỹ thuật, dòng bảng, hình trong report phải có nguồn trong PLAN-M1-02. Không có nguồn thì không viết | Mọi khối có comment `% SRC: Dnn <note>`; mọi hình có `% FIG Fnn` |
| R2 | **Upstream trước.** Người viết thấy thiếu hoặc sai: sửa note walkthrough (hoặc mở PQ mới trong sổ PLAN-M1-02) trước, rồi mới sửa report. Không vá trực tiếp trong `.tex` | Diff `.tex` không có nội dung mà note nguồn chưa có |
| R3 | **Chỉ viết như quyết định khi đã chốt.** PQ còn mở: viết là *proposed* và nêu điều kiện; giả định chờ giảng viên: viết *assumption, awaiting lecturer confirmation (Forum D04)*. Walkthrough chưa có (D16, D17, D18 tại 2026-11-29): dùng `\blocked{...}`, không tự viết | `grep -c "\\blocked"` khớp với số ô 🔴 ở bảng chương |
| R4 | **Requirement mới thắng.** Clarification hoặc forum ✅ mâu thuẫn walkthrough: dừng, sửa walkthrough theo AGENTS §3d.5, §3e.4, rồi đồng bộ lại report | Trích `CL-NN` / `Forum DNN` ở cột Source |
| R5 | **Chỉ đồng bộ từ `main`.** Nội dung đang nằm trên nhánh hay PR chưa merge thì chưa đưa vào report | Ghi commit `main` ở cột "Đồng bộ tại" |
| R6 | **Hình là bản xuất của file nguồn.** Xuất PNG từ file Excalidraw trong sổ hình (F01 → F16), đúng tên file, không chỉnh tay. File nguồn đổi thì xuất lại | Sổ hình ghi commit của file nguồn lúc xuất |
| R7 | **Ghi mốc đồng bộ.** Viết xong một chương: ghi ngày và commit nguồn vào bảng chương. Nguồn có commit mới hơn mốc này thì chương chuyển 🟠 Lệch nguồn và phải đồng bộ lại | Lệnh kiểm ở [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/04-build-and-export\|Build & Export]] §3 |
| R8 | **Giữ đúng tên.** Tên service, component, topic, state machine, mã quyết định (E1, F1, V1, ...) dùng y hệt walkthrough và spec; không đặt tên mới | Rà chéo khi cross-review |
| R9 | **Ngôn ngữ.** Report viết tiếng Anh. Note plan viết tiếng Việt | - |
| R10 | **Không bịa.** Tên thành viên, mã sinh viên, ngày, đóng góp chỉ ghi khi có xác nhận; còn lại giữ `\tofill{}` | Xem PQ-201, PQ-202 |
| R11 | **Format cố định.** Không sửa `preamble.tex` (lề, font, caption, header). Mọi hình đi kèm đoạn "Explanatory note", mọi bảng dùng booktabs có caption | So với `templates/05-milestone-1-report-template/00-index.md` |
| R12 | **Cổng xuất bản.** Chỉ xuất PDF nộp bài khi: 0 `\tofill`, 0 `\blocked`, 0 "FIGURE PENDING", mọi chương 🟢 và mốc đồng bộ mới hơn commit cuối của nguồn | Checklist ở Build & Export §4 |

## 3. Quy trình một lượt đồng bộ

```mermaid
flowchart LR
    A["Chọn chương<br/>(bảng 03)"] --> B{"Nguồn D-nn<br/>đủ và đã chốt?"}
    B -- "Chưa" --> C["Sửa walkthrough<br/>hoặc mở PQ<br/>(PLAN-M1-02)"]
    C --> B
    B -- "Đủ" --> D["Viết .tex<br/>+ % SRC từng khối"]
    D --> E["Xuất hình<br/>theo sổ F-nn"]
    E --> F["Ghi mốc đồng bộ<br/>ngày + commit"]
    F --> G["Cross-review<br/>(S2-20)"]
    style A fill:#1F618D,stroke:#154360,color:#ffffff
    style C fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style G fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|PLAN-M1-02 Pending Questions]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[AGENTS|Project Rules]] — §3, §3d, §3e, §3g
