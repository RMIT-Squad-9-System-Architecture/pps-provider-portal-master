---
id: PLAN-M2-09
tags: [planning, milestone-2, epic, web-app, testing, pps]
aliases: [PLAN-M2-09 DoD and Test]
created: 2026-12-20
updated: 2026-12-20
---
# 🖥️ PLAN-M2-09 - Xong khi và cách kiểm

> [!abstract] TL;DR
> Checklist kiểm giao diện cho mọi PR đụng tới khung: desktop và điện thoại, light và dark, en, vi, th. Kiểm local bằng mock trước, app-pp sau.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/03-tasks|03 Việc]]

## 1. Chạy local với mock

```powershell
cd codebase\pps-provider-client
git checkout main; git pull
$env:VITE_USE_MOCK_AUTH = "true"; npm run dev
```

Mở http://localhost:5173, chọn tài khoản mẫu ở trang login. Điện thoại: F12 → Ctrl+Shift+M → chọn iPhone.

## 2. Checklist giao diện

| # | Kiểm | Desktop | Điện thoại |
|---|---|---|---|
| 1 | Logo PP trên header (lockup desktop, mark điện thoại), bấm logo về Bookings | [ ] | [ ] |
| 2 | Đổi theme: logo (nền trong suốt, R navy ↔ trắng) và màu đổi theo, logo không bị chìm | [ ] | [ ] |
| 3 | Mục menu và tab đang chọn là nền tint nhạt + chữ xanh (tab thêm viền 1px), không vạch trái, không khối đặc (cả light và dark) | [ ] | [ ] |
| 4 | Điện thoại: nút ☰ mở drawer, bấm link hoặc vùng tối thì đóng | - | [ ] |
| 5 | Đổi EN, VI, TH giữ nguyên trang; chữ Thái đủ dấu, không bị cắt | [ ] | [ ] |
| 6 | Trang chưa làm hiện thẻ "Sắp có"; đường dẫn sai hiện 404 có nút quay lại | [ ] | [ ] |
| 7 | Trang login có logo, đúng theme của app | [ ] | [ ] |
| 8 | Tab bằng bàn phím: thấy viền focus, có link "Skip to content" | [ ] | - |

## 3. Definition of Done của PR

- [ ] `npm run lint`, `npm test`, `npm run build` xanh (CI chạy lại khi mở PR).
- [ ] Không mã màu cứng trong component, chỉ token (guideline §8.4).
- [ ] Chữ mới có ở cả `en.ts`, `vi.ts`, `th.ts`.
- [ ] Ảnh chụp desktop + điện thoại gắn vào PR hoặc note 02.
- [ ] Merge xong: kiểm lại mục 1 → 7 trên app-pp (khi đăng nhập thật đã có).

## 4. Đóng US

| US | Đóng khi |
|---|---|
| M2-11.1 #216 | [pps-provider-client#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/6) merge + checklist §2 đạt ở local; kiểm lại app-pp khi có đăng nhập thật |
| M2-11.2 #217 | Đã đủ AC; đóng cùng #216 |
| M2-03.1 #176 | Mục 5 đạt |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-definition-of-done|PLAN-M2-08 Definition of Done]]
- [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/02-current-state|02 Hiện trạng]]
