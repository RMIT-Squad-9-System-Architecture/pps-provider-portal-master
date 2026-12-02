---
id: PLAN-M1-02
design: D20
tags: [moc, planning, milestone-1, design-walkthrough, c4, catalogue, pps]
aliases: [PLAN-M1-02 D20, D20 Catalogue Component, BE Component Catalogue]
---
# D20 - BE Component - Catalogue Service - Mục lục

> [!abstract] Phạm vi
> Component diagram của **Catalogue Service**: chi nhánh, listing phòng và tiện nghi, archive phòng, ảnh phòng, gói giảm giá, danh sách thành phố. Đây là backend component diagram thứ hai của ARCH-D02, **thay cho** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index|D11]] (người dùng duyệt 2026-12-02), vì [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]] yêu cầu giao tiếp trực tiếp với Customer Portal, và [[assignment-requirements/forum-qna/discussion-10/03-interpretation|Forum D10]] xác nhận đường qua API Gateway là trực tiếp. Sơ đồ chưa qua team review.
>
> **Requirement:** ARCH-D02, PP-ROOM-S01 → S06, PP-ROOM-M01, PP-DISCOUNT-S01, S02, PP-API-01, BE-U02, BE-U03 · **Đầu ra cuối:** `technical-documents/c4/` với số file `10`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough\|Catalogue Walkthrough]] | Chín mục: thành phố, chi nhánh, phòng, ảnh, archive, giảm giá, đồng bộ qua Kafka, khi hỏng, độ phủ |
| 10 | [[technical-documents/c4/10-component-catalogue-service\|C4 L3 - Catalogue Service]] | Đặc tả: ARCH-D02, element, quan hệ, spec, 7 mục thảo luận, checklist |
| 10 | [[technical-documents/c4/10-component-catalogue-service.excalidraw\|Sơ đồ đầy đủ]] ([SVG](../../../../../technical-documents/c4/10-component-catalogue-service.excalidraw.svg)) | 22 component. Bản tham chiếu |
| 10-0 | [[technical-documents/c4/10-catalogue-service-view-0-overview.excalidraw\|View 0 - Tổng quan]] ([SVG](../../../../../technical-documents/c4/10-catalogue-service-view-0-overview.excalidraw.svg)) | Ba luồng chính, thấy cả CP và R2 |
| 10-1 | [[technical-documents/c4/10-catalogue-service-view-1-places.excalidraw\|View 1 - Thành phố và chi nhánh]] ([SVG](../../../../../technical-documents/c4/10-catalogue-service-view-1-places.excalidraw.svg)) | Đường từ Customer Portal |
| 10-2 | [[technical-documents/c4/10-catalogue-service-view-2-rooms.excalidraw\|View 2 - Phòng và giảm giá]] ([SVG](../../../../../technical-documents/c4/10-catalogue-service-view-2-rooms.excalidraw.svg)) | Phòng, tồn kho, giảm giá, job nền |
| 10-3 | [[technical-documents/c4/10-catalogue-service-view-3-images.excalidraw\|View 3 - Ảnh phòng]] ([SVG](../../../../../technical-documents/c4/10-catalogue-service-view-3-images.excalidraw.svg)) | Đường tới Cloudflare R2 |

Lý do chọn Catalogue: [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]].

## 🧭 Vì sao report dùng D20 thay D11

> [!success] Đã duyệt (2026-12-02)
> Người dùng duyệt việc thay D11 bằng D20 ngày 2026-12-02. Team chưa review sơ đồ. Report viết đây là quyết định đã duyệt; người dùng cũng duyệt các phần từng ghi 📝 trong D20 cùng ngày; chúng dựa trên D05, D06 (PQ-48, PQ-52, team PP duyệt 2026-11-30) và đề xuất của D19 (PQ-68 vẫn mở trong sổ PQ), nên D20 sửa theo khi PQ-68 đổi (AGENTS §3g).

**Yêu cầu.** ARCH-D02 bắt nộp **đúng hai** backend component diagram. Mỗi module hoặc service được chọn phải có component giao tiếp với nhau, tương tác với subsystem partner **và** với một hệ thống bên ngoài. Sơ đồ thứ nhất là Booking (D10), nên D11 và D20 tranh nhau chỗ thứ hai.

**Điều đã thay đổi.** [[assignment-requirements/forum-qna/discussion-07/02-answers|Forum D07]], giảng viên trả lời: *"we require direct communication"* và *"the Payment Service indeed does not directly talk to the partner system, so that should not be selected"*. Cùng câu trả lời xếp PMS và storage ngoài on-premise vào hệ thống bên ngoài. Partner của Provider Portal vì vậy chỉ là Customer Portal.

