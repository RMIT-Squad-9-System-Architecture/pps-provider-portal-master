---
id: PLAN-M2-07-04-11
tags: [planning, milestone-2, deployment, r2, cloudflare, storage, guide, pps]
aliases: [Guide S9 kho ảnh R2, Rollout S9, R2 Images M2]
created: 2026-12-18
updated: 2026-12-18
---
# 🖼️ Guide S9 - Kho ảnh Cloudflare R2 (logo provider, ảnh phòng)

> [!abstract] TL;DR
> Dựng chỗ lưu ảnh cho Provider Portal:
> - Account ghi logo vào bucket `pp-provider-logos`, Catalogue ghi ảnh phòng vào `pp-room-images`;
> - trình duyệt và CP đọc ảnh qua `img-pp.roomscanner.me`, `logo-pp.roomscanner.me` (D19).
>
> Làm 8 bước, mỗi bước có phần **Kiểm**. Phải xong trước khi PR upload ảnh ([#173](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/173), [#187](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/187)) được merge.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/10-guide-db-viewer|10 DB viewer]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/12-infra-gap-review|12 Rà soát infra]]

## 📍 Tiến độ (cập nhật 2026-12-18)

| Bước | Việc | Ai | Trạng thái |
|---|---|---|---|
| 0 | Chốt PQ-819: URL ảnh theo cách A | Luong Chi Bach | ✅ 2026-12-18 |
| 1 | Chuyển DNS `roomscanner.me` sang Cloudflare | Luong Chi Bach | 🟡 Đã đổi nameserver, **chờ zone Active** |
| 2 | Tạo 4 bucket | Luong Chi Bach | ⬜ |
| 3 | Gắn URL công khai | Luong Chi Bach | ⬜ Cần zone Active |
| 4 | Tạo 4 API token | Luong Chi Bach | ⬜ |
| 5 | PR `pps-deploy` sửa biến R2 | Claude viết, Luong Chi Bach merge | ⬜ |
| 6 | Điền env pool, `.secrets`, secret, deploy lại | Luong Chi Bach | ⬜ Sau bước 4, 5 |
| 7 | Kiểm bằng `check-r2.sh` | Luong Chi Bach, Claude | ⬜ |
| 8 | Cập nhật tài liệu, báo squad | Claude, Luong Chi Bach | ⬜ |

> [!tip] ▶️ Việc tiếp theo
> - **Đang chờ:** Cloudflare báo `roomscanner.me` **Active** (email, hoặc trang Overview hết dòng "Waiting..."). Nhắn Claude để kiểm.
> - **Làm được ngay, không cần chờ:** Bước 2 (tạo bucket), Bước 4 (tạo token), Bước 5 (Claude mở PR).
> - Bước 3 phải chờ Active.

```mermaid
flowchart LR
    B1["1 DNS<br/>🟡 chờ Active"] --> B3["3 URL công khai"]
    B2["2 Bucket"] --> B3
    B2 --> B4["4 Token"]
    B4 --> B6["6 env, secret<br/>deploy lại"]
    B5["5 PR pps-deploy"] --> B6
    B3 --> B7["7 Kiểm"]
    B6 --> B7 --> B8["8 Tài liệu"]
    style B1 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style B7 fill:#1F618D,stroke:#154360,color:#ffffff
    style B8 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 1. Vì sao có S9 (hiện trạng rà 2026-12-18)

| Phần | Thực tế lúc rà | Xử lý ở |
|---|---|---|
| Backup `pp-db-backups` | ✅ Chạy từ S2-9 | Không đụng |
| Ảnh phòng (Catalogue, Máy 1) | `ENV_M1` có endpoint, tên bucket; **key trống**, chưa có URL công khai | Bước 2 → 7 |
| Tên biến key Catalogue | ❌ Compose Máy 1 truyền `R2_ACCESS_KEY_ID`, code đọc `R2_CATALOGUE_ACCESS_KEY_ID` | Bước 5 |
| Logo (Account, Máy 1 và 2) | Compose chưa có biến R2 nào | Bước 2 → 7 |
| Bucket `-dev` trong env pool | Thừa: không còn môi trường `dev` (PQ-122, PQ-811) | Bỏ, xóa dòng env pool |
| Code upload | Việc của dev (#173, #187) | Không thuộc S9 |

## 2. Sẽ có gì sau S9

```mermaid
flowchart LR
    W["Web App"] -->|"upload"| G["Gateway PP"]
    G --> A["Account"] -->|"token account"| BL[("pp-provider-logos")]
    G --> C["Catalogue"] -->|"token catalogue"| BR[("pp-room-images")]
    BL --> DL["logo-pp.roomscanner.me"]
    BR --> DR["img-pp.roomscanner.me"]
    DL & DR -->|"xem ảnh"| U["Trình duyệt, CP"]
    style BL fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style BR fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style DL fill:#1F618D,stroke:#154360,color:#ffffff
    style DR fill:#1F618D,stroke:#154360,color:#ffffff
```

| Bucket | Ai ghi | Token | URL công khai | Dùng ở |
|---|---|---|---|---|
| `pp-room-images` | Catalogue | `pp-r2-catalogue-main` | `https://img-pp.roomscanner.me` | Deploy (Máy 1) |
| `pp-provider-logos` | Account | `pp-r2-account-main` | `https://logo-pp.roomscanner.me` | Deploy (Máy 1, 2) |
| `pp-room-images-local` | Catalogue trên laptop | `pp-r2-catalogue-local` | `https://pub-<id>.r2.dev` | Compose local |
| `pp-provider-logos-local` | Account trên laptop | `pp-r2-account-local` | `https://pub-<id>.r2.dev` | Compose local |

> [!warning] Ba điều không làm
> - **Không** đặt lifecycle rule hay bucket lock cho 4 bucket ảnh: CP giữ URL ảnh trong đơn nên object đã dùng không bao giờ được xóa (D19 §10).
> - **Không** dùng chung một token cho hai bucket hay hai service (BE-U03).
> - **Không** bật public cho `pp-db-backups`.

Upload không đi qua Cloudflare: service tự `PutObject` bằng S3 API. Edge và Caddy không giới hạn dung lượng; giới hạn upload của Spring là việc của dev (§ Lỗi thường gặp).

## 3. Quyết định PQ-819 (✅ chốt cách A, 2026-12-18)

R2 chỉ gắn được tên miền riêng khi Cloudflare giữ DNS của `roomscanner.me`. Ba cách đã xét:

| Cách | Làm gì | Vì sao chọn hoặc loại |
|---|---|---|
| **A ✅** | Chuyển nơi giữ DNS sang Cloudflare Free, bản ghi cũ để DNS only | URL ảnh ổn định, có cache, miễn phí; đường đi web, API, CP không đổi |
| B | Dùng URL `r2.dev` | Bị giới hạn tốc độ, chỉ dành cho dev; đổi sau này làm hỏng URL CP đã lưu |
| C | Caddy Máy 3 làm proxy ảnh | Ảnh đi qua VM, trái D19 |

Giải thích đầy đủ và nhật ký chuyển DNS: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/00-index|HO-M2-01 07 Chuyển DNS sang Cloudflare]].

