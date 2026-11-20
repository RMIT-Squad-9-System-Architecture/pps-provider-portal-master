---
tags: [c4-rules, c4, review, pps]
aliases: [C4 Review and Discussion, C4 Design Discussion Frame]
source: "D:/CanvasHelper/Wrapper-Project/cter-ai-harness-service/prompts/skills/c4/ (discussion.md, review.md)"
---
# 🧪 C4 Review và Design Discussion

> [!abstract] TL;DR
> Hai khung cố định dùng khi viết phần giải thích thiết kế và khi tự review/chấm sơ đồ C4. Design discussion luôn có đúng 7 mục theo thứ tự; review luôn có 5 phần và luôn chấm thêm Connectivity cùng hai mandatory checks L1/L2.

**Điều hướng:** [[c4-rules/00-index|🏠 C4 Rules]] · ← Prev [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]

## 1. Khung design discussion

Use EXACTLY these seven sections, in this order, with these headings (viết bằng ngôn ngữ của đề bài; với report nộp bài tiếng Anh thì dùng heading tiếng Anh tương ứng ở cột phải):

| # | Heading tiếng Việt (nguồn) | Heading tiếng Anh |
|---|---|---|
| 1 | Chuyển dữ liệu lên cloud | Cloud data migration |
| 2 | Chiến lược triển khai | Deployment strategy |
| 3 | Khả năng chịu lỗi (Kafka, circuit breaker, rate limiting, replication) | Resilience |
| 4 | Giám sát (observability: Grafana, Datadog) | Observability |
| 5 | Multi-tenancy | Multi-tenancy |
| 6 | Bảo mật (security service) | Security service |
| 7 | Số instance và auto-scaling | Instances and scaling |

Cover in each section what the design discussion rules ask for that topic. Write short full-sentence paragraphs; use bullets only to list components or options. Base every statement on the problem and the design: name its containers, databases and external systems, and the instance counts the specs give. When a topic does not apply, keep its heading and give the reason in one sentence. When the design lacks something a topic needs (for example no instance count, or a connectivity warning), say what to add. Do not repeat the requirement list and do not output the specs again.

> Liên hệ rubric Milestone 1: Common Requirements còn yêu cầu **hai ưu điểm và hai hạn chế** cho mỗi quality attribute (maintainability, extensibility, resilience, scalability, security, performance). Phần đó viết riêng, không thay thế 7 mục trên.

## 2. Khung review sơ đồ

Use EXACTLY these sections, in this order:

| # | Heading | Nội dung (nguyên văn) |
|---|---|---|
| 1 | Tóm tắt nhận xét | 2-4 sentences: overall verdict and the most important problem. |
| 2 | Đánh giá theo tiêu chí | Table `Tiêu chí \| Điểm \| Nhận xét`, one row per rubric criterion; score as "x/10"; the rubric comes from the problem, else the knowledge base, else the standard C4 rubric: requirement coverage, correct C4 notation per level, consistency between levels, minimality/clarity, technology choices. After the rubric rows, always add one row per design discussion topic (7 topics), one row "Connectivity" (every element connected, enough links), and one row "Mandatory checks (N-Tier layers, Discovery Service)". A topic that does not apply scores "N/A" with the reason in one sentence. |
| 3 | Yêu cầu chưa đáp ứng | Bullets: requirements of the problem the design does not show, and design discussion topics the design ignores although they apply, and every failed mandatory check (missing Domain Model or other layer, missing Discovery Service or its links) even if the question did not ask about it; "- Không có" when none. |
| 4 | Lỗi ký hiệu C4 | Bullets: wrong element kinds, missing technology on containers/components, unlabeled relationships, mixed levels, orphan or disconnected elements… |
| 5 | Đề xuất sửa (ưu tiên) | Numbered list, most important first, each concrete enough to apply; include the fix for every failed mandatory check. |

Judge only what is in the design; never invent elements it does not have. Khi review sơ đồ Excalidraw của dự án, kiểm tra thêm rule multi-instance MI-1 → MI-9 trong [[c4-rules/03-excalidraw-c4-drawing#4. Rule nhiều instance (quy ước dự án)|Excalidraw §4]] và xếp vào mục "Lỗi ký hiệu C4".

## 🔗 Liên kết kiến thức
- [[c4-rules/01-c4-modeling-rules|C4 Modeling Rules]]
- [[c4-rules/03-excalidraw-c4-drawing|Excalidraw C4 Drawing]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
