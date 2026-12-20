---
id: PLAN-M2-09
tags: [planning, milestone-2, epic, web-app, branding, pps]
aliases: [PLAN-M2-09 Current State]
created: 2026-12-20
updated: 2026-12-20
---
# 🖥️ PLAN-M2-09 - Hiện trạng so với Design Guideline

> [!abstract] TL;DR
> Đối chiếu code `pps-provider-client` với [[documents/system-branding/01-roomscanner-design-guideline|Design Guideline Brand v2]] ngày 2026-12-20. Token màu, font, logo file đã đúng từ trước; thiếu logo trên header, khung cho màn lỗi phiên, empty state. Phần thiếu đã sửa ở [pps-provider-client#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/6). Ảnh chụp từ bản local có mock đăng nhập.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/01-overview|01 Overview]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/03-tasks|03 Việc]]

## 1. Bảng đối chiếu

| Guideline | Yêu cầu | Trước 2026-12-20 | Sau [pps-provider-client#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/6) |
|---|---|---|---|
| §3 Màu | Token PP light, dark; khối đậm chữ trắng | ✅ `tokens.css` đúng bảng §3.1, §3.3 | ✅ |
| §4 Font | Inter + Noto Sans Thai, 3 weight | ✅ tự host qua `@fontsource` | ✅ |
| §5 Spacing, card | Lưới 4pt, card viền 1px không bóng | ✅ token có | ✅ |
| §6 Logo | Dùng file `logo-assets`, clear space ≥ ½ ô | ⚠️ chỉ ở sidebar, không có trên header; mất hẳn trên điện thoại | ✅ lockup trên header, mark trên điện thoại; bản nền trong suốt, R navy (light) / trắng (dark), ghi ở guideline §6 |
| §6 Logo dark | Bản dark theo theme | ❌ login chọn theo hệ điều hành, lệch khi bấm đổi theme | ✅ theo theme của app |
| §3.1, §7 Trạng thái đang chọn | Tint nhạt + chữ xanh (đổi 2026-12-20) | ⚠️ khối xanh đặc, chói trên nền tối | ✅ sidebar: nền tint + chữ xanh, không vạch; tab Booking: tint + viền 1px |
| §7 Màn lỗi | Có khung, thông báo cụ thể | ❌ thẻ trơn, không logo | ✅ khung có logo, tiêu đề + mô tả |
| §7 Empty state | Không để trang trống trơn | ❌ một dòng chữ | ✅ thẻ "Sắp có" |
| §4 Cỡ chữ | Thang chữ §4 | ⚠️ Body 14 px, người dùng thấy nhỏ | ✅ nâng một bậc rồi phóng toàn bộ 1.25x (Body 20, Label 18, H1 40; spacing, control, icon theo), chốt 2026-12-20, ghi ở guideline §4, §5, §7 |
| Ngôn ngữ | Đổi ngôn ngữ dễ nhận | ⚠️ ô chọn thô của trình duyệt | ✅ nút quả địa cầu (icon một màu như sun/moon) + mã EN/VI/TH mở menu, tên ngôn ngữ ghi bằng chính tiếng đó (đã thử cờ, người dùng bỏ 2026-12-20) |
| Placeholder | Thẻ trạng thái dễ thấy | ⚠️ dòng chữ lệch trên | ✅ thẻ lỗi, trống, 404 căn giữa vùng nội dung |
| Responsive | Dùng được trên điện thoại | ❌ sidebar cố định 240 px | ✅ drawer (từ [pps-provider-client#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/5)) |
| §7 Icon | Icon một màu theo màu chữ | ❌ nút theme, đăng xuất ghi chữ dài | ✅ icon mặt trời (light), mặt trăng (dark), đăng xuất; chữ giữ làm tooltip và `aria-label`. Icon do team chọn từ SVG Repo là icon đặc (fill), guideline §7 ghi nét 2px không fill: chấp nhận, đổi bộ icon nét nếu cần đồng bộ ở M2-11.3 |

## 2. Ảnh chụp sau khi sửa

Desktop, light, trang Bookings:
![[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/assets/desktop-light-bookings.png]]

Menu ngôn ngữ:
![[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/assets/desktop-light-lang-open.png]]

Desktop, dark, tiếng Việt, trang chưa làm:
![[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/assets/desktop-dark-properties-vi.png]]

Trang đăng nhập, dark:
![[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/assets/desktop-dark-login.png]]

Trang 404:
![[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/assets/desktop-light-404.png]]

Điện thoại 390 px, dark, tiếng Thái:
![[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/assets/mobile-dark-bookings-th.png]]

Điện thoại, menu mở:
![[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/assets/mobile-light-menu-open.png]]

## 3. Vì sao app-pp vẫn hiện màn "Dịch vụ tạm gián đoạn"

App gọi `POST /api/v1/auth/refresh` để lấy lại phiên, nhưng Gateway chưa có route và Account chưa có API đăng nhập (trả 404). Màn này đúng theo D09; sẽ hết khi xong M2-01.1 và M2-02.3. Trong lúc chờ, xem giao diện bằng bản local có mock (xem [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/04-dod-and-test|04 Kiểm]]).

## 🔗 Liên kết kiến thức
- [[documents/system-branding/01-roomscanner-design-guideline|RoomScanner Design Guideline]]
- [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/03-tasks|03 Việc]]
