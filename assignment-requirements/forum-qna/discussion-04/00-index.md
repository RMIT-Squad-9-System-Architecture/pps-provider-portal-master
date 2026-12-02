---
tags: [moc, forum-qna, security, data-storage, pps]
aliases: [Discussion 04, Forum JWE Revocation and Sharding]
---
# Discussion 04 — JWE revocation & BE-M07/BE-M08 — Mục lục

> [!abstract] Phạm vi
> Thread forum do team Provider Portal (Squad 9) hỏi Dr. Tri Huynh hai câu còn lại: thu hồi JWE sau SSO (PQ-02) và BE-M07, BE-M08 còn bắt buộc ở microservices không (PQ-04). Trước khi đăng đã kiểm tra: chưa thread hay clarification nào nhắc tới hai câu này. **Giảng viên đã trả lời** (ghi nhận 2026-11-29) nên thread này **là requirement**: cả hai cách hiểu của nhóm đúng.

**Điều hướng:** ⬆ [[assignment-requirements/forum-qna/00-index|Forum Q&A]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[assignment-requirements/forum-qna/discussion-04/01-questions\|Questions]] | 2 câu hỏi của team PP |
| 02 | [[assignment-requirements/forum-qna/discussion-04/02-answer\|Answer]] | Trả lời nguyên văn của giảng viên |
| 03 | [[assignment-requirements/forum-qna/discussion-04/03-interpretation\|Interpretation]] | Cách hiểu đã chốt, câu về giải mã token đã logout, tác động |

| Thuộc tính | Giá trị |
|---|---|
| Kênh | Forum khóa học (Canvas Project Discussion) |
| Người hỏi | Tran Dinh Hai - team Provider Portal, Squad 9 |
| Người trả lời | Giảng viên; phần nhận được mở đầu "Dear Hai,", không có chữ ký |
| Ngày hỏi / đáp | 2026-11-25 (người dùng xác nhận đã đăng) / [CẦN ĐIỀN] (người dùng gửi nội dung trả lời ngày 2026-11-29) |
| Requirement liên quan | PP-LOGIN-M03, PP-LOGIN-M04, PP-LOGIN-U01, BE-M07, BE-M08, BE-U01 |
| Câu hỏi của nhóm | Q-02 / PQ-02, Q-04 / PQ-04 |

## 🔍 Đã kiểm tra hai câu được nhắc ở đâu chưa

| Nguồn | PQ-02 (JWE sau SSO) | PQ-04 (BE-M07, BE-M08) |
|---|---|---|
| Discussion 01, 02, 03 | Không | Không |
| CL-01 | Không | Không |
| CP vault: `lecturer-answers/`, `announcements/` (`origin/main`, 2026-11-24) | Không | Không |
| Quyết định của CP (không phải trả lời của giảng viên) | CP A3: áp revocation cho mọi account | CP B3: vẫn shard và vẫn dùng Redis cache |

Trả lời trùng với cách hiểu của nhóm ở cả hai câu; tác động ở [[assignment-requirements/forum-qna/discussion-04/03-interpretation#3. Tác động|Interpretation §3]]. Bảng trên là kết quả kiểm trước khi đăng.

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-03/00-index|Discussion 03]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions|PLAN-M1-02 - Hỏi thầy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|D01 Anomalies]] — A08, A10
