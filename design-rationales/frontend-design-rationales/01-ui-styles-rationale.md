---
tags: [design-rationale, frontend, design-system, pps]
aliases: [UI Styles Rationale, PPS Design Style Proposal]
status: proposed
---
# PPS UI Style — Design Rationale

> [!abstract] Tóm tắt
> Đề xuất dùng Modern Flat Design (Flat Design 2.0) kết hợp Bento Grid làm ngôn ngữ giao diện chủ đạo cho Customer Portal và Provider Portal; hai cổng có thể khác layout/mật độ thông tin nhưng dùng chung design system. Trạng thái hiện tại là đề xuất, chưa ghi nhận phê duyệt.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/frontend-design-rationales/00-index|Frontend Rationale Index]] · [[technical-documents/00-index|Technical Documents]]

Nếu phải chọn **duy nhất một phong cách chủ đạo (Single Unified Design Style)** dùng chung cho toàn bộ hệ sinh thái **PPS (bao gồm cả Customer Portal và Provider Portal)**, lựa chọn tối ưu nhất trong 15 phong cách là **Clean Flat Design (Flat Design 2.0)** — hoặc nói chính xác hơn trong bối cảnh sản phẩm số hiện đại là **Modern Flat Design kết hợp hệ thống lưới mô-đun (Bento Grid)**.

Nếu chỉ được chốt đúng **1 tên gọi duy nhất** từ bảng của bạn để đưa vào tài liệu kiến trúc / báo cáo đồ án (SDD / UI Guideline), câu trả lời là: **Flat Design (Modern Flat 2.0)**.

## Rationale chuyên sâu: Tại sao Flat Design là "điểm giao thoa vàng" cho cả hai?
Một nền tảng hai đầu (Two-sided Marketplace/Service Platform) luôn tồn tại một xung đột cố hữu về UX: **Customer** cần sự đơn giản, tốc độ tìm kiếm và cảm giác tin cậy để ra quyết định đặt dịch vụ; trong khi **Provider** cần mật độ thông tin cao, thao tác lặp lại nhanh và quản lý trạng thái phức tạp. **Flat Design** giải quyết được bài toán này ở cả 4 khía cạnh: kiến trúc hệ thống, tâm lý học nhận thức, tính nhất quán thương hiệu và hiệu năng kỹ thuật.
### 1. Giải quyết xung đột về Mật độ thông tin (Information Density) và Tải nhận thức (Cognitive Load)
- **Ở phía Customer Portal:** Người dùng thường ở trạng thái _Browse & Decide_ (duyệt tìm, so sánh giá, đọc đánh giá, đặt lịch). Flat Design loại bỏ các chi tiết trang trí thừa (đổ bóng dày, vân bề mặt, hiệu ứng 3D giả lập), giúp mắt người dùng tập trung 100% vào nội dung cốt lõi: **tên dịch vụ, mức giá, thời gian trống và nút Call-to-Action (CTA)**. Điều này trực tiếp giảm _tải nhận thức ngoại lai (Extraneous Cognitive Load)_ và tăng tỷ lệ chuyển đổi (Conversion Rate).
- **Ở phía Provider Portal:** Người dùng ở trạng thái _Operate & Monitor_ (xử lý hàng loạt đơn hàng, cập nhật trạng thái, xem biểu đồ doanh thu, quản lý lịch). Khi màn hình chứa nhiều bảng biểu (Data Tables), bộ lọc và thẻ thống kê, bất kỳ hiệu ứng thị giác nặng nào (như Glassmorphism hay Neumorphism) đều gây nhiễu thị giác và mỏi mắt khi làm việc liên tục. Flat Design dùng màu sắc phẳng, đường viền mảnh (`1px`) và phân cấp typography để giữ cho giao diện dày đặc dữ liệu nhưng vẫn sắc nét, dễ quét mắt (scannable).

### 2. Tính nhất quán thương hiệu xuyên suốt nhưng vẫn linh hoạt theo ngữ cảnh (Contextual Adaptability)
- Trong kiến trúc hệ thống, Customer và Provider là hai mặt của cùng một nền tảng PPS (thậm chí một người dùng có thể chuyển đổi qua lại giữa vai trò người mua và nhà cung cấp). Việc dùng chung **Flat Design** đảm bảo **Brand Identity & Mental Model** không bị đứt gãy: nút bấm, ô nhập liệu, thẻ trạng thái (Badge), thông báo (Toast) và hệ thống màu ngữ nghĩa (Semantic Colors: xanh lá = thành công/đã xác nhận, vàng = chờ xử lý, đỏ = hủy/lỗi) hoạt động y hệt nhau ở cả hai cổng.
- Sự khác biệt giữa hai cổng chỉ nằm ở **bố cục (Layout)** chứ không phải ngôn ngữ thiết kế: Customer dùng bố cục thoáng (nhiều khoảng trắng, card lớn trực quan), còn Provider dùng bố cục cô đọng (sidebar điều hướng cố định, bảng dữ liệu và lưới widget).

