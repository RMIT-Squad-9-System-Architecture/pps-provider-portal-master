---
id: PLAN-M2-32
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Done
created: 2026-12-31
updated: 2027-01-02
---
# 🚢 PLAN-M2-32 - Deploy

> [!abstract] TL;DR
> Bật từng máy một. Thấy số thật trên Datadog rồi mới sang máy tiếp theo.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/01-config-and-secrets|Cấu hình]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/03-verify-on-main|Kiểm trên main]]

> [!important] Claude nhắc Luong Chi Bach mở quyền trình duyệt
> Nhắc **trước khi bắt đầu** phần đo trên laptop, R5 và R6. Luong Chi Bach mở Chrome, bật tiện ích Claude in Chrome, đăng nhập sẵn Datadog và web CP. Chưa có quyền thì dừng ở đó, không bỏ qua bước kiểm.

## Ai bấm phần nào trên Datadog

Luong Chi Bach giao ngày 02/01/2027: Claude bấm hộ trên Chrome của Luong Chi Bach.

| Việc | Ai làm |
|---|---|
| Đăng nhập Datadog, nhập mã xác thực | Luong Chi Bach |
| Tải bản dashboard cũ về để dành, rồi import bản mới | Claude |
| Bật tính p95, p99 trong Metrics Summary | Claude |
| Xem số đo, chụp ảnh bằng chứng, ghi vào plan | Claude |
| Tạo hoặc nhập API key, đổi gói trả tiền, thêm người dùng | Không cần trong task này. Nếu phát sinh thì Luong Chi Bach tự làm |

## R1. Viết code và thử trên laptop

- [x] PQ-3201, PQ-3202 [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/04-pending-questions/02-closed-history|đã chốt]] 31/12
- [x] Viết hai PR theo [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/01-config-and-secrets|Cấu hình]] mục 1. Commit 02/01 trên laptop, nhánh `feature/bach/inf-td-04-datadog`: Search `b243281`, `pps-deploy` `7f56d5a`, chưa push
- [x] Test của Search: một yêu cầu thành công, một bị từ chối, một lỗi database đều được đo; agent tắt thì Search vẫn trả lời
- [x] Test gửi UDP thật: Search chỉ gửi `pps.search.*`, dạng distribution để Datadog tính được p95, p99 của cả hai máy. 63 test không cần Docker đều đạt
- [x] Bộ test cần database và Kafka thật: đạt 79/79 trên CI, vì laptop chỉ còn khoảng 1 GB RAM và 4 GB ổ C (02/01)
- ~~Dừng một service đọc tin trên laptop~~ Bỏ theo quyết định của Luong Chi Bach 02/01
- [x] CI xanh, Luong Chi Bach merge PR `pps-deploy` ngày 02/01 (`df61bcb`). PR Search để tới R5

Merge PR `pps-deploy` chưa đổi gì trên agent, vì folder `/opt/pps/datadog` được cập nhật bằng tay ở R2 đến R4.

## R2. Máy 6: hộp thư chờ gửi

- [x] Lưu bản cấu hình cũ: `cp -a /opt/pps/datadog /opt/pps/datadog.bak-inf-td-04`
- [x] Chép cấu hình mới, điền mật khẩu `pp_readonly` từ env pool, `chmod 600`
- [x] Chạy `docker compose up -d --force-recreate` trong `/opt/pps/datadog`
- [x] Kiểm `docker exec datadog-agent agent check postgres`: 12 database đều có số, không có lỗi
- [x] `docker stats --no-stream datadog-agent`: quá 290 MiB thì nâng `mem_limit` lên 448 MiB

> [!success] Kết quả 02/01
> 12 database đều có số, tất cả là 0 giây, không có lỗi. Agent `healthy`, dùng 142 MiB nên giữ mức 320 MiB. Database không khởi động lại. Mật khẩu lấy từ `/opt/pps/m6/.env` ngay trên máy.

## R3. Máy 4: tin chờ đọc của Kafka

