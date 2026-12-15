---
id: PLAN-M2-07-04-08
tags: [planning, milestone-2, deployment, guide, dns, domain, tls, namecheap, pps]
aliases: [Guide S0b Domain DNS, Domain Strategy M2, Rollout S0b]
created: 2026-12-15
updated: 2026-12-15
---
# 🌐 Guide S0b - Domain strategy và DNS `roomscanner.me`

> [!abstract] TL;DR
> Bản tham chiếu (danh sách tên, đường đi, quy tắc, lịch sử): [[technical-documents/devops/02-domain-strategy|Domain strategy (DevOps)]].
> Một domain `roomscanner.me` (Namecheap, Luong Chi Bach giữ, hạn 13/12/2027), một môi trường. Giữ **Namecheap BasicDNS** (miễn phí), chỉ dùng bản ghi `A`; chứng chỉ HTTPS do Caddy tự lấy từ Let's Encrypt trên từng máy (PQ-809), không cần Cloudflare hay bản ghi TXT. Làm sớm (chỉ cần IP, đã có) để DNS kịp lan trước S3 → S5. **PP**: làm hết từ A tới Z theo §3. **CP**: Luong Chi Bach thêm 2 bản ghi giúp CP, rồi bàn giao thông tin để CP tự lo chứng chỉ (§4).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/02-guide-s0-prepare|02 S0]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design|01 CI/CD (S1)]]

## 1. Domain strategy

| Tên | Trỏ tới (IP public) | Team | Ai lấy chứng chỉ, cách | Cần cổng | Dùng ở bước |
|---|---|---|---|---|---|
| `app-pp.roomscanner.me` | Máy 3 PP | PP | Caddy Máy 3, HTTP-01 | 80, 443 Máy 3 (✅ đã mở) | S4 |
| `api-pp.roomscanner.me` | Máy 4 | PP | Caddy PP trên Máy 4, TLS-ALPN-01 qua Edge Proxy | 443 Máy 4 | S3 |
| `pms.roomscanner.me` | Máy 5 | Chung (PP giữ) | Caddy Máy 5, TLS-ALPN-01 | 443 Máy 5 | S5 |
| `roomscanner.me`, `www` | Máy 3 PP | PP | Caddy Máy 3 chuyển hướng sang `app-pp` | 80, 443 Máy 3 | S4 |
| `api-cp.roomscanner.me` | Máy 4 | CP | CP tự lấy (Edge Proxy chuyển nguyên luồng TLS) | 443 Máy 4 | CP |
| `app-cp.roomscanner.me` | Máy 3 CP | CP | CP tự lấy | 80 hoặc 443 Máy 3 CP | CP |
| `kafka.roomscanner.me` | - | - | **Chưa tạo**: client Kafka đều trong tailnet, nối bằng IP `100.x`. Tạo khi có client ngoài tailnet | - | - |

Quy tắc:

- Chỉ bản ghi `A` trỏ IP public; TTL **5 phút** trong lúc dựng, đổi **Automatic** khi xong S6.
- Không dùng URL Redirect, PremiumDNS hay hosting của Namecheap (không cần, có thể tốn tiền; AGENTS §3f.5).
- Bản ghi `CAA` chỉ cho Let's Encrypt cấp chứng chỉ cho domain này.
- Đổi IP máy nào thì sửa bản ghi đó trước, rồi báo team dùng tên đó.
- `roomscanner.me` và `www` trỏ Máy 3 rồi chuyển hướng sang `app-pp`: người dùng chốt 2026-12-15 (phương án B, bỏ trang GitHub Pages cũ).

## 2. Thứ tự phụ thuộc