### 3. Tối ưu hóa Khả năng truy cập (Accessibility) và Thiết kế đáp ứng (Responsive Design)
- **Độ tương phản chuẩn mực (WCAG Compliance):** Flat Design dựa trên sự phân tách rõ ràng giữa màu nền và màu chữ/viền, dễ dàng đạt chuẩn tương phản WCAG AA/AAA trên mọi loại màn hình — từ điện thoại giá rẻ của khách hàng ngoài đường cho tới màn hình văn phòng của nhà cung cấp.
- **Co giãn đa thiết bị (Cross-device Scalability):** Customer chủ yếu truy cập qua Mobile/Tablet, trong khi Provider thao tác nhiều trên Desktop. Các thành phần phẳng (hình khối vector, bo góc đơn giản, không phụ thuộc vào hiệu ứng ánh sáng hay đổ bóng phức tạp) co giãn cực kỳ mượt mà giữa màn hình nhỏ và màn hình lớn mà không bị vỡ bố cục hay mất chi tiết.
### 4. Lợi thế về Kiến trúc Frontend & Tốc độ phát triển (Design System & Engineering Efficiency)
- **Dùng chung 1 Design System / Component Library:** Dưới góc độ kỹ thuật, đội ngũ phát triển có thể xây dựng **một thư viện UI dùng chung duy nhất** (ví dụ: sử dụng Headless UI / Radix UI kết hợp Tailwind CSS). Các primitive components như `Button`, `Input`, `Modal`, `Badge`, `Card`, `DatePicker` được định nghĩa một lần theo chuẩn Flat Design và tái sử dụng cho cả Customer lẫn Provider, giảm tới 40–50% công sức thiết kế và code giao diện.
- **Hiệu năng render cao:** Không sử dụng các thuộc tính CSS tốn tài nguyên GPU (như `backdrop-filter: blur()` của Glassmorphism hay đa tầng `box-shadow` của Neumorphism), giúp ứng dụng tải nhanh và phản hồi tức thì ngay cả trên các thiết bị cấu hình thấp hoặc kết nối mạng yếu.
    

### Bảng đối chiếu cách áp dụng cùng 1 style Flat Design cho 2 cổng

| **Yếu tố thiết kế**        | **Quy chuẩn chung (Flat Design)**                                          | **Cách tinh chỉnh cho Customer Portal**                                         | **Cách tinh chỉnh cho Provider Portal**                                                   |
| -------------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| **Bề mặt & Phân cấp**      | Nền phẳng (`#F8FAFC`), card trắng (`#FFFFFF`), viền mảnh `1px` (`#E2E8F0`) | Khoảng cách (padding/margin) rộng rãi, ưu tiên hình ảnh dịch vụ và thẻ card lớn | Mật độ thông tin cao hơn, chia vùng rõ ràng bằng đường kẻ mảnh và các khối widget gọn     |
| **Màu sắc (Color System)** | 1 màu thương hiệu chủ đạo (Primary) + hệ màu trạng thái chuẩn              | Dùng màu Primary nổi bật cho các nút hành động chính (_Book Now, Pay_)          | Tiết chế màu Primary, ưu tiên màu trung tính để làm nổi bật các badge trạng thái đơn hàng |
| **Typography**             | Font Sans-serif hiện đại, rõ nét (Inter, Plus Jakarta Sans)                | Tiêu đề lớn, mô tả dễ đọc, nhấn mạnh giá cả và đánh giá                         | Cỡ chữ vừa phải, dùng _tabular-nums_ (số thẳng hàng) cho bảng giá, doanh thu và thời gian |
| **Thành phần chủ đạo**     | Hình khối 2D sắc nét, bo góc nhất quán (`8px`)                             | Search bar, Filter chips, Service cards, Stepper đặt lịch                       | Sidebar navigation, Data tables, KPI summary cards, Calendar/Schedule grid                |

## 🔗 Liên kết kiến thức
- [[technical-documents/sdd/00-index|Software Design Description]]
- [[knowledge/w3/00-index|Frontend Architecture Knowledge]]
- [[design-rationales/00-index|Design Rationales]]