> [!danger] Kafka dùng chung với CP
> Không chạy lệnh nào trong container Kafka và không khởi động lại Kafka. Agent chỉ kết nối từ ngoài, như một client bình thường.

- [x] Nhắn CP: PP bật một tài khoản chỉ đọc để đếm tin chờ, không đụng topic của CP
- [x] Ghi lại RAM của Kafka: `docker stats --no-stream pps-m4-shared-kafka-1`
- [x] Làm như R2, dùng mật khẩu `pp-monitor`
- [x] Kiểm `docker exec datadog-agent agent check kafka_consumer`: thấy group `pp-...`, không thấy group của CP, không có lỗi quyền
- [x] Xem lại sau 15 phút: Kafka vẫn `healthy`, không tự khởi động lại, RAM không tăng dần. Có dấu hiệu lạ thì tắt ngay theo [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/04-rollback|Rollback]]

> [!success] Kết quả 02/01
> Luong Chi Bach đã nhắn CP trước khi làm. Agent đọc được 10 group của PP, không có group của CP, không có lỗi. Hai group chưa có số: `pp-event-responses` chờ bật S6-11, `pp-event-main` chưa có trong code.
>
> Group đọc tin của service PP luôn báo 1 tin chờ trên mỗi partition dù đã đọc hết, vì dấu kết thúc transaction của Kafka cũng được đếm. Biểu đồ lấy partition chờ nhiều nhất: 0 hoặc 1 nghĩa là không có tin chờ.

## R4. Máy 1, rồi Máy 2: mở agent nhận số đo

- [x] Làm như R2, không cần mật khẩu
- [x] `docker ps` thấy cổng `8125/udp` chỉ mở trên IP Tailscale, không mở trên IP public
- [x] Máy 1 ổn mới làm Máy 2

> [!success] Kết quả 02/01
> Làm trước Máy 4 để PR Search không phải chờ CP. Hai agent `healthy`, Máy 1 dùng 174 MiB, Máy 2 dùng 98 MiB. Cổng `8125/udp` chỉ mở trên IP Tailscale. Gửi thử một gói sai mẫu từ mạng Docker của Search: cả hai agent đều nhận được. Ba http check của Máy 1 vẫn đạt.

## R5. Merge Search

- [x] Luong Chi Bach merge PR Search; pipeline tự deploy Máy 1 rồi Máy 2
- [x] Hai bản Search đều `healthy`; tìm thử một lần trên web CP vẫn ra kết quả
- [x] Datadog có `pps.search` từ cả hai máy

> [!success] Kết quả 02/01
> Hai máy chạy `sha-621f1a7` (bản trước là `sha-5033b93`), `healthy`, không có lỗi trong log. Datadog nhận số đo `pps.search.request` từ cả `m1` và `m2`. Web CP vẫn ra kết quả ở Đà Nẵng và Bangkok.

## R6. Dashboard

- [x] Đã nhắc và Luong Chi Bach đã mở quyền trình duyệt
- ~~Đo 1.000 lần tìm trên laptop, trước khi có cache~~ Bỏ theo quyết định của Luong Chi Bach 02/01
- [x] Tải bản JSON đang có của dashboard `PPS Main - Overview` về để dành, vì import sẽ ghi đè
- [x] Import `dashboard-pps-main.json` bản mới vào dashboard `PPS Main - Overview`. Bản trên Datadog đã được sửa tay nên ghép 4 biểu đồ mới vào bản đó, rồi đưa lại repo ở [pps-deploy#39](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/39)
- [x] Bật tính p95, p99 cho số đo của Search trong Metrics Catalog (bật 02/01, số đo tính theo gói của Search tăng từ 5 lên 10)
- [x] Làm [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/03-rollout/03-verify-on-main|Kiểm trên main]]
- [x] Xóa folder `.bak-inf-td-04` trên Máy 1, 2, 4, 6 (xóa 02/01, bốn agent vẫn `healthy`)

R1 đến R6 phải xong **trước** khi deploy cache của [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/00-index|PLAN-M2-48]], để còn số "trước khi có cache" mà so.
