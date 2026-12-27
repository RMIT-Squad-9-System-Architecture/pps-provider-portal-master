---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🖥️ PLAN-M2-13 - I03 Frontend

> [!abstract] TL;DR
> UI đã có đủ, `propertyService.ts` đã viết sẵn nhánh gọi API thật. Việc còn lại là bỏ mock và sửa vài chỗ lệch.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/00-index|03-design]]

## Route và màn

| Route | Màn |
|---|---|
| `/properties` | Tab Phòng (mặc định), tab Chi nhánh |
| `/properties/rooms/:id` | Room detail |

## Component và state

Giữ nguyên `ui → hook → service → http`. Việc phải làm khi nối API:

- [x] Nhãn giá sang USD, dữ liệu mock theo USD (nhánh `fix/hai/s5-29-price-usd`)
- [ ] Bỏ nhánh mock trong `propertyService.ts`, giữ chữ ký hàm (DoD F1)
- [x] Đường dẫn `/rooms`, `/locations/cities` (PQ-1305)
- [x] Ô loại giường bắt buộc (PQ-1301)
- [x] Bỏ ô "Available now" khỏi form; danh sách vẫn hiện số trống (PQ-1303)
- [x] Mock dùng đúng 12 thành phố của contract (PQ-1302)

## Trạng thái rỗng, lỗi, loading

Đã có trong UI mock. Đã thử với API thật ở local: danh sách, tìm, tạo chi nhánh, tạo phòng, sửa, tiện nghi, lưu trữ.

## i18n

Thêm câu dịch `en`, `vi`, `th` cho 3 mã lỗi mới ở note API. Tên thành phố do backend trả: tiếng Việt cho VN, tiếng Thái kèm tiếng Anh cho TH.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
