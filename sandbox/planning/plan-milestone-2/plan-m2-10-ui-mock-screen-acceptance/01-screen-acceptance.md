---
id: PLAN-M2-10
tags: [planning, milestone-2, frontend, mock, acceptance, pps]
aliases: [PLAN-M2-10 Screen Acceptance]
status: In Progress
created: 2026-12-20
updated: 2026-12-20
---
# ✅ PLAN-M2-10 Screen Acceptance

> [!abstract] TL;DR
> 9 màn (không có landing page), mỗi màn ghi route, ID SRS, domain Sprint 5 (PLAN-M2-08) và checklist. Nghiệm thu từng màn ở mock mode; tick "API" khi màn đã nối service thật.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/00-index|🏠 PLAN-M2-10]]

## 1. Chạy mock

```powershell
cd codebase/pps-provider-client
git switch feature/bach/s5-ui-mock-all
$env:VITE_USE_MOCK='true'; npm run dev
```

Mở `http://localhost:5173` (vào thẳng màn đăng nhập). Đăng nhập bằng tài khoản mock trong account pool: `owner.vn@example.test` (đủ dữ liệu VN), `owner.th@example.test` (TH, PMS chưa đăng ký), `owner.global@example.test` (trống, để xem empty state). Mật khẩu ở account pool hoặc `src/mocks/accountPool.ts`. Dữ liệu lưu trong trình duyệt; **Đặt lại dữ liệu mẫu** nằm trong menu tài khoản (icon người, góc phải header).

## 2. Bảng màn

| # | Màn | Route | ID SRS | Domain | UI mock | API |
|---|---|---|---|---|---|---|
| 1 | Privacy | `/privacy` (`/` chuyển thẳng vào app hoặc đăng nhập) | TD-08 | Khung app (PLAN-M2-09) | ✅ | ➖ tĩnh |
| 2 | Auth | `/login`, `/register`, `/activate` | PP-REG-S01→S04, M01→M03; PP-LOGIN-S01, M02 | I01 | ✅ | ⏳ |
| 3 | Profile | `/profile` | SRS 2.3; PP-ROOM-S06 (loại provider); logo cho PP-SEARCH-S02 | I01 | ✅ | ⏳ |
| 4 | Properties | `/properties` (tab Chi nhánh, Phòng) | PP-ROOM-S01, S02, S03 | I03 | ✅ | ⏳ |
| 5 | Room detail | `/properties/rooms/:id` | PP-ROOM-S03, S04, S05, S06, M01 | I03 | ✅ | ⏳ |
| 6 | Bookings | `/bookings` | PP-BOOK-S01, S02; PP-MONEY-S01; PP-ROOM-M02 | I05 | ✅ | ⏳ |
| 7 | Ratings | `/ratings` | PP-RATING-S01, M01, U01 | I06 | ✅ | ⏳ |
| 8 | Discounts | `/discounts` | PP-DISCOUNT-S01 (W2) | I04 | ✅ | ⏳ |
| 9 | PMS | `/pms` | PP-PMS-S01, S02 (mua, gia hạn; PayPal thật chờ TD-07) | I07 | ✅ | ⏳ |

Không có màn: Search (PP-SEARCH-*), Event (PP-EVENT-*), Gateway, Discovery. Phục vụ CP qua API, Kafka; nghiệm thu bằng Swagger hoặc message mẫu.

## 3. Checklist nghiệm thu từng màn

