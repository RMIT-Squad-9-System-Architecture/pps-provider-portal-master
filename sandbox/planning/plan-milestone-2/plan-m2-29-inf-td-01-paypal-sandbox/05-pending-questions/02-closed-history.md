---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-28
updated: 2026-12-29
---
# ✅ PLAN-M2-29 - Lịch sử đã chốt

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/05-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/05-pending-questions/01-open-questions|Câu hỏi mở]]

| Mã      | Câu hỏi                                                                               | Chốt                                                                                                                                                                  | Ngày       | Người chốt     |
| ------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | -------------- |
| PQ-2903 | Phần thu tiền của khách squad khác làm ở đâu?                                         | Làm thật với PayPal Sandbox ngay trong plan này; S6-14, S6-16 chỉ nối tin Kafka                                                                                       | 2026-12-28 | Luong Chi Bach |
| PQ-2904 | Ai review và approve Booking#7?                                                       | Luong Chi Bach tự review, tự approve; Claude kiểm giúp                                                                                                                | 2026-12-28 | Luong Chi Bach |
| PQ-2905 | Dừng test giữa các lần merge hay merge hết rồi test?                                  | Merge hết, kể cả S6-17, rồi test một vòng; lỗi ghi thành defect                                                                                                       | 2026-12-28 | Luong Chi Bach |
| PQ-2902 | Màn Bookings có hiện khoản hoàn của khách squad khác và nút "đã hoàn bằng tay" không? | **Không làm**, vì spec không yêu cầu. PP-MONEY-M03 và contract PMS phần 4 chỉ đòi báo kết quả cho squad của khách; D12 §7 ghi đơn `OWNER_COLLECTED` không có nút tiền | 2026-12-29 | Luong Chi Bach |
| PQ-2901 | Địa chỉ web của Customer Portal Squad 10 là gì? | `https://roomscanner.itsb1n.id.vn`. S6-16 cần giá trị này: [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/06-rollout/01-config-and-secrets\|cấu hình của I07 PMS]]. Chưa đặt trên server | 2026-12-29 | Luong Chi Bach |
