---
id: TD-DEVOPS-02
tags: [technical-documents, devops, dns, domain, tls, pps]
aliases: [Domain Strategy, Chiến lược tên miền roomscanner.me]
created: 2026-12-15
updated: 2026-12-19
---
# 🌐 Domain strategy `roomscanner.me`

> [!abstract] Tóm tắt
> Một tên miền `roomscanner.me` cho môi trường duy nhất (main, PQ-122), đăng ký ở Namecheap, DNS ở **Cloudflare Free** từ 2026-12-18; tên của máy là bản ghi `A` trỏ IP public, để **DNS only** (không qua proxy Cloudflare). Ảnh PP đi qua 2 tên `img-pp`, `logo-pp` gắn vào bucket Cloudflare R2. Chứng chỉ HTTPS do Caddy trên từng máy tự lấy từ Let's Encrypt; `api-pp` và `api-cp` cùng vào Máy 4 qua **Edge Proxy chia theo tên miền, chuyển nguyên luồng TLS**. Tài liệu này là bản tham chiếu; các bước bấm nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/08-guide-s0b-domain-dns|PLAN-M2-07 Guide S0b]] (Namecheap, trước khi chuyển) và [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/11-guide-s9-r2-images|Guide S9]] (Cloudflare, R2).

**Điều hướng:** ⬆ [[technical-documents/devops/00-index|DevOps]] · ← Prev [[technical-documents/devops/01-local-environment|01 Local Environment]] · Next → [[technical-documents/devops/03-database-access|03 Database Access]]

## 1. Sở hữu và nơi quản lý

| Mục | Giá trị |
|---|---|
| Tên miền | `roomscanner.me` |
| Nhà đăng ký | Namecheap (gia hạn, nameserver) |
| DNS | **Cloudflare Free** từ 2026-12-18, nameserver `dahlia.ns.cloudflare.com`, `randall.ns.cloudflare.com`. Zone nằm trong cùng tài khoản Cloudflare với R2 (PQ-819 cách A). Sửa bản ghi **chỉ ở Cloudflare**; Advanced DNS của Namecheap không còn tác dụng |
| Người giữ | Luong Chi Bach (PP), mua 2026-12-12, hạn 2027-12-13, tắt auto-renew |
| Ai sửa bản ghi | Chỉ Luong Chi Bach; CP cần đổi gì thì nhắn, không chia quyền domain |
| Không dùng | PremiumDNS, URL Redirect, email theo domain, hosting Namecheap; proxy Cloudflare cho tên của máy (bản ghi máy để DNS only); DNSSEC |

## 2. Danh sách tên

IP thật không ghi ở đây (AGENTS §3f.6); xem env pool hoặc `.local/hosts.env`.

| Tên | Trỏ tới | Team | Phục vụ | Chứng chỉ | Trạng thái |
|---|---|---|---|---|---|
| `app-pp.roomscanner.me` | Máy 3 PP (`pp-m3-frontend`) | PP | Web frontend PP | Caddy Máy 3, HTTP-01 | ✅ Có bản ghi (2026-12-15) |
| `api-pp.roomscanner.me` | Máy 4 (`shared-m4-gateway`) | PP | API qua Gateway PP | Caddy PP sau Edge, TLS-ALPN-01 | ✅ Có bản ghi (2026-12-15) |
| `pms.roomscanner.me` | Máy 5 (`shared-m5-pms`) | Chung (PP giữ) | Shared PMS cho các squad | Caddy Máy 5, TLS-ALPN-01 | ✅ Có bản ghi (2026-12-15) |
| `roomscanner.me`, `www.roomscanner.me` | Máy 3 PP | PP | Chuyển hướng sang `app-pp` (Caddy Máy 3) | Caddy Máy 3 | ✅ Có bản ghi (2026-12-15) |
| `api-cp.roomscanner.me` | Máy 4 | CP | API qua Gateway CP | CP tự lấy (Caddy CP ở `:9443` sau Edge), TLS-ALPN-01 | ✅ PP đã thêm bản ghi (2026-12-15) |
| `app-cp.roomscanner.me` | Máy 3 CP (`cp-m3-frontend`) | CP | Web frontend CP | CP tự lấy | ✅ Có bản ghi (2026-12-15) |
| `img-pp.roomscanner.me` | Bucket R2 `pp-room-images` (custom domain) | PP | Ảnh phòng công khai (`R2_ROOM_IMAGES_PUBLIC_URL`) | Cloudflare tự cấp | ✅ Active (2026-12-18). Bản ghi do R2 tạo, đi qua Cloudflare; không sửa tay |
| `logo-pp.roomscanner.me` | Bucket R2 `pp-provider-logos` (custom domain) | PP | Logo provider công khai (`R2_PROVIDER_LOGOS_PUBLIC_URL`) | Cloudflare tự cấp | ✅ Active (2026-12-18), Minimum TLS 1.2. Như trên |
| `kafka.roomscanner.me` | - | - | Không tạo: client Kafka đều trong tailnet, nối bằng IP `100.x` | - | Tạo khi có client ngoài tailnet |

