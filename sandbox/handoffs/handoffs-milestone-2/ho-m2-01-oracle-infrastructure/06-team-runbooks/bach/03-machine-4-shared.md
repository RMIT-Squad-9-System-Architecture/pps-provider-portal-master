---
id: HO-M2-01-06-BACH-03
tags: [handoffs, milestone-2, deployment, kafka, edge-proxy, runbook, pps]
aliases: [Máy 4 runbook, shared-m4-gateway runbook]
created: 2026-12-15
updated: 2026-12-27
---
# 🌐 Dựng phần chung Máy 4 `shared-m4-gateway` (Luong Chi Bach)

> [!abstract] TL;DR
> Máy 4 dùng chung với CP: Edge Proxy 443, Gateway PP và CP, Eureka mỗi team 2 peer, một Kafka cho cả squad (`SASL_SSL` 9093), Redis rate limit của CP. Đổi gì phải báo kênh squad trước 30 phút (R6). Owner W6 chuyển từ Tran Dinh Hai sang Luong Chi Bach ngày 2026-12-15.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index|bach/]] · ← [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database|02 Máy 6]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca|04 CA]]

## 1. Máy

> [!warning] Máy 4 cũ chết ngày 2026-12-16
> Anh Ngọc cấp máy mới cùng tên `shared-m4-gateway`; phần PP dựng lại cùng ngày (S3). Các container CP trên máy cũ mất theo máy, CP deploy lại theo gói [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/07-handoff-cp-lam/00-index|07-handoff-cp-lam]].

| Mục | Giá trị |
|---|---|
| Tài khoản | Anh Ngọc cấp lại 2026-12-16 |
| Cấu hình | ARM (Oracle A1), RAM 10 GB |
| Hệ điều hành | Oracle Linux 9.8 aarch64; Docker 29.10.2, Compose v5.8.1 |
| User | `bachluong`, `hai`, `minh` (sudo); `deploy` (CI, nhóm `docker`) |
| IP | Tailscale: `tailscale ip -4 shared-m4-gateway`; public: env pool, alias `m4` trong `.local/ssh_config` |
| Thư mục | `/opt/pps/m4-shared`: Kafka, Edge, `tls/` (dựng tay); `/home/deploy/pps`: Eureka, Gateway, Caddy `api-pp` (CI `pps-deploy`, `machines/m4`) |

## 2. Các bước

| # | Bước | Ghi chú | Trạng thái |
|---|---|---|---|
| 1 | Cài Docker và Compose, user `deploy`, tường lửa | firewalld: `tailscale0` trusted, mở `https`; `PRESERVE_HOSTINFO=2` giữ tên máy; `ip_nonlocal_bind` | ✅ 2026-12-16 |
| 2 | Ký chứng chỉ Máy 4 ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/04-internal-ca\|04 CA]]) | SAN: `shared-m4-gateway`, `kafka.roomscanner.me`, IP Tailscale máy mới | ✅ 2026-12-16 |
| 3 | Kafka 1 broker (KRaft), listener `SASL_SSL` 9093 trên IP Tailscale, SCRAM-SHA-512 | [[technical-documents/external-systems/01-pp-kafka-message-catalog\|Catalog Kafka]], D06 | ✅ 2026-12-16 |
| 4 | User SCRAM: `pp` dùng chung 7 service PP, 6 user CP; ACL theo topic | Env pool STT 27. ACL chưa bật: làm cùng user PMS ở S5 | 🟡 |
| 5 | Eureka PP 2 peer, cổng `8771`, `8772` (env pool STT 15) | CI deploy | ✅ 2026-12-16 |
| 6 | Gateway PP | CI deploy, sau Caddy `api-pp` | ✅ 2026-12-16 |
| 7 | Edge Proxy: nginx `stream`, chia theo SNI, chuyển nguyên luồng TLS | `api-pp` → Caddy PP `127.0.0.1:8443` (PROXY protocol); `api-cp` → Caddy CP `127.0.0.1:9443` (không PROXY header, CP giữ chứng chỉ) | ✅ 2026-12-16 |
| 8 | Redis rate limit cho Gateway CP | Phần CP (Lam) | ⏳ |
| 9 | Mở 443 ở security list và tường lửa trong máy | 443 mở từ Internet; 9093 và cổng khác chỉ qua Tailscale | ✅ 2026-12-16 |
| 10 | Bàn giao CP: bootstrap, user Kafka CP, `ca.crt` | Gói [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/07-handoff-cp-lam/00-index\|07-handoff-cp-lam]], gửi riêng | 🟡 chờ gửi |
| 11 | Kiểm | `check-kafka.sh m1` gửi, nhận OK; Eureka 2 peer healthy; `api-pp` có chứng chỉ Let's Encrypt, `/actuator/health` 200; env pool STT 15, 27 đã điền | ✅ 2026-12-16 |

## 3. Quy tắc phần chung

- Đổi Kafka, Edge Proxy: báo kênh squad trước ít nhất 30 phút, không restart khi team kia demo hoặc phỏng vấn (R6, Final Plan §3).
- Mỗi team tự restart Gateway và Eureka của mình, tự xem log container của mình.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan §3 Máy 4 dùng chung]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge (D07)]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|PP Kafka message catalog]]
