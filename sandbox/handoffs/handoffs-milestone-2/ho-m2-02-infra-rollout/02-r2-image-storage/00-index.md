---
id: HO-M2-02-02
tags: [handoffs, milestone-2, r2, cloudflare, storage, devops, pps]
aliases: [R2 Image Storage, Kho ảnh R2]
created: 2026-12-18
updated: 2026-12-18
---
# 🖼️ HO-M2-02 02 - Kho ảnh Cloudflare R2 cho PP

> [!abstract] TL;DR
> Ngày 2026-12-18 (PLAN-M2-07 S9-3 → S9-9), PP có kho ảnh thật trên Cloudflare R2: **4 bucket** (2 main, 2 local), **4 token** mỗi token chỉ chạm một bucket, **2 tên miền công khai** `img-pp`, `logo-pp`. Catalogue và Account trên Máy 1, 2 đã nhận biến R2 và chạy lại khỏe; `check-r2.sh` kiểm đầu cuối đều `OK`. Luong Chi Bach làm trên Cloudflare, Claude hướng dẫn, viết PR, ghi chép và kiểm.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/00-index|HO-M2-02]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/01-dns-cloudflare-migration/00-index|01 Chuyển DNS]]

## 1. Vì sao

- Thiết kế (D03, BE-U03) để ảnh phòng và logo provider trong object storage, không trong DB; FE và CP tải ảnh thẳng qua URL công khai không hết hạn (CP P1 cần cache được).
- Gắn tên miền riêng cho bucket R2 đòi hỏi zone DNS nằm ở Cloudflare cùng tài khoản: đó là lý do chuyển DNS ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-02-infra-rollout/01-dns-cloudflare-migration/00-index|01]] (PQ-819 cách A).

## 2. Kết quả

| Thành phần | Main (Máy 1, 2) | Local (máy dev) |
|---|---|---|
| Bucket ảnh phòng, Catalogue ghi | `pp-room-images` | `pp-room-images-local` |
| Bucket logo, Account ghi | `pp-provider-logos` | `pp-provider-logos-local` |
| URL công khai | `https://img-pp.roomscanner.me`, `https://logo-pp.roomscanner.me` (custom domain) | link `r2.dev` (giới hạn tốc độ) |
| Token (`Object Read & Write`, một bucket) | `pp-r2-catalogue-main`, `pp-r2-account-main` | `pp-r2-catalogue-local`, `pp-r2-account-local` |
| Giá trị | Env pool nhóm 6 (dòng 136 → 142), secret `ENV_M1`, `ENV_M2` | Env pool nhóm `10. Local dev` (dòng 160 → 165), `local/.env` |

Bucket cùng tài khoản Cloudflare giữ zone `roomscanner.me` và `pp-db-backups`, vùng APAC, không jurisdiction.

```mermaid
flowchart LR
    C["Catalogue<br/>Máy 1"] -->|"key catalogue"| B1["pp-room-images"]
    A["Account<br/>Máy 1, 2"] -->|"key account"| B2["pp-provider-logos"]
    B1 --> D1["img-pp.roomscanner.me"]
    B2 --> D2["logo-pp.roomscanner.me"]
    D1 --> U["FE PP, CP<br/>tải ảnh"]
    D2 --> U
    style B1 fill:#1F618D,stroke:#154360,color:#ffffff
    style B2 fill:#1F618D,stroke:#154360,color:#ffffff
```

## 3. Các bước đã làm

| Bước | Việc | Kết quả |
|---|---|---|
| S9-3 | Tạo 4 bucket | APAC, Standard |
| S9-4 | Custom domain cho 2 bucket main, `r2.dev` cho 2 bucket local | Cả 4 URL trả `404` khi bucket trống (đúng) |
| S9-5 | 4 API token theo bucket | Thử S3 ListObjects: `200` bucket mình, `403` bucket khác, cả 4 token |
| S9-6 | [pps-deploy#17](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/17) | Sửa lỗi cũ: Compose Máy 1 truyền `R2_ACCESS_KEY_ID` trong khi Catalogue đọc `R2_CATALOGUE_ACCESS_KEY_ID`, nên Catalogue chưa từng có key. Thêm biến cho Account, `local/`, script `check-r2.sh` |
| S9-7 | `build-env.sh m1`, `m2`, cập nhật `ENV_M1`, `ENV_M2`, deploy lại cùng tag | Catalogue `sha-7209e82` healthy 30 s; Account `sha-6a0504d` healthy Máy 1 35 s, Máy 2 40 s |
| S9-8 | `check-r2.sh m1d`, `m2d` | Ghi, đọc, mở qua URL công khai `200`, ghi sang bucket kia bị từ chối, xóa: mọi dòng `OK` |
| S9-9 | DevOps registry, Domain Strategy, note này | Xong 2026-12-18 |

## 4. Điểm cần biết

- **Account chưa dùng R2:** image Account hiện không đọc biến `R2_*`; Compose đã truyền sẵn cho tính năng upload logo. Khi code xong, không phải đổi hạ tầng.
- **Key đã qua chat:** cả 4 cặp key được dán vào phiên làm việc với Claude; người dùng chọn giữ, không xoay. Nếu cần xoay: Cloudflare → R2 → API Tokens → xóa token, tạo lại cùng cấu hình, cập nhật env pool, `.secrets/env-m*`, `ENV_M*`, deploy lại service, chạy `check-r2.sh`.
- **Hook chống lộ:** pre-commit của `pps-deploy` coi mọi giá trị trong `.secrets/env-*` là bí mật, kể cả tên bucket; vì vậy `env.example` để trống giá trị, lấy từ env pool.
- **`r2.dev` không dùng cho main:** bị giới hạn tốc độ, không có cache; chỉ cho dev.

## 5. Quay lui

| Muốn bỏ | Làm |
|---|---|
| Một tên miền ảnh | R2 → bucket → Settings → Custom Domains → gỡ. URL ảnh đã trả cho CP sẽ hỏng: giữ tên cũ khi chuyển |
| Một token | Xóa ở API Tokens; service mất quyền ghi ngay, ảnh cũ vẫn đọc được qua URL công khai |
| Biến mới trên máy | Revert PR #17 trong `pps-deploy`, đẩy lại `ENV_M*` từ `.secrets/env-m*.bak-20261218` trên laptop, deploy lại |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/11-guide-s9-r2-images|PLAN-M2-07 Guide S9]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]] (S9)
- [[technical-documents/devops/00-index|DevOps registry]] (`R2_*`)
- [[technical-documents/devops/02-domain-strategy|Domain Strategy]] (`img-pp`, `logo-pp`)
