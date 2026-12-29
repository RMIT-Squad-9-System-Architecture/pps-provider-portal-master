---
id: HO-M2-36
tags: [handoffs, milestone-2, code-review, qna, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 💬 HO-M2-36 - PR Review QnA Log

> [!abstract] TL;DR
> Mỗi câu hỏi một dòng; câu dài thì thêm file `qa-NN-<slug>.md`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-36-s6-17-code-cleanup/01-pr-review-qna/00-index|PR Review QnA]]

| Mã | Ngày | PR | Người hỏi | Người trả lời | Câu hỏi | Trả lời ngắn | Chi tiết | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| QA-01 | 2026-12-28 | [pps-booking-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/8) | Luong Chi Bach | Claude | Thư mục `client/` có chia theo domain không? | Không. `client/` chứa code gọi ra ngoài service; domain đã chia ở mức service. Đề xuất, chưa chốt: trong `client/` mỗi hệ thống bên ngoài một thư mục, như `client/paypal` | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/01-scope-and-rules\|Phạm vi và quy tắc]] | ✅ |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]]
