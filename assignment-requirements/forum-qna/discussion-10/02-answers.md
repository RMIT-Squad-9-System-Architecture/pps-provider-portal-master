---
tags: [forum-qna, arch-d02, gateway, kafka, pps]
aliases: [Discussion 10 Answers]
---
# 💬 Discussion 10 - Answers

> [!abstract] Tóm tắt
> Câu trả lời nguyên văn của Dr. Tri Huynh: API Gateway chỉ forward request nên partner giao tiếp với microservice qua Gateway vẫn được coi là giao tiếp với partner subsystem. Kafka request/response giữa Customer Portal và Catalogue Service cũng thỏa requirement.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-10/00-index|🏠 Discussion 10]] · ← Prev [[assignment-requirements/forum-qna/discussion-10/01-questions|Questions]] · Next → [[assignment-requirements/forum-qna/discussion-10/03-interpretation|Interpretation]]

## Nội dung nguyên văn

Dear Nhật,

(a) Yes, API Gateway is just a request forwarder, so if your partner system communicates with your microservice through your API gateway, it is still considered a communication with the partner system  
(b) This approach also satisfy the requirement  

Warm Regards,

Tri Huynh

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-10/01-questions|Questions]]
- [[assignment-requirements/forum-qna/discussion-10/03-interpretation|Interpretation]]
