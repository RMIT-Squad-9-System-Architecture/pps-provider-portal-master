---
tags: [forum-qna, booking, guest-data, interpretation, pps]
aliases: [Discussion 12a Interpretation]
---
# 🧭 Discussion 12a - Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS.md §3e). CP gửi kèm dữ liệu khách trong booking request; PP được lưu thông tin liên lạc tối thiểu vào Booking để không phải hỏi lại CP. Luật lưu giữ dữ liệu khách của Pháp, Đức được bỏ qua trong project.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-12a/00-index|🏠 Discussion 12a]] · ← Prev [[assignment-requirements/forum-qna/discussion-12a/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | Nhận dữ liệu khách | Dữ liệu khách đi **kèm trong booking request** từ CP; PP nhận ("accept"). Cách đính kèm do nhóm tự thiết kế | *"You can "accept" the customer data, which should be attached into the request"* | PP-BOOK-S01 |
| 2 | Lưu tối thiểu | Được lưu thông tin liên lạc tối thiểu (tên, customer id của CP, tùy chọn email, điện thoại) trong Booking để lễ tân xem, khỏi gọi lại CP | *"it is possible to store it in the Booking to avoid further requests to CP"* | PP-BOOK-S01 |
| 3 | Luật dữ liệu khách | Không phải theo luật lưu giữ, xóa dữ liệu khách ở Pháp, Đức | *"You can ignore this rule for this project"* | — |

## 2. Tác động

| Tài liệu / việc | Tác động | Mức |
|---|---|---|
| ERD Booking Service | Cho phép bản sao tối thiểu thông tin khách (snapshot) trong Booking; ghi rõ CP vẫn là nguồn gốc dữ liệu khách | 🟢 Thấp |
| Contract booking request với CP | Booking request phải mang kèm dữ liệu khách tối thiểu | 🟡 Trung bình |
| Rationale bảo mật, lưu trữ | Không cần chính sách retention theo luật quốc gia; trích `Forum D12a` | 🟢 Thấp |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-12b/00-index|Discussion 12b — Kafka cho booking request]]
