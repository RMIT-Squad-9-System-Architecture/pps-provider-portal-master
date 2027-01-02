---
id: PLAN-M2-32
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-31
updated: 2027-01-02
---
# 🔧 PLAN-M2-32 - Cấu hình và mật khẩu

> [!abstract] TL;DR
> Không tạo mật khẩu mới. `pp-monitor` và `pp_readonly` đều đã có trong env pool.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/02-deploy|Deploy]]

## 1. Hai PR

| PR | Sửa gì |
|---|---|
| `pps-search-service` | Thêm `micrometer-registry-statsd`; đo thời gian trong `CpRequestListener.answer()`, nhãn là loại yêu cầu và kết quả |
| `pps-deploy` | Cấu hình agent cho Máy 4 và 6, cổng 8125 cho Máy 1 và 2, biến gửi số đo của Search, 3 biểu đồ trong `dashboard-pps-main.json` |

> [!warning] Chỉ gửi đúng số đo của mình
> Thư viện này mặc định gửi **mọi** số đo của Java, dễ vượt mức của gói Datadog. Search phải lọc, chỉ cho số đo tên bắt đầu bằng `pps.search` đi ra.

## 2. Từng agent cần gì

| Máy | Cấu hình thêm | Mật khẩu |
|---|---|---|
| 1, 2 | `DD_DOGSTATSD_NON_LOCAL_TRAFFIC=true`; mở `8125/udp` trên IP Tailscale. Mặc định trong compose là `127.0.0.1`, để máy khác không bị mở cổng theo | Không |
| 4 | `conf.d/kafka_consumer.d/conf.yaml`: chỉ đọc các group của service PP có trong `access.txt`, không đọc group của CP | `pp-monitor` |
| 6 | `conf.d/postgres.d/conf.yaml`: 12 database, chỉ chạy câu đo hộp thư (`only_custom_queries`) | `pp_readonly` |

- File trong repo không chứa mật khẩu, chỉ có chỗ trống. Mật khẩu điền trên máy, file để `chmod 600`.
- Cả hai kết nối dùng TLS và kiểm chứng chỉ, nên agent cần thêm file CA nội bộ `ca.crt` (chỉ đọc).

## 3. Câu đo hộp thư

```sql
-- 10 database: Account 3, Catalogue 3, Booking 2, Rating 1, Event 1
SELECT COALESCE(EXTRACT(EPOCH FROM now() - min(created_at)), 0) FROM outbox_message WHERE status = 'PENDING';
-- 2 database của Search
SELECT COALESCE(EXTRACT(EPOCH FROM now() - min(created_at)), 0) FROM index_outbox;
```

Hộp thư trống thì kết quả là 0 giây. Câu này không đọc nội dung tin. PMS Integration chưa có hộp thư, thêm khi I07 xong.

## 4. Vì sao chọn các con số

| Con số | Vì sao | Căn cứ |
|---|---|---|
| Đo hộp thư và Kafka 15 giây một lần | Mặc định của agent; đủ nhanh để thấy mức 45 giây mà Search coi là dữ liệu cũ | 🟡 Mặc định, chưa đo tải |
| Nâng RAM agent khi vượt 290 MiB | Khoảng 90% của mức 320 MiB. Ngày 31/12 Máy 1 dùng 242, Máy 6 dùng 220 | ✅ Đo 31/12, ngưỡng 90% là chọn |
| 1.000 lần tìm để lấy p99 | p99 khi đó dựa trên 10 lần chậm nhất; 100 lần thì chỉ dựa vào 1 | 🟡 Chọn theo cách tính |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/01-design|Design]] · [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]]