## 3. Đường đi của request

```mermaid
flowchart LR
    U["Người dùng"] -->|"app-pp, @, www"| M3["Máy 3 PP<br/>Caddy"]
    U -->|"api-pp, api-cp<br/>443"| E["Máy 4<br/>Edge Proxy (SNI)"]
    E -->|"api-pp"| CPP["Caddy PP"] --> GPP["Gateway PP"]
    E -->|"api-cp"| CCP["Caddy CP :9443"] --> GCP["Gateway CP"]
    U -->|"pms"| M5["Máy 5<br/>Caddy"] --> PMS["pms-1, pms-2"]
    U -->|"app-cp"| M3C["Máy 3 CP"]
    U -->|"img-pp, logo-pp"| R2["Cloudflare R2<br/>2 bucket PP"]
    style E fill:#1F618D,stroke:#154360,color:#ffffff
```

- Edge chỉ đọc tên miền (SNI) rồi chuyển nguyên luồng, không giải mã; mỗi team tự giữ chứng chỉ của mình (Final Plan K76, K77; PLAN-M2-07 PQ-816 cách B).
- Edge gửi IP người dùng cho Caddy PP bằng PROXY protocol (PQ-809); CP muốn nhận thì báo PP bật cho đường `api-cp`.
- Máy 4 không mở cổng 80 cho PP, nên chứng chỉ sau Edge lấy bằng TLS-ALPN-01.
- Ảnh không đi qua máy nào của PP: service ghi object vào R2 bằng key riêng, trình duyệt và CP tải thẳng qua `img-pp`, `logo-pp`.

## 4. Quy tắc

| Quy tắc | Lý do |
|---|---|
| Tên của máy: chỉ bản ghi `A`, trỏ IP public, **DNS only** | Người dùng vào thẳng VM, Caddy tự lấy chứng chỉ; Cloudflare chỉ giữ DNS. Không bật "chỉ cho IP Cloudflare vào máy": bản ghi không qua proxy nên sẽ chặn người dùng |
| `img-pp`, `logo-pp` do R2 tạo và quản lý | Gỡ hay đổi qua R2 (bucket → Settings → Custom Domains), không sửa ở trang DNS |
| TTL **5 phút** khi đang dựng, **Automatic** sau S6 | Sửa sai có hiệu lực nhanh lúc dựng; đỡ truy vấn khi ổn định |
| Bản ghi `CAA 0 issue "letsencrypt.org"` | Chỉ Let's Encrypt được cấp chứng chỉ cho máy. Caddy có thể dự phòng sang ZeroSSL; CAA chặn đường dự phòng này, chấp nhận được. Từ khi lên Cloudflare (2026-12-18), Cloudflare tự thêm CAA cho các CA nó dùng (để cấp chứng chỉ `img-pp`, `logo-pp`); `letsencrypt.org` vẫn còn |
| Đổi IP máy: sửa bản ghi trước, báo team dùng tên đó | Tránh trỏ nhầm máy |
| Không ghi IP vào repo, PR, issue | Repo public trước hạn nộp (AGENTS §3f.6) |
| Thêm tên mới: cập nhật bảng §2 và Guide S0b cùng đợt | Một nguồn tham chiếu |

