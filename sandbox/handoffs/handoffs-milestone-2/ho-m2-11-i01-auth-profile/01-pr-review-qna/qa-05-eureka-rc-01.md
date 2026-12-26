---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-05 - RC-01 của Eureka nghĩa là gì?

> [!abstract] TL;DR
> PR ghi instance chết bị loại sau khoảng 20 giây, thực tế nhiều khả năng lâu hơn. Không chặn merge. Luong Chi Bach đã quyết định không sửa, vì đây chỉ là con số ước tính trong mô tả PR.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-05-eureka-rc-01.excalidraw]]

## Chi tiết

- Eureka chờ khoảng 2 lần lease (30 giây) mới coi instance là hết hạn.
- Mỗi lượt dọn chỉ loại một phần danh sách, nên nhiều instance chết cùng lúc thì mất thêm thời gian.

Comment gốc: RC-01 trong [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/04-pps-discovery-service-pr-4|review Discovery#4]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
