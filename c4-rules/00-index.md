---
tags: [moc, c4-rules, c4, pps]
aliases: [C4 Rules, Quy tắc vẽ C4]
---
# C4 Rules — Mục lục

> [!abstract] Phạm vi
> Bộ quy tắc **bắt buộc** khi thiết kế, vẽ, review hoặc giải thích sơ đồ C4 trong dự án. Nguồn ưu tiên cao nhất là `prompts/domains/system-architecture.md` (v1.6.0) của CTER AI Harness; các rule theo level lấy từ `prompts/skills/c4/`; rule vẽ bằng Excalidraw và rule biểu diễn nhiều instance là quy ước riêng của dự án.

**Điều hướng:** ⬆ [[00-index|🏠 Project Index]] · [[AGENTS|Project Rules]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[c4-rules/01-c4-modeling-rules\|C4 Modeling Rules]] | ⚠️ Nguồn follow strictly nhất: định nghĩa C4, modular monolith, microservices, database, mandatory checks L1/L2, 7 mục design discussion, connectivity, multi-tenancy |
| 02 | [[c4-rules/02-c4-level-rules\|C4 Level Rules]] | Rule theo từng level (Context, Container, Component, Sequence), universal rules, critic checklist |
| 03 | [[c4-rules/03-excalidraw-c4-drawing\|Excalidraw C4 Drawing]] | Bắt buộc vẽ C4 bằng Excalidraw; ký hiệu, màu, nhãn và rule **nhiều instance = các box chồng lệch** |
| 04 | [[c4-rules/04-c4-review-and-discussion\|C4 Review and Discussion]] | Khung viết design discussion 7 mục và khung review/chấm sơ đồ C4 |

## 🧭 Thứ tự áp dụng

```mermaid
flowchart TB
    A["01 Modeling Rules<br/>(ưu tiên cao nhất)"] --> B["02 Level Rules<br/>(chi tiết từng level)"]
    B --> C["03 Excalidraw Drawing<br/>(cách vẽ + multi-instance)"]
    C --> D["04 Review & Discussion<br/>(tự kiểm tra trước khi nộp)"]
    style A fill:#922B21,stroke:#641E16,color:#ffffff
    style B fill:#1F618D,stroke:#154360,color:#ffffff
    style C fill:#1E8449,stroke:#145A32,color:#ffffff
    style D fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

Khi các tài liệu xung đột: `01` thắng `02`–`04`; mọi note trong `c4-rules/` thắng note tham khảo trong `knowledge/` và sơ đồ cũ. Rule multi-instance trong `03` **bổ sung** (không thay thế) yêu cầu ghi số instance lên box của `01`.

## 🔗 Liên kết kiến thức
- [[AGENTS|Project Rules and State]]
- [[obsidian-skills/05-excalidraw|Excalidraw Skill]]
- [[technical-documents/c4/00-index|C4 Architecture]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
