---
id: PLAN-M2-09
tags: [planning, milestone-2, epic, web-app, pps]
aliases: [PLAN-M2-09 Overview]
created: 2026-12-20
updated: 2026-12-20
---
# 🖥️ PLAN-M2-09 - Overview: Epic M2-11 để làm gì

> [!abstract] TL;DR
> M2-11 là **khung dùng chung của trang web provider** (repo `pps-provider-client`): layout có logo, menu, router, chặn trang khi chưa đăng nhập, một API client chung, state đăng nhập, component dùng lại. Các Epic khác (Account, Catalogue, Booking...) chỉ việc gắn trang của mình vào khung này. PIC: **Luong Chi Bach**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/02-current-state|02 Hiện trạng]]

## 1. Vì sao cần Epic riêng

Mọi trang đều cần cùng một layout, cùng cách gọi API, cùng cách xử lý đăng nhập và lỗi, cùng màu, font, logo. Làm một lần ở đây để:
- Mỗi PIC không tự làm một kiểu, giao diện không lệch nhau.
- Đổi branding hay đổi cách xử lý lỗi chỉ sửa một chỗ.
- Đúng tầng UI / hook / service / state của D09.

## 2. Gồm những gì

| Phần | Ở đâu trong repo | Ai dùng |
|---|---|---|
| App shell: header có logo, sidebar, vùng nội dung, thông báo | `src/layout/` | Mọi trang đã đăng nhập |
| Khung trang đứng riêng (login, lỗi phiên) | `src/layout/StandaloneFrame.tsx` | Account (đăng nhập, đăng ký, kích hoạt) |
| Router, tiền tố ngôn ngữ `/en`, `/vi`, `/th` | `src/router/` | Mọi Epic thêm route ở đây |
| Chặn trang khi chưa đăng nhập, refresh phiên | `src/security/` | Mọi route bảo vệ |
| API client chung (token, refresh, retry, lỗi chuẩn) | `src/http/` | Mọi `service/` của từng Epic |
| State dùng chung (phiên, provider, thông báo) | `src/state/` | Mọi Epic |
| Component dùng lại (Button, TextField, DataTable, ConfirmDialog, BrandLogo, EmptyState) | `src/reusable/`, `src/headless/` | Mọi trang |
| Token màu, font, spacing theo Brand v2 | `src/styles/tokens.css` | Mọi CSS |

## 3. Phạm vi theo sprint

| Sprint | US | Nội dung | Trạng thái |
|---|---|---|---|
| 5 | M2-11.1 #216 | App shell, routing, auth guard, responsive, logo theo branding | 🟢 Code xong: [pps-provider-client#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/5) đã merge, [pps-provider-client#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/6) chờ merge |
| 5 | M2-11.2 #217 | API client, state layer | 🟢 Có sẵn trên `main`, thêm test ở [pps-provider-client#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/5) |
| 6 | M2-11.3 #218 | Headless components D12, D13, dùng cho trang duyệt booking | 🟡 Một phần có sẵn (table, confirm, form field) |
| 6 | M2-11.4 #219 | Rà soát giao diện theo 10 nguyên tắc Nielsen, có ảnh chụp | ⚪ Chưa làm |

## 4. Không thuộc Epic này

- Nội dung từng trang (danh sách booking, form phòng, profile...): thuộc Epic của trang đó.
- Chữ "Sắp có" trên các trang Properties, Discounts, Ratings, PMS, Profile chỉ là chỗ trống chờ Epic tương ứng.
- Trang Bookings báo "Không kết nối được máy chủ" vì Booking Service chưa có API: việc của M2-07.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]]
- [[documents/system-branding/01-roomscanner-design-guideline|RoomScanner Design Guideline]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Frontend]]
