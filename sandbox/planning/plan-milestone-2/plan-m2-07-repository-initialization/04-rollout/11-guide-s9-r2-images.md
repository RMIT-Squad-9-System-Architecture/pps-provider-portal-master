---
id: PLAN-M2-07-04-11
tags: [planning, milestone-2, deployment, r2, cloudflare, storage, guide, pps]
aliases: [Guide S9 kho ảnh R2, Rollout S9, R2 Images M2]
created: 2026-12-18
updated: 2026-12-18
---
# 🖼️ Guide S9 - Kho ảnh Cloudflare R2 (logo provider, ảnh phòng)

> [!abstract] TL;DR
> Theo D19, Account ghi logo vào bucket `pp-provider-logos`, Catalogue ghi ảnh phòng vào `pp-room-images`. Trình duyệt và CP đọc ảnh thẳng từ R2 qua URL công khai.
>
> Rà ngày 2026-12-18: R2 mới có bucket backup `pp-db-backups` (S2-9). Phần ảnh còn thiếu:
> - chưa có key;
> - chưa có URL công khai;
> - Compose Máy 1 truyền sai tên biến key của Catalogue;
> - Account chưa có biến R2 nào.
>
> S9 làm các việc:
> - tạo 4 bucket: 2 cho deploy, 2 cho local. Bỏ các bucket `-dev` vì chỉ còn một môi trường (PQ-122);
> - tạo 4 token, mỗi token chỉ có quyền trên một bucket;
> - gắn URL công khai theo **PQ-819**;
> - sửa Compose;
> - kiểm bằng `scripts/check-r2.sh`.
>
> **Phải xong trước khi PR upload ảnh đầu tiên được merge** ([#173](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/173) logo, [#187](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/187) ảnh phòng).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/10-guide-db-viewer|10 DB viewer]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/12-infra-gap-review|12 Rà soát infra]]

## 1. Hiện trạng (rà 2026-12-18)

Cách rà: so DevOps registry và D19 với code trên `main` và với `machines/*/compose.yaml`. Các file `.secrets/env-m*` chỉ xem biến nào có giá trị, không in giá trị.

| Phần | Thiết kế | Thực tế | Việc ở S9 |
|---|---|---|---|
| Backup `pp-db-backups` | Bucket private, key riêng | ✅ Chạy từ S2-9 | Không đụng. Bucket lock, cảnh báo 26 giờ xem ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/12-infra-gap-review\|Rà soát]] S13 |
| Ảnh phòng (Catalogue, Máy 1) | `pp-room-images`, key riêng, URL công khai | 🟡 `ENV_M1` có endpoint và tên bucket; **key trống**; chưa có URL công khai | Bước 2 → 7 |
| Tên biến key Catalogue | Code đọc `R2_CATALOGUE_ACCESS_KEY_ID`, `R2_CATALOGUE_SECRET_ACCESS_KEY` | ❌ Compose Máy 1 truyền `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` | Bước 6 (PR) |
| Logo (Account, Máy 1 và 2) | `pp-provider-logos`, key riêng, URL công khai | ⬜ Compose chưa có biến R2 nào | Bước 2 → 7 |
| Bucket local | `pp-room-images-local`, `pp-provider-logos-local` | ⬜ Chưa kiểm được (không có quyền vào Cloudflare) | Bước 2 |
| Bucket `-dev` | `pp-room-images-dev`, `pp-provider-logos-dev` | Thừa: không còn môi trường `dev` (PQ-122, PQ-811) | Không tạo, xóa dòng trong env pool |
| Code upload | D19 §4, §5 | Catalogue mới có thư viện S3 và cấu hình; Account chưa có gì | Việc của dev (#173, #187), không thuộc S9 |

## 2. Cần có gì

```mermaid
flowchart LR
    W["Provider Web App"] -->|"upload<br/>multipart"| G["Edge, Caddy<br/>Gateway PP"]
    G --> A["Account<br/>Máy 1, 2"]
    G --> C["Catalogue<br/>Máy 1"]
    A -->|"PutObject<br/>token account"| BL[("pp-provider-logos")]
    C -->|"PutObject<br/>token catalogue"| BR[("pp-room-images")]
    BL --> DL["logo-pp.roomscanner.me"]
    BR --> DR["img-pp.roomscanner.me"]
    DL & DR -->|"GET ảnh"| U["Trình duyệt, CP"]
    style BL fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style BR fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style DL fill:#1F618D,stroke:#154360,color:#ffffff
    style DR fill:#1F618D,stroke:#154360,color:#ffffff
```

File ảnh không đi qua Cloudflare khi ghi. Service tự resize rồi `PutObject` bằng S3 API (`R2_ENDPOINT`). Edge Máy 4 chỉ đọc SNI rồi chuyển nguyên luồng, Caddy không giới hạn dung lượng body, nên phần hạ tầng không chặn file 5 MB. Giới hạn upload của Spring (mặc định 1 MB mỗi file) là việc của dev, xem §11.

| Bucket | Ai ghi | Token | URL công khai | Dùng ở |
|---|---|---|---|---|
| `pp-room-images` | Catalogue | `pp-r2-catalogue-main` | `https://img-pp.roomscanner.me` (PQ-819 cách A) | Deploy (Máy 1) |
| `pp-provider-logos` | Account | `pp-r2-account-main` | `https://logo-pp.roomscanner.me` (PQ-819 cách A) | Deploy (Máy 1, 2) |
| `pp-room-images-local` | Catalogue trên laptop | `pp-r2-catalogue-local` | `https://pub-<id>.r2.dev` | Compose local |
| `pp-provider-logos-local` | Account trên laptop | `pp-r2-account-local` | `https://pub-<id>.r2.dev` | Compose local |
| `pp-db-backups` (đã có) | `pg-backup-upload` Máy 6 | Đã có | Không công khai | Backup |

> [!warning] Ba điều không làm
> - **Không** đặt lifecycle rule hay bucket lock cho 4 bucket ảnh. CP được giữ URL ảnh trong đơn đã lưu, nên object đã commit thì không bao giờ được xóa (D19 §10). Job dọn object mồ côi của service lại cần quyền xóa.
> - **Không** dùng chung một token cho hai bucket hay hai service (BE-U03, registry).
> - **Không** bật public cho `pp-db-backups`.

## 3. Quyết định trước khi làm (PQ-819)

R2 chỉ gắn custom domain được khi **zone của tên miền nằm trong cùng tài khoản Cloudflare** với bucket ([Cloudflare: Public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/)). Hiện DNS `roomscanner.me` ở **Namecheap BasicDNS** ([[technical-documents/devops/02-domain-strategy\|Domain Strategy]] §1). Đưa zone sang Cloudflare theo kiểu partial (CNAME) cần gói trả phí. Vì vậy có ba cách:

| Cách | Làm gì | Được | Mất |
|---|---|---|---|
| **A (đề xuất)** | Chuyển **nameserver** `roomscanner.me` sang Cloudflare gói Free; Namecheap vẫn là nơi đăng ký domain. Tạo lại 7 bản ghi A và CAA ở chế độ **DNS only**, rồi gắn `img-pp`, `logo-pp` | URL ổn định cho production, có cache của Cloudflare, không tốn tiền | Đổi nơi giữ DNS của cả zone (có bản ghi CP): phải báo kênh squad (R6), sửa Domain Strategy |
| B | Dùng URL `r2.dev` cho cả bucket deploy | Không đụng DNS | Cloudflare ghi rõ `r2.dev` bị giới hạn tốc độ, chỉ dành cho dev, không có cache. Sau này đổi sang domain thật thì **URL CP đã lưu trong đơn bị hỏng** (D19 §10) |
| C | Caddy Máy 3 làm proxy `img-pp` → R2 | Không đụng DNS | Ảnh đi qua VM (tốn RAM, băng thông), trái D19 "R2 → trình duyệt" |

**Đã chốt A** (Luong Chi Bach, 2026-12-18). Bản ghi để **DNS only** (mây xám) nên đường đi của `app-pp`, `api-pp`, `pms`, `app-cp`, `api-cp` giữ nguyên: Cloudflare chỉ trả lời DNS, không đứng giữa. DNSSEC đang tắt (SD-4), nên đổi nameserver không cần tắt trước. Chọn B thì bỏ Bước 1, ở Bước 3 bật `r2.dev` cho cả 4 bucket.

## 4. Bước 1: chuyển DNS sang Cloudflare (chỉ khi PQ-819 chọn A)

Giao diện Cloudflare đôi khi đổi tên nút. Nút nào khác tên dưới đây thì chọn nút cùng ý nghĩa.

1. Báo kênh squad trước 30 phút (R6). Nội dung: "PP chuyển nơi giữ DNS `roomscanner.me` sang Cloudflare, không đổi IP nào; `app-cp`, `api-cp` không cần làm gì; sau khi xong nhờ CP mở thử 2 tên".
2. Đăng nhập Cloudflare bằng **tài khoản đang có bucket `pp-db-backups`**. Zone và R2 phải cùng tài khoản.
3. **Account Home** → `Add a domain` → nhập `roomscanner.me` → giữ `Quick scan for DNS records` → `Continue` → chọn gói **Free** → `Continue`.
4. Màn **Review DNS records**: so với bảng §2 của Domain Strategy (IP lấy ở env pool, không chép vào repo):
   - 7 bản ghi `A`: `@`, `www`, `app-pp`, `api-pp`, `pms`, `api-cp`, `app-cp`;
   - 1 bản ghi `CAA` `0 issue "letsencrypt.org"`.

   Với **mỗi** bản ghi `A`, bấm vào biểu tượng đám mây cho thành **DNS only** (xám). Để mây cam (Proxied) thì Cloudflare giải mã TLS ở giữa: Edge Máy 4 không đọc được SNI, và Caddy không lấy được chứng chỉ bằng TLS-ALPN-01. Bản ghi nào thiếu thì `Add record`. Bản ghi lạ do quét ra thì xóa.
5. `Continue to activation`. Cloudflare hiện **2 nameserver** dạng `<tên>.ns.cloudflare.com`.
6. Namecheap: **Domain List** → `Manage` ở dòng `roomscanner.me` → mục **NAMESERVERS** đổi `Namecheap BasicDNS` thành `Custom DNS` → nhập 2 nameserver → bấm dấu tích xanh để lưu.
7. Về Cloudflare bấm `Check nameservers now`, chờ zone **Active** (thường vài phút, có khi vài giờ; Cloudflare gửi email khi xong).

**Kiểm** (Git Bash trên laptop):

```bash
nslookup -type=NS roomscanner.me dns.google          # ra 2 nameserver Cloudflare
for h in app-pp api-pp pms; do curl -s -o /dev/null -w "$h %{http_code}\n" https://$h.roomscanner.me/; done
curl -s https://api-pp.roomscanner.me/actuator/health    # {"status":"UP"...}
```

`app-pp` trả `200`. `api-pp`, `pms` trả mã như trước khi đổi. Nhờ CP mở `app-cp`, `api-cp`. Sau đó Claude sửa Domain Strategy:
- §1: DNS ở Cloudflare Free, đăng ký ở Namecheap;
- bỏ "Cloudflare" khỏi dòng "Không dùng";
- §2: thêm `img-pp`, `logo-pp`;
- ghi một dòng lịch sử.

## 5. Bước 2: tạo 4 bucket

Cloudflare → **R2 Object Storage** → **Overview** → `Create bucket`:

| Ô | Điền |
|---|---|
| Bucket name | `pp-room-images` (lần lượt 4 tên ở bảng §2). Chỉ chữ thường, số, gạch nối; 3 đến 63 ký tự |
| Location | `Automatic` (có thể thêm location hint Asia-Pacific). **Không** chọn jurisdiction: bucket có jurisdiction phải dùng endpoint riêng (`<id>.eu.r2...`), trong khi các service đang dùng `R2_ENDPOINT` thường |
| Default storage class | `Standard` |

Bấm `Create bucket`. Lặp lại cho đủ 4 bucket.

**Kiểm:** Overview có 5 bucket: 4 bucket mới và `pp-db-backups`.

## 6. Bước 3: URL công khai

**3a. Hai bucket deploy, gắn custom domain (cách A):**
1. Mở bucket `pp-room-images` → `Settings` → mục **Custom Domains** → `Add`.
2. Nhập `img-pp.roomscanner.me` → `Continue` → xem bản ghi Cloudflare sẽ tạo → `Connect Domain`.
3. Trạng thái chuyển từ `Initializing` sang `Active` sau vài phút. Kẹt lâu thì vào menu `...` → `Retry connection`.
4. Lặp lại với `pp-provider-logos` và `logo-pp.roomscanner.me`.
5. **Không** bật `Public Development URL` cho 2 bucket này: ảnh chỉ đi một đường.

**3b. Hai bucket local, dùng `r2.dev`:**
1. Mở bucket `pp-room-images-local` → `Settings` → mục **Public Development URL** → `Enable`.
2. Hộp `Allow Public Access?`: gõ `allow` → `Allow`. Dòng `Public URL Access` phải hiện `Allowed`.
3. Chép URL `https://pub-<id>.r2.dev` vào env pool.
4. Lặp lại với `pp-provider-logos-local`.

Không tạo bản ghi CNAME trỏ về `r2.dev`; Cloudflare không hỗ trợ đường này.

**Kiểm:** 2 custom domain ở trạng thái `Active`. Mở thẳng tên miền gốc trả lỗi là bình thường, vì R2 không liệt kê bucket. Kiểm đọc ảnh thật ở Bước 7.

## 7. Bước 4: tạo 4 API token

**R2 Object Storage** → **Overview** → khung **Account Details** → `Manage` cạnh **API Tokens** → `Create Account API token`. Chọn token gắn với tài khoản để token không mất khi người tạo rời team.

| Ô | Điền |
|---|---|
| Token name | Tên ở bảng dưới |
| Permissions | `Object Read & Write` (không chọn Admin: Admin tạo, xóa được bucket) |
| Bucket | `Apply to specific buckets only` → chọn **đúng một** bucket |
| TTL | `Forever`, hoặc tới sau ngày nộp M2 |
| Client IP filtering | Để trống |

Bấm `Create Account API token`. Màn kết quả hiện **Access Key ID** và **Secret Access Key**. **Secret chỉ hiện một lần**: dán thẳng vào env pool, không dán vào chat hay file nào khác. Endpoint S3 dạng `https://<account-id>.r2.cloudflarestorage.com`, trùng `R2_ENDPOINT` đã có trong env pool.

| Token | Bucket | Biến nhận giá trị |
|---|---|---|
| `pp-r2-catalogue-main` | `pp-room-images` | `R2_CATALOGUE_ACCESS_KEY_ID`, `R2_CATALOGUE_SECRET_ACCESS_KEY` (Máy 1) |
| `pp-r2-account-main` | `pp-provider-logos` | `R2_ACCOUNT_ACCESS_KEY_ID`, `R2_ACCOUNT_SECRET_ACCESS_KEY` (Máy 1, 2) |
| `pp-r2-catalogue-local` | `pp-room-images-local` | Như trên, trong `local/.env` của từng dev |
| `pp-r2-account-local` | `pp-provider-logos-local` | Như trên, trong `local/.env` của từng dev |

**Kiểm:** danh sách API Tokens có 4 token mới. Token cũ của backup vẫn còn.

## 8. Bước 5: env pool và `.secrets`

**Env pool:** điền các dòng R2 cho 4 bucket: tên bucket, key, URL công khai, trạng thái `Đã điền`. Các dòng `-dev` ghi "Bỏ, PQ-122".

**`.secrets` trên laptop** (`codebase/pps-deploy/.secrets/`): chỉ điền sau khi PR ở Bước 6 đã merge, vì `env.example` mới có tên biến mới.

| File | Biến |
|---|---|
| `env-m1` | `R2_ENDPOINT`, `R2_ROOM_IMAGES_BUCKET` (đã có); `R2_CATALOGUE_ACCESS_KEY_ID`, `R2_CATALOGUE_SECRET_ACCESS_KEY`, `R2_ROOM_IMAGES_PUBLIC_URL`, `R2_PROVIDER_LOGOS_BUCKET`, `R2_ACCOUNT_ACCESS_KEY_ID`, `R2_ACCOUNT_SECRET_ACCESS_KEY`, `R2_PROVIDER_LOGOS_PUBLIC_URL`. Xóa 2 dòng cũ `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` |
| `env-m2` | `R2_ENDPOINT`, `R2_PROVIDER_LOGOS_BUCKET`, `R2_ACCOUNT_ACCESS_KEY_ID`, `R2_ACCOUNT_SECRET_ACCESS_KEY`, `R2_PROVIDER_LOGOS_PUBLIC_URL` |

```bash
cd codebase/pps-deploy
bash scripts/build-env.sh m1 && bash scripts/build-env.sh m2      # cả hai in "complete"
for m in 1 2; do gh secret set ENV_M$m -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m$m; done
```

URL công khai ghi **không có** dấu `/` cuối (registry).

## 9. Bước 6: PR `pps-deploy` (Claude viết, người dùng merge)

| File | Sửa |
|---|---|
| `machines/m1/compose.yaml` | Catalogue: đổi sang `R2_CATALOGUE_ACCESS_KEY_ID`, `R2_CATALOGUE_SECRET_ACCESS_KEY`, thêm `R2_ROOM_IMAGES_PUBLIC_URL`. Account: thêm `R2_ENDPOINT`, `R2_PROVIDER_LOGOS_BUCKET`, `R2_ACCOUNT_*`, `R2_PROVIDER_LOGOS_PUBLIC_URL` |
| `machines/m2/compose.yaml` | Account: như Máy 1 |
| `machines/m1/env.example`, `machines/m2/env.example` | Tên biến mới, bỏ tên cũ |
| `local/.env.example`, `local/docker-compose.yml` | Thêm biến logo cho Account, bucket `-local` |
| `scripts/check-r2.sh` (mới) | Kiểm ở Bước 7 |
| `README.md` | Dòng `check-r2.sh` |

Theo D19 I9, Search, Event Notification và PMS Integration cũng ghép URL ảnh. Đề xuất cho 3 service này đọc `R2_*_PUBLIC_URL` vẫn chờ duyệt, nên PR chưa thêm biến cho chúng; khi đề xuất được duyệt thì thêm.

Sau khi merge và đặt lại secret ở Bước 5, deploy lại Catalogue và Account với **tag đang chạy** để container nhận biến mới. Tag đang chạy xem bằng `bash scripts/status.sh m1d m2d`:

```bash
gh workflow run deploy.yml -R RMIT-Squad-9-System-Architecture/pps-deploy -f service=catalogue -f tag=sha-xxxxxxx
gh workflow run deploy.yml -R RMIT-Squad-9-System-Architecture/pps-deploy -f service=account -f tag=sha-xxxxxxx
```

## 10. Bước 7: kiểm

```bash
bash scripts/check-r2.sh m1d      # token Catalogue và Account trên Máy 1
bash scripts/check-r2.sh m2d      # token Account trên Máy 2
```

Script chạy `rclone` trong một container tạm trên máy, đọc key từ `.env` của máy và không in key. Với mỗi token, kết quả mong đợi là các dòng `OK`:

| Kiểm | Mong đợi |
|---|---|
| Ghi, đọc, xóa `healthcheck/<giờ>.txt` trên bucket của token | `OK write`, `OK read`, `OK delete` |
| Ghi sang bucket còn lại | `OK denied` (bị từ chối là đúng) |
| `GET <URL công khai>/healthcheck/<giờ>.txt` trước khi xóa | `OK public 200` |

Thêm một lần kiểm tay: tải 1 ảnh `.webp` lên `pp-room-images` qua dashboard (`Upload`), mở `https://img-pp.roomscanner.me/<tên file>` trên trình duyệt, rồi xóa file.

## 11. Lỗi thường gặp

| Hiện tượng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Custom domain kẹt `Initializing` | Zone chưa `Active`, zone ở tài khoản khác, hoặc CAA không cho CA mà Cloudflare dùng | Chờ zone `Active` rồi `Retry connection`; kiểm tab DNS có bản ghi CAA cho CA của Cloudflare |
| `AccessDenied` khi service ghi | Token gắn sai bucket, hoặc Compose truyền sai tên biến (lỗi ở §1) | So token và bucket ở dashboard; `docker compose config` trên máy xem biến có giá trị |
| `NoSuchBucket` | Sai tên bucket, hoặc bucket tạo có jurisdiction | Tạo lại bucket ở Location `Automatic` |
| Ảnh 404 qua URL công khai | Object key sai, hoặc URL công khai có `/` cuối nên ghép thành `//` | So key trong DB với object trên dashboard; bỏ `/` cuối |
| Upload báo `413` hoặc `MaxUploadSizeExceededException` | Spring mặc định 1 MB mỗi file, 10 MB mỗi request; không phải R2, Edge hay Caddy | Dev đặt `spring.servlet.multipart.max-file-size: 5MB` và `max-request-size` theo D19 §8 |
| Local ảnh tải chậm hoặc lỗi `429` | `r2.dev` bị giới hạn tốc độ | Bình thường ở local; deploy dùng custom domain |
| Lộ Secret Access Key | Dán nhầm vào chat, commit | Xóa token ở **API Tokens**, tạo token mới, cập nhật env pool (ghi ở cột Ghi chú), `.secrets`, secret `ENV_M*`, deploy lại |

## 12. Sau khi xong

- Claude: cập nhật [[technical-documents/devops/00-index|DevOps registry]] (bỏ bucket `-dev`, ghi tên token), Domain Strategy, tracker S9.
- Người dùng: env pool chuyển `Đã điền`; báo kênh squad rằng domain ảnh PP là `img-pp`, `logo-pp`. CP chỉ nhận URL qua API, nên CP không phải đổi gì; nếu CP có CSP `img-src` thì thêm 2 domain này.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image flow]] (§3.3 mẫu key, §7 quyền, §8 giới hạn file, §10 vòng đời object)
- [[technical-documents/devops/00-index|DevOps registry]] (`R2_*`)
- [[technical-documents/devops/02-domain-strategy|Domain Strategy]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database|Guide S2]] (backup `pp-db-backups`, Bước 8)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/12-infra-gap-review|Rà soát infra 2026-12-18]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/01-open-questions|PQ-819]]
- Cloudflare: [Public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/), [API tokens](https://developers.cloudflare.com/r2/api/tokens/)
