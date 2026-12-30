---
id: PLAN-M1-02
design: D19
tags: [design-walkthrough, milestone-1, image-flow, object-storage, sequence, pps]
aliases: [D19 Walkthrough, Image Flow Walkthrough, Luồng ảnh và logo]
status: Draft
created: 2026-12-01
---
# 🖼️ D19 - Walkthrough luồng ảnh: logo và ảnh phòng

> [!abstract] TL;DR
> File ảnh chỉ đi **một chặng ghi** (trình duyệt → API Gateway → service sở hữu → Cloudflare R2) và **một chặng đọc** (R2 → trình duyệt hoặc Customer Portal). Account nhận, resize và ghi logo; Catalogue nhận, resize, tạo thumbnail và ghi ảnh phòng. Database chỉ giữ **object key**; Kafka chỉ mang key; service nào trả dữ liệu ra ngoài thì ghép URL công khai từ key. Ba sequence S7 (logo), S8 (ảnh phòng), S9 (đọc ảnh) vẽ bằng Excalidraw trong folder này. Phần đã chốt giữ nguyên; endpoint, giới hạn file, thứ tự ghi khi lỗi, mẫu key ảnh phòng, nơi ghép URL và mã lỗi là **đề xuất 📝 chờ team PP duyệt**.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/00-index|🏠 D19 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/01-image-flow-plan|D19 Plan]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Cách đọc và nhãn trạng thái]] |
| 2 | [[#2. Trả lời nhanh sáu câu hỏi của task]] |
| 3 | [[#3. Ai giữ gì]] |
| 4 | [[#4. S7 - Upload logo]] |
| 5 | [[#5. S8 - Upload nhiều ảnh phòng]] |
| 6 | [[#6. S9 - Đọc và hiển thị ảnh]] |
| 7 | [[#7. Quyền]] |
| 8 | [[#8. Giới hạn file và xử lý ảnh]] |
| 9 | [[#9. Lỗi]] |
| 10 | [[#10. Vòng đời object và object mồ côi]] |
| 11 | [[#11. Kết quả kiểm tra nhất quán]] |
| 12 | [[#12. Phương án đã xét]] |
| 13 | [[#13. Truy vết requirement]] |
| 14 | [[#14. Đề xuất chờ duyệt]] |
| 15 | [[#15. Việc đồng bộ ra ngoài D19]] |
| 16 | [[#16. Vấn đáp]] |

## 1. Cách đọc và nhãn trạng thái

| Nhãn | Nghĩa |
|---|---|
| ✅ | Đã chốt trước D19; nguồn ghi ở cột bên cạnh. D19 chỉ ghi lại, không mở lại |
| 📝 | Đề xuất của D19 (Luong Chi Bach, 2026-12-01), chờ team PP duyệt; dùng kèm nhãn, không ghi thành quyết định trong report (AGENTS §3g.3) |
| 🔍 | Kết quả kiểm tra nhất quán giữa các tài liệu |

Sơ đồ ở mức **container** như D14: lifeline là container của [[technical-documents/c4/02-container-provider-portal|D08]], không vẽ component bên trong service. Mũi tên nét liền là gọi đồng bộ (REST hoặc S3 API), nét đứt là Kafka hoặc trả lời.

## 2. Trả lời nhanh sáu câu hỏi của task

| Câu hỏi | Logo | Ảnh phòng | Trạng thái |
|---|---|---|---|
| Ai nhận file? | Account Service, qua API Gateway | Catalogue Service, qua API Gateway | ✅ D08, G07 |
| Ai xử lý (resize, nén)? | Account: vuông 256 x 256, WebP | Catalogue: cạnh dài 1600 px và thumbnail 400 px, WebP | ✅ G07, D04 |
| Lưu ở đâu? | Bucket R2 `pp-provider-logos` | Bucket R2 `pp-room-images` | ✅ SD11 |
| Ai giữ tham chiếu? | `provider_profile.logo_object_key` (Account); bản sao ở Search, Booking, PMS Integration qua `provider-changed` | `room_image.object_key`, `thumbnail_object_key` (Catalogue); bản sao ở Search, PMS Integration qua `listing-changed` | ✅ D04, Kafka catalog |
| Khi nào lưu key? | **Sau** khi object đã lên R2, cùng transaction với outbox | Như logo, kèm khóa dòng phòng và đếm lại số ảnh | ✅ SM-05 T5 |
| Frontend, consumer lấy ảnh thế nào? | Nhận URL = base URL công khai + key, rồi tải thẳng từ R2 | Như logo | ✅ CP P1, D09 |

Giữa các service **không có binary**: REST trả URL, Kafka mang key ([[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]] §3 allowlist: "Logo và ảnh chỉ dùng object key công khai tương ứng").

## 3. Ai giữ gì

### 3.1. Trách nhiệm từng thành phần

| Thành phần | Làm gì với ảnh | Không làm gì |
|---|---|---|
| Provider Web App | Chọn file, gửi multipart qua Gateway; hiển thị ảnh bằng URL; kiểm sơ bộ loại và dung lượng để báo lỗi sớm 📝 | Không giữ secret R2, không ghi R2 |
| API Gateway | Kiểm JWE, chuyển request tới service sở hữu; giới hạn dung lượng body của route ảnh 📝 | Không đọc nội dung file |
| Account Service | Nhận, kiểm, resize, ghi logo; lưu key; phát `provider-changed` | Không ghi bucket ảnh phòng |
| Catalogue Service | Nhận, kiểm, resize, tạo thumbnail, ghi ảnh phòng; lưu key; phát `listing-changed` | Không ghi bucket logo |
| Search Service | Giữ key trong projection; ghép `logoUrl`, `imageUrls` khi trả CP | Không tải hay xử lý ảnh |
| Event Notification | Ghép URL logo khi gửi gợi ý sự kiện cho CP | Không tải ảnh |
| PMS Integration | Ghép `logoUrl`, `imageUrls` khi đăng phòng lên Shared PMS | Không tải ảnh |
| Booking, Rating | Không dùng ảnh (🔍 §11) | - |
| Cloudflare R2 | Lưu object, phục vụ ảnh công khai | - |
| Customer Portal | Nhận URL, tải và cache ảnh; được giữ URL trong đơn đã lưu (contract) | Không nhận key |

### 3.2. Dữ liệu ảnh ở từng nơi

| Nơi | Trường | Nguồn ghi | Trạng thái |
|---|---|---|---|
| `account_vn`, `account_th` | `provider_profile.logo_object_key` | Account | ✅ D04 |
| `catalogue_vn`, `catalogue_th` | `room_image` (`object_key`, `thumbnail_object_key`, `width_px`, `height_px`, `size_bytes`, `sort_order`, `deleted_at`) | Catalogue | ✅ D04 |
| `archived_room_listing.listing_snapshot` | Key ảnh lúc archive | Catalogue | ✅ SM-05 T2 |
| `search_vn`, `search_th` | `logo_object_key`, `cover_thumbnail_key`, `image_object_keys` | Search consumer | ✅ D04 |
| `pms_integration` | Bản sao provider và phòng gồm key | PMS Integration consumer | ✅ D18-7 |
| Kafka `pp.account.provider-changed` | `logoObjectKey` | Account outbox | ✅ |
| Kafka `pp.catalogue.listing-changed` | `imageObjectKeys` (có thứ tự, tối đa 10), `coverThumbnailKey` | Catalogue outbox | ✅ |
| Contract CP (PP-API-02 → 05, gợi ý sự kiện) | `logoUrl`, `imageUrls` | Search, Event Notification | ✅ PR #3 |
| PMS contract | `provider.logoUrl`, `imageUrls` | PMS Integration | 📝 D18, Squad 10 chưa xác nhận |

### 3.3. Mẫu object key

| Loại | Mẫu | Trạng thái |
|---|---|---|
| Logo | `providers/{providerId}/logo-{uuid}.webp` | ✅ D04 |
| Ảnh phòng | `rooms/{roomId}/{imageId}.webp` | 📝 I8 (D04 chưa có mẫu) |
| Thumbnail | `rooms/{roomId}/{imageId}-thumb.webp` | 📝 I8 |

Mỗi lần ghi dùng **id mới** nên object không bao giờ bị ghi đè. Vì vậy có thể đặt `Cache-Control: public, max-age=31536000, immutable` khi `PutObject` 📝: CP và trình duyệt cache lâu mà không bao giờ thấy ảnh cũ dưới URL mới.

## 4. S7 - Upload logo

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/03-s7-logo-upload-sequence.excalidraw.svg]]

Sơ đồ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/03-s7-logo-upload-sequence.excalidraw|S7 Excalidraw]]

| Bước | Thành phần | Nội dung | Requirement | Trạng thái |
|---|---|---|---|---|
| 1 → 2 | Web App → Gateway | `PUT /providers/me/logo`, `multipart/form-data`, một file, kèm JWE | PP-PROFILE-M01 | 📝 I1 |
| 3 | Gateway → Account | Chọn một trong hai instance qua Discovery; route `/providers/**` | BE-U04 | ✅ D07, D09 |
| 4 | Account | Kiểm loại bằng magic bytes và dung lượng; decode; bỏ EXIF; cắt giữa thành hình vuông rồi resize 256 x 256; mã hóa WebP | PP-PROFILE-M01 (tự resize + nén) | ✅ G07, kích thước D04 · 📝 cách cắt, chất lượng §8 |
| 5 | Account → R2 | `PutObject` key `providers/{providerId}/logo-{uuid}.webp` bằng key chỉ có quyền bucket logo | PP-PROFILE-M01 | ✅ SD11, D04 |
| 6 | Account → shard | Một transaction: cập nhật `logo_object_key` + outbox `provider-changed`. Nếu tài khoản đang chuyển shard (`migrating_to` có giá trị) thì từ chối `retryable` | PP-PROFILE-M01, PP-REG-U03 | ✅ D05 §5 (khóa khi chuyển shard) |
| 7 | Gateway → Web App | `200` với `logoUrl` mới | PP-PROFILE-M01 | 📝 I1 |
| 8 → 9 | Account → Kafka → Search | Relay outbox phát `logoObjectKey`; Search, Booking, PMS Integration cập nhật bản sao | PP-SEARCH-S02 | ✅ Kafka catalog |
| 10 → 11 | Nhánh lỗi | File hỏng, R2 lỗi hoặc DB lỗi: xóa object vừa ghi (nếu đã ghi), trả `422` hoặc `503` | - | 📝 I4, I12 |
| 12 | Web App → R2 | Tải logo bằng URL công khai | PP-PROFILE-M01 (hiển thị) | ✅ D09 |

**Xóa logo** 📝: `DELETE /providers/me/logo` đặt `logo_object_key = NULL` và phát `provider-changed` với `logoObjectKey: null`; contract đã cho `logoUrl` là `null`. Object cũ giữ lại (§10).

## 5. S8 - Upload nhiều ảnh phòng

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/04-s8-room-image-upload-sequence.excalidraw.svg]]

Sơ đồ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/04-s8-room-image-upload-sequence.excalidraw|S8 Excalidraw]]

| Bước | Thành phần | Nội dung | Requirement | Trạng thái |
|---|---|---|---|---|
| 1 → 3 | Web App → Gateway → Catalogue | `POST /rooms/{roomId}/images`, `multipart/form-data`, 1 → n file (n không vượt số chỗ còn trống) | PP-ROOM-S05 | 📝 I1 |
| 4 | Catalogue → shard | Kiểm **trước khi xử lý**: phòng thuộc provider trong JWE, phòng Active, số ảnh chưa xóa + n ≤ 10. Sai thì trả lỗi ngay, không tốn CPU resize | PP-ROOM-S05, R16 | ✅ SM-05 T5 (guard) · 📝 kiểm sớm |
| 5 | Catalogue | Với từng file: kiểm, decode, bỏ EXIF, resize cạnh dài 1600 px (không phóng to ảnh nhỏ) và thumbnail cạnh dài 400 px, mã hóa WebP | PP-ROOM-S05, PP-SEARCH-S03 | ✅ G07, D04 · 📝 §8 |
| 6 | Catalogue → R2 | `PutObject` bản lớn và thumbnail cho mọi file | PP-ROOM-S05 | ✅ SD11 |
| 7 | Catalogue → shard | **Một** transaction cho cả lô: khóa dòng `room_listing`, đếm lại, `INSERT room_image` theo `sort_order` nối tiếp, outbox `listing-changed` với `imageObjectKeys` mới | PP-ROOM-S05, R16 | ✅ SM-05 T5 · 📝 cả lô một transaction |
| 8 | Gateway → Web App | `201` với danh sách `imageId`, URL ảnh và thumbnail | PP-ROOM-S05 | 📝 I1 |
| 9 → 10 | Catalogue → Kafka → Search | Search cập nhật `image_object_keys`, `cover_thumbnail_key`; PMS Integration cũng nhận. Ảnh đầu tiên của phòng đang chia sẻ làm phòng đủ điều kiện đăng lên PMS (R16) | PP-SEARCH-S03, PP-PMS-S02 | ✅ Kafka catalog, D18 R16 |
| 11 → 12 | Nhánh lỗi | Đếm lại vượt 10 (hai request cùng lúc) hoặc DB lỗi: rollback, xóa các object của request này, trả `409 ROOM_IMAGE_LIMIT` hoặc `503` | R16 | 📝 I4, I12 |

**Vì sao cả lô một transaction** 📝: provider thấy kết quả "tất cả hoặc không" và chỉ một `listing-changed` được phát, nên Search và PMS không nhận 5 event cho 5 ảnh. Đổi lại, một file hỏng làm hỏng cả lô; Web App báo file nào hỏng để provider bỏ file đó và gửi lại.

**Thao tác khác** 📝:

| Thao tác | Endpoint | Guard | Kết quả |
|---|---|---|---|
| Xóa ảnh | `DELETE /rooms/{roomId}/images/{imageId}` | Còn ít nhất 1 ảnh khác (SM-05 T4 ✅) | Soft delete, outbox `listing-changed` |
| Đổi thứ tự, chọn ảnh bìa | `PUT /rooms/{roomId}/images/order` | Danh sách đúng bằng tập ảnh chưa xóa | Cập nhật `sort_order`; ảnh đầu là bìa (contract), outbox `listing-changed` |

## 6. S9 - Đọc và hiển thị ảnh

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/05-s9-image-read-sequence.excalidraw.svg]]

Sơ đồ: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/05-s9-image-read-sequence.excalidraw|S9 Excalidraw]]

| Bước | Thành phần | Nội dung | Requirement | Trạng thái |
|---|---|---|---|---|
| 1 → 4 | Web App → Gateway → Catalogue | Provider mở phòng; Catalogue ghép URL = `R2_ROOM_IMAGES_PUBLIC_URL` + key, trả URL bản lớn và thumbnail | PP-ROOM-S05 | ✅ registry · 📝 trả cả thumbnail |
| 5 | Web App → R2 | Trình duyệt tải ảnh; CSP `img-src` cho domain ảnh | PP-ROOM-S05 | ✅ D09, D15 |
| 6 → 10 | CP → Kafka → Search → Kafka → CP | PP-API-04 qua `rs.search.rooms.request` và `.response`; Search ghép `imageUrls` (1 → 10, ảnh đầu là bìa) và `logoUrl` từ key trong projection | PP-SEARCH-S03, PP-ROOM-S05 | ✅ contract PR #3 |
| 11 | CP → R2 | CP tải và cache ảnh; URL không hết hạn | PP-SEARCH-S03 | ✅ CP P1 |

Các consumer khác dùng cùng cách: Event Notification ghép `logoUrl` khi gửi gợi ý sự kiện (contract `03-event-suggestions`), PMS Integration ghép `logoUrl`, `imageUrls` khi đăng phòng (D18). Không consumer nào tải binary về service.

## 7. Quyền

| Hành động | Ai được làm | Kiểm ở đâu | Trạng thái |
|---|---|---|---|
| Đổi, xóa logo | Provider đã đăng nhập, chỉ logo của mình (`providerId` trong JWE, route `me`) | Gateway kiểm JWE, Account kiểm chủ sở hữu | ✅ D07 · 📝 route `me` |
| Thêm, xóa, sắp ảnh phòng | Provider sở hữu branch của phòng; phòng Active | Catalogue | ✅ SM-05 T4, T5 |
| Ghi bucket logo | Chỉ Account (access key riêng) | Cloudflare API token theo bucket | ✅ SD11, registry |
| Ghi bucket ảnh phòng | Chỉ Catalogue | Như trên | ✅ |
| Đọc ảnh | Bất kỳ ai có URL (bucket public-read) | - | ✅ CP P1 |

Hệ quả của public-read: ảnh không được chứa thông tin riêng. Vì vậy bỏ EXIF (có thể chứa tọa độ GPS) khi xử lý 📝.

## 8. Giới hạn file và xử lý ảnh

| Hạng mục | Logo | Ảnh phòng | Trạng thái |
|---|---|---|---|
| Loại nhận | JPEG, PNG, WebP; kiểm bằng magic bytes, không tin đuôi file hay `Content-Type` | Như logo | 📝 I2 |
| Dung lượng mỗi file | 5 MB | 5 MB | 📝 I2 |
| Số file mỗi request | 1 | 1 → 10, không vượt số chỗ còn trống | ✅ R16 (tối đa 10) · 📝 số mỗi request |
| Giới hạn điểm ảnh khi decode | 40 megapixel, chống "decompression bomb"; WebP và JPEG progressive 10 megapixel; mỗi cạnh tối đa 16.383 px; JPEG tối đa 100 scan | Như logo | 📝 I3; hai mức 10 megapixel: Tran Nhat Minh chốt 2026-12-25 cho logo |
| Kích thước ra | Vuông 256 x 256, cắt giữa | Cạnh dài 1600 px; thumbnail cạnh dài 400 px; giữ tỉ lệ, không phóng to | ✅ D04 · 📝 cắt giữa, không phóng to |
| Định dạng ra | WebP, chất lượng 80 | WebP, chất lượng 80 | ✅ WebP (D04) · 📝 chất lượng |
| Giới hạn body ở Gateway | Route ảnh 55 MB (10 x 5 MB + phần đầu multipart); route khác giữ mặc định | | 📝 I2, phần của D07 |
| Xử lý | Đồng bộ trong request, trong service sở hữu | Như logo | ✅ G07 · 📝 đồng bộ |

**WebP được giải mã bằng `dwebp` (libwebp) trong tiến trình riêng** 📝 (code Account, 2026-12-25), không bằng thư viện Java: file do người dùng gửi, và khi kiểm thử, một file vài KB làm thư viện Java cấp bộ nhớ đến mức service sập, kể cả khi đã giới hạn điểm ảnh. Tiến trình `dwebp` bị giới hạn 128 MiB bộ nhớ (`ulimit -v`), vì nó dùng chung bộ nhớ của container với Java: hết bộ nhớ thì hệ điều hành tắt Java. Ảnh thật 10 megapixel cần nhiều nhất 64 MiB. Image đã có `libwebp-tools` vì dùng `cwebp` để ghi. Ảnh phòng ở Catalogue nên theo cùng cách.

**Vì sao xử lý đồng bộ** 📝: ảnh nhỏ và số lượng ít ở demo; provider cần thấy kết quả ngay. Làm bất đồng bộ (hàng đợi, worker) phải thêm trạng thái "đang xử lý" vào `room_image` và một luồng báo kết quả, không đáng ở quy mô này. Rủi ro là request upload chiếm CPU của Catalogue; giới hạn dung lượng và số file ở trên chặn trường hợp xấu nhất.

## 9. Lỗi

| Tình huống | Mã trả về | Dữ liệu | Trạng thái |
|---|---|---|---|
| Sai loại file | `415 IMAGE_TYPE_UNSUPPORTED` | Không ghi gì | 📝 I12 |
| Quá dung lượng | `413 IMAGE_TOO_LARGE` (Gateway hoặc service) | Không ghi gì | 📝 |
| File không decode được, quá số điểm ảnh | `422 IMAGE_UNREADABLE` | Không ghi gì | 📝 |
| Không phải chủ sở hữu | `403` | Không ghi gì | ✅ D07 |
| Phòng không Active | `409 ROOM_NOT_ACTIVE` | Không ghi gì | 📝 |
| Vượt 10 ảnh (kiểm sớm hoặc lúc đếm lại) | `409 ROOM_IMAGE_LIMIT` | Object của request bị xóa | ✅ R16 · 📝 mã |
| R2 không ghi được | `503 IMAGE_STORAGE_UNAVAILABLE` + `Retry-After` | DB chưa đổi | 📝 |
| DB lỗi sau khi đã ghi R2 | `503` + `Retry-After` | Rollback, xóa object bù; xóa không được thì để job dọn (§10) | 📝 I4 |
| Tài khoản đang chuyển shard | `503` `retryable` | Không ghi gì | ✅ D05 §5 |
| R2 không phục vụ được khi đọc | Trình duyệt, CP không tải được ảnh; dữ liệu nghiệp vụ vẫn trả bình thường | Không đổi | ✅ SD11 (phụ thuộc R2 khi demo) · 📝 Web App hiện ảnh thay thế từ `Assets` (D12) |

Ghi R2 **trước** DB là cố ý (SM-05 T5): nếu ghi DB trước thì sẽ có lúc DB trỏ tới object chưa tồn tại và consumer nhận URL hỏng. Ghi R2 trước thì trường hợp xấu nhất chỉ là một object thừa không ai trỏ tới.

## 10. Vòng đời object và object mồ côi

Contract CP ghi rõ CP **được giữ URL ảnh và logo trong đơn đã lưu** (contract PR #3, `logoUrl`, `imageUrls`). Vì vậy object nào từng được commit vào DB thì không được xóa, kể cả khi đã đổi hay xóa trên PP.

| Trường hợp | Object | Trạng thái |
|---|---|---|
| Đổi logo | Giữ object cũ; chỉ `logo_object_key` trỏ sang object mới | 📝 I5 |
| Xóa ảnh phòng | Giữ object (soft delete) | ✅ SM-05 T4 |
| Archive phòng | Giữ object; `listing_snapshot` ghi khóa của mọi ảnh, kể cả ảnh provider đã gỡ trước đó (`all_object_keys`) | ✅ SM-05 T2, PLAN-M2-42 (2026-12-30) |
| Object chưa từng được commit (request lỗi) | Xóa bù ngay; xóa không được thì job dọn | 📝 I4 |

**Job dọn object mồ côi** 📝: chạy mỗi ngày trong Account và Catalogue (mỗi service chỉ dọn bucket của mình, dùng key của mình). Liệt kê object cũ hơn 24 giờ; object nào không có trong `logo_object_key` (Account) hoặc `room_image` cả dòng đã xóa và `listing_snapshot` (Catalogue) thì xóa. Mốc 24 giờ tránh xóa nhầm object của request đang chạy.

**Hai quy tắc thêm cho job của Catalogue** (2026-12-30, PLAN-M2-42):

- Archive phòng xóa luôn các dòng `room_image`, nên ảnh đã gỡ chỉ còn dấu vết trong `all_object_keys`. Phòng archive trước bản này không có trường đó, nên job bỏ qua cả thư mục ảnh của phòng.
- Job chỉ ghi log danh sách khi `PPS_PHOTO_CLEANUP_DELETE` là `false`. Có người xem danh sách rồi mới bật xóa thật, vì file đã xóa không lấy lại được.

**Dung lượng** 📝 ước tính: logo khoảng 20 KB, ảnh 1600 px khoảng 250 KB, thumbnail khoảng 30 KB. Demo 20 provider x 10 phòng x 10 ảnh khoảng 0.6 GB, dưới mức miễn phí 10 GB của R2 (D03 R9). Giữ object cũ không làm vượt mức này ở M2.

## 11. Kết quả kiểm tra nhất quán

| Mã | Kiểm gì | Kết quả | Việc cần làm |
|---|---|---|---|
| I7 | Thumbnail cho PP-SEARCH-S03 | 🔍 Contract PP-API-04 chỉ có `imageUrls` (bản lớn); PP-SEARCH-S03 chỉ yêu cầu "ảnh". Không lệch requirement. `cover_thumbnail_key` của Search hiện không đi ra contract | **Không sửa contract, không cần hỏi CP.** Thumbnail dùng cho danh sách phòng trên Provider Web App (Catalogue trả); Search giữ key để dùng sau. Không mở PQ-69 |
| I8 | Mẫu key ảnh phòng | 🔍 D04 chưa có mẫu. Ví dụ đang khác nhau: Kafka catalog `rooms/lotus/cover.webp`, contract `.../media/rooms/{id}/1.webp`, PMS draft `.../rooms/{id}/1.jpg` | Đề xuất mẫu §3.3; khi duyệt thì sửa ví dụ Kafka catalog và PMS draft (đuôi `.webp`). Ví dụ contract là URL minh họa, CP không phân tích URL nên không cần sửa |
| I9 | Ai ghép URL, biến cấu hình | 🔍 Search, Event Notification, PMS Integration cũng ghép URL, nhưng registry chỉ gán `R2_*_PUBLIC_URL` cho Account, Catalogue. Contract dùng một domain mẫu `pp.roomscanner.example/media/...` | Đề xuất mở rộng phạm vi hai biến base URL cho ba service trên (không phải secret, chỉ đọc). Domain thật do cấu hình quyết định |
| I10 | Consumer nào cần ảnh | 🔍 Booking (quote, reservation) và Rating không có trường ảnh trong contract hay D04. Search, Event, PMS Integration chỉ cần key | Ghi bảng §3.1; không service nào cần binary |
| I14 | ARCH-D02 | 🔍 Forum D07: R2 là hệ thống ngoài, nên Catalogue gọi R2 trực tiếp ở S8 là bằng chứng cho điều kiện (3); người dùng duyệt D20 (Catalogue) làm BE component #2 ngày 2026-12-02 | D20 dùng S8 làm bằng chứng và dùng lại tên component ảnh của D19 |
| - | S7 → S9 khớp D08, D09 | 🔍 Cạnh `account_r2`, `catalogue_r2`, `web_r2`, `cp_r2` của C4 02 và cạnh Profile, Property → R2 của C4 03 khớp ba sequence | Không phải sửa C4 02, C4 03 |

## 12. Phương án đã xét

| Phương án | Ưu | Nhược | Kết luận |
|---|---|---|---|
| **A. Upload qua backend, service sở hữu xử lý** (đang dùng) | Đúng G07: resize, nén ngay khi nhận; secret R2 chỉ ở backend; một chỗ kiểm quyền và giới hạn; R2 không bao giờ nhận file chưa kiểm | File đi qua Gateway và service, tốn băng thông và CPU của Máy 1, 2 | ✅ Giữ (SD11, G07) |
| B. Pre-signed URL, trình duyệt upload thẳng lên R2 | Gateway và service không chịu băng thông file | R2 nhận file gốc chưa kiểm; phải thêm bước xử lý sau upload (worker đọc lại từ R2, resize, ghi lại) và object tạm; thêm trạng thái "đang xử lý"; trái G07 về thời điểm resize | Không chọn. Muốn đổi thì cần rationale và PQ mới (AGENTS, Sprint 2 Planning) |
| C. Một Media Service riêng xử lý ảnh cho cả hai | Một chỗ xử lý ảnh | Thêm một service, một DB; đổi owner đã chốt ở D03; Account, Catalogue phải gửi binary sang service khác | Không chọn |

Sprint 2 Planning ghi việc so sánh này không bắt buộc để đạt điểm; bảng trên chỉ giải thích vì sao giữ A.

## 13. Truy vết requirement

| Requirement | Đáp ứng | Bằng chứng |
|---|---|---|
| PP-PROFILE-M01 (upload, tự resize + nén, hiển thị logo) | Account nhận, resize 256 x 256, nén WebP, ghi R2; Web App và CP hiển thị bằng URL | S7 bước 4 → 6, 12; S9; §8 |
| PP-ROOM-S05 (nhiều ảnh mỗi phòng, trả kèm chi tiết phòng) | 1 → 10 ảnh mỗi phòng, có thứ tự và ảnh bìa; chi tiết phòng trả `imageUrls` | S8; S9 bước 1 → 4 và 6 → 10 (PP-API-05 cùng request) |
| PP-SEARCH-S03 (listing của provider có ảnh) | Search giữ key, trả `imageUrls` trong PP-API-04 | S9 bước 6 → 11 |
| ARCH-D02 (liên quan) | Catalogue gọi R2 trực tiếp | S8 bước 6; Forum D07 |

## 14. Đề xuất chờ duyệt

Các mục 📝 dưới đây sẽ ghi thành **PQ-68** (team PP duyệt) trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]]. Theo yêu cầu của người dùng ngày 2026-12-01, D19 chỉ ghi trong folder này; sổ PQ **chưa** được cập nhật (§15).

| Mã | Đề xuất | Mục |
|---|---|---|
| I1 | Endpoint logo và ảnh phòng | §4, §5 |
| I2 | Loại file, 5 MB mỗi file, số file mỗi request, giới hạn body route ảnh ở Gateway | §8 |
| I3 | Xử lý đồng bộ, giới hạn 40 megapixel, bỏ EXIF, cắt giữa logo, chất lượng WebP 80 | §8 |
| I4 | Xóa bù và job dọn object mồ côi hằng ngày | §10 |
| I5, I6 | Không xóa object đã từng commit | §10 |
| I8 | Mẫu key ảnh phòng và `Cache-Control: immutable` | §3.3 |
| I9 | Ba service thêm dùng biến base URL | §11 |
| I12 | Mã lỗi ảnh | §9 |
| - | Cả lô ảnh trong một transaction | §5 |

## 15. Việc đồng bộ ra ngoài D19

Chưa làm, theo yêu cầu chỉ ghi trong folder D19. Làm cùng đợt khi mở PR hoặc sau khi PQ-68 được duyệt:

| Tài liệu | Việc | Người làm gợi ý |
|---|---|---|
| Sổ PQ (`02-pp-team.md`, dashboard, mã kế tiếp → PQ-69) | Ghi PQ-68 | Luong Chi Bach |
| [[technical-documents/c4/09-sequence-feature-flows\|C4 Note 09]], `technical-documents/c4/00-index.md` | Chuyển S7 → S9 thành `09-7`, `09-8`, `09-9` hoặc dẫn link tới folder này | Bach, Minh review |
| `design-rationales/architecture-design-rationales/14-image-flow-rationale.md` | Rationale cho §12 và các đề xuất | Bach |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|D01 Traceability]] | Ba dòng requirement trỏ tới D19, S7 → S9 | Bach, Minh (S2-14) |
| D04 Catalogue field guide | Mẫu key ảnh phòng (I8) | Bach |
| Kafka catalog, D18 PMS draft | Sửa ví dụ key, đuôi `.webp` (I8) | Bach; Hai cho PMS draft |
| [[technical-documents/devops/00-index\|DevOps registry]] | Phạm vi biến base URL (I9), biến giới hạn upload (I2) | Bach |
| D07 | Giới hạn body route ảnh ở Gateway (I2) | Tran Dinh Hai |
| Dependency Matrix, `01-overview.md`, Status Tracking, AGENTS §1 | Thêm D19 | Bach |
| D19 §8, §14 (I3, giới hạn điểm ảnh) | Ghi: logo WebP và JPEG progressive giới hạn 10 megapixel, JPEG baseline và PNG giữ 40 megapixel. Lý do: bộ đọc WebP (TwelveMonkeys) không giảm bộ nhớ khi subsampling (đo trên máy local: ảnh 40 megapixel cần khoảng 2,9 GB); JPEG progressive tốn thêm bộ nhớ ngoài heap. Kèm theo: Account `MaxRAMPercentage` 60 và `mem_limit` 1 GB. Tran Nhat Minh chốt 2026-12-25 khi sửa RC-02 của [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4). Ảnh phòng ở Catalogue dùng cùng bộ đọc, cần rà | Bach (owner D19); Hai cho Catalogue |

## 16. Vấn đáp

| Câu hỏi | Trả lời |
|---|---|
| Sao không cho trình duyệt upload thẳng lên R2 để giảm tải backend? | Requirement bắt resize và nén; nhóm đã chốt làm việc đó trong service sở hữu (G07) ngay khi nhận file. Upload thẳng thì R2 nhận file gốc chưa kiểm và phải thêm worker xử lý sau. Với vài chục ảnh ở demo, băng thông qua backend không đáng kể (§12) |
| Service khác có nhận file ảnh không? | Không. Kafka chỉ mang object key, REST chỉ trả URL. Ảnh chỉ đi giữa trình duyệt, Gateway, service sở hữu và R2 |
| Lỡ ghi R2 xong mà DB lỗi thì sao? | Rollback, xóa object vừa ghi; xóa không được thì job hằng ngày dọn object không ai trỏ tới. DB không bao giờ trỏ tới object chưa tồn tại |
| Đổi logo thì CP có còn thấy logo cũ không? | URL mới có key mới nên CP thấy logo mới khi nhận `provider-changed` qua Search. URL cũ vẫn chạy vì object cũ được giữ, để đơn CP đã lưu không bị ảnh hỏng |
| Hai provider tải ảnh cùng lúc cho một phòng thì sao? | Chỉ chủ phòng tải được; hai request cùng lúc của cùng chủ được chặn ở bước đếm lại trong transaction có khóa dòng phòng (SM-05 T5), request sau nhận `409` |
| R2 sập thì hệ thống còn dùng được không? | Dữ liệu nghiệp vụ vẫn chạy; ảnh không tải được và upload trả `503`. Đây là trade-off đã chấp nhận khi chọn R2 (D03 R9) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/01-image-flow-plan|D19 Plan]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R9 - G07: kho ảnh phòng và logo|D03 R9 - Kho ảnh]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle|SM-05]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide|Catalogue Field Guide]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-field-guide|Account Field Guide]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Message Catalog]]
- [[technical-documents/c4/02-container-provider-portal|C4 02]] · [[technical-documents/c4/03-container-frontend|C4 03]] · [[technical-documents/c4/09-sequence-feature-flows|C4 Note 09]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]]
