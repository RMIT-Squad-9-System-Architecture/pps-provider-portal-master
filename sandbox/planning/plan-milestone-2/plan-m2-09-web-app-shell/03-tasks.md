---
id: PLAN-M2-09
tags: [planning, milestone-2, epic, web-app, pps]
aliases: [PLAN-M2-09 Tasks]
created: 2026-12-20
updated: 2026-12-20
---
# 🖥️ PLAN-M2-09 - Việc của Epic M2-11

> [!abstract] TL;DR
> 4 user story. Sprint 5 (M2-11.1, M2-11.2) code xong, chờ merge [pps-provider-client#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/6) và kiểm. Sprint 6 (M2-11.3, M2-11.4) chưa bắt đầu.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/02-current-state|02 Hiện trạng]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/04-dod-and-test|04 Kiểm]]

## 1. Tổng quan

| US | Việc | Sprint | Giờ | Trạng thái |
|---|---|---|---|---|
| M2-11.1 #216 | App shell, routing, auth guard, responsive, logo | 5 | 4 h | 🟢 [pps-provider-client#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/5) merged, [pps-provider-client#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/6) chờ merge |
| M2-11.2 #217 | API client, state layer | 5 | 4 h | 🟢 Có sẵn, test ở [pps-provider-client#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/5) |
| M2-11.3 #218 | Headless components D12, D13 | 6 | [CẦN ĐIỀN] | 🟡 Một phần có sẵn |
| M2-11.4 #219 | Rà soát Nielsen | 6 | [CẦN ĐIỀN] | ⚪ Chưa làm |

## 2. M2-11.1 App shell, routing, auth guard

- **Đã làm:**
  - Header chạy ngang có lockup PP (mark trên điện thoại), chọn ngôn ngữ, nút icon đổi theme (mặt trời light, mặt trăng dark) và đăng xuất.
  - Sidebar quản trị, mục đang chọn là nền tint nhạt, chữ xanh; trên điện thoại thành drawer mở bằng nút ☰.
  - Router `/:lang/...`, route bảo vệ qua `RequireSession`; chưa đăng nhập về `/<lang>/login`; lỗi khác 401 hiện màn "dịch vụ gián đoạn" có logo, nút Thử lại.
  - `StandaloneFrame` cho trang đứng riêng; `EmptyState` cho trang chưa làm và 404.
- **Acceptance criteria:**
  - [x] Responsive mobile, desktop
  - [x] Thiếu token chuyển về trang đăng nhập
  - [x] Logo, màu, font theo Design Guideline
  - [ ] Kiểm trên app-pp sau khi có Gateway route và đăng nhập thật
- **Thêm trang mới (cho PIC Epic khác):** thêm path vào `src/router/paths.ts`, route trong `router.tsx` dưới `AppLayout`, mục menu trong `NAV` của `AppLayout.tsx`, khóa `nav.<tên>` ở 3 file locale.

## 3. M2-11.2 API client, state layer

- **Đã có:** `httpClient` (`src/http`) gắn Bearer token, `X-Request-Id`; 401 `TOKEN_EXPIRED` refresh một lần, các request song song dùng chung một lần refresh; GET thử lại một lần khi 503 hoặc mất mạng, ghi thì không; mọi lỗi thành `ApiError` có `code` để dịch qua `errors.<code>`.
- **Acceptance criteria:**
  - [x] Tầng UI / hook / service / state như D09
  - [x] Một API client gắn token, xử lý lỗi chung
- **Dùng thế nào:** `service/` của Epic gọi `httpClient.get/post/...` với path tương đối `/api/v1`; không gọi axios trực tiếp, không tự gắn token.

## 4. M2-11.3 Headless components (Sprint 6)

- **Có sẵn:** `useHeadlessTable` (phân trang, chọn dòng, polling), `useConfirm`, `useFormField`, `useActionButton`; `DataTable`, `ConfirmDialog`, `TextField`, `Button`.
- **Còn làm:** hai component nghiệp vụ D12 (Decision Panel duyệt booking, danh sách listing), badge trạng thái, select, tabs; đối chiếu `pp-03-components-*.svg`.
- **AC:** headless như D12, D13; trang duyệt booking (M2-07.3) dùng được.

## 5. M2-11.4 Rà soát Nielsen (Sprint 6)

- Kiểm ít nhất 8 trên 10 nguyên tắc, mỗi nguyên tắc một ảnh chụp và cách đạt, ghi vào note mới của plan này.
- Làm sau khi các trang chính (đăng nhập, phòng, booking) có dữ liệu thật.

## 6. Màn Tổng quan (dashboard, thêm 2026-12-20)

Trang chủ sau đăng nhập, `/dashboard`. Chỉ đọc dữ liệu sẵn có, không booking, không endpoint mới. Lý do chọn từng ô: [[design-rationales/frontend-design-rationales/04-provider-dashboard-rationale|Provider Dashboard Rationale]].

| Ô | Insight | Nguồn dữ liệu (API đã có) | Vì sao |
|---|---|---|---|
| Chỉ số 1 | Occupancy rate (công suất phòng) | `/branches`, `/listings?status=ACTIVE` | Chỉ số chuẩn ngành, biết ngay còn bao nhiêu phòng chưa bán |
| Chỉ số 2 | Average guest rating | `/ratings/me` | Điểm quyết định thứ hạng trên CP; kèm số lượt để biết độ tin cậy |
| Chỉ số 3 | PMS subscription (ngày còn lại) | `/pms/subscription` | Hết hạn là mất truy cập liên nền tảng (PP-PMS-S02); nhắc gia hạn khi ≤ 30 ngày |
| Biểu đồ 1 | Occupancy by branch (thanh ngang) | như chỉ số 1 | Thấy chi nhánh nào ế để chỉnh giá, giảm giá |
| Biểu đồ 2 | Ratings 5★ → 1★ (thanh ngang) | như chỉ số 2 | Phân bố cho biết điểm trung bình "đều" hay "phân cực" |

Đã bỏ theo yêu cầu: số booking, "Listings needing action" (phòng hết chỗ, thiếu ảnh, thiếu tiện nghi). Code: `pps-provider-client` commit `74451b3` (local, chưa push). Test: `screens.test.tsx` "dashboard: three KPIs and two horizontal bar charts".

## 7. Sửa code cho khớp M1 (từ PQ-1901 → PQ-1907, chốt 2026-12-20)

Nguồn: [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/05-pending-questions/02-closed-history|Closed History]]. Code ở `pps-provider-client` commit `35821d5` (local, chưa push): tsc, lint, build qua; vitest 48/48.

