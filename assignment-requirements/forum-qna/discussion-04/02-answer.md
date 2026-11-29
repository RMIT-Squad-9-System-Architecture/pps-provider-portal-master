---
tags: [forum-qna, security, data-storage, pps]
aliases: [Discussion 04 Answer]
---
# 💬 Discussion 04 — Answer

> [!abstract] Tóm tắt
> Trả lời của giảng viên cho hai câu ở [[assignment-requirements/forum-qna/discussion-04/01-questions|Questions]], Tran Dinh Hai gửi nguyên văn ngày 2026-11-29. Ngày giờ giảng viên trả lời: [CẦN ĐIỀN]. Kênh trả lời: [CẦN ĐIỀN]. Phần nhận được mở đầu "Dear Hai," và không có chữ ký; câu hỏi gửi cho Dr. Tri Huynh.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-04/00-index|🏠 Discussion 04]] · ← Prev [[assignment-requirements/forum-qna/discussion-04/01-questions|Questions]] · Next → [[assignment-requirements/forum-qna/discussion-04/03-interpretation|Interpretation]]

## Nội dung nguyên văn

Dear Hai,

1/ Yes, token revocation also includes the JWE token. You shall not decrypt a token if you know it is already logged out. "Redis revocation and application access/refresh behavior apply to both local and SSO accounts at their applicable feature levels." has no contradiction. As you states: "At Ultimo, must the application-issued JWE after SSO login also be revoked and checked through the dedicated Redis instance, in the same way as the JWE of a local account?". The answer is Yes as you understood.

At Medium, you are NOT required to implement any SSO login, so you only have local accounts. However, if you address the Ultimo level, you will have both SSO and local accounts. Regardless of the account type, your Backend will issue a token to your frontend. That token must be blacklisted when the user logs out.

2\. BE-M07 and BE-M08 - are they still required for a microservices backend?

They are still required, as you understood. BE-M07 and BE-M08 are NOT module's architecture requirements. They are sharding and caching requirements.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-04/00-index|Discussion 04]]
- [[assignment-requirements/forum-qna/discussion-04/03-interpretation|Interpretation]]
