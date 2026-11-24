---
tags: [moc, forum-qna, security, data-storage, pps]
aliases: [Discussion 04, Forum JWE Revocation and Sharding]
---
# Discussion 04 — JWE revocation & BE-M07/BE-M08 — Mục lục

> [!abstract] Phạm vi
> Thread forum do team Provider Portal (Squad 9) hỏi Dr. Tri Huynh hai câu còn lại: thu hồi JWE sau SSO (PQ-02) và BE-M07, BE-M08 còn bắt buộc ở microservices không (PQ-04). Trước khi đăng đã kiểm tra: chưa thread hay clarification nào nhắc tới hai câu này. **Giảng viên chưa trả lời** (tính đến 2026-11-25) nên thread này **chưa phải requirement**.

**Điều hướng:** ⬆ [[assignment-requirements/forum-qna/00-index|Forum Q&A]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[assignment-requirements/forum-qna/discussion-04/01-questions\|Questions]] | 2 câu hỏi của team PP |
| 02 | Answer | ⏳ Chưa có - tạo `02-answer.md` khi giảng viên trả lời |
| 03 | Interpretation | ⏳ Chưa có - tạo `03-interpretation.md` khi giảng viên trả lời; tới lúc đó theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions\|giả định PQ-02, PQ-04]] |

| Thuộc tính | Giá trị |
|---|---|
| Kênh | Forum khóa học (Canvas Project Discussion) |
| Người hỏi | Tran Dinh Hai - team Provider Portal, Squad 9 |
| Người trả lời | ⏳ Chờ Dr. Tri Huynh |
| Ngày hỏi / đáp | 2026-11-25 (người dùng xác nhận đã đăng) / ⏳ Chưa có |
| Requirement liên quan | PP-LOGIN-M03, PP-LOGIN-M04, PP-LOGIN-U01, BE-M07, BE-M08, BE-U01 |
| Câu hỏi của nhóm | Q-02 / PQ-02, Q-04 / PQ-04 |

## 🔍 Đã kiểm tra hai câu được nhắc ở đâu chưa

| Nguồn | PQ-02 (JWE sau SSO) | PQ-04 (BE-M07, BE-M08) |
|---|---|---|
| Discussion 01, 02, 03 | Không | Không |
| CL-01 | Không | Không |
| CP vault: `lecturer-answers/`, `announcements/` (`origin/main`, 2026-11-24) | Không | Không |
| Quyết định của CP (không phải trả lời của giảng viên) | CP A3: áp revocation cho mọi account | CP B3: vẫn shard và vẫn dùng Redis cache |

Khi có trả lời: tạo `02-answer.md` nguyên văn và `03-interpretation.md`, cập nhật [[assignment-requirements/forum-qna/00-index|bảng Forum Q&A]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions|Hỏi thầy]]; nếu khác giả định thì sửa design D05, D07 cùng đợt (AGENTS §3e.4).

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-03/00-index|Discussion 03]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions|PLAN-M1-02 - Hỏi thầy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|D01 Anomalies]] — A08, A10
