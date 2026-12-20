---
tags: [design-rationale, frontend, dashboard, dataviz, milestone-2, pps]
aliases: [Provider Dashboard Rationale, Rationale FE 04]
status: proposed
created: 2026-12-20
---
# 📊 Provider Dashboard - Design Rationale

> [!abstract] Tóm tắt
> Màn **Tổng quan** (`/dashboard`) là trang chủ sau đăng nhập của Provider Portal. Gồm 3 chỉ số và 2 biểu đồ thanh ngang, tính hoàn toàn ở client từ các API mà các màn khác đã gọi. Không có số liệu booking, không thêm endpoint. Trạng thái: **đề xuất**, chờ team duyệt.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/frontend-design-rationales/00-index|Frontend Rationale Index]] · ← Prev [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Booking & Headless Components]]

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | Chủ dự án yêu cầu ngày 2026-12-20: dashboard riêng cho PP, không có booking, không tạo luồng request mới, chỉ tính từ dữ liệu sẵn có, ít ô để giảm khối lượng, phải có biểu đồ |
| Dữ liệu có sẵn | `GET /branches`, `GET /listings?status=ACTIVE` (Catalogue), `GET /ratings/me` (Rating, PP-RATING-S01), `GET /pms/subscription` (PMS, PP-PMS-S01) |
| Nguồn thiết kế | Knowledge DB `14-frontend`: Bento UI cho dashboard, luật Miller (khoảng 7 ± 2 cụm), luật Hick (ít lựa chọn); skill dataviz (một màu cho độ lớn, ghi giá trị trên thanh, có tooltip) |

## 2. Insight được chọn

| # | Ô | Cách tính | Vì sao chọn |
|---|---|---|---|
| I1 | **Occupancy rate** (Công suất phòng) | (tổng `quantity` − tổng `available`) / tổng `quantity` của phòng đang bán | Chỉ số chuẩn của ngành khách sạn; trả lời câu hỏi đầu tiên của chủ cơ sở: còn bao nhiêu phòng chưa bán |
| I2 | **Average guest rating** | `overall.average` / 5 và `overall.count` từ rating summary | Chất lượng dịch vụ quyết định thứ hạng trên Customer Portal; số lượt đánh giá cho biết điểm có đáng tin hay không |
| I3 | **PMS subscription** | `daysLeft`, `activeUntil`; hiện link gia hạn khi còn ≤ 30 ngày | PP-PMS-S02: hết hạn thì mất truy cập liên nền tảng. Đây là rủi ro doanh thu duy nhất có ngày hết hạn |
| C1 | **Occupancy by branch** (biểu đồ thanh ngang) | I1 tách theo `branchId`, sắp xếp từ cao xuống thấp | Cho thấy chi nhánh nào đang lấp đầy, chi nhánh nào ế, để chỉnh giá hoặc giảm giá |
| C2 | **Ratings** (biểu đồ thanh ngang 5★ → 1★) | `overall.distribution` / `overall.count` | Cùng điểm trung bình có thể là "đều 4★" hoặc "nhiều 5★ lẫn 1★"; phân bố cho thấy điều đó |

## 3. Đã cân nhắc và bỏ

| Phương án | Lý do bỏ |
|---|---|
| Số booking chờ duyệt, doanh thu | Chủ dự án không muốn booking trên dashboard; màn Bookings đã có số đếm theo trạng thái |
| "Listings needing action" (phòng hết chỗ, thiếu ảnh, thiếu tiện nghi) | Đã làm rồi bỏ theo yêu cầu 2026-12-20: giữ dashboard gọn; các lỗi này đã thấy trong bảng ở màn Properties |
| Độ phủ giảm giá, mức hoàn thiện hồ sơ | Thêm lời gọi API và ô; giá trị ra quyết định thấp hơn I1 đến C2 |
| Biểu đồ cột dọc cho phân bố sao | Đổi sang thanh ngang theo yêu cầu: nhãn dài đọc được, cùng kiểu với C1 |
| Endpoint `/dashboard/summary` tổng hợp ở backend | Trái ràng buộc "không tạo luồng request mới"; thêm việc cho Catalogue, Rating |

## 4. Thiết kế

| Hạng mục | Lựa chọn |
|---|---|
| Bố cục | Lưới 12 cột: hàng 1 có 3 ô chỉ số, hàng 2 có C1 (7 cột) và C2 (5 cột). Tablet 2 cột, điện thoại 1 cột |
| Kiến trúc | Mỗi package giữ ô của mình (`PropertyDashboard`, `RatingKpi`, `PmsKpi`), gọi qua hook của nó; trang `DashboardPage` chỉ sắp xếp. Giữ quy tắc package không import lẫn nhau (D09, D12) |
| Màu | Một màu cho thanh: `#257de0` (sáng), `#338ced` (tối), lấy từ bảng màu đã kiểm định của dataviz. Accent `#0047ab` không đạt dải độ sáng cho vùng tô |
| Đọc được không cần màu | Mỗi thanh có số ghi bên cạnh; tooltip khi rê chuột hoặc focus bằng bàn phím; nhãn ARIA cho từng dòng |
| Chuyển động | Mức nhẹ: các ô hiện lần lượt, số đếm lên (CountingNumber), thanh dài ra; tắt khi bật giảm chuyển động |

## 5. Trade-off và rủi ro

| Rủi ro | Xử lý |
|---|---|
| Tính trên trang đầu 100 loại phòng; nhà cung cấp lớn hơn sẽ thiếu | Hiện dòng "Tính trên 100 tin phòng đầu tiên" khi `total > 100`. Khi cần thì thêm endpoint tổng hợp, cần rationale mới |
| Occupancy dùng `available` hiện tại, không theo ngày | Đủ cho ảnh chụp "lúc này"; công suất theo ngày cần dữ liệu booking, ngoài phạm vi |
| Dashboard gọi 4 API khi mở | Đều là lời gọi nhẹ, các màn khác đã dùng; tải song song, mỗi ô có skeleton riêng |

## 6. Trạng thái phê duyệt

| Mục | Trạng thái |
|---|---|
| I1 → I3, C1, C2 | 🟡 Đề xuất, code mock ở `pps-provider-client` commit `74451b3` (local), chờ team duyệt |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/03-tasks|PLAN-M2-09 Việc]]
- [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Frontend Architecture Rationale]]
