---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, code-review, pps]
domain: I03
status: Draft
created: 2026-12-26
updated: 2026-12-26
---
# 📝 PLAN-M2-13 - I03 Comment pps-provider-client#9

> [!abstract] TL;DR
> 1 comment nên sửa. Đã đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-provider-client#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9), commit `8fb4420` |
| Task | S5-28, 29, 30, 39, 40, 45, 49 (phần màn) |
| Đã đọc | Code màn, hook, service, kiểu dữ liệu, câu dịch. CSS, mock và test chỉ đọc lướt |
| Điểm ổn | Đường dẫn, tham số, tên trường khớp API của Catalogue, Booking, Rating. Lệnh sửa gói và booking gửi `If-Match`. Tải ảnh mất kết nối thì đọc lại phòng trước khi gửi lại |
| Chưa kiểm | Không tự chạy test; dựa vào CI xanh. Màn vẫn dùng mock nên chưa kiểm với API trên server |

## Comment

| Mã    | File:dòng                                  | Khía cạnh | Mức        | Vấn đề                                                                                                                                                                                                           | Đề xuất sửa                                                                                                                              | Link PR | Trạng thái | Reply của Tran Dinh Hai | Approve |
| ----- | ------------------------------------------ | --------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- | ----------------------- | ------- |
| RC-01 | `ratingService.ts:35`, `RatingHome.tsx:28` | K1, K6    | 🟡 Nên sửa | CP không trả lời sau mọi lần hỏi thì màn Ratings hiện số cũ như bình thường, không báo lỗi. Giờ lấy chỉ có giờ và phút, nên số của hôm qua trông như của hôm nay. SM-12 T4 yêu cầu báo lỗi và có nút yêu cầu lại | Vẫn hiện số cũ, kèm thông báo chưa lấy được số mới và nút thử lại. Giờ lấy thêm ngày khi không phải hôm nay. Làm cùng RC-01 của Rating#6 | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9#discussion_r5060432749) | Đã đăng 2026-12-26, tên trên PR là I03-RC12 |                         |         |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Nợ kỹ thuật I03]]