| # | Việc | PQ | Trạng thái |
|---|---|---|---|
| 1 | Ghi `total`, `sort` vào D12 §5 và D13 §3 | PQ-1901 | ✅ |
| 2 | Hỏi người làm Booking Service (D10) và Catalogue: API cursor trả `total`, nhận `sort=` | PQ-1901 | ⬜ chờ Luong Chi Bach hỏi |
| 3 | Bookings, Properties chuyển sang `useHeadlessTable` (cursor, "Xem thêm"); mock API sang cursor; bỏ `DataTable` nếu không dùng | PQ-1901 | ✅ |
| 4 | Tách Booking: `BookingRow`, `DecisionPanel`, `useBookingDetail`, `useBookingDecision`; đọc lại khi gặp `504` | PQ-1902 | ✅ |
| 5 | Bỏ `useT` khỏi 6 hook; `notices` mang mã khóa, Layout dịch | PQ-1903 | ✅ |
| 6 | Bỏ import `mocks/` ở hook auth và `AccountMenu`; rule lint chặn | PQ-1904 | ✅ |
| 7 | Chuông tính từ dữ liệu sẵn có, bỏ package `notification` và `/notifications`; ghi D09 §3 | PQ-1905 | ✅ |
| 8 | Thêm 2 rule oxlint: không import chéo package; Page, Layout không gọi service | PQ-1906 | ✅ |
| - | Khóa refresh giữa các tab | PQ-1907 | ⏸ chờ Account Service thật |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 FE Business]]
