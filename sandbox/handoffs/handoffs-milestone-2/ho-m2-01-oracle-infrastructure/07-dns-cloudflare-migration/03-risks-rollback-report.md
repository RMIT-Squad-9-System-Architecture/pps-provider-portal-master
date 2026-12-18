---
id: HO-M2-01-07-03
tags: [handoffs, milestone-2, dns, cloudflare, risk, report, pps]
aliases: [DNS migration risks, Quay lui DNS, Ý cho report DNS]
created: 2026-12-18
updated: 2026-12-18
---
# ⚖️ Rủi ro, quay lui và ý cho report

> [!abstract] TL;DR
> Rủi ro chính:
> - bật nhầm proxy (mây cam) làm hỏng Edge và chứng chỉ;
> - sót bản ghi khi chuyển;
> - sửa DNS ở nhầm nơi sau khi chuyển.
>
> Quay lui đơn giản: đổi nameserver Namecheap về BasicDNS, vì bản ghi cũ vẫn còn ở đó. Phần cuối gom các ý dùng cho report M2.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/00-index|Mục lục]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/02-migration-log|02 Nhật ký]]

## 1. Rủi ro và cách tránh

| Rủi ro | Hậu quả | Cách tránh đã dùng |
|---|---|---|
| Bản ghi để **Proxied** (mây cam) | Cloudflare giải mã TLS ở giữa: Edge Máy 4 không đọc được SNI, Caddy không lấy được chứng chỉ (TLS-ALPN-01, HTTP-01) | Cả 7 bản ghi A để DNS only; kiểm qua ảnh chụp trước khi đổi nameserver |
| Sót bản ghi khi quét | Tên bị sót mất DNS khi nameserver đổi | Đối chiếu đủ 8 bản ghi với Namecheap; phát hiện và thêm `api-pp` bị sót |
| Ảnh hưởng tên của CP (`app-cp`, `api-cp`) | CP mất truy cập | Giữ nguyên IP, báo kênh squad trước (R6), nhờ CP kiểm sau khi Active |
| Bot policies chặn client tự động | CP không tải được ảnh qua `img-pp`, `logo-pp` | Để mọi nhóm bot `Allow` |
| Sửa bản ghi ở Namecheap sau khi chuyển | Sửa không có tác dụng, dễ nhầm | Quy tắc mới ở §3 |
| DNSSEC bật khi đổi nameserver | Domain không phân giải được | DNSSEC đã tắt từ S0b (SD-4) |

## 2. Quay lui

Namecheap vẫn giữ 8 bản ghi cũ trong Advanced DNS, nên quay lui chỉ là đổi lại nameserver:

1. Namecheap → `Manage` `roomscanner.me` → tab **Domain** → NAMESERVERS: `Custom DNS` → **Namecheap BasicDNS** → lưu.
2. Chờ lan nameserver (tới 24 giờ). Trong thời gian này cả hai nơi đều trả cùng IP nên không gián đoạn.
3. Hậu quả: mất `img-pp`, `logo-pp`. Chỉ nên quay lui trước khi có ảnh thật mà CP đã lưu URL.

## 3. Quy tắc từ 2026-12-18

| Quy tắc | Lý do |
|---|---|
| Sửa bản ghi DNS **chỉ ở Cloudflare** | Namecheap chỉ còn là nơi đăng ký |
| Bản ghi trỏ VM luôn để **DNS only** | Giữ Edge SNI và chứng chỉ do Caddy tự lấy |
| Chỉ tên ảnh R2 (`img-pp`, `logo-pp`) đi qua Cloudflare | R2 custom domain cần thế, được cache |
| Gia hạn domain vẫn ở Namecheap (hạn 2027-12-13, auto-renew tắt) | Chuyển DNS không chuyển quyền sở hữu |
| Domain Strategy là nguồn tham chiếu duy nhất về tên | Một nơi cập nhật |

## 4. Ý cho report M2

- **Bối cảnh:** URL ảnh là một phần của contract với CP (CP giữ URL trong đơn), nên tính ổn định của URL là yêu cầu chất lượng, không chỉ là cấu hình.
- **Quyết định:** chuyển nơi giữ DNS, không chuyển nơi đăng ký; tách hai vai trò này giúp đổi DNS mà không động tới quyền sở hữu domain.
- **Trade-off:** đánh đổi một thay đổi hạ tầng dùng chung (zone có tên của CP) lấy URL ảnh ổn định và cache miễn phí; loại `r2.dev` vì giới hạn tốc độ và rủi ro hỏng URL đã lưu; loại proxy qua VM vì trái D19 và tốn tài nguyên VM.
- **Giảm rủi ro:** DNS only cho mọi bản ghi trỏ VM, đối chiếu từng bản ghi trước khi chuyển, báo squad trước, có đường quay lui.
- **Bài học:** quét DNS tự động của Cloudflare bỏ sót subdomain (3 trong 8); luôn đối chiếu tay với nơi giữ DNS cũ.

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/02-domain-strategy|Domain Strategy]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/02-closed-history|PQ-819]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/12-infra-gap-review|Rà soát infra 2026-12-18]]
