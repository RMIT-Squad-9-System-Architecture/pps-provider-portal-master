---
tags: [forum-qna, arch-d02, gateway, kafka, interpretation, pps]
aliases: [Discussion 10 Interpretation]
---
# 🧭 Discussion 10 - Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS.md §3e). API Gateway chỉ forward request vẫn được coi là giao tiếp trực tiếp với partner subsystem. Kafka request/response trực tiếp giữa partner và microservice cũng thỏa ARCH-D02 ở Ultimo.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-10/00-index|🏠 Discussion 10]] · ← Prev [[assignment-requirements/forum-qna/discussion-10/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | API Gateway | Gateway chỉ forward request được coi là request forwarding, không làm mất quan hệ giao tiếp trực tiếp giữa partner và microservice | *"API Gateway is just a request forwarder"*; *"still considered a communication with the partner system"* | ARCH-D02 |
| 2 | REST qua Gateway | CP gọi Catalogue Service qua PP API Gateway vẫn tính giao tiếp trực tiếp với partner khi Gateway không thêm service nghiệp vụ trung gian | Áp dụng câu trả lời (a) | ARCH-D02 |
| 3 | Kafka request/response | Kafka request/response trực tiếp giữa CP và microservice PP thỏa yêu cầu giao tiếp trực tiếp | *"This approach also satisfy the requirement"* | ARCH-D02, BE-U08 |

> [!warning] Phạm vi
> Câu trả lời chỉ xác nhận Gateway forwarding và Kafka request/response. Gateway không được coi là microservice nghiệp vụ trung gian; API hoặc Kafka vẫn phải có trace tới ranh giới partner và Catalogue Service.

## 2. Tác động

| Tài liệu / việc | Tác động | Mức |
|---|---|---|
| Catalogue / backend component diagram | Có thể chọn Catalogue nếu đủ ba điều kiện: nội bộ trực tiếp, partner CP, external system R2 | 🟢 Thấp |
| API Gateway | Giữ Gateway làm forwarder xác thực, rate limit và routing; không thêm microservice nghiệp vụ trung gian vào đường giao tiếp | 🟢 Không đổi |
| Kafka catalog | Có thể dùng Kafka request/response làm cơ chế giao tiếp trực tiếp với partner; contract và topic vẫn theo quyết định/contract đã chốt | 🟡 Trung bình |
| Report M1 | Ghi rõ phương án communication với partner đã chọn và cách nó thỏa ARCH-D02 | 🟡 Trung bình |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Discussion 07 — direct communication]]
- [[technical-documents/c4/02-container-provider-portal|C4 02 — Container]]
