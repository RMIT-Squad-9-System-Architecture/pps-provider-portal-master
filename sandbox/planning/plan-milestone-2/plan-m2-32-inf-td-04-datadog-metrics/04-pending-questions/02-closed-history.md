---
id: PLAN-M2-32
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-31
updated: 2027-01-02
---
# 🗃️ PLAN-M2-32 - Lịch sử đã chốt

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/04-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/04-pending-questions/01-open-questions|Câu hỏi mở]]

| Mã | Câu hỏi | Kết quả | Nguồn |
|---|---|---|---|
| PQ-3201 | Đo hộp thư chờ gửi bằng cách nào? | **Agent Máy 6 đọc thẳng database** bằng tài khoản chỉ đọc `pp_readonly`. Không sửa code 6 service | Luong Chi Bach 2026-12-31 |
| PQ-3202 | Lấy p95, p99 cho report ở đâu? | **Chạy 1.000 lần tìm trên laptop**, trước và sau cache, cùng dữ liệu. Report ghi rõ là số đo trên laptop. Trước khi làm, Claude nhắc Luong Chi Bach mở quyền trình duyệt. **Đổi 2027-01-02:** không chạy 1.000 lần tìm nữa, lấy số trên dashboard Datadog. Số này phụ thuộc lượng khách thật, nên report ghi kèm số lần tìm | Luong Chi Bach 2026-12-31, đổi 2027-01-02 |
