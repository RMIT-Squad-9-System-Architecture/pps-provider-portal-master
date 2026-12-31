---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-31
---
# PLAN-M2-14 - I04 Technical Debt

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index|PLAN-M2-14]]

**Plan trả nợ Sprint 6:** [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/00-index|PLAN-M2-43 I04-TD Nợ của Discounts]]

## Việc trễ sang Sprint 6

| Mã | Việc | Ảnh hưởng |
|---|---|---|
| TD-I04-01 | Trừ giảm giá Premium trong báo giá (M2-07.6) | Khách Premium vẫn trả đủ giá |

## Chỗ làm tắt và rủi ro

| Mã        | Việc                                                                                     | Ảnh hưởng                                          |
| --------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------- |
| TD-I04-02 | Màn Discounts trên bản web chung còn dùng mock                                           | ✅ Xong 2026-12-31: web thật dùng API thật. [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/03-rollout/01-verify-on-main\|Bằng chứng]] |
| TD-I04-03 | Phòng nhận thay đổi của gói qua outbox                                                   | Trễ vài giây sau khi sửa hoặc hủy gói              |
| TD-I04-04 | Nút xóa thẻ gói đã hủy chỉ ẩn thẻ trên trình duyệt đang dùng, vì SM-06 không có bước xóa | Mở bằng máy khác vẫn thấy thẻ trong mục gói đã hủy |
