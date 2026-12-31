---
id: HO-M2-42
tags: [handoffs, milestone-2, qna, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 HO-M2-42 - QnA Log

> [!abstract] TL;DR
> Mỗi câu hỏi một dòng; câu dài thì thêm file `qa-NN-<slug>.md`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/00-index|Decision QnA]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-archive-room|QA-01]]

| Mã | Ngày | Người hỏi | Người trả lời | Câu hỏi | Trả lời ngắn | Chi tiết | Trạng thái |
|---|---|---|---|---|---|---|---|
| QA-01 | 2026-12-30 | Luong Chi Bach | Claude | PQ-4201 nghĩa là gì? | Catalogue báo Booking trước khi đóng phòng. Booking ngừng nhận đơn, đếm đơn thật rồi trả lời. Hết đơn thì Catalogue mới lưu trữ phòng | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-archive-room\|QA-01]] | Đã trả lời; PQ-4201 chốt cách D ngày 30/12 |
| QA-02 | 2026-12-30 | Luong Chi Bach | Claude | Đổi cách lưu trữ phòng có bị trừ điểm vì không khớp M1 không? | Rủi ro thấp. Report M1 trang 59 đã ghi phòng chỉ được lưu trữ *"after Booking confirms that no active booking remains"*. Code hiện nay chưa làm đúng câu này, nên sửa là để khớp M1. Topic, component, contract và ERD đều giữ nguyên (cách D ở QA-01). Đề M2 và danh sách Penalty không có mục trừ điểm vì đổi design; rubric Architecture chấm sơ đồ cuối cùng theo hệ thống thật | [[assignment-requirements/milestone-2/01-milestone-2-overview\|Đề bài và rubric M2]] | Đã trả lời |
| QA-03 | 2026-12-30 | Luong Chi Bach | Claude | Có cách nào không phải đổi spec không? | Có, cách D: dùng `status=ARCHIVED` đã có trong Kafka catalog làm câu hỏi và câu trả lời, và dùng `outbox_message` có sẵn để nhớ phòng đang chờ. Không đổi contract, không đổi ERD | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-01-archive-room\|QA-01 mục 4, 5, 8]] | Đã trả lời; PQ-4201 chốt cách D ngày 30/12 |
| QA-04 | 2026-12-30 | Claude | Luong Chi Bach | Yêu cầu không đổi contract và ERD có áp dụng cho cả đợt không? | Có. TD-I03-12, TD-I05-09, TD-I06-04, TD-I06-06, TD-I06-08 để lại trong sổ nợ | [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/04-pending-questions/02-closed-history\|PQ-4202]] | Đã chốt |
| QA-05 | 2026-12-30 | Luong Chi Bach | Claude | Cách D có lỗi gì trong design không? | Có 2 lỗi và 3 chỗ thiếu. Nặng nhất: Catalogue đọc lại phòng lúc gửi nên tin `ARCHIVED` không bao giờ đi ra. Cả 5 điểm sửa được, không đổi contract và ERD | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d\|QA-05]] | Đã đồng ý sửa 30/12; đã sửa design và rollout |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/04-pending-questions/01-open-questions|Câu hỏi mở của PLAN-M2-42]]
