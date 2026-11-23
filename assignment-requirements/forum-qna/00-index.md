---
tags: [moc, forum-qna, assignment-requirements, pps]
aliases: [Forum Q&A, Forum Discussions, Thảo luận forum với giảng viên]
---
# Forum Q&A — Mục lục

> [!abstract] Phạm vi
> Lưu các thread thảo luận trên forum khóa học giữa giảng viên và sinh viên (kể cả câu hỏi của nhóm khác). Câu trả lời của giảng viên tại đây **được tính là requirement**, cùng mức ưu tiên với [[assignment-requirements/clarifications/00-index|Clarifications]] và cao hơn bản gốc PDF (AGENTS.md §3e).

**Điều hướng:** ⬆ [[assignment-requirements/00-index|Assignment Requirements]] · [[AGENTS|Project Rules]]

## 📚 Danh sách

| # | Thread | Chủ đề | Requirement liên quan |
|---|---|---|---|
| 01 | [[assignment-requirements/forum-qna/discussion-01/00-index\|Discussion 01 — Data Model notation]] | Ký hiệu ERD, ranh giới database-per-service, tham chiếu liên service, data model của squad | M1-D01, M1-P01, BE-U03 |
| 02 | [[assignment-requirements/forum-qna/discussion-02/00-index\|Discussion 02 — Requirements, PMS, Teamwork, Deployment]] | Quốc gia/sub-region, PMS, nơi lưu biên bản họp, mix cấp độ, bằng chứng teamwork, hạ tầng deploy | BE-U09, PP-PMS-S01/S02, INT-U01…03, TW-S01, TW-S04, TW-S05, TW-U03, DEP-U01, DEP-U04 |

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

## 🔗 Liên kết kiến thức
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[AGENTS|Project Rules and State]]