## 5. Email

| Việc | Cách | Bản ghi DNS | Trạng thái |
|---|---|---|---|
| **Nhận** thư ở `@roomscanner.me` | Không dùng | MX (do MAIL SETTINGS tạo) | MAIL SETTINGS = **No Email Service** (2026-12-15). Cần hộp thư thì đổi sang Email Forwarding (miễn phí, chuyển về Gmail) |
| **Gửi** email cho người dùng (kích hoạt tài khoản PP-REG-S03, thông báo) | Nhà cung cấp gửi mail qua SMTP hoặc API, gọi từ Account Service (C4 context, Email Service [SMTP]) | **SPF** (TXT), **DKIM** (TXT hoặc CNAME), **DMARC** (TXT) theo hướng dẫn nhà cung cấp; thêm ở trang DNS của Cloudflare (từ 2026-12-18), DNS only | ✅ **Resend** (PQ-820), region Tokyo, domain Verified 2026-12-19. Bản ghi (DNS only): TXT `resend._domainkey` (DKIM), CNAME `send` → `send.forge.rmta.net` (SPF, bounce), CNAME `rsend` → `rsend-apne1.forge.rmta.net`, TXT `_dmarc` `v=DMARC1; p=none;`. Biến SMTP ở [[technical-documents/devops/00-index#📋 Deploy variable registry\|DevOps registry]] |

Địa chỉ gửi đề xuất: `no-reply@roomscanner.me`. Không gửi email bằng tên miền mà chưa có SPF, DKIM: thư dễ vào spam hoặc bị từ chối.

## 6. Lịch sử

| Ngày | Thay đổi | Ai |
|---|---|---|
| 2026-12-12 | Mua `roomscanner.me` (Namecheap, S3-18 #246), thay `roomscanner-s9.me`; bỏ `roomscanner-s9.tech` (PQ-106, PQ-122) | Luong Chi Bach |
| 2026-12-13 | Domain trỏ về GitHub Pages cá nhân `lbibi1805-dot.github.io` (nhiều khả năng do bước "Connect to GitHub Pages" của GitHub Student Pack) | Tài khoản Luong Chi Bach |
| 2026-12-15 | Chốt strategy ở bảng §2; bỏ GitHub Pages, `@` và `www` chuyển sang app PP (phương án B); tạo 7 bản ghi A và CAA, kiểm qua DNS Google đều đúng | Luong Chi Bach |
| 2026-12-18 | Chuyển DNS sang Cloudflare Free (PQ-819 cách A, để gắn tên miền riêng cho R2): 7 bản ghi A DNS only, CAA; nameserver Namecheap đổi sang Cloudflare, zone Active cùng ngày, web, API, PMS không gián đoạn. Thêm `img-pp`, `logo-pp` (custom domain R2). Chi tiết [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/01-dns-cloudflare-migration/00-index\|HO-M2-02 chuyển DNS]] | Luong Chi Bach |
| 2026-12-19 | Email gửi qua Resend: thêm 4 bản ghi DKIM, SPF (CNAME `send`, `rsend`), DMARC `p=none` | Luong Chi Bach |

## 7. Biến liên quan

`PP_FE_ORIGIN` = `https://app-pp.roomscanner.me`, `PP_API_BASE_URL` = `https://api-pp.roomscanner.me`, `R2_ROOM_IMAGES_PUBLIC_URL` = `https://img-pp.roomscanner.me`, `R2_PROVIDER_LOGOS_PUBLIC_URL` = `https://logo-pp.roomscanner.me` (registry ở [[technical-documents/devops/00-index#📋 Deploy variable registry|DevOps registry]]).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/08-guide-s0b-domain-dns|PLAN-M2-07 Guide S0b (bấm từng bước trên Namecheap)]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan hạ tầng M2 (Edge Proxy, tên miền)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/02-pending-questions/02-closed-history|PQ-809, PQ-816]]