| Điều kiện ARCH-D02 | D11 - PMS Integration | D20 - Catalogue |
|---|---|---|
| Component giao tiếp với nhau | ✅ | ✅ |
| Trực tiếp với Customer Portal | ❌ Chỉ tới được CP qua Booking | ✅ CP gọi danh sách thành phố qua API Gateway (PP-API-01); giảng viên xác nhận ([[assignment-requirements/forum-qna/discussion-10/03-interpretation|Forum D10]]) |
| Hệ thống bên ngoài | ✅ PayPal, Shared PMS | ✅ Cloudflare R2 |

**Vì sao không giữ D11.** D11 coi Shared PMS là partner. Theo Forum D07, PMS là hệ thống bên ngoài, nên D11 không còn đường nào đáp ứng điều kiện partner. PQ-15 từng loại Catalogue vì "không gọi hệ thống ngoài"; lý do đó không còn đúng khi storage ngoài on-premise được tính.

**Vì sao là Catalogue.** Search, Rating và Event Notification nói chuyện với CP qua Kafka nhưng không gọi hệ thống bên ngoài nào. Account có hệ thống bên ngoài nhưng không nói chuyện với CP. So sánh đầy đủ ở [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale#3. Lựa chọn khác|Rationale 15 §3]].

**Đánh đổi và rủi ro.**

- D20 đạt điều kiện partner vì giảng viên đã xác nhận (2026-12-02, [[assignment-requirements/forum-qna/discussion-10/03-interpretation|Forum D10]]) rằng lời gọi qua API Gateway, vốn chỉ forward request, vẫn là giao tiếp trực tiếp. Điều kiện này chỉ giữ khi Gateway không thêm service nghiệp vụ trung gian.
- Liên hệ với CP mỏng: một API đọc dữ liệu tham chiếu, CP giữ lại 24 giờ.
- Phương án dự phòng qua Kafka không còn cần. Forum D10 (b) xác nhận Kafka request/response cũng thỏa yêu cầu, nên đây là lựa chọn nếu sau này đổi ý, không phải điều kiện bắt buộc.
- Report mất hình phóng to phần PMS. Thiết kế D11 vẫn giữ nguyên trong repository và vẫn là đầu vào của D14; chỉ không nộp như sơ đồ thứ ba.

## 📥 Đầu vào

Cột Trạng thái là trạng thái của tài liệu nguồn, không phải của D20. D20 dùng cả các phần nguồn còn ghi 📝 và người dùng đã duyệt các phần đó trong D20 ngày 2026-12-02.

| Nguồn | Nội dung dùng | Trạng thái |
|---|---|---|
| ARCH-D02, Forum D07 | Đúng hai backend component diagram; ở Ultimo phải giao tiếp trực tiếp với partner và hệ thống ngoài; storage ngoài on-premise là hệ thống ngoài | ✅ Requirement |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03]] | Trách nhiệm của Catalogue, một instance, ba database, bucket `pp-room-images` | ✅ |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide\|D04 field guide Catalogue]] | Bảng `branch`, `room_listing`, `room_image`, `room_amenity`, `archived_room_listing`, `discount_package`, `city`, `country`, `room_directory` | ✅ ERD v0.2.1 |
| [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-05 Branch room image lifecycle\|SM-05]], [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package\|SM-06]] | Vòng đời chi nhánh, phòng, ảnh, gói giảm giá | 📝 theo HO-M1-03; R16 đã chốt |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06]] | Thứ tự ghi global và shard, outbox, topic và group | ✅ kho · 📝 giao thức (PQ-48, PQ-52) |
| [[technical-documents/sdd/01-edge-security-resilience\|SDD Edge]] | Route, timeout, rate limit, `X-Gateway-Auth` | ✅ PQ-61 |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough\|D19]] | Luồng upload ảnh phòng | 📝 đề xuất chờ PQ-68 |

Không còn điểm mở về việc chọn sơ đồ: người dùng duyệt D20 thay D11 ngày 2026-12-02 và PQ-15 đã sửa ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]]; câu hỏi về Gateway đã đóng bằng Forum D10. Các phần D20 từng ghi 📝 được người dùng duyệt 2026-12-02; PQ-48, PQ-52, PQ-68 của thiết kế gốc vẫn mở trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] và D20 sửa theo khi chúng đổi.

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/10-component-catalogue-service|C4 L3 - Catalogue Service]]
- [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]]
- [[technical-documents/c4/02-container-provider-portal|D08 Backend Container]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index|D11 PMS Integration]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[c4-rules/00-index|C4 Rules]]
