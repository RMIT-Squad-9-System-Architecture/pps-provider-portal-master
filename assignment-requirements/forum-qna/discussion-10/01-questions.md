---
tags: [forum-qna, arch-d02, gateway, kafka, pps]
aliases: [Discussion 10 Questions]
---
# ❓ Discussion 10 - Questions

> [!abstract] Tóm tắt
> Câu hỏi nguyên văn của Nhat Minh Tran: cuộc gọi CP tới Provider Catalogue qua API Gateway có tính là direct communication cho ARCH-D02 không; và Kafka request/response cho cùng dữ liệu có thỏa requirement không.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-10/00-index|🏠 Discussion 10]] · Next → [[assignment-requirements/forum-qna/discussion-10/02-answers|Answers]]

## Nội dung nguyên văn

Hi Dr. Tri,

Our team would have some clarifications regarding your previous reply on the requirements of ARCH-D02:

"we require direct communication ... the Payment Service indeed does not directly talk to the partner system, so that should not be selected."

We would like to verify how this requirement applies to our Ultimo-level design. For our second backend component diagram, we plan to use the Provider Portal's Catalogue Service with the following setup:

1. Its internal components communicate directly with one another.
    
2. It exposes a REST API (providing the list of supported cities) to the Customer Portal. These calls pass through our API Gateway, which strictly handles authentication, rate-limiting, and routing without involving any other business services.
    
3. It stores room images externally in Cloudflare R2.
    

Could you please confirm:

(a) Does a call routed solely through our API Gateway qualify as direct communication with the partner subsystem?

(b) If not, would using a Kafka request/response pattern between the Customer Portal and the Catalogue Service for the same data satisfy the requirement?

Thank you very much for your time and looking forward to your response.

Kind regards,

Nhat Minh Tran

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-10/02-answers|Answers]]
- [[assignment-requirements/forum-qna/discussion-10/03-interpretation|Interpretation]]
