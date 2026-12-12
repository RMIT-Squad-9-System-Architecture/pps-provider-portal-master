---
tags: [forum-qna, kafka, rest, communication, interpretation, pps]
aliases: [Discussion 12b Interpretation]
---
# 🧭 Discussion 12b - Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS.md §3e). Search và booking request giữa CP và PP vẫn đi qua Kafka như SRS. Giảng viên không nới ra REST; lý do là Kafka cho nhiều service cùng nghe một topic (mở rộng dễ, giảm coupling) và cho scale bằng consumer group, partition mà không cần discovery server.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-12b/00-index|🏠 Discussion 12b]] · ← Prev [[assignment-requirements/forum-qna/discussion-12b/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | Kafka vẫn giữ | Search và booking request CP → PP giữ Kafka như SRS; câu trả lời giải thích lý do, không cho đổi sang REST | *"we choose solution not only to address the current problems, but future issues as well"* | Kafka CP ↔ PP (SRS) |
| 2 | Fan-out, giảm coupling | Nhiều service cùng nghe một topic và xử lý theo vai trò riêng (ví dụ Room và Analytics cùng nhận search); thêm consumer mới không phải sửa bên gửi | *"tell the Analytics and Room microservices to listen on the same topic"*; *"remove coupling between different microservices"* | — |
| 3 | Scale và redundancy | Nhiều instance nhận việc qua consumer group và partition, không phải đăng ký với discovery server như REST | *"listen to a topic as a group member, and maybe a partition ID"* | — |

> [!note] Phạm vi
> Câu trả lời không cấm REST ở chỗ khác. Forum D10 vẫn đúng: REST qua API Gateway tới service PP được tính giao tiếp trực tiếp với partner.

## 2. Tác động

| Tài liệu / việc | Tác động | Mức |
|---|---|---|
| Kafka message catalog, D06 | Không đổi: search và booking CP → PP đã dùng Kafka request/response | 🟢 Không đổi |
| Design rationale messaging | Thêm lý do Kafka thay REST (fan-out, giảm coupling, consumer group thay discovery), trích `Forum D12b` | 🟢 Thấp |
| Topic và consumer group | Đặt consumer group cho từng service nghe cùng topic, để sau thêm consumer (ví dụ Analytics) không cần sửa CP | 🟢 Thấp |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-10/03-interpretation|Discussion 10 Interpretation]]