## Bước 1: chuyển DNS sang Cloudflare (🟡 chờ Active)

**Đã làm 2026-12-18:**
- [x] Báo kênh squad.
- [x] Cloudflare → `Add a domain` → `roomscanner.me` → gói Free; Bot policies để `Allow`.
- [x] Đủ 8 bản ghi (7 A, 1 CAA), cả 7 A **DNS only**. Cloudflare chỉ quét được 3, thêm tay 5.
- [x] Namecheap → tab **Domain** → NAMESERVERS → **Custom DNS**: `dahlia.ns.cloudflare.com`, `randall.ns.cloudflare.com`.
- [x] Cloudflare → `I updated my nameservers`.
- [ ] Zone **Active** (Cloudflare báo thường 1 đến 2 giờ, tối đa 24 giờ).

**Kiểm** (Claude chạy khi zone Active):

```bash
curl -s "https://dns.google/resolve?name=roomscanner.me&type=NS"     # ra dahlia, randall
for u in app-pp.roomscanner.me/ api-pp.roomscanner.me/actuator/health pms.roomscanner.me/api/v1/status; do
  curl -s -o /dev/null -w "%{http_code} $u\n" "https://$u"; done                    # cả ba 200
```

Rồi nhờ CP mở thử `app-cp`, `api-cp`.

