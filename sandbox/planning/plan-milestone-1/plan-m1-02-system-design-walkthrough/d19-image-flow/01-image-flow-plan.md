---
id: PLAN-M1-02
design: D19
tags: [planning, milestone-1, design-walkthrough, image-flow, object-storage, dependency, pps]
aliases: [D19 Plan, Image Flow Plan, Kế hoạch luồng ảnh]
status: In Progress
created: 2026-12-01
---
# 🖼️ D19 - Kế hoạch thiết kế luồng ảnh: logo và ảnh phòng (S2-35)

> [!abstract] TL;DR
> Kiến trúc lưu ảnh **đã chốt** (R2, hai bucket, service sở hữu tự resize và nén, chỉ trao đổi object key), nhưng chưa có sequence end-to-end và còn 14 chỗ thiếu hoặc lệch (I1 → I14): endpoint upload, giới hạn file, thứ tự ghi và object mồ côi, mẫu key ảnh phòng, nơi ghép URL, thumbnail cho PP-SEARCH-S03. Kế hoạch: ghi baseline, vẽ **ba sequence** S7 → S9 vào bộ C4 09 có sẵn, ghi đề xuất vào walkthrough D19 và Rationale 14, mở **PQ-68** cho team duyệt. **Không phải chờ bên nào**: mọi đầu vào đã có trên `main`; CP chỉ cần hỏi nếu bước kiểm contract (I7, I9) tìm ra chỗ lệch.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/00-index|🏠 D19 Index]] · ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh và phạm vi]] |
| 2 | [[#2. Baseline đã chốt]] |
| 3 | [[#3. Luồng hiện tại suy ra từ baseline]] |
| 4 | [[#4. Gap và kiểm tra nhất quán (I1 → I14)]] |
| 5 | [[#5. Đầu ra và nơi ghi]] |
| 6 | [[#6. Các bước thực hiện]] |
| 7 | [[#7. Phụ thuộc - chờ hay độc lập]] |
| 8 | [[#8. Pending Questions dự kiến]] |
| 9 | [[#9. Đối chiếu Definition of Done]] |
| 10 | [[#10. Rủi ro]] |

## 1. Bối cảnh và phạm vi

| Hạng mục | Giá trị |
|---|---|
| Task | S2-35 · [#111](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/111) · Sprint 2 (30/11 → 05/12/2026) · nguồn [[meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning\|Sprint 2 Planning]] mục 5 |
| Owner · Reviewer | Luong Chi Bach · [CẦN ĐIỀN] (gợi ý ở §7.3) |
| Hạn | 01/12/2026 23:59 |
| Requirement | PP-PROFILE-M01 (Medium: upload logo, **tự resize + nén**, hiển thị) · PP-ROOM-S05 (Simplex: nhiều ảnh mỗi phòng, trả kèm chi tiết phòng) · PP-SEARCH-S03 (Simplex: listing của provider đã chọn có **ảnh**) |
| Liên quan | ARCH-D02: R2 là hệ thống ngoài ([[assignment-requirements/forum-qna/discussion-07/03-interpretation\|Forum D07]] #3), nên luồng ảnh là một lý do Catalogue đạt 3/3 |
| Cấp độ | Không có ID Ultimo cho ảnh; giữ cả ba ID trên, không hạ cấp (AGENTS §3b) |

**Trong phạm vi:**

1. Sequence end-to-end: upload logo; upload nhiều ảnh phòng (resize, nén, thumbnail); đọc và hiển thị ảnh.
2. Ai nhận file, ai xử lý, lưu ở đâu, service và database nào giữ tham chiếu nào, frontend và consumer lấy ảnh ra sao.
3. Khẳng định: giữa các service chỉ có **object key và metadata** (REST hoặc Kafka), không có binary.
4. Quyền, giới hạn file, xử lý lỗi, object mồ côi ở mức đủ để developer biết phải làm gì.

**Ngoài phạm vi:** code; chọn lại nhà cung cấp kho ảnh; đổi sang pre-signed URL hoặc đổi service xử lý ảnh (chỉ ghi là phương án đã xét, §4 I13); CDN hay image proxy.

## 2. Baseline đã chốt

Chỉ ghi lại và kiểm tra nhất quán, không mở lại.

| # | Điểm | Nội dung | Nguồn | Trạng thái |
|---|---|---|---|---|
| B1 | Kho ảnh | Cloudflare R2, External System, S3 API | D03 R9, SD11 | ✅ 2026-11-24 |
| B2 | Bucket và quyền | `pp-provider-logos` chỉ Account ghi; `pp-room-images` chỉ Catalogue ghi; mỗi service một access key theo bucket; frontend không giữ secret R2 | SD11, [[technical-documents/devops/00-index\|DevOps registry]] | ✅ |
| B3 | Đọc ảnh | Bucket public-read, URL công khai **không hết hạn** = base URL + object key; trình duyệt và CP tải thẳng, CP được cache | CP P1 2026-11-24 | ✅ |
| B4 | Nơi resize, nén | Trong service sở hữu, trước khi ghi R2 | D01 G07, PQ-19 | ✅ |
| B5 | Kích thước | Logo WebP 256 x 256; ảnh phòng WebP 1600 px; thumbnail 400 px | D04 field guide Account, Catalogue | ✅ |
| B6 | Tham chiếu trong DB | `provider_profile.logo_object_key`; `room_image.object_key`, `thumbnail_object_key`, `sort_order`, kích thước; Search: `logo_object_key`, `cover_thumbnail_key`, `image_object_keys` | D04 (ERD v0.2.1, PR #102) | ✅ |
| B7 | Mẫu key logo | `providers/{providerId}/logo-{uuid}.webp` | D04 Account field guide | ✅ |
| B8 | Vòng đời ảnh phòng | T5 tải ảnh: file lên R2 trước, rồi một transaction khóa `room_listing`, đếm dưới 10, ghi `room_image` + outbox. T4 xóa: soft delete, giữ object cho `listing_snapshot` của archive | SM-05 | ✅ |
| B9 | Số ảnh | 1 → 10 ảnh mỗi phòng khách thấy; 0 ảnh thì Search không trả, PMS chưa đăng | D18 R16, PR #116 | ✅ Merge 2026-11-30 |
| B10 | Kafka | `pp.account.provider-changed` mang `logoObjectKey`; `pp.catalogue.listing-changed` mang `imageObjectKeys` (có thứ tự, tối đa 10), `coverThumbnailKey` | [[technical-documents/external-systems/01-pp-kafka-message-catalog\|Kafka catalog]] | ✅ |
| B11 | Container | Account → R2 "Stores provider logos"; Catalogue → R2 "Stores room images"; Web App, CP → R2 "Loads public images" | [[technical-documents/c4/02-container-provider-portal\|C4 02]] (D08) | ✅ |
| B12 | Frontend | Profile, Property Components tải ảnh từ R2 qua HTTPS; mọi dữ liệu khác qua Gateway | [[technical-documents/c4/03-container-frontend\|C4 03]] (D09, PQ-58) | ✅ |
| B13 | Contract CP | Trả CP `logoUrl` (hoặc `null`) và `imageUrls` (1 → 10, ảnh đầu là bìa), tức URL chứ không phải key | Contract `pp-provided/01-search-catalogue.md` (PR #3) | ✅ Cần fetch bản mới nhất khi kiểm |
| B14 | PMS contract | `provider.logoUrl`, `imageUrls` (1 → 10 URL không hết hạn) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|D18 PMS draft]] | 📝 Squad 10 chưa xác nhận |
| B15 | Deploy | CSP `img-src` tới domain ảnh R2 | D15 §5 | ✅ |

## 3. Luồng hiện tại suy ra từ baseline

Các sơ đồ dưới là **nháp để lập kế hoạch** (AGENTS §3a.7: Mermaid trong plan chỉ để lập kế hoạch). Bản chính thức vẽ Excalidraw ở bước 4 của §6.

### 3.1. Upload logo (S7 dự kiến)

```mermaid
sequenceDiagram
    autonumber
    actor P as Provider
    participant W as Provider Web App
    participant G as API Gateway
    participant A as Account Service
    participant R as Cloudflare R2
    participant D as Account DB shard
    participant K as Kafka
    P->>W: Chọn file logo
    W->>G: POST logo, multipart, JWE
    G->>A: Chuyển tiếp tới instance Account
    A->>A: Kiểm loại, kích thước, resize 256 x 256, WebP
    A->>R: PutObject providers/id/logo-uuid.webp
    A->>D: Cập nhật logo_object_key + outbox
    A-->>W: 200, logoUrl
    D-->>K: Relay provider-changed, logoObjectKey
    W->>R: GET logo qua URL công khai
```

### 3.2. Upload nhiều ảnh phòng (S8 dự kiến)

```mermaid
sequenceDiagram
    autonumber
    actor P as Provider
    participant W as Provider Web App
    participant G as API Gateway
    participant C as Catalogue Service
    participant R as Cloudflare R2
    participant D as Catalogue DB shard
    participant K as Kafka
    participant S as Search Service
    P->>W: Chọn 1 đến n ảnh
    W->>G: POST ảnh phòng, multipart, JWE
    G->>C: Chuyển tiếp
    C->>D: Kiểm phòng thuộc provider, Active, còn chỗ
    C->>C: Mỗi ảnh: resize 1600 px + 400 px, WebP
    C->>R: PutObject bản lớn và thumbnail
    C->>D: Khóa room_listing, đếm dưới 10, INSERT room_image + outbox
    C-->>W: 201, danh sách ảnh và URL
    D-->>K: Relay listing-changed, imageObjectKeys
    K-->>S: Cập nhật document và cover_thumbnail_key
```

### 3.3. Đọc và hiển thị (S9 dự kiến)

| Consumer | Nhận gì | Từ đâu | Tải ảnh thế nào |
|---|---|---|---|
| Provider Web App | URL logo, URL ảnh phòng | Account, Catalogue qua Gateway (REST) | Trình duyệt `GET` thẳng R2 |
| Customer Portal | `logoUrl`, `imageUrls` | Search qua Kafka `rs.search.*`, Catalogue qua PP-API-01 | CP tải thẳng R2, được cache |
| Search Service | Object key | Kafka `provider-changed`, `listing-changed` | Không tải; ghép URL khi trả CP |
| Event Notification | `logoObjectKey` | Search (top providers) | Không tải; ghép URL khi gửi CP |
| PMS Integration | Object key | Kafka từ Account, Catalogue | Không tải; ghép URL khi đăng lên PMS (B14) |
| Booking | Không cần ảnh | - | - (sẽ kiểm lại ở I10) |

**Kết luận cần ghi rõ trong walkthrough:** binary chỉ đi một chặng (trình duyệt → Gateway → service sở hữu → R2) và một chặng đọc (R2 → trình duyệt hoặc CP). Giữa các service chỉ có key.

## 4. Gap và kiểm tra nhất quán (I1 → I14)

Ký hiệu: 📝 đề xuất (đưa vào PQ-68) · 🔍 kiểm tra nhất quán, sửa tài liệu nếu lệch · ✅ chỉ ghi lại.

| Mã | Chỗ thiếu hoặc lệch | Hiện trạng | Hướng xử lý | Loại |
|---|---|---|---|---|
| I1 | Endpoint upload | D09 chỉ có tiền tố route `/providers/**`, `/rooms/**`; chưa có endpoint ảnh | Đề xuất: `PUT /providers/me/logo`, `POST /rooms/{roomId}/images` (multipart, nhiều file), `DELETE /rooms/{roomId}/images/{imageId}`, `PUT /rooms/{roomId}/images/order` | 📝 |
| I2 | Giới hạn file | Chưa có loại file, dung lượng, số file mỗi request; Gateway chưa có giới hạn body cho route upload | Đề xuất: JPEG, PNG, WebP, kiểm bằng magic bytes; số MB mỗi file và tổng request; số file mỗi request không vượt số chỗ còn lại (R16). Giới hạn ở Gateway là phần D07 (Hai) | 📝 |
| I3 | Xử lý ảnh nằm ở component nào, đồng bộ hay bất đồng bộ | G07 chỉ nói "trong service sở hữu" | Giữ owner (không đổi). Đề xuất xử lý **đồng bộ** trong request (ảnh nhỏ, demo), các bước: decode, bỏ EXIF, resize, mã hóa WebP. Tên component đề xuất `ImageProcessor`, `ObjectStorageClient` | 📝 |
| I4 | Object mồ côi | T5 ghi R2 trước DB: DB lỗi thì object còn trên R2 mà không ai trỏ tới | Đề xuất: xóa bù ngay khi transaction lỗi; job định kỳ dọn object không có trong DB quá một khoảng thời gian | 📝 |
| I5 | Đổi logo | Key có `uuid` nên URL mới không bị cache cũ; chưa nói object cũ xử lý thế nào | Đề xuất: giữ object cũ tới khi `provider-changed` đã phát và qua một khoảng an toàn cho cache CP, rồi xóa | 📝 |
| I6 | Xóa ảnh phòng | T4 giữ object cho snapshot archive | Ghi lại; đề xuất chỉ dọn object khi không còn `room_image` hay snapshot nào trỏ tới | ✅ + 📝 |
| I7 | Thumbnail cho PP-SEARCH-S03 | Search có `cover_thumbnail_key`; contract CP chỉ có `imageUrls` (bản 1600 px) | Kiểm contract mới nhất: danh sách dùng ảnh nào. Nếu cần `thumbnailUrl` thì đó là sửa contract → hỏi CP (PQ-69 dự kiến) | 🔍 |
| I8 | Mẫu key ảnh phòng | D04 chỉ có mẫu key logo. Ví dụ đang lệch: Kafka `rooms/lotus/cover.webp`, contract `media/rooms/{id}/1.webp`, PMS draft `.../1.jpg` | Đề xuất mẫu `rooms/{roomId}/{imageId}.webp` và `rooms/{roomId}/{imageId}-thumb.webp`; sửa ví dụ cho khớp (đuôi `.webp`) | 🔍 + 📝 |
| I9 | Ai ghép URL, biến cấu hình | Registry chỉ gán `R2_*_PUBLIC_URL` cho Account, Catalogue; Search, Event, PMS Integration cũng ghép URL | Đề xuất: mọi service trả URL ra ngoài dùng cùng biến base URL; bổ sung phạm vi trong registry; đối chiếu domain mẫu trong contract | 🔍 + 📝 |
| I10 | Consumer nào cần ảnh | Bảng §3.3 | Rà Booking, Rating có cần ảnh không; khẳng định không service nào cần binary | 🔍 |
| I11 | Quyền upload, xóa | `providerId` trong JWE (D07), phòng phải Active (T5), key R2 riêng (B2) | Ghi lại thành bảng quyền | ✅ |
| I12 | Lỗi | Chưa có mã lỗi cho ảnh | Đề xuất: `422 IMAGE_INVALID`, `413` khi quá dung lượng, `409 ROOM_IMAGE_LIMIT`, `503` + `Retry-After` khi R2 lỗi; R2 lỗi không làm hỏng dữ liệu vì DB chỉ ghi sau | 📝 |
| I13 | Cơ chế upload | Qua backend (B4 suy ra) | **Không đổi.** Ghi pre-signed URL là phương án đã xét và vì sao không chọn (resize phải chạy trong service theo G07; frontend upload thẳng thì cần thêm bước xử lý sau và object tạm). Team muốn đổi thì mở PQ riêng | ✅ |
| I14 | ARCH-D02 | Forum D07, D10: Catalogue đạt 3/3 nhờ R2 và đường Gateway; người dùng duyệt D20 (Catalogue) làm BE component #2 ngày 2026-12-02 | Ghi trong walkthrough là bằng chứng giao tiếp ngoài của Catalogue; D20 dùng lại tên component ảnh của D19 | 🔍 |

## 5. Đầu ra và nơi ghi

**Tiến độ 2026-12-01:** người dùng yêu cầu chỉ ghi trong folder D19. Đã làm O1 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|walkthrough]]) và O2 (ba sequence `03`, `04`, `05` trong folder này thay vì `technical-documents/c4/`); kiểm O4 xong, không phải sửa C4 02, C4 03; I7 không cần hỏi CP nên không mở PQ-69. O3, O5 → O10 chưa làm, danh sách ở walkthrough §15.

| # | Tài liệu | Việc | Loại |
|---|---|---|---|
| O1 | `d19-image-flow/02-image-flow-walkthrough.md` | Walkthrough đầy đủ: §2 baseline, §3 luồng, §4 gap đã xử lý, bảng quyền, bảng lỗi, bảng consumer, tách rõ ✅ / 📝 / ❓ | Mới |
| O2 | `technical-documents/c4/09-7-sequence-logo-upload.excalidraw.md`, `09-8-sequence-room-image-upload.excalidraw.md`, `09-9-sequence-image-read.excalidraw.md` + SVG | Ba sequence theo `c4-rules/`, lifeline cấp container như D14 | Mới, **thêm vào bộ 09 có sẵn** |
| O3 | [[technical-documents/c4/09-sequence-feature-flows\|C4 Note 09]] và `technical-documents/c4/00-index.md` | Thêm mục S7 → S9 vào note có sẵn, không tạo note sequence thứ hai | Sửa |
| O4 | C4 02 view 1, view 2 và [[technical-documents/c4/03-container-frontend\|C4 03]] | Đối chiếu nhãn cạnh R2; chỉ sửa nếu lệch với sequence | Kiểm |
| O5 | `design-rationales/architecture-design-rationales/14-image-flow-rationale.md` + index | Bối cảnh, I1 → I13, phương án đã xét (gồm pre-signed URL), trade-off, trạng thái | Mới |
| O6 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|D01 Traceability]] | Ba dòng PP-PROFILE-M01, PP-ROOM-S05, PP-SEARCH-S03 trỏ tới D19 và S7 → S9 | Sửa |
| O7 | D04 field guide Catalogue, Kafka catalog, contract mẫu | Mẫu key ảnh phòng (I8), sửa ví dụ | Sửa nếu I8 được duyệt |
| O8 | [[technical-documents/devops/00-index\|DevOps registry]] | Phạm vi biến base URL (I9), biến giới hạn upload (I2) ở dạng đề xuất | Sửa |
| O9 | Sổ PQ: `02-pp-team.md`, dashboard, mã kế tiếp | PQ-68 (và PQ-69 nếu cần) | Sửa |
| O10 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix\|Dependency Matrix]], `01-overview.md`, [[sandbox/status-tracking\|Status Tracking]] (dòng PLAN-M1-02), AGENTS §1 | Thêm D19 | Sửa |

## 6. Các bước thực hiện

Theo quy trình AGENTS §6.1. Thời lượng là ước tính để kịp hạn 23:59.

| Bước | Việc | Xong khi | Ước tính |
|---|---|---|---|
| 1 | Tạo nhánh `feature/bach/d19-image-flow-S2-35` từ `origin/main`; fetch repo contract (PR #3) | Có bản contract mới nhất để kiểm I7, I8, I9 | 10 phút |
| 2 | Kiểm nhất quán I7 → I10, I14 trên tài liệu ở §2 | Danh sách chỗ lệch kèm file và dòng | 40 phút |
| 3 | Viết walkthrough O1, chốt phần đề xuất I1 → I6, I8, I9, I12 | Developer trả lời được: file đi đâu, ai xử lý, khi nào lưu key, service khác nhận gì, tải ảnh thế nào, lỗi ra sao | 1.5 giờ |
| 4 | Vẽ S7, S8, S9 bằng script Excalidraw (O2) theo `c4-rules/01` → `04` và checklist [[obsidian-skills/obsidian-skills/06-excalidraw-generation-pitfalls\|06 Excalidraw Pitfalls]] | Text id 8 ký tự, `json` không nén, không chữ đè, mở thử trong Obsidian | 2 giờ |
| 5 | Cập nhật C4 Note 09, c4 index (O3), kiểm O4 | Không còn hai nơi mô tả khác nhau | 20 phút |
| 6 | Viết Rationale 14 (O5), traceability (O6), registry (O8) | Mỗi đề xuất có lý do và phương án loại | 40 phút |
| 7 | Mở PQ-68 (O9); cấp mã theo AGENTS §6.0 (fetch, kiểm mọi nhánh) | Dashboard và mã kế tiếp đã đổi | 15 phút |
| 8 | Ghi cùng đợt O10; `grep -c compressed-json` ra 0; commit, push, mở PR, gắn reviewer | PR mở, issue #111 In Progress → In Review | 20 phút |

## 7. Phụ thuộc - chờ hay độc lập

### 7.1. Kết luận

**D19 độc lập: bắt đầu được ngay, không có đầu vào nào đang chờ.** Mọi quyết định nền (B1 → B15) đã nằm trên `main`. Các bên dưới chỉ ảnh hưởng tới **review** hoặc **đồng bộ sau**, không chặn việc viết và vẽ.

### 7.2. Bảng phụ thuộc

| Bên | D19 cần gì | Chặn? | Cách xử lý |
|---|---|---|---|
| D03, D04, D08, D09, SM-05, Kafka catalog | Baseline B1 → B12 | ✅ Không chặn, đã chốt | Dùng thẳng |
| D18 R16 (Tran Dinh Hai) | Giới hạn 1 → 10 ảnh | ✅ Không chặn, PR #116 đã merge | Dùng thẳng |
| Team PP | Duyệt đề xuất I1 → I6, I8, I9, I12 (PQ-68) | 🟡 Không chặn việc viết; chặn việc ghi "đã chốt" | Ghi nhãn 📝 tới khi team duyệt |
| Tran Nhat Minh (D14, C4 Note 09; S1-22, S2-14 traceability) | Thêm S7 → S9 vào bộ sơ đồ Minh đang giữ | 🟡 Phối hợp | Báo trước, mời Minh review; giữ quy ước vẽ của D14 (lifeline container, nhãn ngắn) |
| Tran Dinh Hai (D07 Gateway, D15 CSP) | Giới hạn body ở Gateway (I2), breaker cho R2 (I12) | 🟡 Phối hợp | D19 ghi đề xuất; sửa D07, D15 do Hai làm sau, ghi việc vào handoff |
| S2-06 component #2 Catalogue (Forum D07) | Tên component ảnh nếu Catalogue được vẽ L3 | 🟡 Theo dõi | D19 chỉ đề xuất tên (I3); S2-06 dùng lại nếu chọn Catalogue |
| Team CP (contract PR #3) | Chỉ khi I7 hoặc I9 cần sửa contract (ví dụ thêm `thumbnailUrl`) | ⚪ Có điều kiện | PP và CP tự quyết, không đợi giảng viên; contract hiện có `logoUrl`, `imageUrls` nên mặc định không phải sửa |
| Squad 10 (PMS contract) | Sửa ví dụ `.jpg` → `.webp` (I8) | ⚪ Không chặn | Chỉ là ví dụ trong bản nháp D18; báo cùng lượt review PMS |
| Giảng viên | Không có câu hỏi nào về ảnh | ✅ Không chặn | Không cần hỏi; Sprint Planning đã nói so sánh pre-signed URL không bắt buộc |

### 7.3. Sơ đồ phụ thuộc

```mermaid
flowchart LR
    B["Baseline đã chốt<br/>D03 D04 D08 D09<br/>SM-05 R16 Kafka"] --> D19["D19 Image Flow<br/>S2-35"]
    D19 --> PQ["PQ-68<br/>team PP duyệt"]
    D19 --> C9["C4 Note 09<br/>S7 S8 S9"]
    D19 --> R14["Rationale 14"]
    C9 -. "review" .-> MINH["Minh<br/>D14, traceability"]
    D19 -. "đề xuất" .-> HAI["Hai<br/>D07 Gateway, D15"]
    D19 -. "chỉ khi lệch" .-> CP["CP<br/>contract PR #3"]
    D19 -. "dùng lại tên" .-> S206["S2-06<br/>component Catalogue"]
    style B fill:#1E8449,stroke:#145A32,color:#ffffff
    style D19 fill:#1F618D,stroke:#154360,color:#ffffff
    style PQ fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style C9 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style R14 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style MINH fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
    style HAI fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
    style CP fill:#fdedec,stroke:#922B21,color:#1a1a1a
    style S206 fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
```

Nét liền là đầu ra của D19; nét đứt là bên cần phối hợp, không chặn. **Reviewer gợi ý:** Tran Nhat Minh (S7 → S9 nằm trong bộ C4 09 của D14).

## 8. Pending Questions dự kiến

Nội dung câu hỏi sẽ nằm trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] (AGENTS §3c.7). Mã kế tiếp trên `main` hiện là **PQ-68**; kiểm lại mọi nhánh trước khi ghi (AGENTS §6.0).

| Mã dự kiến | Nhóm | Nội dung | Điều kiện mở |
|---|---|---|---|
| PQ-68 | Team PP | Duyệt đề xuất D19: endpoint (I1), giới hạn file (I2), xử lý đồng bộ và tên component (I3), object mồ côi (I4, I5, I6), mẫu key (I8), biến base URL (I9), mã lỗi (I12) | Luôn mở |
| PQ-69 | Team CP | Thêm `thumbnailUrl` hoặc đổi domain mẫu trong contract | Chỉ khi bước 2 tìm ra lệch ở I7, I9 |

## 9. Đối chiếu Definition of Done

| DoD của #111 | Đáp ứng bằng |
|---|---|
| Sequence Excalidraw theo `c4-rules/`, sửa sơ đồ có sẵn thay vì tạo bản trùng | O2, O3, O4 (thêm vào bộ C4 09; chỉ sửa C4 02, 03 nếu lệch) |
| Cập nhật design note, rationale, traceability tới ba requirement | O1, O5, O6, O7, O8 |
| Tách rõ đã chốt, đề xuất, câu hỏi mở; cập nhật PQ và status tracking | Ký hiệu ✅ / 📝 / ❓ trong O1; O9, O10 |
| PR được review và merge vào `main` | Bước 8; reviewer [CẦN ĐIỀN] |

## 10. Rủi ro

| Rủi ro | Ảnh hưởng | Cách giảm |
|---|---|---|
| Hạn trong ngày, vẽ ba sequence tốn thời gian | Trễ hạn | Vẽ S8 trước (đủ ba requirement), S7 dùng lại bố cục S8, S9 có thể là bảng + sơ đồ nhỏ |
| Đề xuất bị hiểu là đã chốt | Sai report (AGENTS §3g.3) | Mọi mục I-đề xuất mang nhãn 📝 PQ-68 |
| Sửa vào tài liệu người khác (C4 09, D07) | Conflict nhánh | Chỉ thêm mục mới ở C4 09; phần D07, D15 ghi việc cho Hai thay vì tự sửa |
| Contract local cũ (bản 2026-11-24) | Kiểm I7 → I9 sai | Fetch PR #3 trước bước 2 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/00-index|D19 Index]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle|SM-05 Branch room image lifecycle]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide|Catalogue Service Field Guide]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-field-guide|Account Service Field Guide]]
- [[technical-documents/c4/09-sequence-feature-flows|C4 Note 09]] · [[technical-documents/c4/02-container-provider-portal|C4 02]] · [[technical-documents/c4/03-container-frontend|C4 03]]
- [[c4-rules/00-index|C4 Rules]] · [[obsidian-skills/obsidian-skills/05-excalidraw|Excalidraw]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]]
