---
id: PLAN-M1-04
tags: [planning, milestone-1, report, sync-rules, pps]
aliases: [PLAN-M1-04 Source Sync Rules, Quy tắc đồng bộ report M1]
---
# 🔒 PLAN-M1-04 - Quy tắc đồng bộ nguồn cho report M1

> [!abstract] Tóm tắt
> **Strictly follow, không có ngoại lệ.** Nội dung kỹ thuật của report M1 (chương 1 → 9, abstract, appendix phần contract) **chỉ được lấy từ** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]] (D01 → D18 và sổ câu hỏi `03-pending-questions/`). Report không bao giờ đi trước walkthrough: thiếu hoặc sai thì sửa walkthrough trước, report sau. Văn phong (R13): xuyên suốt report viết dễ hiểu cho người đọc, chỉ đi vào low level khi thật cần. Bỏ D11, dùng D20 làm BE component diagram thứ hai (R17); sổ PQ PLAN-M1-02 đã clear, viết như quyết định đã chốt (R18). Quy tắc này được dẫn lại ở AGENTS.md §3g.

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
| R3 | **Chỉ viết như quyết định khi đã chốt.** Từ 2026-12-03 sổ PQ PLAN-M1-02 đã clear, xem R18. PQ còn mở: viết là *proposed* và nêu điều kiện; giả định chờ giảng viên: viết *assumption, awaiting lecturer confirmation (Forum D04)*. Walkthrough chưa có (D16, D17, D18 tại 2026-11-29): dùng `\blocked{...}`, không tự viết | `grep -c "\\blocked"` khớp với số ô 🔴 ở bảng chương |
| R4 | **Requirement mới thắng.** Clarification hoặc forum ✅ mâu thuẫn walkthrough: dừng, sửa walkthrough theo AGENTS §3d.5, §3e.4, rồi đồng bộ lại report | Trích `CL-NN` / `Forum DNN` ở cột Source |
| R5 | **Chỉ đồng bộ từ `main`.** Nội dung đang nằm trên nhánh hay PR chưa merge thì chưa đưa vào report | Ghi commit `main` ở cột "Đồng bộ tại" |
| R6 | **Hình là bản xuất của file nguồn.** Xuất PNG từ file Excalidraw trong sổ hình (F01 → F16), đúng tên file, không chỉnh tay. File nguồn đổi thì xuất lại | Sổ hình ghi commit của file nguồn lúc xuất |
| R7 | **Ghi mốc đồng bộ.** Viết xong một chương: ghi ngày và commit nguồn vào bảng chương. Nguồn có commit mới hơn mốc này thì chương chuyển 🟠 Lệch nguồn và phải đồng bộ lại | Lệnh kiểm ở [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/04-build-and-export\|Build & Export]] §3 |
| R8 | **Giữ đúng tên.** Tên service, component, topic, state machine, mã quyết định (E1, F1, V1, ...) dùng y hệt walkthrough và spec; không đặt tên mới | Rà chéo khi cross-review |
| R9 | **Ngôn ngữ.** Report viết tiếng Anh. Note plan viết tiếng Việt | - |
| R10 | **Không bịa.** Tên thành viên, mã sinh viên, ngày, đóng góp chỉ ghi khi có xác nhận; còn lại giữ `\tofill{}` | Xem PQ-201, PQ-202 |
| R11 | **Format cố định.** Không sửa `preamble.tex` (lề, font, caption, header). Mọi hình đi kèm đoạn "Explanatory note", mọi bảng dùng booktabs có caption | So với `templates/05-milestone-1-report-template/00-index.md` |
| R12 | **Cổng xuất bản.** Chỉ xuất PDF nộp bài khi: 0 `\tofill`, 0 `\blocked`, 0 "FIGURE PENDING", mọi chương 🟢 và mốc đồng bộ mới hơn commit cuối của nguồn | Checklist ở Build & Export §4 |
| R13 | **Dễ hiểu trước, low level chỉ khi thật cần.** Xuyên suốt report viết cho người đọc hiểu được ngay: nói hệ thống làm gì và vì sao. Chi tiết low level chỉ đưa vào khi nó là lý do của một quyết định hoặc rubric đòi | Xem §3; rà ở cross-review S2-20 |
| R14 | **Không dùng em dash.** Strictly follow: không dùng ký tự em dash U+2014 trong Markdown, LaTeX, Mermaid, bảng, chú thích, tiêu đề hoặc nhãn thuộc PLAN-M1-04. Dùng dấu hai chấm, dấu phẩy, dấu chấm phẩy, ngoặc đơn hoặc dấu gạch nối | Kiểm `grep -r` ký tự em dash trong folder PLAN-M1-04 trước khi cross-review |
| R15 | **Không thêm giả định giới hạn trang.** Không có tối đa hoặc tối thiểu số trang trong nguồn M1 và template hiện có. Dùng yêu cầu định dạng A4 và độ đủ đầy rubric làm cổng chất lượng | Không rút gọn hoặc mở rộng chỉ để đạt số trang giả định |
| R16 | **Sơ đồ có mặt trong report và trong bộ nộp.** Nhúng bản hình C4/data model vào report; giữ file gốc và SVG có thể mở trong thư mục submission để dùng trong phỏng vấn theo M1-P04 | Checklist submission kiểm đủ hình trong report, nguồn trong thư mục nộp và link không lỗi |
| R17 | **Bỏ D11, dùng D20.** Strictly follow (người dùng chốt 2026-12-03). Report không lấy [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index\|D11 PMS Integration]] làm nguồn, không nhúng hình C4 05, không có mục component diagram của PMS Integration Service. BE component diagram thứ hai (ARCH-D02) là [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/00-index\|D20 Catalogue Service]] (C4 10, hình F06-0 → F06-3), theo quyết định ngày 2026-12-02 (Forum D07, D10). Chỗ trước đây trích D11 thì thay bằng D20; nội dung tích hợp PMS ở chương 7 lấy từ D06, D18 và Kafka catalog | `grep -rn "D11\|c4-05" documents/reports/m1-report` ra 0 dòng |
| R18 | **Pending questions đã clear.** Người dùng xác nhận 2026-12-03: mọi câu hỏi trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|sổ PQ của PLAN-M1-02]] đã giải quyết. Report viết các điểm đó như quyết định đã chốt, không ghi *proposed* hay `\blocked{}` chỉ vì PQ còn mở (thay phần PQ của R3), và không nhắc mã PQ trong câu văn (R13). Không áp dụng cho PQ-201 → PQ-205 của PLAN-M1-04 (thông tin trang bìa, người viết, tên file nộp). Số ước tính chưa đo (CPU, ngưỡng, RAM) vẫn ghi là ước tính, đo ở Milestone 2 | Rà `grep -n "proposed\|blocked" documents/reports/m1-report/chapters/*.tex`; mỗi chỗ còn lại phải có lý do khác PQ |