**Từ giờ:** sửa bản ghi DNS **chỉ ở Cloudflare**. Tab Advanced DNS của Namecheap không còn tác dụng.

## Bước 2: tạo 4 bucket

1. Cloudflare → menu trái **R2 Object Storage** → **Overview**.
2. Bấm **Create bucket**.
3. Điền:
   - **Bucket name:** `pp-room-images`;
   - **Location:** `Automatic`. **Không** chọn "Specify jurisdiction": bucket có jurisdiction dùng endpoint khác, service sẽ không tìm thấy;
   - **Default storage class:** `Standard`.
4. Bấm **Create bucket**.
5. Quay lại Overview, lặp lại với `pp-provider-logos`, `pp-room-images-local`, `pp-provider-logos-local`.

**Kiểm:** Overview có 5 bucket: 4 bucket mới và `pp-db-backups`.

## Bước 3: gắn URL công khai (cần zone Active)

**3a. Hai bucket deploy, gắn tên miền riêng:**
1. Mở bucket `pp-room-images` → tab **Settings**.
2. Mục **Custom Domains** → **Add**.
3. Gõ `img-pp.roomscanner.me` → **Continue** → xem bản ghi Cloudflare sẽ tạo → **Connect Domain**.
4. Chờ trạng thái từ `Initializing` thành `Active` (vài phút). Kẹt lâu thì menu `...` → **Retry connection**.
5. Lặp lại với bucket `pp-provider-logos` và tên `logo-pp.roomscanner.me`.
6. **Không** bật **Public Development URL** cho 2 bucket này.

**3b. Hai bucket local, dùng link `r2.dev`:**
1. Mở bucket `pp-room-images-local` → **Settings**.
2. Mục **Public Development URL** → **Enable** → gõ `allow` → **Allow**.
3. Dòng **Public URL Access** phải hiện `Allowed`. Chép URL `https://pub-<id>.r2.dev` vào env pool.
4. Lặp lại với `pp-provider-logos-local`.

**Kiểm:** 2 custom domain ở `Active`. Mở thẳng tên miền gốc bị lỗi là bình thường (R2 không liệt kê bucket); đọc ảnh thật kiểm ở Bước 7.

## Bước 4: tạo 4 API token

1. **R2 Object Storage** → **Overview** → khung **Account Details** → **Manage** cạnh **API Tokens**.
2. Bấm **Create Account API token** (token gắn với tài khoản, không mất khi người tạo rời team).
3. Điền:
   - **Token name:** theo bảng dưới;
   - **Permissions:** `Object Read & Write`. Không chọn Admin, vì Admin tạo, xóa được bucket;
   - **Specify bucket(s):** `Apply to specific buckets only` → chọn **đúng một** bucket;
   - **TTL:** `Forever`;
   - **Client IP Address Filtering:** để trống.
4. Bấm **Create Account API token**.
5. Màn kết quả hiện **Access Key ID** và **Secret Access Key**. **Secret chỉ hiện một lần:** dán ngay vào env pool, không dán vào chat hay file khác.
6. Lặp lại cho đủ 4 token.

