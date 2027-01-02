---
id: PLAN-M2-32
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-31
updated: 2027-01-02
---
# 🔎 PLAN-M2-32 - Kiểm trên main

> [!abstract] TL;DR
> Có biểu đồ chưa đủ. Phải so với một con số lấy từ nguồn khác thì mới biết số đo đúng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/02-deploy|Deploy]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/04-rollback|Rollback]]

| # | Làm | Phải thấy | Kết quả | Bằng chứng |
|---|---|---|---|---|
| 1 | Tìm 5 lần trên web CP | Biểu đồ Search tăng đúng 5 yêu cầu, tính tổng hai máy | ✅ | 02/01: tìm 5 thành phố, agent nhận 5 gói số đo (Máy 1: 2, Máy 2: 3), biểu đồ hiện đúng 5. Tìm thêm 5 lần thì biểu đồ hiện 10 |
| 2 | Chạy câu đo hộp thư bằng pgAdmin ở `booking_vn`, so với Datadog | Hai số gần bằng nhau | ✅ | 02/01: đọc bằng `psql` trên Máy 6 thay cho pgAdmin. 35 tin đều `PUBLISHED`, không có tin chờ; Datadog hiện 0 |
| 3 | Xem tin chờ đọc lúc bình thường | Đủ các group PP đang chạy, số gần 0, không có group của CP | ✅ | 02/01: 10 group của PP, số chờ 0 hoặc 1 mỗi partition (1 là dấu kết thúc transaction), không có group của CP |
| 4 | Đọc nhãn của 3 số đo | Không có mã phòng, mã booking, email | ✅ | 02/01: Search có `request`, `outcome`; Kafka có group, topic, partition; hộp thư có `db` |
| 5 | ~~Xem lại sau 24 giờ~~ | Bỏ theo quyết định của Luong Chi Bach 02/01 | Bỏ | - |

Không dừng service trên server để thử số tin chờ. Phần đó thử trên laptop ở R1.

## Số đo cho report

Không chạy 1.000 lần tìm nữa (PQ-3202 đổi 02/01). Lấy số trên dashboard, ghi kèm số lần tìm. Không đạt mục tiêu cũng ghi đúng.

| Lần đo | p95 | p99 | Số lần tìm | Mục tiêu 99% trong 2 giây |
|---|---|---|---|---|
| Trước khi có cache, 02/01 | khoảng 17 ms | khoảng 17 ms | 2 | Quá ít lần tìm để kết luận |
| Sau khi có cache | - | - | - | ⬜ |

Số này tính từ lúc Search nhận tin tới lúc gửi câu trả lời. Thời gian chờ trong Kafka không nằm trong đó, xem ở biểu đồ tin chờ đọc.
