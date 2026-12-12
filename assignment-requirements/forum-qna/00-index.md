---
tags: [moc, forum-qna, assignment-requirements, pps]
aliases: [Forum Q&A, Forum Discussions, Thảo luận forum với giảng viên]
---
# Forum Q&A - Mục lục

> [!abstract] Phạm vi
> Lưu các thread thảo luận trên forum khóa học giữa giảng viên và sinh viên (kể cả câu hỏi của nhóm khác). Câu trả lời của giảng viên tại đây **được tính là requirement**, cùng mức ưu tiên với [[assignment-requirements/clarifications/00-index|Clarifications]] và cao hơn bản gốc PDF (AGENTS.md §3e).

**Điều hướng:** ⬆ [[assignment-requirements/00-index|Assignment Requirements]] · [[AGENTS|Project Rules]]

## 📚 Danh sách

| # | Thread | Chủ đề | Requirement liên quan | Trạng thái |
|---|---|---|---|---|
| 01 | [[assignment-requirements/forum-qna/discussion-01/00-index\|Discussion 01 — Data Model notation]] | Ký hiệu ERD, ranh giới database-per-service, tham chiếu liên service, data model của squad | M1-D01, M1-P01, BE-U03 | ✅ Đã trả lời |
| 02 | [[assignment-requirements/forum-qna/discussion-02/00-index\|Discussion 02 — Requirements, PMS, Teamwork, Deployment]] | Quốc gia/sub-region, PMS, nơi lưu biên bản họp, mix cấp độ, bằng chứng teamwork, hạ tầng deploy | BE-U09, PP-PMS-S01/S02, INT-U01…03, TW-S01, TW-S04, TW-S05, TW-U03, DEP-U01, DEP-U04 | ✅ Đã trả lời |
| 03 | [[assignment-requirements/forum-qna/discussion-03/00-index\|Discussion 03 — PMS subscription & Escrow]] | "premium membership" trong PP-PMS-S02 là gói nào; escrow có thay hẳn luồng Medium không | PP-PMS-S01/S02, PP-MONEY-M01/M02/U01 | ✅ Đã trả lời (2026-11-25, ghi vào repo 2026-11-29) |
| 04 | [[assignment-requirements/forum-qna/discussion-04/00-index\|Discussion 04 — JWE revocation & BE-M07/BE-M08]] | Thu hồi JWE sau SSO qua Redis; BE-M07, BE-M08 ở microservices | PP-LOGIN-M03/M04/U01, BE-M07, BE-M08, BE-U01 | ✅ Đã trả lời (ghi nhận 2026-11-29) |
| 05 | [[assignment-requirements/forum-qna/discussion-05/00-index\|Discussion 05 — Search results, PMS & room quantity]] | Search trả provider trước rồi mới tới phòng; PMS bắt buộc ở Ultimo; `quantity` = số phòng của một loại phòng (Squad 2 Team 3 hỏi) | PP-SEARCH-S01/S02/S03/M01, PP-PMS-S01/S02, PP-ROOM-S02 | ✅ Đã trả lời |
| 06 | [[assignment-requirements/forum-qna/discussion-06/00-index\|Discussion 06 — Squad data model]] | Một squad data model giống hệt ở hai team; team kia trễ thì ghi deadline trong report và ghi block trong biên bản stand-up (squad khác hỏi) | M1-D01, TW-S01, TW-S04 | ✅ Đã trả lời (2026-11-28) |
| 07 | [[assignment-requirements/forum-qna/discussion-07/00-index\|Discussion 07 — ARCH-D02 direct communication & report scope]] | Ultimo yêu cầu giao tiếp **trực tiếp** với CP và hệ thống ngoài; PMS và storage ngoài on-premise là hệ thống ngoài; report bao mọi tính năng M2 (nhóm khác hỏi) | ARCH-D02, M1-D01 | ✅ Đã trả lời (ghi nhận 2026-12-01) |
| 08 | [[assignment-requirements/forum-qna/discussion-08/00-index\|Discussion 08 — Headless & UI library]] | Được dùng Radix, Base UI, ShadCN; headless phải để Business UI tùy biến theo trang (nhóm khác hỏi) | FE-U01, FE-U02, ARCH-D03 | ✅ Đã trả lời (ghi nhận 2026-12-01) |
| 09 | [[assignment-requirements/forum-qna/discussion-09/00-index\|Discussion 09 — ERD field vs service level]] | Quan hệ hai data model có thể thể hiện ở entity level; field tham gia quan hệ là khuyến khích, không bắt buộc (nhóm khác hỏi) | M1-D01 | ✅ Đã trả lời (ghi nhận 2026-12-02) |
| 10 | [[assignment-requirements/forum-qna/discussion-10/00-index\|Discussion 10 — Gateway & Kafka direct communication]] | API Gateway chỉ forward vẫn tính direct communication; Kafka request/response trực tiếp với partner cũng thỏa ARCH-D02 | ARCH-D02, BE-U08 | ✅ Đã trả lời (ghi nhận 2026-12-02) |
| 11 | [[assignment-requirements/forum-qna/discussion-11/00-index\|Discussion 11 — Ultra HD, PMS liên squad, rating & payment]] | Ultra HD thuộc Ultimo; PMS **phải** làm với squad khác (mock không tính); team được bỏ PMS mà không ảnh hưởng team khác; rating/review hiển thị sang nền tảng partner; thanh toán liên nền tảng nhóm tự đề xuất (squad khác hỏi) | BE-U09, DEP-U05, PP-PMS-S01/S02, INT-U01…03, PP-MONEY-* | ✅ Đã trả lời (ghi nhận 2026-12-12) |
| 12a | [[assignment-requirements/forum-qna/discussion-12a/00-index\|Discussion 12a — Dữ liệu khách trong booking]] | CP gửi kèm dữ liệu khách; PP được lưu thông tin liên lạc tối thiểu trong Booking; bỏ qua luật lưu giữ dữ liệu khách | PP-BOOK-S01 | ✅ Đã trả lời (ghi nhận 2026-12-12) |
| 12b | [[assignment-requirements/forum-qna/discussion-12b/00-index\|Discussion 12b — Kafka thay REST cho search, booking]] | Search và booking CP → PP giữ Kafka: nhiều service nghe chung topic, giảm coupling, scale bằng consumer group thay discovery. Số `12b` thay cho 13 | Kafka CP ↔ PP, ARCH-D02 | ✅ Đã trả lời (ghi nhận 2026-12-12) |

