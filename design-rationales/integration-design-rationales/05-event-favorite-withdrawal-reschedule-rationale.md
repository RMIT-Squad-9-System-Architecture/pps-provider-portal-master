---
tags: [design-rationale, integration, kafka, event-notification, milestone-1, pps]
aliases: [Event Favorite Withdrawal Rationale, Rationale tích hợp 05]
status: approved
created: 2026-11-30
---
# 🔗 Favorite bị rút hoặc đổi ngày - Design Rationale

> [!abstract] Tóm tắt
> Contract yêu cầu PP hủy lịch chưa publish khi CP gửi `REMOVED` và tính lại giờ publish khi CP gửi lại `ADDED` với ngày mới, nhưng SM-13 chỉ có chuyển trạng thái cho favorite mới. Rationale này bổ sung SM-13 T8 → T10 và chốt hủy bằng cách xóa dòng (PQ-66, Tran Nhat Minh 2026-11-30).

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/integration-design-rationales/00-index|Integration Rationale Index]] · ← Prev [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|PMS Shared Design D18]]

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | PP-EVENT-U01 🎁, PP-EVENT-U02 🎁, CP-EVENT-U03 |
| Contract | Contract 1.0.0 (PR #3), CP-API-05 và EXP-PP-11: `REMOVED` hủy thông báo chưa publish; `ADDED` cùng `favoriteId` với ngày đổi thì tính lại, PP thay bản ghi theo `favoriteId`; đã publish thì bỏ qua; `favoritedAt` giữ giá trị gốc |
| Lỗ hổng | SM-13 chỉ nhận `rs.event.favorite` ở T1 với điều kiện `favorite_id` chưa có, và T1 không xét `action` |
| Phát hiện | Rà trace test E6 của squad data model, CP PR #126, 2026-11-30 |

Ví dụ: sự kiện 12/04/2027, favorite ngày 12/12/2026, PP hẹn gửi 11/02/2027. CP dời sự kiện lên 12/03/2027 thì phải gửi ngày 11/01/2027; thiết kế cũ vẫn gửi 11/02, trễ một tháng và mang ngày cũ.

## 2. Quyết định

| # | Nội dung | Trạng thái |
|---|---|---|
| 1 | Lịch chưa publish: `REMOVED` hủy; `ADDED` với ngày mới thay dữ liệu sự kiện, tính lại `notify_rule` và `due_at`, giữ `favorited_at`. Đã publish: bỏ qua | Theo contract, SM-13 T8 → T10 |
| 2 | Hủy bằng cách **xóa dòng** `event_favorite_schedule` | ✅ Chốt (PQ-66) |
| 3 | Khi tính lại: `correlation_id = NULL`, `attempt_count = 0`, để response Search của lịch cũ bị T4 loại | ✅ Chốt (PQ-66) |
| 4 | Lịch `SKIPPED_EVENT_ENDED`, `DEAD_LETTERED` cũng là "chưa publish" nên được tính lại hoặc hủy | ✅ Chốt (PQ-66) |

Xóa dòng an toàn với khóa ngoại: `event_suggestion` chỉ được tạo cùng lúc chuyển sang `PUBLISHED` (SM-13 T4), nên lịch chưa publish không có dòng con.

## 3. Lựa chọn thay thế đã cân nhắc

| Lựa chọn | Lợi | Vì sao loại |
|---|---|---|
| Thêm trạng thái `CANCELLED` | Giữ lịch sử favorite đã rút | Sửa enum, vẽ lại ERD 08 và ERD tổng, CP phải chép lại phần PP vào squad data model; favorite lại cùng `favoriteId` cần thêm chuyển trạng thái từ `CANCELLED` |
| Giữ dòng, chặn lúc publish bằng cờ | Không đổi enum | Thêm cột nên vẫn phải sửa ERD; job vẫn quét dòng đã hủy |
| Không làm gì, dựa vào CP bỏ thông báo | Không tốn công | CP chỉ bỏ thông báo của favorite đã xóa; trường hợp đổi ngày vẫn gửi sai giờ và trái contract |

## 4. Trade-off và rủi ro

- Xóa dòng làm mất lịch sử favorite đã rút ở PP. CP vẫn giữ `event_favorite.status = REMOVED` và `removed_at`.
- Sau khi xóa, một `ADDED` cũ được phát lại sẽ tạo lịch mới nếu inbox không còn `messageId` đó. Giao thức inbox và replay team PP duyệt 2026-11-30 (PQ-52).
- Thứ tự các message dựa vào key `eventId`: cùng sự kiện vào cùng partition.

## 5. Tác động tới quality attributes

| Thuộc tính | Tác động |
|---|---|
| Functional correctness | Giờ publish theo ngày sự kiện mới nhất; favorite đã rút không còn lịch |
| Reliability | Message gửi lại không tạo thông báo thứ hai |
| Maintainability | Không đổi ERD, enum, topic hay contract |
| Auditability | Giảm: không còn dòng của favorite đã rút |

## 6. Trạng thái phê duyệt

`approved`. Tran Nhat Minh chọn phương án xóa dòng ngày 2026-11-30, kèm hai điểm ở mục 2 dòng 3 và 4. Note 17 trong CP PR #126 giao E6 cho Luong Chi Bach; Bách xem lại khi review, chưa có ghi nhận.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-13 Event favorite schedule|SM-13]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-field-guide|Field Guide 08]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|PQ-66]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/01-d04-data-model-handoff|D04 Handoff]]