```mermaid
flowchart LR
    IP["IP public<br/>(env pool, .local)"] --> R["§3 Bản ghi PP<br/>+ api-cp"]
    CPIP["CP gửi IP Máy 3 CP"] --> R2["§4.1 Bản ghi app-cp"]
    R --> V["§3 bước 6<br/>Kiểm DNS lan"]
    R2 --> H["§4.2 Bàn giao CP"]
    V --> S3["S3 Caddy api-pp<br/>(cần 443 Máy 4)"]
    V --> S4["S4 Caddy app-pp"]
    V --> S5["S5 Caddy pms<br/>(cần 443 Máy 5)"]
    style R fill:#1F618D,stroke:#154360,color:#ffffff
    style H fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style S4 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

DNS không phụ thuộc SSH hay code, nên làm ngay. Chứng chỉ chỉ được cấp khi Caddy trên máy đó chạy (S3, S4, S5) **và** cổng đã mở; trước đó trình duyệt báo không kết nối được là bình thường.

## 3. PP: từng bước trên Namecheap

Mở sẵn trong Git Bash ở gốc repo master: `source .local/hosts.env && echo $PP_M3_IP $SHARED_M4_IP $SHARED_M5_IP` để có 3 IP cần dán (không dán vào chat).

### Bước 1. Vào trang quản lý DNS

1. Đăng nhập Namecheap → menu trái **Domain List** → dòng `roomscanner.me` bấm **MANAGE**.
2. Tab **Domain**: mục **NAMESERVERS** phải là **Namecheap BasicDNS** (như hiện tại). Không đổi.
3. Bấm tab **Advanced DNS** (biểu tượng máy chủ, bên phải tab Sharing & Transfer).

**Kiểm:** thấy mục **HOST RECORDS** và nút **ADD NEW RECORD**.

### Bước 2. Xóa bản ghi GitHub Pages cũ

Kiểm 2026-12-15: domain không có bản ghi mặc định của Namecheap mà đang trỏ về **GitHub Pages** của repo cá nhân `lbibi1805-dot.github.io` (nhiều khả năng do bước "Connect to GitHub Pages" khi nhận domain qua GitHub Student Pack). Người dùng chọn **phương án B** (2026-12-15): bỏ trang GitHub Pages, `roomscanner.me` và `www` chuyển sang app PP.

Xóa 5 dòng sau (rê chuột vào dòng → biểu tượng **thùng rác** cuối dòng → xác nhận):

| Type | Host | Value |
|---|---|---|
| A Record (4 dòng) | `@` | 4 IP của GitHub Pages, dạng `185.199.1xx.153` (đúng 4 dòng như ảnh) |
| CNAME Record | `www` | `roomscanner.me.` |

Bốn IP trên là IP công khai của GitHub Pages, không phải IP máy của squad. CNAME `www` phải xóa trước thì mới thêm được bản ghi A `www` ở bước 3 (một tên không thể vừa CNAME vừa A).

Dọn phía GitHub (khuyến nghị, tránh GitHub báo lỗi tên miền): repo `lbibi1805-dot.github.io` → **Settings** → **Pages** → mục **Custom domain** bấm **Remove**. Trang vẫn xem được ở `https://lbibi1805-dot.github.io`.

**Kiểm:** **HOST RECORDS** trống. Từ lúc này tới khi Caddy Máy 3 chạy (S4), mở `roomscanner.me` sẽ không vào được: bình thường.

### Bước 3. Thêm bản ghi A của PP và `api-cp`

Với mỗi dòng dưới: bấm **ADD NEW RECORD** → ô **Type** chọn **A Record** → ô **Host** gõ tên → ô **Value** dán IP → ô **TTL** chọn **5 min** → bấm **dấu tích xanh** ở cuối dòng để lưu (chưa bấm tích là chưa lưu).

| Type | Host | Value | TTL |
|---|---|---|---|
| A Record | `app-pp` | `$PP_M3_IP` | 5 min |
| A Record | `api-pp` | `$SHARED_M4_IP` | 5 min |
| A Record | `pms` | `$SHARED_M5_IP` | 5 min |
| A Record | `@` | `$PP_M3_IP` | 5 min |
| A Record | `www` | `$PP_M3_IP` | 5 min |
| A Record | `api-cp` | `$SHARED_M4_IP` | 5 min |
| A Record | `app-cp` | `$CP_M3_IP` | 5 min |

**Kiểm:** 6 dòng hiện trong **HOST RECORDS** (dòng `app-cp` thêm sau khi CP gửi IP), không dòng nào còn ở trạng thái đang sửa; góc trên có thông báo đã lưu.

### Bước 4. Bản ghi CAA

**ADD NEW RECORD** → **Type** chọn **CAA Record** → **Host** `@` → **Flag** `0` → **Tag** `issue` → **Value** `letsencrypt.org` → TTL **5 min** → dấu tích xanh. Nếu giao diện chỉ có một ô **Value**, gõ `0 issue "letsencrypt.org"`.

**Kiểm:** dòng `CAA Record | @ | 0 issue "letsencrypt.org"` hiện trong danh sách.

### Bước 5. Mục còn lại trên tab Advanced DNS

- **MAIL SETTINGS**: để **No Email Service** (squad không dùng email theo domain; tránh bản ghi MX thừa).
- **DNSSEC**, **DYNAMIC DNS**: để tắt.
- Tab **Domain**: **AUTO-RENEW** để tắt (hạn tới 13/12/2027, qua hết thời gian chấm); **WithheldforPrivacy** giữ bật.