```mermaid
flowchart LR
    F["Forum Q&A<br/>(giảng viên trả lời)"] --> R["Requirement đã làm rõ"]
    C["Clarifications<br/>(CL-NN)"] --> R
    P["PDF gốc"] -. "ưu tiên thấp hơn" .-> R
    R --> D["technical-documents/<br/>design-rationales/<br/>sandbox/"]
    style F fill:#1F618D,stroke:#154360,color:#ffffff
    style C fill:#1F618D,stroke:#154360,color:#ffffff
    style R fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 📐 Quy ước ghi một thread

| Hạng mục | Quy tắc |
|---|---|
| Folder | `discussion-NN/`, `NN` tăng dần, không tái sử dụng; mỗi folder có `00-index.md` |
| `01-question(s).md` | Câu hỏi **nguyên văn** của sinh viên |
| `02-answer(s).md` | Câu trả lời **nguyên văn** của giảng viên (chỉ sửa định dạng Markdown, không sửa chữ) |
| `03-interpretation.md` | Cách hiểu đã chốt + tác động lên tài liệu/thiết kế — đây mới là phần diễn giải của nhóm |
| Ngày | Không rõ ngày thì ghi `[CẦN ĐIỀN]`, không tự suy đoán |
| Trạng thái | ⚪ Nháp, chưa đăng · ⏳ Chờ giảng viên · ✅ Đã trả lời. **Chỉ thread ✅ được tính là requirement**; chưa có trả lời thì không tạo `02-answer.md` |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[AGENTS|Project Rules and State]]
