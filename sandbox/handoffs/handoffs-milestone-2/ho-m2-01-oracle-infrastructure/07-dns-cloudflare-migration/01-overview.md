---
id: HO-M2-01-07-01
tags: [handoffs, milestone-2, dns, cloudflare, r2, pps]
aliases: [DNS migration overview, Vì sao chuyển DNS sang Cloudflare]
created: 2026-12-18
updated: 2026-12-18
---
# 🧭 Tổng quan: vì sao chuyển DNS sang Cloudflare

> [!abstract] TL;DR
> Kho ảnh Cloudflare R2 chỉ gắn được tên miền riêng (`img-pp`, `logo-pp`) khi **Cloudflare giữ DNS** của `roomscanner.me`. Ngày 2026-12-18 squad chọn cách A (PQ-819):
> - chỉ chuyển nơi giữ DNS sang Cloudflare gói Free;
> - domain vẫn đăng ký ở Namecheap;
> - mọi bản ghi cũ để **DNS only**, nên đường đi của web, API, PMS và các tên của CP không đổi.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/00-index|Mục lục]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/02-migration-log|02 Nhật ký]]

## 1. Bốn khái niệm cần nắm

| Khái niệm | Hiểu đơn giản | Ở `roomscanner.me` |
|---|---|---|
| **Nơi đăng ký** (registrar) | Nơi mua và gia hạn domain, giống giấy chủ quyền | Namecheap, không đổi |
| **Nơi giữ DNS** (DNS host) | Danh bạ "tên nào trỏ tới máy nào" | Trước: Namecheap BasicDNS. Sau: Cloudflare |
| **Nameserver** | Dòng ở nơi đăng ký chỉ ra "danh bạ nằm ở đâu" | Đổi từ `dns1/dns2.registrar-servers.com` sang `dahlia/randall.ns.cloudflare.com` |
| **DNS only và Proxied** | DNS only (mây xám): Cloudflare chỉ trả lời IP, người dùng vào thẳng máy. Proxied (mây cam): request đi xuyên Cloudflare | 7 bản ghi cũ: DNS only. 2 tên ảnh mới: đi qua Cloudflare (do R2 tạo) |

## 2. Vì sao phải chuyển

```mermaid
flowchart TB
    N["Cần URL ảnh ổn định<br/>CP lưu URL trong đơn (D19 §10)"] --> Q{"R2 gắn custom domain<br/>cần zone ở Cloudflare"}
    Q -->|"DNS đang ở Namecheap"| X["Không gắn được"]
    X --> D["PQ-819: chọn cách"]
    style N fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style X fill:#fdedec,stroke:#c0392b,color:#1a1a1a
    style D fill:#1F618D,stroke:#154360,color:#ffffff
```

- Theo D19, Account và Catalogue ghi ảnh vào R2; trình duyệt và Customer Portal đọc ảnh thẳng từ R2 qua URL công khai.
- Contract CP cho phép CP **giữ URL ảnh trong đơn đã lưu**, nên URL phải dùng được lâu dài, không được đổi về sau.
- Cloudflare chỉ cho gắn tên miền riêng vào bucket khi zone nằm cùng tài khoản Cloudflare. Gắn kiểu "partial" (chỉ CNAME, không chuyển nameserver) cần gói trả phí.

## 3. Ba cách đã cân nhắc (PQ-819)

| Cách | Làm gì | Được | Mất | Kết quả |
|---|---|---|---|---|
| **A** | Chuyển nameserver sang Cloudflare Free, bản ghi cũ để DNS only | URL ảnh ổn định, có cache, miễn phí | Đổi nơi giữ DNS của cả zone (có tên của CP), phải báo squad | ✅ **Chọn** (Luong Chi Bach, 2026-12-18) |
| B | Dùng URL `r2.dev` | Không đụng DNS | Bị giới hạn tốc độ, Cloudflare ghi chỉ dành cho dev; đổi sau này thì URL CP đã lưu bị hỏng | ❌ |
| C | Caddy Máy 3 làm proxy ảnh | Không đụng DNS | Ảnh đi qua VM, tốn RAM và băng thông, trái D19 | ❌ |

## 4. Trước và sau

```mermaid
flowchart LR
    subgraph T["Trước (2026-12-15 → 12-18)"]
        R1["Namecheap<br/>đăng ký + DNS"] --> A1["7 bản ghi A, 1 CAA"]
    end
    subgraph S["Sau (2026-12-18)"]
        R2["Namecheap<br/>chỉ đăng ký"] -->|"nameserver"| C2["Cloudflare Free<br/>giữ DNS"]
        C2 --> A2["7 A, 1 CAA<br/>DNS only"]
        C2 --> I2["img-pp, logo-pp<br/>→ bucket R2 (S9)"]
    end
    style T fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
    style S fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style C2 fill:#1F618D,stroke:#154360,color:#ffffff
```

| Tên | Trỏ tới | Trước | Sau |
|---|---|---|---|
| `@`, `www`, `app-pp` | Máy 3 PP | Namecheap | Cloudflare, DNS only |
| `api-pp`, `api-cp` | Máy 4 (Edge đọc SNI) | Namecheap | Cloudflare, DNS only |
| `pms` | Máy 5 | Namecheap | Cloudflare, DNS only |
| `app-cp` | Máy 3 CP | Namecheap | Cloudflare, DNS only |
| CAA `letsencrypt.org` | Chỉ Let's Encrypt cấp chứng chỉ | Namecheap | Cloudflare |
| `img-pp`, `logo-pp` | Bucket R2 | Chưa có | Thêm ở S9-4 |

IP thật không ghi ở đây (AGENTS §3f.6); xem env pool.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image flow]] (§6 đọc ảnh, §10 vòng đời object)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/11-guide-s9-r2-images#3. Quyết định trước khi làm (PQ-819)|Guide S9 §3]]
- [[technical-documents/devops/02-domain-strategy|Domain Strategy]]
