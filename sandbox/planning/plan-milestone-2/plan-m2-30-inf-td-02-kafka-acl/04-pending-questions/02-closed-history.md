---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 📜 PLAN-M2-30 - Lịch sử đã chốt

> [!abstract] TL;DR
> 3 câu đã chốt.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/01-open-questions|Câu hỏi mở]]

| Mã | Câu hỏi | Kết quả | Nguồn |
|---|---|---|---|
| PQ-3004 | Năm khối nợ đi chung một đợt hay từng khối | Chung một tên nhánh, merge trong một buổi; mỗi repo một PR | Luong Chi Bach yêu cầu 2026-12-30 |
| PQ-3001 | Ai tạo tài khoản Kafka riêng cho từng service (TD-M2-I1-07) | **Phương án A:** Luong Chi Bach làm cả tài khoản riêng lẫn phân quyền trong đợt này. TD-M2-I1-07 chuyển từ Tran Nhat Minh sang Luong Chi Bach; TD-M2-I1-02, 09, 10 vẫn của Tran Nhat Minh. Contract `00-conventions.md` §3, K75 và D06 §8 bắt buộc mỗi service một tài khoản nên C bị loại. Kiểm 30/12: GitHub, env pool và broker đều chưa có tài khoản `pp-*`. Giải thích: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-service-accounts\|QA-02]] | Luong Chi Bach chốt 2026-12-30 |
| PQ-3002 | Hạn của cả đợt khi merge một buổi | I03-TD, I05-TD, I06-TD và INF-TD-02 cùng dời sang **02/01 23:59** | Luong Chi Bach chốt 2026-12-30 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design]]
