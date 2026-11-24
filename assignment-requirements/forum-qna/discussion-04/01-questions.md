---
tags: [forum-qna, security, data-storage, pps]
aliases: [Discussion 04 Questions]
---
# ❓ Discussion 04 — Questions

> [!abstract] Tóm tắt
> Câu hỏi của team Provider Portal, đã đăng Canvas 2026-11-25: (1) JWE do ứng dụng phát hành sau SSO có phải thu hồi qua Redis riêng không; (2) BE-M07 (shard) và BE-M08 (Redis cache) còn bắt buộc với backend microservices không.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-04/00-index|🏠 Discussion 04]]

## Nội dung nguyên văn

Dear Dr. Tri Huynh,

Our team (Provider Portal, Squad 9) would like to clarify two more points in the requirements.

### 1. PP-LOGIN-M04 - does Redis revocation also cover the JWE issued after SSO login?

PP-LOGIN-M04 (Medium) says: "Use a dedicated Redis instance to store and check non-SSO JWE revocation status during token validation."

However, the introduction of section 2.2 says: "Redis revocation and application access/refresh behavior apply to both local and SSO accounts at their applicable feature levels." At Ultimo, PP-LOGIN-U01 also requires the backend to issue an application JWE after successful SSO authentication.

At Ultimo, must the application-issued JWE after SSO login also be revoked and checked through the dedicated Redis instance, in the same way as the JWE of a local account?

Our current understanding is yes: every JWE issued by our application, after local or SSO login, is revoked through the dedicated Redis instance. The SSO provider's own tokens are outside this scope.

### 2. BE-M07 and BE-M08 - are they still required for a microservices backend?

BE-U01 says: "Internally, a service may use N-Tier layers, business-capability modules satisfying BE-M01 to BE-M06 requirements, or another suitable pattern." It does not mention BE-M07 ("Shard Primary Resource data and execute queries against relevant shards.") or BE-M08 ("Apply backend caching with Redis to reduce repeated retrieval or computation."). Section 5 also says that "N-Tier, modular monolith, and microservice backend styles are alternatives."

If our backend is at the Ultimo level (microservices), are BE-M07 and BE-M08 still required?

Our current understanding is yes: choosing microservices does not replace them, so we still shard the Primary Resource data and apply Redis caching, in addition to the sharding required by the Ultimo feature requirements (for example, PP-REG-U03 and PP-LOGIN-U03).

Could you please confirm whether our understanding of these points is correct?

Kind regards,
Tran Dinh Hai (s4041605) - Provider Portal team, Squad 9

> [!note] Ghi chú
> Hai câu hỏi được đặt thành tiêu đề `###`; chữ giữ theo bản đã soạn để đăng.

Các đoạn trích trong ngoặc kép đã đối chiếu với `ProviderPortalSRS_v1.0.pdf` và `CommonRequirements_v1.0.pdf`.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-04/00-index|Discussion 04]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions|PLAN-M1-02 - Hỏi thầy]]
