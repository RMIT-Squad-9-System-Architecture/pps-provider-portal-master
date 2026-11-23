---
tags: [forum-qna, data-model, interpretation, pps]
aliases: [Discussion 01 Interpretation]
---
# 🧭 Discussion 01 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Diễn giải của nhóm từ câu trả lời giảng viên ở Discussion 01. Data model phải dùng **một** ký hiệu thống nhất với team CP, chia ranh giới theo microservice (database-per-service), vẽ tham chiếu liên service nhất quán, và nộp data model squad **dạng gộp CP + PP**.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-01/00-index|🏠 Discussion 01]] · ← Prev [[assignment-requirements/forum-qna/discussion-01/02-answer|Answer]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Requirement |
|---|---|---|---|
| Q1 | Ký hiệu ERD | Crow's-foot, Chen hay UML class đều được; bắt buộc **một ký hiệu duy nhất** cho toàn bộ data model và **thống nhất với team CP** (hai team dùng chung data model) | M1-D01 |
| Q2 | Ranh giới | Thiết kế database-per-service; ERD **chia theo boundary của từng microservice** (giảng viên khuyến khích vì dễ thảo luận kiến trúc) | BE-U03, M1-P01 |
| Q3 | Tham chiếu liên service | Nét đứt "reference by ID" hay FK đều được; phải **nhất quán** trong toàn sơ đồ | M1-D01 |
| Q4 | Data model của squad | Ưu tiên **một sơ đồ gộp CP + PP**; nếu quá lớn thì đặt ảnh trong submission folder và **chèn hyperlink** trong report | M1-D01 |

## 2. Tác động

| Tài liệu / việc | Hành động cần làm |
|---|---|
| Data model PP (`technical-documents/`) | Chia boundary theo service; chọn và ghi rõ một quy ước tham chiếu liên service |
| Phối hợp với team CP | Chốt chung ký hiệu ERD + quy ước tham chiếu trước khi vẽ; ghi bằng chứng thống nhất (biên bản họp / issue) |
| Report Milestone 1 | Có mục Squad Data Model dạng gộp; nếu ảnh lớn thì kèm file ảnh + hyperlink |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
- [[templates/05-milestone-1-report-template/00-index|Milestone 1 Report Template]]
