---
id: HO-M2-01-06-BACH-03
tags: [handoffs, milestone-2, deployment, kafka, edge-proxy, runbook, pps]
aliases: [Máy 4 runbook, shared-m4-gateway runbook]
created: 2026-12-15
updated: 2026-12-15
---
# 🌐 Dựng phần chung Máy 4 `shared-m4-gateway` (Luong Chi Bach)

> [!abstract] TL;DR
> Máy 4 dùng chung với CP: Edge Proxy 443, Gateway PP và CP, Eureka mỗi team 2 peer, một Kafka cho cả squad (`SASL_SSL` 9093), Redis rate limit của CP. Đổi gì phải báo kênh squad trước 30 phút (R6). Owner W6 chuyển từ Tran Dinh Hai sang Luong Chi Bach ngày 2026-12-15.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index|bach/]] · ← [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database|02 Máy 6]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca|04 CA]]

## 1. Máy

| Mục | Giá trị |
|---|---|
| Tài khoản | Ngọc A |
| Cấu hình | 2 OCPU ARM, 12 GB |
| Hệ điều hành | **TBD** (T6) |
| User | `bach`; `hai` ⏳; `minh` ⏳ |
| IP | Tailscale: `tailscale status`; public: hỏi Tran Dinh Hai hoặc anh Ngọc |

## 2. Các bước

| # | Bước | Ghi chú | Trạng thái |
|---|---|---|---|
| 1 | Xem hệ điều hành, cài Docker và Compose, cấp sudo `hai` nếu cần | Ubuntu: `apt`, `ufw`/iptables | ⏳ |
| 2 | Ký chứng chỉ Máy 4 ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca\|04 CA]]): SAN có IP Tailscale Máy 4, thêm `DNS:kafka.roomscanner.me` và IP public nếu có client nối Kafka từ ngoài | | ⏳ |
| 3 | Kafka 1 broker (KRaft), listener `SASL_SSL` 9093, SCRAM-SHA-512 | [[technical-documents/external-systems/01-pp-kafka-message-catalog\|Catalog Kafka]], D06 | ⏳ |
| 4 | User SCRAM cho 7 service PP (và CP khi CP gửi danh sách), mật khẩu ngẫu nhiên, ACL theo topic | Env pool STT 27 | ⏳ |
| 5 | Eureka PP 2 peer, cổng `8761`, `8762` (env pool STT 15) | Eureka CP: **TBD** (T3) | ⏳ |
| 6 | Gateway PP | CI hay tay: **TBD** (T1) | ⏳ |
| 7 | Edge Proxy: nginx `stream`, chia theo SNI, `api-pp` → Gateway PP, `api-cp` → Gateway CP, chuyển nguyên luồng TLS (CP giữ chứng chỉ `api-cp`) | IP người dùng: **TBD** (T4); có thể phải đổi `TRUSTED_PROXY_CIDRS` | ⏳ |
| 8 | Redis rate limit cho Gateway CP | Phần CP, **TBD** (T3) | ⏳ |
| 9 | Mở 443, 9093 ở security list tài khoản A (nhờ anh Ngọc nếu không có Console) và tường lửa trong máy | Cổng khác chỉ qua Tailscale | ⏳ |
| 10 | Báo CP người giữ phần chung Máy 4 là Luong Chi Bach | Final Plan §3 đang ghi Tran Dinh Hai | ⏳ trước họp 16/12 |
| 11 | Kiểm: từ `pp-m1-services` nối Kafka bằng `SASL_SSL`, gọi Eureka; từ ngoài `openssl s_client -connect <IP public Máy 4>:443 -servername api-pp.roomscanner.me`; điền env pool STT 27, 29 | | ⏳ |

## 3. Quy tắc phần chung

- Đổi Kafka, Edge Proxy: báo kênh squad trước ít nhất 30 phút, không restart khi team kia demo hoặc phỏng vấn (R6, Final Plan §3).
- Mỗi team tự restart Gateway và Eureka của mình, tự xem log container của mình.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan §3 Máy 4 dùng chung]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge (D07)]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|PP Kafka message catalog]]
