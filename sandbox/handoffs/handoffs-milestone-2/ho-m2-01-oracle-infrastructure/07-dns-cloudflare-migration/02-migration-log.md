---
id: HO-M2-01-07-02
tags: [handoffs, milestone-2, dns, cloudflare, log, pps]
aliases: [DNS migration log, Nhật ký chuyển DNS]
created: 2026-12-18
updated: 2026-12-18
---
# 📝 Nhật ký chuyển DNS sang Cloudflare (2026-12-18)

> [!abstract] TL;DR
> Luong Chi Bach làm trên giao diện Cloudflare và Namecheap, Claude hướng dẫn và kiểm từng bước:
> - Cloudflare quét được **3 trong 8** bản ghi; thêm tay 5 bản ghi A, cả 7 bản ghi A để DNS only;
> - đổi nameserver ở Namecheap sang Cloudflare;
> - lúc ghi note: đang chờ nameserver lan ra Internet, web, API, PMS vẫn trả `200`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/00-index|Mục lục]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/01-overview|01 Tổng quan]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/03-risks-rollback-report|03 Rủi ro]]

## 1. Dòng thời gian

```mermaid
flowchart TB
    P["PQ-819 chốt cách A"] --> Z["Cloudflare: Add a domain<br/>gói Free"]
    Z --> B["Bot policies<br/>tất cả Allow"]
    B --> S["Quét DNS: 3 / 8 bản ghi"]
    S --> M["Thêm tay 5 bản ghi A<br/>7 A đều DNS only"]
    M --> N["Namecheap: Custom DNS<br/>2 nameserver Cloudflare"]
    N --> W["Chờ lan nameserver<br/>Cloudflare: Waiting"]
    W --> A["Zone Active"]
    style P fill:#1F618D,stroke:#154360,color:#ffffff
    style S fill:#fdedec,stroke:#c0392b,color:#1a1a1a
    style W fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style A fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 2. Từng bước

| # | Bước | Làm gì | Ghi chú |
|---|---|---|---|
| 1 | Thêm domain | Cloudflare → `Add a domain` → `roomscanner.me`, Import DNS records `Automatic`, gói **Free** | Tài khoản Cloudflare là tài khoản đang giữ bucket `pp-db-backups` (zone và R2 phải cùng tài khoản) |
| 2 | Bot policies | Để mọi nhóm bot `Allow (do not block)`; tắt "Share site and page insights" | Để server CP tải ảnh về không bị Cloudflare coi là bot rồi chặn |
| 3 | Rà bản ghi quét được | Cloudflare chỉ thấy `@`, `www` (đều để mặc định **Proxied**) và CAA | Quét tự động bỏ sót subdomain. Đổi `@`, `www` sang **DNS only** |
| 4 | Thêm bản ghi thiếu | `Add record` 5 bản ghi A: `app-pp`, `api-pp`, `api-cp`, `app-cp`, `pms`, IP chép từ Namecheap Advanced DNS, Proxy **tắt** | Lần đầu sót `api-pp`; Claude so ảnh chụp, phát hiện, thêm lại. Đối chiếu từng IP với Namecheap: khớp |
| 5 | Kiểm trước khi chuyển | Đủ 8 bản ghi (7 A, 1 CAA), cả 7 A `DNS only`, IP khớp Namecheap | Kiểm qua ảnh chụp màn hình |
| 6 | Đổi nameserver | Namecheap → Domain List → `Manage` → tab **Domain** → NAMESERVERS: `Namecheap BasicDNS` → **Custom DNS**, nhập `dahlia.ns.cloudflare.com`, `randall.ns.cloudflare.com`, lưu | Hai nameserver cũ `dns1/dns2.registrar-servers.com` tự bị thay. DNSSEC đã tắt từ S0b (SD-4) nên không phải tắt trước |
| 7 | Báo Cloudflare | `I updated my nameservers` → trang Overview: *Waiting for your registrar to propagate your new nameservers* | Cloudflare báo thường 1 đến 2 giờ, tối đa 24 giờ |
| 8 | Chờ Active | Cloudflare gửi email khi zone Active | Chưa xong lúc ghi note |

**Bỏ qua có chủ ý:** gợi ý "Only allow Cloudflare IP addresses at your origin" của Cloudflare. Bản ghi để DNS only nên người dùng vào thẳng VM; chặn IP ngoài Cloudflare sẽ làm sập web.

## 3. Kiểm

| Lúc | Kiểm | Kết quả |
|---|---|---|
| Sau bước 6 | Nameserver mà Google DNS, Cloudflare DNS thấy (DNS-over-HTTPS, vì mạng laptop chặn truy vấn DNS cổng 53 ra ngoài) | Vẫn `dns1/dns2.registrar-servers.com`: chưa lan tới, bình thường |
| Sau bước 6 | `app-pp` `/`, `api-pp` `/actuator/health`, `pms` `/api/v1/status` | Cả ba `200` |
| Khi Active | Nameserver ra `dahlia`, `randall`; 7 tên vẫn đúng IP; chứng chỉ Let's Encrypt còn hạn; CP mở thử `app-cp`, `api-cp` | ⬜ Chờ |

Lệnh kiểm nameserver dùng lại được:

```bash
curl -s "https://dns.google/resolve?name=roomscanner.me&type=NS"
```

## 4. Việc sau khi Active

- Claude cập nhật [[technical-documents/devops/02-domain-strategy|Domain Strategy]]: DNS ở Cloudflare Free, bỏ "Cloudflare" khỏi danh sách không dùng, thêm `img-pp`, `logo-pp`, ghi lịch sử.
- Đi tiếp PLAN-M2-07 S9-3 (tạo bucket) và S9-4 (gắn `img-pp`, `logo-pp`).
- Từ nay sửa bản ghi **chỉ ở Cloudflare**; tab Advanced DNS của Namecheap không còn tác dụng.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/11-guide-s9-r2-images#4. Bước 1: chuyển DNS sang Cloudflare (chỉ khi PQ-819 chọn A)|Guide S9 §4]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]] (S9-2)
