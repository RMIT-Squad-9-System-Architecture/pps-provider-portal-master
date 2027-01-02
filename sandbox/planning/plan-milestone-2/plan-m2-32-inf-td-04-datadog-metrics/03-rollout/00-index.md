---
id: PLAN-M2-32
tags: [moc, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-31
updated: 2027-01-02
---
# 🚢 PLAN-M2-32 - Rollout (Mục lục)

> [!abstract] TL;DR
> 2 PR, 6 bước, làm lần lượt từng máy. Chỉ khởi động lại Datadog agent và Search; không khởi động lại Kafka hay database.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/00-index|PLAN-M2-32]]

| # | Bước | Ở đâu | Ảnh hưởng tới người dùng |
|---|---|---|---|
| R1 | Viết 2 PR, thử trên laptop | Laptop | Không |
| R2 | Đo hộp thư chờ gửi | Máy 6 | Không, chỉ agent khởi động lại |
| R3 | Đo tin chờ đọc của Kafka | Máy 4 | Không, báo CP trước |
| R4 | Mở agent nhận số đo | Máy 1, rồi Máy 2 | Không |
| R5 | Merge Search | Máy 1, rồi Máy 2 | Không, luôn còn một bản Search chạy |
| R6 | Thêm 3 biểu đồ, kiểm, ghi số đo | Datadog | Không |

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/01-config-and-secrets\|Cấu hình và mật khẩu]] | Hai PR sửa gì, mật khẩu lấy ở đâu |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/02-deploy\|Deploy]] | Lệnh và kết quả phải thấy của R1 đến R6 |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/03-verify-on-main\|Kiểm trên main]] | Cách biết số đo đúng, bảng bằng chứng |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/04-rollback\|Rollback]] | Tắt từng số đo |

Làm xong một bước thì dừng, chờ Luong Chi Bach đồng ý rồi mới sang bước sau.
