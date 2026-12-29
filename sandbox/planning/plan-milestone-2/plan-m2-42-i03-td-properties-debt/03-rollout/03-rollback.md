---
id: PLAN-M2-42
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I03
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# ↩️ I03-TD - Rollback

> [!abstract] TL;DR
> Deploy lại tag trước. Database không cần quay lại.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/00-index|Rollout]]

GitHub Actions của `pps-deploy` → deploy → Run workflow, chọn service và tag cũ.

| Service | Tag trước đợt này |
|---|---|
| Catalogue | `sha-c0cb74f` |
| Search | `sha-1da11d6` |
| Client | `sha-4489616` |

| Tình huống | Làm |
|---|---|
| Catalogue bản mới lỗi | Trước khi quay lại, chờ hết phòng "đang lưu trữ". Bản cũ không đọc câu trả lời của Booking, nên phòng đang chờ sẽ bị Booking từ chối đơn mãi. Phòng nào còn kẹt thì sửa thông tin phòng một lần: bản cũ gửi lại `ACTIVE` và phòng mở lại |
| Phòng kẹt ở "đang lưu trữ" | Bấm lưu trữ lần nữa để Catalogue hỏi lại Booking. Vẫn kẹt thì xem tin dồn của group `pp-booking-vn`, `pp-booking-th`, `pp-catalogue-vn`, `pp-catalogue-th`, rồi xem topic `.dlt` |
| Log báo phòng đã lưu trữ mà còn booking | Khe hở ở QA-01 mục 7. Đơn của khách vẫn còn trong Booking; Luong Chi Bach báo provider xử lý đơn đó |
| Nghi job R2 xóa nhầm | Tắt công tắc xóa thật rồi deploy lại Catalogue. File đã xóa trên R2 **không lấy lại được**, nên bước xem danh sách trước khi bật là bắt buộc |

## Tìm phòng đang chờ

Chạy ở `catalogue_vn` và `catalogue_th` trước khi quay lại Catalogue. Có 0 dòng thì quay lại được ngay.

```sql
SELECT r.room_id, r.name
FROM room_listing r
JOIN LATERAL (
    SELECT o.payload FROM outbox_message o
    WHERE o.topic = 'pp.catalogue.listing-changed' AND o.aggregate_id = r.room_id
    ORDER BY o.seq DESC LIMIT 1
) latest ON latest.payload ->> 'archiving' = 'true';
```

Giải thích dấu `archiving`: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05 điểm 1]].
