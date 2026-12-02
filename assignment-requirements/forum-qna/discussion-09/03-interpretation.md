---
tags: [forum-qna, data-model, erd, interpretation, pps]
aliases: [Discussion 09 Interpretation]
---
# 🧭 Discussion 09 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS.md §3e), dù người hỏi là sinh viên khác. ERD squad cần thể hiện quan hệ giữa các entity. Nếu thể hiện thêm field tham gia quan hệ thì sẽ dễ đọc hơn, nhưng giảng viên không bắt buộc mức chi tiết field level.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-09/00-index|🏠 Discussion 09]] · ← Prev [[assignment-requirements/forum-qna/discussion-09/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | Mức quan hệ | Đủ khi ERD biểu diễn quan hệ giữa hai entities ở mức entity/relationship | *"you can express the relationship(s) between the two entities"* | M1-D01 |
| 2 | Chi tiết field | Liệt kê field tham gia quan hệ là khuyến khích để dễ đọc, không bắt buộc | *"If you can show which field(s) involves in that relationship, that would enhance readability"* | M1-D01 |
| 3 | Giới hạn chi tiết | Có thể giữ quan hệ ở entity level nếu field-level detail làm ERD quá phức tạp; ưu tiên quan hệ rõ ràng và trace tới ranh giới microservice | Cách suy ra trực tiếp từ câu hỏi và câu trả lời | M1-D01 |

## 2. Tác động

| Tài liệu / việc | Tác động | Mức |
|---|---|---|
| ERD CP và PP | Giữ quan hệ entity rõ ràng; thêm field tham gia quan hệ khi có thể làm ERD dễ đọc hơn | 🟢 Không đổi bắt buộc |
| Squad data model gộp CP + PP | Có thể dùng ảnh và hyperlink theo Discussion 06; không bắt buộc nối từng field trong hình tổng | 🟢 Thấp |
| Bản đặc tả data model | Có thể ghi field tham gia trong phần text thay vì làm hình ERD quá rối | 🟡 Trung bình |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Discussion 01 Interpretation]]
- [[assignment-requirements/forum-qna/discussion-06/03-interpretation|Discussion 06 Interpretation]]
