---
tags: [design-rationale, frontend, headless-component, booking, milestone-1, pps]
aliases: [Booking and Headless Components Rationale, Rationale D12 D13, Rationale FE 03]
status: approved
created: 2026-11-25
---
# 🧩 Booking & Headless Components (D12, D13) - Design Rationale

> [!abstract] Tóm tắt
> Ghi lý do của hai frontend component: gói **Booking Components** (D12) và **Headless Components** của nó (D13). **B1 → B7 và H1 → H7 team duyệt 2026-11-28** (PQ-59). API REST giữa frontend và Booking đã được D10 xác nhận (PQ-60, Tran Nhat Minh, 2026-11-26).

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/frontend-design-rationales/00-index|Frontend Rationale Index]] · ← Prev [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Frontend Architecture]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Đề xuất]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái phê duyệt]] |
| 7 | [[#7. Sửa sơ đồ 2026-11-30]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | ARCH-D03 → D06; FE-L01 → L05, FE-U01, FE-U02; PP-BOOK-S02, PP-ROOM-M02, PP-MONEY-S01, M03, U01 🎁 |
| Đầu vào | D07, D09, SM-08, SM-09, PQ-13, PQ-24, PQ-37 |
| Vấn đề | (1) Luật hủy phụ thuộc escrow, ngày check-in, nguồn booking. (2) Kết quả duyệt có thể không biết khi Gateway hết thời gian chờ. (3) Chưa có API REST cho frontend. (4) Danh sách booking và phòng cùng hành vi, khác giao diện |
| Nguồn | S1-29, issue #78 |

## 2. Đề xuất

| # | Nội dung | Vì sao |
|---|---|---|
| B1 | UI không gọi service hay Gateway | FE-L02 |
| B2 | Hook giữ hành vi, service giữ REST | FE-L03, FE-L04 |
| B3 | Backend trả `allowedActions`; frontend chỉ bật nút | Luật ở một nơi, không lệch |
| B4 | Kết quả chưa biết thì đọc lại, không gửi lại | Không duyệt hai lần; khớp D07 E8 |
| B5 | Archive quy trình tách khỏi hủy | PP-ROOM-M02 |
| B6 | Hành vi bảng lấy từ headless; loader, hành động, dòng của gói | FE-U01 |
| B7 | API REST đề xuất ở D12 §5 | Không chặn D12 khi D10 chưa có |
| H1 | Headless không có markup | FE-U02 |
| H2 | Headless không import service, store, HttpUtil, gói nghiệp vụ | Dùng lại, test độc lập |
| H3 | Vào bằng hàm tải, ra bằng callback và template | Giữ một chiều phụ thuộc |
| H4 | Không từ nghiệp vụ trong tên và kiểu | Dùng cho màn hình bất kỳ |
| H5 | Trả lời muộn không đè trả lời mới | Tránh hiện sai danh sách |
| H6 | Làm mới giữ lựa chọn theo ID | Polling không làm mất thao tác |
| H7 | Phím và `aria` nằm trong hook | Mọi giao diện đều được hưởng |

## 3. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án | Vì sao không chọn |
|---|---|---|
| Component nghiệp vụ | Property, Rating, PMS | Ít trạng thái, chỉ đọc, hoặc chờ contract hai squad |
| B3 | Frontend tự tính theo SM-08 | Trùng luật, lệch múi giờ và trạng thái escrow |
| B3 | Không khóa nút, để backend từ chối | Lễ tân chỉ biết sau khi bấm; PQ-37 đòi khóa nút |
| B4 | Tự gửi lại với khóa idempotency | Gateway không biết thao tác đã chạy chưa; đọc lại rẻ và chắc hơn |
| B4 | Cập nhật lạc quan trước khi có trả lời | Hiện `CONFIRMED` sai khi backend từ chối |
| B5 | Dùng `status` mới cho archive | Trái SM-08: archive là trục độc lập |
| B7 | Chờ D10 rồi mới làm | Trễ hạn 25/11 |
| H2 | Headless gọi API qua cấu hình URL | Headless biết backend, khó test |
| H3 | Headless nhận nguyên service (slide W3) | Biết nhiều hơn mức cần |
| H | Thư viện bảng có sẵn | Không chứng minh team tự tách hành vi (D09 F3). [[assignment-requirements/forum-qna/discussion-08/03-interpretation\|Forum D08]]: dùng thư viện được, miễn trang tự tùy biến |
| H | Component cấu hình bằng nhiều cờ | Mỗi màn hình mới thêm cờ |

## 4. Trade-off và rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| D10 chọn API khác | API chỉ nằm ở Booking API và Mapper; UI, hook, headless không đổi |
| `allowedActions` cũ giữa hai lần làm mới | Backend kiểm lại; `409` thì tải lại |
| Đọc lại vẫn không được | Hiện trạng thái "chưa xác định", nút kiểm tra lại |
| Headless khó đọc | Component mẫu, test hook, lint chặn import sai |
| Danh sách thiếu một nước | Dải cảnh báo nêu tên nước |
| D13 có hai bản vẽ (sandbox và S2-08) | Ghi rõ bản sandbox là đầu vào; S2-08 là bản nộp |

## 5. Tác động tới quality attributes

| Thuộc tính | Tốt | Xấu |
|---|---|---|
| Maintainability | Đổi API chỉ sửa service và mapper | Nhiều file hơn cho một màn hình |
| Extensibility | Danh sách mới chỉ cần loader và template | Đổi hợp đồng headless ảnh hưởng mọi nơi dùng |
| Resilience | Phân biệt `409`, `503`, `504`; một nước lỗi vẫn dùng được | Phụ thuộc đọc lại được trạng thái |
| Performance | Tải theo trang, chỉ làm mới trang đầu | Polling thêm request |
| Security | Nút chỉ là gợi ý; quyền kiểm ở backend | - |
| Scalability | Không giữ kết nối dài | Danh sách đọc hai shard |

## 6. Trạng thái phê duyệt

| Mục | Trạng thái |
|---|---|
| B1 → B7, H1 → H7 | ✅ Team PP 2026-11-28 (PQ-59): theo đề xuất; chi tiết API của B7 đã chốt ở PQ-60 |
| B7 API frontend | ✅ Tran Nhat Minh xác nhận ở D10, 2026-11-26 (PQ-60), xem [[technical-documents/c4/04-component-booking-service#4. API REST cho frontend (PQ-60)\|C4 L3 Booking Service §4]] |
| Sơ đồ D12 | 📝 v2 (2026-11-30), chờ review |
| Sơ đồ D13 chính thức | 🟡 [[technical-documents/c4/07-component-headless\|C4 07]] v1, Tran Dinh Hai vẽ 2026-11-30, chờ review (S2-08) |

## 7. Sửa sơ đồ 2026-11-30

Tran Dinh Hai chốt, chờ team review. Không đổi các quyết định đã duyệt ở mục 2.

| Thay đổi | Vì sao |
|---|---|
| D12 và C4 07 mỗi hình một trang dọc, không chia view | Chữ đọc được trong report; D12 đã thử chia, chữ chỉ lên 7,5 đến 7,9 pt |
| Box component nền `#1F618D`, chữ trắng | Cùng màu component của D10; lệch C4 Rules §2, chờ review |
| D12 thêm `Assets` | D09 ghi mọi gói tính năng tải `Assets` (ARCH-D06) |
| D12 ghi `Validates and formats [import]` | Cùng chữ D09; không còn ám chỉ hook nào cũng kiểm lý do hủy |
| D12 ghi Gateway → Booking `[REST/HTTPS]` | Khớp D08 |
| D12 vẽ mũi tên tới Headless Components từ Booking Workflow | Chỉ Booking Workflow truyền loader và template; mũi tên trên khung UI có nghĩa là mọi component |
| C4 07 thêm Booking, Property → Reusable | Sơ đồ phải là một khối liền (C4 Rules §5); quan hệ đã có ở D09 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough|D13 Walkthrough]]
- [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]]
- [[technical-documents/c4/06-component-booking-components|C4 L3 - Booking Components]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]]