**0. Khung chung (mọi màn)**
- [ ] Header: logo, chuông thông báo có chấm số chưa đọc, ngôn ngữ, sáng/tối, menu tài khoản (Hồ sơ chỉ ở đây, không ở sidebar; đăng xuất)
- [ ] Bấm chuông: danh sách thông báo, bấm một dòng thì đánh dấu đã đọc và mở màn liên quan; "Đánh dấu đã đọc tất cả"
- [ ] Desktop (> 1024 px): nút thu gọn nằm ở đáy sidebar, sidebar không còn khoảng trống phía trên; thu thành dải icon và mở lại; tải lại trang vẫn nhớ
- [ ] Tablet (641-1024 px) và điện thoại (≤ 640 px): nút sidebar ở header, sidebar là drawer, chọn mục thì tự đóng
- [ ] Bảng: có tiêu đề cột, mọi cột căn trái; điện thoại hiện dạng thẻ; phân trang số trang + trước/sau + "1–10 trên N"
- [ ] Sắp xếp cột: bấm tiêu đề có icon z-a; chữ theo A→Z rồi Z→A, số theo lớn nhỏ; icon xoay theo chiều
- [ ] Bộ lọc: ô tìm bên trái, nút icon phễu mở thanh bên phải (right bar) chứa các ô chọn; nút hiện số bộ lọc đang bật; có "Xóa bộ lọc", "Xong"
- [ ] Ô chọn: mũi tên SVG thẳng hàng, mở ra thì lật lên; danh sách có dấu tick ở mục đang chọn
- [ ] Nút tải lại (icon reload) thay "Lấy bản mới" ở mọi màn, xoay một vòng mỗi lần bấm
- [ ] Nút tạo mới là dấu "+"; chuyển động nhẹ (subtle); bật "giảm chuyển động" trong hệ điều hành thì không còn xoay, trượt
- [ ] Không có chữ gạch chân ở đâu cả; mọi ngày dạng dd/mm/yyyy (giờ dạng dd/mm/yyyy HH:mm)
- [ ] Mọi cửa sổ (hộp thoại, right bar) đóng bằng nút X góc trên phải, cùng một kiểu
- [ ] Chữ dài bị cắt bằng "…" và có nút "Xem thêm" / "Thu gọn" (bình luận, địa chỉ chi nhánh, liên hệ và phòng trong booking)
- [ ] Right bar lọc: nút xóa bộ lọc (icon phễu gạch chéo) và nút xong (icon tick tròn)
- [ ] Khi tải: khung skeleton (thanh xám nhấp nháy) đúng hình nội dung, không còn chữ "Đang tải…"; bật giảm chuyển động thì hết nhấp nháy
- [ ] Giao diện tối: chữ sáng, đọc rõ (cả chữ trong nút, ô nhập, badge); góc các hộp bo nhẹ
- [ ] Mọi ô nhập có placeholder; không còn chữ kiểu "sprint sau", "mock mode"

**0b. Tổng quan (`/dashboard`)**
- [ ] Đăng nhập xong vào thẳng Tổng quan; menu trái có mục Tổng quan đầu tiên
- [ ] 3 ô: Công suất phòng (%, thanh), Điểm đánh giá trung bình (số và sao), Gói PMS (ngày còn lại, ngày hết hạn)
- [ ] 2 biểu đồ thanh ngang: Công suất theo chi nhánh, Đánh giá 5★ → 1★; rê chuột hoặc Tab vào một thanh thì hiện tooltip
- [ ] Không có số liệu booking; `global-owner` thấy trạng thái trống

**1. Privacy**
- [ ] `/` không có landing page: khách vào màn đăng nhập, đã đăng nhập vào Bookings
- [ ] `/privacy` nêu dữ liệu Google dùng (email, tên), mục đích, liên hệ

**2. Auth**
- [ ] Đăng ký thiếu trường bị báo; email có dấu chấm ở phần trước `@` bị từ chối (PP-REG-M02)
- [ ] Mật khẩu yếu, nhập lại không khớp, số điện thoại > 12 số bị báo
- [ ] Email trùng `owner.vn@example.test` bị từ chối
- [ ] Đăng nhập trước kích hoạt bị từ chối; mở link ở "Hộp thư mock" rồi đăng nhập được
- [ ] Màn đăng nhập, đăng ký, kích hoạt, privacy có thanh trên cùng đổi ngôn ngữ và sáng/tối
- [ ] Đăng nhập và đăng ký có ảnh nền khách sạn mờ, tối; khung đăng nhập rộng hơn, không còn ô "Tài khoản dùng thử"
- [ ] Một ô "Email hoặc số điện thoại": có `@` là email; `0905 123 456` hiểu là +84 (tiếng Thái mặc định +66); `+66 …`, `0066…` đọc đúng mã
- [ ] Ô mật khẩu có nút con mắt hiện/ẩn
- [ ] "Tiếp tục với Google" có logo Google; mock thì đăng nhập luôn, thật thì chuyển sang trang đăng nhập Google rồi quay về `/auth/google/callback` của web
- [ ] Sai mật khẩu 5 lần trong 60 giây thì báo khóa, kể cả trộn email và điện thoại

**3. Profile**
- [ ] Sửa điện thoại, quốc gia, địa chỉ, loại hình; tải lại trang vẫn giữ
- [ ] Tải logo lên, xóa logo bằng 2 nút icon (upload, remove)
- [ ] Có thẻ PMS: trạng thái, hạn dùng, link sang màn PMS (PP-PMS-S01)

