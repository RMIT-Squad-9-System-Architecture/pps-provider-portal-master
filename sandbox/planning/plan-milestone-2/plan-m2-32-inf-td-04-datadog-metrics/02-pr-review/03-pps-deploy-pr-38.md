---
id: PLAN-M2-32
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: Done
created: 2027-01-02
updated: 2027-01-02
---
# 📝 INF-TD-04 - Comment pps-deploy#38

> [!abstract] TL;DR
> Cả 5 comment đã sửa. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/02-summary|Tóm tắt review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/04-pps-search-service-pr-11|pps-search-service-pr-11]]

| Mục | Nội dung |
|---|---|
| PR | [pps-deploy#38](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/38), commit `8ff71df` |
| Trọng tâm | Đủ ba số đo, quyền chỉ xem, không lộ IP, bật từng máy |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| TD04-RC-02 | `dashboard-pps-main.json:175` | K1 | 🟡 | Không biểu đồ nào cho thấy số yêu cầu Search, trong khi bước 1 của note Kiểm trên main cần thấy tăng đúng 5 yêu cầu | Thêm số yêu cầu theo loại và kết quả | Chưa đăng | Đã sửa ở `8ff71df` |
| TD04-RC-03 | `dashboard-pps-main.json:175` | K1 | 🟡 | p95 và p99 trộn cả yêu cầu bị từ chối hay lỗi. Yêu cầu bị từ chối rất nhanh nên kéo số xuống, số đưa vào report sẽ sai | Chỉ tính yêu cầu trả lời thành công (`outcome:ok`) | Chưa đăng | Đã sửa ở `8ff71df` |
| TD04-RC-04 | `machines/m1/compose.yaml:179`, `machines/m2/compose.yaml:177` | K10 | ⚪ | Biến bật gửi số đo ghi cứng `true`, nên muốn tắt gấp phải mở PR. Note rollback lại viết là chỉ cần tắt biến | Cho phép đổi bằng `.env` của máy, mặc định vẫn bật | Chưa đăng | Đã sửa ở `8ff71df` |
| TD04-RC-05 | `conf.d/postgres.d/conf.yaml.m6` | K1 | ⚪ | Agent gửi thêm số đo `postgresql.running` cho mỗi database, trong khi Design chỉ cho gửi 3 số đo | Chỉ cho số đo `pps.outbox.` đi ra, như file của Kafka | Chưa đăng | Đã sửa ở `8ff71df` |
| TD04-RC-06 | dòng hướng dẫn đầu hai file `conf.yaml.m4`, `conf.yaml.m6` | K4 | ⚪ | Làm theo hướng dẫn bằng cách gõ thẳng mật khẩu thì mật khẩu nằm lại trong lịch sử lệnh của server | Hướng dẫn nạp mật khẩu từ file quyền 600 trên máy | Chưa đăng | Đã sửa ở `8ff71df` |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/01-design|Design của PLAN-M2-32]]
