---
tags: [forum-qna, data-model, pps]
aliases: [Discussion 01 Answer]
---
# 💬 Discussion 01 — Answer

> [!abstract] Tóm tắt
> Câu trả lời nguyên văn của giảng viên: chấp nhận crow's-foot hoặc ký hiệu khác nhưng phải nhất quán và thống nhất với team CP; chia ERD theo ranh giới service; tham chiếu liên service vẽ kiểu nào cũng được miễn nhất quán; ưu tiên data model squad dạng gộp.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-01/00-index|🏠 Discussion 01]] · ← Prev [[assignment-requirements/forum-qna/discussion-01/01-questions|Questions]] · Next → [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Interpretation]]

## Nội dung nguyên văn

Thank you for your questions, expressing your ideas consistently is indeed not an easy task:

### Q1

> **Is a crow's-foot ERD (tables with attributes, types, PK/FK, cardinality) acceptable, or do you expect a specific notation such as Chen or a UML class diagram?**

I am fine with both notations, but you have to use them consistently across the Data Model. Note that two teams shall have the same data model, so the notation must be agreed on both teams.

### Q2

> **As we're designing for Ultimo with database per service, should the ERD be grouped by microservice (each service's tables in its own boundary), or presented as one logical ERD of the whole subsystem?**

You shall design with database per service. You splitting them into boundary would help us discussing your architecture further, so you could proceed with that option.

### Q3

> **We show references between services as dashed "reference by ID" lines rather than foreign keys. Is that the representation you expect?**

I am fine with both ways, just ensure that the references are expressed consistently in your diagram.

### Q4

> **Besides each team's own ERD, the brief asks each team to include the squad's data model. Should that be one merged CP + PP diagram, or a higher-level view showing each subsystem's data and the IDs that link them (e.g., customer_id, room_id, reservation_id)?**

I prefer a merged version. If you think this is too large, include the image in your submission folder and put the hyperlink in your document. I will open the image to see it.

If you need further *(bản gốc bị cắt tại đây)*

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-01/01-questions|Questions]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Interpretation]]