| Token name | Bucket | Biến nhận giá trị |
|---|---|---|
| `pp-r2-catalogue-main` | `pp-room-images` | `R2_CATALOGUE_ACCESS_KEY_ID`, `R2_CATALOGUE_SECRET_ACCESS_KEY` |
| `pp-r2-account-main` | `pp-provider-logos` | `R2_ACCOUNT_ACCESS_KEY_ID`, `R2_ACCOUNT_SECRET_ACCESS_KEY` |
| `pp-r2-catalogue-local` | `pp-room-images-local` | Như dòng 1, nhưng trong `local/.env` của dev |
| `pp-r2-account-local` | `pp-provider-logos-local` | Như dòng 2, nhưng trong `local/.env` của dev |

Endpoint không cần tạo mới: dùng `R2_ENDPOINT` đã có trong env pool (dạng `https://<account-id>.r2.cloudflarestorage.com`).

**Kiểm:** danh sách API Tokens có 4 token mới, token backup cũ vẫn còn.

## Bước 5: PR `pps-deploy` (Claude viết, người dùng merge)

| File | Sửa |
|---|---|
| `machines/m1/compose.yaml` | Catalogue: đổi sang `R2_CATALOGUE_*`, thêm `R2_ROOM_IMAGES_PUBLIC_URL`. Account: thêm `R2_ENDPOINT`, `R2_PROVIDER_LOGOS_BUCKET`, `R2_ACCOUNT_*`, `R2_PROVIDER_LOGOS_PUBLIC_URL` |
| `machines/m2/compose.yaml` | Account: như Máy 1 |
| `machines/m1/env.example`, `m2/env.example` | Tên biến mới, bỏ tên cũ |
| `local/.env.example`, `local/docker-compose.yml` | Biến logo cho Account, bucket `-local` |
| `scripts/check-r2.sh` (mới) | Kiểm ở Bước 7 |
| `README.md` | Dòng `check-r2.sh` |

**Kiểm:** CI của PR xanh; người dùng merge.

## Bước 6: env pool, `.secrets`, secret, deploy lại (sau Bước 4 và 5)

1. **Env pool:** điền dòng R2 của 4 bucket (tên bucket, key, URL công khai), trạng thái `Đã điền`. Dòng `-dev` ghi "Bỏ, PQ-122".
2. **`.secrets` trên laptop** (`codebase/pps-deploy/.secrets/`):

   | File | Biến cần có giá trị |
   |---|---|
   | `env-m1` | `R2_ENDPOINT`, `R2_ROOM_IMAGES_BUCKET` (đã có), `R2_CATALOGUE_ACCESS_KEY_ID`, `R2_CATALOGUE_SECRET_ACCESS_KEY`, `R2_ROOM_IMAGES_PUBLIC_URL`, `R2_PROVIDER_LOGOS_BUCKET`, `R2_ACCOUNT_ACCESS_KEY_ID`, `R2_ACCOUNT_SECRET_ACCESS_KEY`, `R2_PROVIDER_LOGOS_PUBLIC_URL`. Xóa 2 dòng cũ `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` |
   | `env-m2` | `R2_ENDPOINT`, `R2_PROVIDER_LOGOS_BUCKET`, `R2_ACCOUNT_ACCESS_KEY_ID`, `R2_ACCOUNT_SECRET_ACCESS_KEY`, `R2_PROVIDER_LOGOS_PUBLIC_URL` |

   URL công khai ghi **không có** dấu `/` cuối.
3. Ghép và đẩy secret:

   ```bash
   cd codebase/pps-deploy
   bash scripts/build-env.sh m1 && bash scripts/build-env.sh m2      # cả hai in "complete"
   for m in 1 2; do gh secret set ENV_M$m -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m$m; done
   ```
4. Deploy lại Catalogue và Account với **tag đang chạy** (xem bằng `bash scripts/status.sh m1d m2d`):

   ```bash
   gh workflow run deploy.yml -R RMIT-Squad-9-System-Architecture/pps-deploy -f service=catalogue -f tag=sha-xxxxxxx
   gh workflow run deploy.yml -R RMIT-Squad-9-System-Architecture/pps-deploy -f service=account -f tag=sha-xxxxxxx
   ```