### Bước 6. Kiểm DNS đã lan

Sau 5 đến 30 phút, ở gốc repo master:

```bash
source .local/hosts.env
for n in app-pp api-pp pms api-cp app-cp www @; do d=$([ $n = @ ] && echo roomscanner.me || echo $n.roomscanner.me); printf "%-24s " $d; nslookup $d dns.google 2>/dev/null | awk '/^Name/{f=1} f&&/Address/{print $NF}' | tr "\n" " "; echo; done
curl -s "https://dns.google/resolve?name=roomscanner.me&type=CAA"      # nslookup Windows không tra được CAA
curl -s "https://dns.google/resolve?name=roomscanner.me&type=MX"       # phải không có "Answer" (đã tắt email)
```

**Kiểm:** `app-pp`, `www` ra `$PP_M3_IP`; `api-pp`, `api-cp` ra `$SHARED_M4_IP`; `pms` ra `$SHARED_M5_IP` (so bằng mắt với `echo $PP_M3_IP ...`); có dòng `issue "letsencrypt.org"`. Lệnh hỏi thẳng DNS Google (`dns.google`); `nslookup` không kèm `dns.google` sẽ hỏi DNS của mạng đang dùng, có thể **còn nhớ bản cũ** tới hết TTL cũ (30 phút). CAA phải có `issue "letsencrypt.org"`.

### Bước 7. Đồng bộ env pool

Env pool: `PP_FE_ORIGIN` = `https://app-pp.roomscanner.me`, `PP_API_BASE_URL` = `https://api-pp.roomscanner.me` (Tran Dinh Hai đã điền, chỉ đối chiếu). Đổi trạng thái SD-1 → SD-5 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]].

## 4. CP: thêm giúp rồi bàn giao

### 4.1. Bản ghi `app-cp`

Xin CP (anh Ngọc hoặc Lam) **IP public Máy 3 CP**. Nhận xong làm như §3 bước 3 với `Host` = `app-cp`, `Value` = IP đó. `api-cp` đã thêm ở §3 bước 3 (trỏ Máy 4). Kiểm bằng `nslookup app-cp.roomscanner.me`.

Không chia quyền quản lý domain cho CP (tab **Sharing & Transfer** để nguyên): chỉ 2 bản ghi, CP cần đổi gì thì nhắn Luong Chi Bach.

### 4.2. Gửi CP (kênh squad)

Mẫu tin, sửa chỗ trong ngoặc:

> DNS `roomscanner.me` đã có: `app-cp` → Máy 3 CP, `api-cp` → Máy 4 (Edge Proxy). Phía CP cần:
> 1. **`app-cp`**: chạy web server có HTTPS trên Máy 3 CP, tự lấy chứng chỉ Let's Encrypt (HTTP-01 qua cổng 80 hoặc TLS-ALPN-01 qua 443; Caddy làm tự động). Mở 80/443 ở security list tài khoản Ngọc A.
> 2. **`api-cp`**: Edge Proxy trên Máy 4 chuyển **nguyên luồng TLS** theo tên `api-cp` tới **Caddy CP ở cổng `:9443`** trên Máy 4 (đã thống nhất với Lam, PQ-816). CP tự giữ chứng chỉ `api-cp` ở đầu nhận (Caddy hoặc Gateway CP); lấy bằng **TLS-ALPN-01** (Máy 4 không mở cổng 80). Muốn biết IP người dùng thì nói PP bật PROXY protocol cho đường `api-cp`.
> 3. Cần bản ghi TXT `_acme-challenge` (DNS-01) hay đổi IP: nhắn (Luong Chi Bach), không tự sửa domain.
> 4. Domain có CAA chỉ cho Let's Encrypt; dùng CA khác thì báo trước.

**Kiểm:** CP xác nhận đã nhận; giờ chuyển Caddy CP sang `:9443` hẹn ở tracker S3-0.

## 5. Sau khi xong S6

Đổi TTL các bản ghi về **Automatic** (Advanced DNS → bấm biểu tượng bút ở từng dòng → TTL **Automatic** → dấu tích xanh).

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/02-domain-strategy|Domain strategy (DevOps)]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan (tên miền, Edge Proxy)]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#5. Việc còn chờ|HO-M2-01 W5]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/04-guide-s3-m4-shared|Guide S3 Máy 4 (Edge Proxy)]]
