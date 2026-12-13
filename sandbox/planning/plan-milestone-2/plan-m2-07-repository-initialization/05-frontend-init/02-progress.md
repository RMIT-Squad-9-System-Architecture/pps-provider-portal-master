---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, frontend, progress]
aliases: [Frontend Progress]
created: 2026-12-12
updated: 2026-12-12
---
# 🎨 Tiến độ pps-provider-client (§5.1)

> [!abstract] Tóm tắt
> Đã push `main` + `develop` 2026-12-12; lint, build, test xanh. Còn bảo vệ nhánh và chạy trong Compose local.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-frontend-init/00-index|Task 3 Frontend]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 5.1. Tiến độ pps-provider-client

> [!success] Đã init và push 2026-12-12
> Commit `fcda3d2` `chore: init provider client` lên `main`, nhánh `develop` tạo từ `main` và đặt làm nhánh mặc định (repo private). Người dùng yêu cầu push thẳng commit khởi tạo thay vì mở PR. Kiểm local: `npm run lint` (oxlint, có luật tầng), `npm run build`, `npm test` (2 test headless table, H5 và H6) đều xanh.

| Bước | Trạng thái |
|---|---|
| §3.1 → 3.2 Tạo repo private, clone về `codebase/` | ✅ Người dùng |
| §3.3 Commit khởi tạo lên `main`, tạo `develop`, đặt `develop` mặc định | ✅ 2026-12-12 |
| §3.4 Bảo vệ nhánh `develop`, `main` | ⬜ Người dùng làm trên GitHub |
| §3.5 PR template | ✅ `.github/pull_request_template.md` |
| §3.6 Workflow CI trên PR | ✅ `.github/workflows/ci.yml` (lint, build, test, `docker build`); chưa chạy vì chưa có PR |
| §5.2 Vite react-ts, Router, Redux Toolkit, Axios, thư viện headless | ✅ Chọn **Radix UI** (`radix-ui`) cho primitive có focus trap (Dialog); hành vi headless của D13 là hook tự viết |
| §5.3 Cấu trúc tầng D09 §4 | ✅ Luật H2, FE-L02, HttpUtil không import Security/State chặn bằng oxlint `no-restricted-imports` |
| §5.4 Branding: token light/dark, logo | ✅ `src/styles/tokens.css`, logo copy nguyên từ `logo-assets/` |
| §5.5 Account pool mock, `.env.example`, Dockerfile | ✅ `src/mocks/accountPool.ts` (bật bằng `VITE_USE_MOCK_AUTH=true`) |
| §5.6 Font Inter + Noto Sans Thai tự host | ✅ Noto Sans Thai đăng ký bằng `FontFace` có `unicode-range` Thái (file CSS của Fontsource không có `unicode-range`) |
| i18n F11 (`/:lang`, `en.ts`, `vi.ts`, `th.ts`, `useT`) | ✅ Mỗi ngôn ngữ một chunk |
| `docker build` và healthcheck | ⬜ Chưa kiểm: Docker daemon trên máy chưa chạy |
| Chạy trong Compose local `pps-deploy` | ⬜ Chờ repo `pps-deploy` |
| Port, biến vào DevOps registry | ⬜ |

Khác mẫu §6.3: image runtime dùng `nginxinc/nginx-unprivileged:1.27-alpine` để chạy user không phải root (DoD), nghe port **3000** theo §2; Dockerfile nhận thêm `VITE_USE_MOCK_AUTH` (mặc định `false`).