**4. Properties**
- [ ] Nút "+" mở menu 2 mục: Phòng mới, Chi nhánh mới
- [ ] Tạo, sửa chi nhánh (icon bút); chỉ chọn được thành phố VN, TH; các thẻ chi nhánh cao bằng nhau
- [ ] Tab Phòng (mặc định) là bảng có ảnh, tìm theo tên; right bar lọc chi nhánh, xem phòng đã lưu trữ; sắp xếp cột; phân trang 10/trang
- [ ] Hộp thoại phòng mới: các ô thẳng hàng (nhãn "Giá (VND)" một dòng); kéo thả hoặc chọn ảnh, xem trước, bỏ ảnh
- [ ] Bấm Tạo: tạo phòng, ảnh tải lên lần lượt có thanh %, xong chuyển sang trang chi tiết có ảnh

**5. Room detail**
- [ ] Sửa giá, số lượng, số trống (trống > số lượng bị báo)
- [ ] Bật, tắt 4 tiện nghi (mỗi nút có icon: wifi, máy giặt, bếp, thú cưng); nút Lưu trữ có icon, rộng hơn
- [ ] Thêm nhiều ảnh (tải ngay, có thanh %), xóa ảnh bằng icon, tối đa 10; ảnh đầu là ảnh bìa
- [ ] Lưu trữ phòng còn đặt phòng bị chặn; phòng không còn đặt thì lưu trữ được và chỉ xem

**6. Bookings**
- [ ] Không còn 4 tab: trạng thái (Chờ duyệt, Đã xác nhận, Đã hủy, Lưu trữ, có số đếm) và chi nhánh nằm trong right bar; Chờ duyệt mới nhất lên đầu
- [ ] Tìm theo tên khách hoặc mã đặt phòng; sắp xếp Khách, Phòng, Ngày ở, Tổng tiền; cột Tổng tiền căn trái; phân trang 10/trang
- [ ] Hộp thoại booking: chữ không tràn sang cột khác, ngày ở không xuống dòng; nút Duyệt, Từ chối có icon
- [ ] Duyệt trừ số phòng trống; từ chối, hủy cần lý do
- [ ] Lưu trữ, khôi phục; booking hoàn tiền lỗi có nút gửi lại

**7. Ratings**
- [ ] 4 thẻ, 2 thẻ một hàng (1 cột ở điện thoại); điểm sao hiện số rồi 5 ngôi sao: điểm tổng và phân bố sao; 3 hạng mục với phản hồi soạn sẵn (số, %)
- [ ] Nút reload cập nhật giờ lấy; bình luận lọc theo số sao, sắp xếp điểm, khách, ngày; phân trang 5/trang

**8. Discounts**
- [ ] Nút "+" tạo gói; icon bút sửa gói (% 1-90, ngày kết thúc sau ngày bắt đầu)
- [ ] Thẻ gói gọn, thẳng hàng: tên và trạng thái, % lớn, bảng Hiệu lực / Áp dụng / Phòng
- [ ] Bảng chọn gói cho từng phòng: tìm phòng, right bar lọc chi nhánh và gói (kể cả "Không giảm giá"), sắp xếp, phân trang; trang chi tiết phòng hiện tên gói

**9. PMS**
- [ ] 2 thẻ cao bằng nhau: gói (200 USD/năm, trạng thái, hạn dùng, số ngày còn lại có thanh) và quyền lợi; bảng lịch sử thanh toán bên dưới
- [ ] `th-owner` bấm "Đăng ký qua PayPal": mock kích hoạt 365 ngày; thật thì chuyển sang PayPal (TD-07)
- [ ] `vn-owner` bấm "Gia hạn 1 năm": năm mới cộng tiếp từ ngày hết hạn cũ, thêm một dòng thanh toán; bật/tắt tự động gia hạn

Mọi màn: đổi ngôn ngữ en, vi, th; giao diện tối; 3 cỡ màn hình (mục 0).

## 4. Nối API thật

Mỗi `components/<pkg>/service/*Service.ts` có nhánh `if (isMockEnabled())` gọi `src/mocks/api/*`. PIC Epic giữ chữ ký hàm, sửa URL nếu contract khác, tắt mock bằng `VITE_USE_MOCK=false`. Mock lặp lại luật validate để kiểm "backend chặn khi bỏ qua frontend" trước khi có service.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|PLAN-M2-08 DoD]]
