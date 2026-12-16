---
tags: [plan-m2-07, rollout, s3, handoff, cp]
---
# Bàn giao cho CP (Lam): Kafka chung và Edge Proxy Máy 4

S3-7 của [[05-plan-status-tracking|PLAN-M2-07 Rollout]]. Lam đồng ý ngày 2026-12-15 cho PP gỡ Kafka tạm, Caddy tạm và dựng lại (PQ-816). PP dựng xong Kafka chung ngày 2026-12-16.

File này chỉ có **tên**. Giá trị nằm trong `goi-cho-lam.local/` cạnh file này: thư mục đó bị git bỏ qua (mẫu `*.local`), không commit, không đẩy lên GitHub. Gửi riêng cho Lam (tin nhắn riêng, không qua nhóm chat, repo, PR, issue), gửi xong thì xóa thư mục đó.

## Gửi gì

| # | Mục | File trong `goi-cho-lam.local/` | Bí mật? |
|---|---|---|---|
| 1 | Địa chỉ Kafka: IP Tailscale Máy 4, cổng `9093`, `SASL_SSL`, `SCRAM-SHA-512` | `kafka-cp.env` | Không |
| 2 | 6 user Kafka CP: `cp-identity-service`, `cp-search-service`, `cp-notification-service`, `cp-premium-service`, `cp-review-service`, `cp-order-service` | `kafka-cp.env` | Không |
| 3 | Mật khẩu 6 user trên, mỗi user một mật khẩu riêng | `kafka-cp.env` | **Có** |
| 4 | Chứng chỉ CA nội bộ PP, để client CP tin chứng chỉ Kafka (truststore PEM) | `ca.crt` | Không |
| 5 | Hướng dẫn ngắn cho Lam | `README.txt` | Không |

Không gửi: `ca.key`, mật khẩu user `pp`, mật khẩu Eureka PP, khóa TLS Máy 4.

## Lam cần làm phía CP

1. Client Kafka CP: `bootstrap.servers=<IP Tailscale Máy 4>:9093`, `security.protocol=SASL_SSL`, `sasl.mechanism=SCRAM-SHA-512`, truststore là `ca.crt` (kiểu PEM). Chứng chỉ có SAN là IP Tailscale Máy 4 và `kafka.roomscanner.me`.
2. Máy CP chạy service phải vào được tailnet của squad để tới cổng 9093.
3. Kafka chưa bật ACL: user nào cũng đọc, ghi được mọi topic. Topic CP đặt tiền tố `cp.` để không trùng PP (`pp.`).
4. `api-cp.roomscanner.me`: Edge Proxy (cổng 443) chuyển nguyên luồng TLS theo tên miền tới `127.0.0.1:9443` trên Máy 4, không kèm PROXY protocol. Caddy CP nghe `127.0.0.1:9443` và tự lấy chứng chỉ (TLS-ALPN qua 443). Caddy tạm cũ `cp-edge-tmp-caddy-1` và `cp-kafka-tmp-kafka-1` đã **dừng, chưa xóa**; Lam tự xóa khi không cần.
5. Cần thêm user Kafka: báo PP, PP thêm vào `pps-deploy` và chạy `create-users.sh`, không phải dựng lại broker.

## Trạng thái

| Mục | Trạng thái |
|---|---|
| Soạn gói `goi-cho-lam.local/` | ✅ 2026-12-16 |
| Gửi riêng cho Lam | ⏳ người dùng |
| Lam xác nhận CP nối được Kafka | ⏳ |
| Xóa `goi-cho-lam.local/` sau khi gửi | ⏳ người dùng |
