---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 📜 PLAN-M2-30 - Lịch sử đã chốt

> [!abstract] TL;DR
> 4 câu đã chốt.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/01-open-questions|Câu hỏi mở]]

| Mã | Câu hỏi | Kết quả | Nguồn |
|---|---|---|---|
| PQ-3004 | Năm khối nợ đi chung một đợt hay từng khối | Chung một tên nhánh, merge trong một buổi; mỗi repo một PR. *Ghi chú 30/12:* phân quyền Kafka tách thành PR thứ 8 ở `pps-deploy`, vì 7 PR đã xong trước và PR này cần CP duyệt | Luong Chi Bach yêu cầu 2026-12-30 |
| PQ-3001 | Ai tạo tài khoản Kafka riêng cho từng service (TD-M2-I1-07) | **Phương án A:** Luong Chi Bach làm cả tài khoản riêng lẫn phân quyền trong đợt này. TD-M2-I1-07 chuyển từ Tran Nhat Minh sang Luong Chi Bach; TD-M2-I1-02, 09, 10 vẫn của Tran Nhat Minh. Contract `00-conventions.md` §3, K75 và D06 §8 bắt buộc mỗi service một tài khoản nên C bị loại. Kiểm 30/12: GitHub, env pool và broker đều chưa có tài khoản `pp-*`. Giải thích: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-service-accounts\|QA-02]] | Luong Chi Bach chốt 2026-12-30 |
| PQ-3002 | Hạn của cả đợt khi merge một buổi | I03-TD, I05-TD, I06-TD và INF-TD-02 cùng dời sang **02/01 23:59** | Luong Chi Bach chốt 2026-12-30 |
| PQ-3003 | Bảng quyền 6 tài khoản CP đã đúng và đủ chưa, và CP chia 1 MiB mỗi giây thế nào | **Đã chốt, xác nhận lần cuối 31/12:** bảng quyền đúng; giữ group `cp-order-booking-outcomes`; không cấp `cp.order.confirmed`, `cp.order.cancelled`; đồng ý 6 mức tốc độ; khởi động lại Kafka sớm hơn khung 18:00 đến 23:00 ngày 02/01 cũng được, miễn báo Lam trước 30 phút và Lam trả lời. Xem [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/05-communicate/02-form\|form CP đã điền]]. Các việc cần làm trước S6: [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy#⏰ Nhắc trước khi làm với Kafka (PQ-3003)\|mục nhắc]] | Lam Dao Duc trả lời, Luong Chi Bach tạm chốt 2026-12-30 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design]]
