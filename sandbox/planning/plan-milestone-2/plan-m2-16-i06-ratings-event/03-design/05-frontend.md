---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🖥️ PLAN-M2-16 - I06 Frontend

> [!abstract] TL;DR
> UI đã có đủ. Cần sửa một chỗ cho nút reload và 1 câu báo lỗi.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/00-index|03-design]]

## Route và màn

| Route | Màn |
|---|---|
| `/ratings` | 4 thẻ điểm, bảng bình luận |
| `/dashboard` | Ô điểm tổng, đọc `GET /ratings/me/saved`, không hỏi CP (PQ-1603) |

## Component và state

- [x] Mở màn và nút reload đều hỏi CP, nhận `202` thì hỏi lại; trong lúc chờ hiện bản đã lưu (PQ-1603)
- [x] CP không trả lời (`stale`, hoặc web hỏi lại hết lượt): hiện dòng "Chưa lấy được số mới từ Customer Portal, đang hiện số đã lưu."
- [ ] Bỏ nhánh mock trong `ratingService.ts`, giữ chữ ký hàm (DoD F1)

## Trạng thái rỗng, lỗi, loading

Đã có trong UI: khung chờ, "chưa có đánh giá", nút thử lại. Hạng mục chưa ai chấm thì CP gửi điểm `null`; PP trả `0` kèm số lượt 0 để UI không lỗi.

## i18n

Đã thêm câu dịch `en`, `vi`, `th` cho `RATING_UNAVAILABLE` và dòng báo số cũ. Câu phản hồi soạn sẵn hiện đúng chữ CP gửi, không dịch.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
