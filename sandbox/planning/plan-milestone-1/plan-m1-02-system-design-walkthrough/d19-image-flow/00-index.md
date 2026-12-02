---
id: PLAN-M1-02
design: D19
tags: [moc, planning, milestone-1, design-walkthrough, image-flow, object-storage, pps]
aliases: [PLAN-M1-02 D19, Image Flow, Luồng ảnh và logo]
---
# D19 - Image Flow: logo và ảnh phòng - Mục lục

> [!abstract] Phạm vi
> **🟡 Có walkthrough và ba sequence (2026-12-01), chờ review và PQ-68.** Task S2-35 ([#111](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/111)): ghi lại và kiểm tra luồng upload, xử lý, lưu trữ và chia sẻ tham chiếu của logo provider và ảnh phòng, có sequence Excalidraw. Đây là task thiết kế, không viết code, và **không chọn lại** kiến trúc upload: R2, hai bucket, service sở hữu tự resize và nén đã chốt từ D03 (SD11) và G07. Chỗ còn thiếu ghi là đề xuất 📝; đổi cơ chế upload hoặc đổi service xử lý ảnh phải có rationale và Pending Question.
>
> **Requirement:** PP-PROFILE-M01, PP-ROOM-S05, PP-SEARCH-S03 (kèm ARCH-D02 theo Forum D07) · **Owner:** Luong Chi Bach · **Hạn:** 01/12/2026 23:59 · **Kết luận phụ thuộc:** làm được ngay, không phải chờ bên nào; chỉ cần phối hợp review (xem plan §7)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/01-image-flow-plan\|D19 Plan]] | Baseline đã chốt, luồng nháp, 14 gap I1 → I14, đầu ra và nơi ghi, các bước, phân tích phụ thuộc (chờ hay độc lập), PQ dự kiến, DoD |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough\|D19 Walkthrough]] | Ai nhận, xử lý, lưu, giữ key; giải thích từng bước S7 → S9; quyền, giới hạn file, lỗi, vòng đời object; kết quả kiểm nhất quán I7 → I14; phương án đã xét; truy vết; đề xuất chờ PQ-68; việc đồng bộ ra ngoài D19 |
| 03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/03-s7-logo-upload-sequence.excalidraw\|S7 - Upload logo]] | Sequence Excalidraw: Account nhận, resize 256 x 256, ghi R2 rồi lưu key; nhánh lỗi; hiển thị |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/04-s8-room-image-upload-sequence.excalidraw\|S8 - Upload ảnh phòng]] | Sequence Excalidraw: Catalogue kiểm phòng, resize 1600 px và thumbnail 400 px, ghi R2, transaction tối đa 10 ảnh; nhánh lỗi |
| 05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/05-s9-image-read-sequence.excalidraw\|S9 - Đọc ảnh]] | Sequence Excalidraw: Provider Web App và Customer Portal nhận URL, tải thẳng từ R2 |

Ba sequence là bản trong folder D19 (người dùng yêu cầu chỉ ghi trong folder này, 2026-12-01). Việc đưa vào C4 Note 09 và các tài liệu khác ở walkthrough §15.

## 📥 Đầu vào đã chốt

D19 chỉ ghi lại các nguồn dưới đây. **Ai sửa nguồn thì sửa D19 trong cùng PR** theo bảng ở [[AGENTS#6.11. D19 phụ thuộc tài liệu khác: đổi nguồn thì sửa D19 cùng đợt|AGENTS §6.11]].

| Nguồn | Nội dung | Trạng thái |
|---|---|---|
| D03 SD11, R9 | Cloudflare R2, hai bucket `pp-provider-logos` (Account) và `pp-room-images` (Catalogue), mỗi service một access key, đọc bằng URL công khai không hết hạn (CP P1) | ✅ Người dùng chọn 2026-11-24 |
| D01 G07 (PQ-19) | Resize và nén **trong service sở hữu** trước khi ghi lên R2 | ✅ 2026-11-24 |
| D04 | `provider_profile.logo_object_key` (WebP 256 x 256), `room_image.object_key` (1600 px), `thumbnail_object_key` (400 px); Search giữ `logo_object_key`, `cover_thumbnail_key`, `image_object_keys` | ✅ ERD v0.2.1 (PR #102) |
| SM-05 T4, T5 | Xóa ảnh là soft delete và giữ object; tải ảnh: file lên R2 trước, rồi một transaction đếm dưới 10 ảnh, ghi `room_image` và outbox | ✅ |
| D18 R16 (PR #116) | Phòng khách nhìn thấy có 1 đến 10 ảnh; chưa có ảnh thì Search không trả và PMS chưa đăng | ✅ Merge 2026-11-30 |
| D08, D09 | Account, Catalogue ghi R2; Web App và CP tải ảnh thẳng từ R2; dữ liệu nghiệp vụ đi qua Gateway | ✅ (PQ-58) |
| Kafka catalog | `ProviderChanged.logoObjectKey`, `ListingChanged.imageObjectKeys` (tối đa 10, có thứ tự), `coverThumbnailKey` | ✅ Có trong catalog |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#R9 - G07: kho ảnh phòng và logo|D03 R9 - Kho ảnh]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|Rationale D02/D03 (SD11)]]
- [[technical-documents/c4/09-sequence-feature-flows|C4 Note 09 - Feature Flow Sequences]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]] - R2 là hệ thống ngoài (ARCH-D02)
- [[meeting-minutes/sprint-2-30-11-2026/01-2026-11-30-sprint-planning|Sprint 2 Planning]] - nguồn task S2-35
