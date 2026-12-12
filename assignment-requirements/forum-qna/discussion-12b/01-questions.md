---
tags: [forum-qna, kafka, rest, communication, pps]
aliases: [Discussion 12b Questions]
---
# ❓ Discussion 12b - Questions

> [!abstract] Tóm tắt
> Câu hỏi nguyên văn của Viet: các request có tính đồng bộ (CP search phòng ở PP, CP gửi booking request sang PP) vì sao bắt buộc dùng Kafka mà không dùng REST, khi REST ít phải setup hơn (không cần correlation ID) và fail fast.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-12b/00-index|🏠 Discussion 12b]] · Next → [[assignment-requirements/forum-qna/discussion-12b/02-answers|Answers]]

## Nội dung nguyên văn

Hi Dr. Tri Huynh,

When analyzing the system, I see there are synchronous requests (like the search CP request from PP, CP send booking request to PP). Just out of my curiosity, why are they required to be Kafka, and why not REST, as I think that for those cases a REST need less setup (no correlation ID, etc.) and can fail fast ?

Thank you for your time,

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-12b/02-answers|Answers]]
- [[assignment-requirements/forum-qna/discussion-12b/03-interpretation|Interpretation]]
