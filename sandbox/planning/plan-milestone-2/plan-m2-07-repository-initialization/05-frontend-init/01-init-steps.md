---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, frontend, branding]
aliases: [Frontend Init Steps]
created: 2026-12-12
updated: 2026-12-12
---
# 🎨 Các bước init frontend (§5)

> [!abstract] Tóm tắt
> Bảy bước: người dùng tạo repo, Claude init Vite, cấu trúc tầng D09, branding, mock account pool, font.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-frontend-init/00-index|Task 3 Frontend]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 5. Frontend: `pps-provider-client`

**Người làm:** bạn tạo repo và clone (bước 1); **Claude init code** khi bắt đầu đợt init (người dùng giao 2026-12-12). Branding lấy từ [[documents/system-branding/00-index|System Branding]] (AGENTS §3l).

1. Bạn làm §3 bước 1 → 2, báo đường dẫn repo đã clone.
2. Claude: `npm create vite@latest . -- --template react-ts`, rồi `npm i react-router-dom @reduxjs/toolkit react-redux axios` và thư viện headless đã chọn (Radix, Base UI hoặc shadcn).
3. Claude tạo cấu trúc tầng theo D09 §4, D12, D13: `main/ router/ security/ layout/ pages/ state/ http/ config/ util/ locales/ assets/`, `headless/`, `reusable/`, và 7 gói `components/<gói>/{ui,hook,service,model}`.
4. Claude đưa branding vào code:

| Nguồn trong `documents/system-branding/` | Vào repo |
|---|---|
| Guideline §3.1, §3.3, §3.4 (màu PP, neutrals, blue scale) | Biến CSS theme `light` và `dark` (`src/styles/tokens.css`), component chỉ dùng biến, không hard-code mã màu |
| Guideline §4, §4.1 (Inter + Noto Sans Thai, 8 style chữ, tabular numbers) | Biến font và lớp chữ; tối đa 3 weight một màn hình |
| Guideline §5 (lưới 4pt, radius, elevation) | Biến spacing, radius, shadow |
| Guideline §7 (button 32/40/48, text field, badge, icon 2px) | Style mặc định cho component headless |
| `media-assets/roomscanner-ui-v2/logo-assets/pp-*-{light,dark}.svg` | Copy vào `src/assets/brand/`, dùng nguyên file, không vẽ lại |
| `pp-02-tokens.svg`, `pp-03-components-*.svg` | Đối chiếu khi viết token và style, không đưa vào bundle |

5. Claude thêm account pool cho mock account (quyết định 7), file `.env.example` (`VITE_API_BASE_URL=http://localhost:8080`), Dockerfile (§6.3).
6. Font: stack `"Inter", "Noto Sans Thai", system-ui, sans-serif`, tự host qua `@fontsource/inter`, `@fontsource/noto-sans-thai` (Guideline §4.1, PQ-806 ✅); kiểm chữ Thái không bị cắt trong input, badge.
7. Bạn làm §3 bước 3 → 6, review PR của Claude.
