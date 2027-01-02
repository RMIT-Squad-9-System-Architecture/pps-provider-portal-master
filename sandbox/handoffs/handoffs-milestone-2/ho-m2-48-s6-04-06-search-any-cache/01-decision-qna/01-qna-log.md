---
id: HO-M2-48
tags: [handoffs, milestone-2, qna, search, pps]
domain: I03
status: In Progress
created: 2026-12-31
updated: 2026-12-31
---
# 💬 HO-M2-48 - QnA Log

> [!abstract] TL;DR
> Mỗi câu hỏi một dòng; câu dài thì thêm file `qa-NN-<slug>.md`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/00-index|Decision QnA]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels|QA-01]]

| Mã | Ngày | Người hỏi | Người trả lời | Câu hỏi | Trả lời ngắn | Chi tiết | Trạng thái |
|---|---|---|---|---|---|---|---|
| QA-01 | 2026-12-31 | Luong Chi Bach | Claude | PQ-4801 hỏi gì? | Hỏi đợt này làm mấy mức dự phòng khi Elasticsearch hỏng. Đề xuất B: mức 1, mức 2, tự kiểm dữ liệu cũ và một công tắc tắt tay | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels\|QA-01]] | Đã trả lời, PQ-4801 đã chốt C (đủ ba mức) |
| QA-02 | 2026-12-31 | Luong Chi Bach | Claude | PQ-4802 hỏi gì? | Hỏi gộp hay tách code của hai việc. Đề xuất A: hai PR, cache trước | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-02-two-prs\|QA-02]] | Đã trả lời, PQ-4802 đã chốt (làm đủ cả hai) |
| QA-03 | 2026-12-31 | Luong Chi Bach | Claude | S6-04, S6-06 là chưa có code hay đang có defect? | Chưa có code. Tìm kiểu `ALL` vẫn chạy. Hai việc đã nằm trong sổ nợ I03 từ trước | [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design\|Design]] | Đã trả lời |
| QA-04 | 2026-12-31 | Luong Chi Bach | Claude | UI đã có chưa? | Có ở web CP, theo code CP bản 30/12: ô gõ, bộ lọc, nhãn số ý khớp. Web CP còn gửi `ALL`; PP deploy xong `ANY` thì CP mới đổi | [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design\|Design]] | Đã trả lời |
| QA-05 | 2026-12-31 | Luong Chi Bach | Claude | Chia ba mức nhưng SLA thế nào, vì sao không thấy nói? | Note bản đầu thiếu. Contract: trả lời trong 10 giây, dữ liệu cũ tối đa 60 giây. Mục tiêu 99% trong 2 giây mới là đề xuất. Đối chiếu xong thì đề xuất B thêm phần tự kiểm | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels\|QA-01 mục 2, 3]] | Đã trả lời, PQ-4803 đã chốt |
| QA-06 | 2026-12-31 | Luong Chi Bach | Claude | Vì sao chọn các con số đó? | Tính ngược từ 10 giây và 60 giây của contract, và mục tiêu 2 giây. Nhiều số mới là ước tính | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-06-number-rationale\|QA-06]] | Đã trả lời, cập nhật lại sau khi đo |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/04-pending-questions/01-open-questions|Câu hỏi của PLAN-M2-48]]
