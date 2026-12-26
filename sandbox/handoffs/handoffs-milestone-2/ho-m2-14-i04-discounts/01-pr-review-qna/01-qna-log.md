---
id: HO-M2-14
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I04
created: 2026-12-26
updated: 2026-12-26
---
# 💬 HO-M2-14 - PR Review QnA Log

> [!abstract] TL;DR
> Mỗi câu hỏi một dòng ở đây và một file riêng `qa-NN-<slug>.md`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/02-summary|Tóm tắt review]]

| Mã | Ngày | PR | Người hỏi | Người trả lời | Câu hỏi | Trả lời ngắn | Chi tiết | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| QA-01 | 2026-12-26 | [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) | Luong Chi Bach | Claude | RC-01 của #304: sai tên trường giảm giá thì hỏng cái gì? | Catalogue gửi `policyId`, `percentOff`, Search đọc `packageId`, `percent` theo spec. Tìm trúng phòng giảm giá thì CP nhận lỗi. Sửa tên ở note I04 và Catalogue#4. | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/qa-01-discount-field-names\|QA-01]] | ✅ Đã trả lời |
| QA-02 | 2026-12-26 | [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) | Luong Chi Bach | Claude | RC-01 của Catalogue#4: luồng code của lỗi tên giảm giá đi thế nào? | Catalogue tạo sự kiện sai tên, Search lưu mà không báo, tới lúc CP tìm phòng mới lỗi. Sửa hai dòng ở Catalogue trước khi merge. | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/qa-02-discount-code-flow\|QA-02]] | ✅ Đã trả lời |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