**Kiểm:** 2 run deploy xanh, `status.sh` thấy Catalogue, Account `healthy`.

## Bước 7: kiểm

```bash
bash scripts/check-r2.sh m1d      # token Catalogue và Account trên Máy 1
bash scripts/check-r2.sh m2d      # token Account trên Máy 2
```

Script chạy `rclone` trong container tạm trên máy, đọc key từ `.env` của máy, không in key.

| Kiểm | Mong đợi |
|---|---|
| Ghi, đọc, xóa `healthcheck/<giờ>.txt` trên bucket của token | `OK write`, `OK read`, `OK delete` |
| Ghi sang bucket còn lại | `OK denied` (bị từ chối là đúng) |
| `GET <URL công khai>/healthcheck/<giờ>.txt` trước khi xóa | `OK public 200` |

Kiểm tay thêm: dashboard bucket `pp-room-images` → **Upload** một ảnh `.webp` → mở `https://img-pp.roomscanner.me/<tên file>` → thấy ảnh → xóa file.

## Bước 8: cập nhật tài liệu, báo squad

- Claude: [[technical-documents/devops/00-index|DevOps registry]] (bỏ bucket `-dev`, ghi tên token), [[technical-documents/devops/02-domain-strategy|Domain Strategy]] (DNS ở Cloudflare, thêm `img-pp`, `logo-pp`), tracker S9.
- Người dùng: env pool `Đã điền`; báo kênh squad domain ảnh PP. CP nhận URL qua API nên không phải đổi gì; nếu CP có CSP `img-src` thì thêm 2 domain này.

## Lỗi thường gặp

| Hiện tượng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Zone mãi "Waiting..." quá 24 giờ | Nameserver ở Namecheap chưa lưu | Tab Domain của Namecheap phải ghi Custom DNS với `dahlia`, `randall` |
| Custom domain kẹt `Initializing` | Zone chưa Active, zone ở tài khoản khác, hoặc CAA chặn CA của Cloudflare | Chờ Active rồi **Retry connection**; xem tab DNS có CAA cho CA của Cloudflare |
| `AccessDenied` khi service ghi | Token gắn sai bucket, hoặc Compose truyền sai tên biến | So token với bucket trên dashboard; `docker compose config` trên máy xem biến có giá trị |
| `NoSuchBucket` | Sai tên bucket, hoặc bucket có jurisdiction | Tạo lại bucket với Location `Automatic` |
| Ảnh 404 qua URL công khai | Sai object key, hoặc URL công khai có `/` cuối thành `//` | So key trong DB với object trên dashboard; bỏ `/` cuối |
| Upload báo `413` hoặc `MaxUploadSizeExceededException` | Spring mặc định 1 MB mỗi file; không phải R2, Edge, Caddy | Dev đặt `spring.servlet.multipart.max-file-size: 5MB`, `max-request-size` theo D19 §8 |
| Local ảnh chậm hoặc `429` | `r2.dev` bị giới hạn tốc độ | Bình thường ở local |
| Web hỏng sau khi chuyển DNS | Có bản ghi bị bật Proxied (mây cam) | Cloudflare → DNS → **Edit** bản ghi → DNS only |
| Lộ Secret Access Key | Dán nhầm vào chat, commit | Xóa token ở API Tokens, tạo mới, cập nhật env pool (cột Ghi chú), `.secrets`, `ENV_M*`, deploy lại |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/00-index|HO-M2-01 07 Chuyển DNS sang Cloudflare]] (lý do, nhật ký, quay lui)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image flow]] (§3.3 mẫu key, §8 giới hạn file, §10 vòng đời object)
- [[technical-documents/devops/00-index|DevOps registry]] (`R2_*`)
- [[technical-documents/devops/02-domain-strategy|Domain Strategy]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]] (S9)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/12-infra-gap-review|Rà soát infra 2026-12-18]]
- Cloudflare: [Public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/), [API tokens](https://developers.cloudflare.com/r2/api/tokens/)
