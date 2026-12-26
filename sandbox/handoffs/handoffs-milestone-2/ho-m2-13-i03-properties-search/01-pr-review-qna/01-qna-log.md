---
id: HO-M2-13
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I03
created: 2026-12-26
updated: 2026-12-26
---
# 💬 HO-M2-13 - PR Review QnA Log

> [!abstract] TL;DR
> Mỗi câu hỏi một dòng ở đây và một file riêng `qa-NN-<slug>.md`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/02-summary|Tóm tắt review]]

| Mã | Ngày | PR | Người hỏi | Người trả lời | Câu hỏi | Trả lời ngắn | Chi tiết | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| QA-01 | 2026-12-26 | [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) | Luong Chi Bach | Claude | RC-02 của #304: năm chỗ nào trong note ghi khác thiết kế? | Năm chỗ trong note I03, I05, I06; code đã đúng, chỉ sửa tài liệu. D05 và D10 của M1 nói ngược nhau về lúc một nước lỗi. | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-01-outdated-notes\|QA-01]] | ✅ Đã trả lời |
| QA-02 | 2026-12-26 | [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) | Luong Chi Bach | Claude | RC-03 của #304: mã INVALID_REQUEST ngoài contract là sao? | Cách xử lý đúng D06, nhưng contract chưa có mã này. Cần báo CP. | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-02-invalid-request-code\|QA-02]] | ✅ Đã trả lời |
| QA-03 | 2026-12-26 | [pps-deploy#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) | Luong Chi Bach | Claude | RC-01 của pps-deploy#26: pg_trgm trên Máy 6 là chuyện gì? | Search không đủ quyền tự bật `pg_trgm`; đoạn bật phải nằm trong script Máy 6 của repo, không chỉ trong runbook. | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-03-pg-trgm-machine-6\|QA-03]] | ✅ Đã trả lời |
| QA-04 | 2026-12-26 | [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) | Luong Chi Bach | Claude | RC-02 của Catalogue#4: các việc chạy nền dùng chung một luồng là sao? | Năm việc chạy nền chung một luồng nên việc này chậm thì việc kia chờ. Không mất dữ liệu, chỉ trễ. Đặt 3 luồng trong cấu hình. | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-04-one-scheduler-thread\|QA-04]] | ✅ Đã trả lời |
| QA-05 | 2026-12-26 | [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) | Luong Chi Bach | Claude | RC-03 của Catalogue#4: correlationId ngẫu nhiên có sai không? | Không thấy sai specs: mã tạo một lần và giữ nguyên khi gửi lại, tra theo phòng đã có aggregateId. Đã đăng I03-RC08, chỉ nhờ làm rõ Kafka catalog. | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-05-correlation-id\|QA-05]] | ✅ Đã trả lời |
| QA-06 | 2026-12-26 | [pps-search-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5) | Luong Chi Bach | Claude | RC-01 của Search#5: vì sao một gói giảm giá hỏng làm mất cả danh sách phòng? | Search cất gói giảm giá mà không kiểm, lúc đọc ra mới vỡ và báo nhầm là CP gửi sai. Kiểm lúc nhận, và khi đọc hỏng thì chỉ bỏ phần giảm giá. | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-06-one-bad-discount-breaks-search\|QA-06]] | ✅ Đã trả lời |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
