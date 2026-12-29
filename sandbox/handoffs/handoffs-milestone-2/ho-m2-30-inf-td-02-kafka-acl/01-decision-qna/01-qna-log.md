---
id: HO-M2-30
tags: [handoffs, milestone-2, qna, infrastructure, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 HO-M2-30 - QnA Log

> [!abstract] TL;DR
> Mỗi câu hỏi một dòng; câu dài thì thêm file `qa-NN-<slug>.md`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/00-index|Decision QnA]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-kafka-overview|QA-01]]

| Mã | Ngày | Người hỏi | Người trả lời | Câu hỏi | Trả lời ngắn | Chi tiết | Trạng thái |
|---|---|---|---|---|---|---|---|
| QA-01 | 2026-12-30 | Luong Chi Bach | Claude | Vụ Kafka này là thế nào? | Kafka chỉ kiểm mật khẩu, chưa kiểm quyền, nên ai đăng nhập được cũng dùng được mọi topic. Cần tài khoản riêng và danh sách quyền | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-kafka-overview\|QA-01]] | Đã trả lời |
| QA-02 | 2026-12-30 | Luong Chi Bach | Claude | PQ-3001 là gì, có phương án nào? | Ai tạo tài khoản riêng cho từng service: A Luong Chi Bach làm cả hai nửa, B mỗi người một nửa, C chưa tạo. Contract và D06 bắt buộc tài khoản riêng nên C bị loại. **Đã chốt A** ngày 30/12 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-service-accounts\|QA-02]] | Đã chốt A |
| QA-03 | 2026-12-30 | Luong Chi Bach | Claude | PQ-3003 là gì? | PP khóa Kafka dùng chung nên phải biết 6 tài khoản CP cần quyền gì. Bảng nháp đã dò từ code và Kafka thật; Lam xác nhận bằng form trong PLAN-M2-30 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-cp-permission-list\|QA-03]] | Đã trả lời, PQ-3003 chờ Lam |