## 3. Văn phong (R13)

Walkthrough PLAN-M1-02 viết rất chi tiết cho người làm design. Report lấy **ý** từ đó (R1) nhưng **không chép nguyên độ sâu**: chọn ý chính, viết lại cho người đọc lần đầu thấy hệ thống.

| Nên | Không nên |
|---|---|
| Mở mỗi mục bằng 1 - 2 câu: phần này giải quyết vấn đề gì, cho ai | Mở đầu bằng tên bảng, cột, topic Kafka hay mã cấu hình |
| Giải thích quyết định bằng lợi ích và trade-off (ví dụ: "mỗi service có database riêng để lỗi một phần không kéo sập cả hệ thống") | Liệt kê field, kiểu dữ liệu, tên index, giá trị TTL, số partition |
| Giải thích thuật ngữ ở lần dùng đầu (escrow, circuit breaker, shard, headless component) | Dùng viết tắt nội bộ của nhóm (PQ-NN, D05 G12, E11, V6) trong câu văn |
| Mỗi hình: Explanatory note kể luồng chính bằng lời, theo thứ tự người đọc nhìn | Đọc lại từng mũi tên, từng nhãn trên hình |
| Giữ requirement ID (PP-*, BE-U*, M1-P*) để chứng minh độ phủ, gom ở cuối câu hoặc trong bảng | Rải ID dày đặc làm câu khó đọc |

**Khi nào được đi vào low level:**

1. Chi tiết đó là **lý do** của một quyết định kiến trúc (ví dụ: dùng Redis riêng cho thu hồi JWE vì phải kiểm ở mọi request).
2. Rubric hoặc requirement **bắt buộc thấy** chi tiết đó (ví dụ: tầng Controller → Service → Domain Model ← Repository trong component diagram, ví dụ JSON của contract theo TW-U04).
3. Giải thích **edge case** mà rubric mức Excellent chấm (ví dụ: failover khi Booking Service chính chết, PayPal lỗi giữa chừng).

Ngoài ba trường hợp trên, chi tiết để ở Appendix hoặc dẫn người đọc về tài liệu trong repo. Tên service, component và mã quyết định vẫn giữ đúng như walkthrough (R8) khi cần nhắc tới.

## 4. Quy trình một lượt đồng bộ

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
- [[AGENTS|Project Rules]]: §3, §3d, §3e, §3g
