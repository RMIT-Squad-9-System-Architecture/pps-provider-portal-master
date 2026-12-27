---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, backend, refactor, pps]
aliases: [S6-17, Dọn code dto và controller]
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# 🧹 S6-17 - Dọn code cho thống nhất

> [!abstract] TL;DR
> Chuyển các record dữ liệu vào ra sang `dto`, để `controller` chỉ còn controller. Làm ở **Catalogue, Booking, Rating**.
> **PIC Tran Dinh Hai · hạn 28/12 12:00 trưa**, tính tới lúc đã merge và deploy.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt|Gantt]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]

## 1. Quy tắc

| Thư mục | Chỉ chứa |
|---|---|
| `controller` | Các class `XxxController` |
| `controller/http` | Phần hỗ trợ HTTP: `ApiExceptionHandler`, `CurrentProvider` (theo Account Service) |
| `dto` | Record nhận từ web hoặc trả ra web, gồm `ApiError` |
| `service` | Class nghiệp vụ; record trả ra ngoài service chuyển sang `dto` |

Record chỉ dùng trong một class và để `private` thì giữ nguyên.

> [!warning] Account là mẫu cho cách chia thư mục, chưa phải mẫu cho `dto`
> Account Service hiện **không có** thư mục `dto`: record còn nằm trong `AuthController`, `SSOController`, `SessionService`, `ProfileService`..., thân lỗi thì ghép bằng `Map`. Task này không sửa Account.

## 2. Chỗ cần sửa

Đọc từ `main` ngày 27/12.

| Service | Trong `controller` | Trong `service` |
|---|---|---|
| Catalogue | `ApiError`; `BranchInput`, `BranchView`; `DiscountInput`, `PolicyInput`, `DiscountView`, `UsageView`, `PolicyView`, `PolicyPageView`; `CityView`, `CityRef`, `CityList`; `RoomInput`, `AmenityInput`, `PageView`, `Price`, `ImageView`, `RoomView` | `Usage`, `PolicyFilter`, `PolicyPage` (`DiscountService`); `Night` (`RoomListingService`) |
| Booking | `ApiError`; `CancelInput`, `GuestView`, `MoneyView`, `FundsView`, `BookingView`, `PageView` | Không có |
| Rating | `ApiError`; `Waiting`, `Answered` | `CommentPage`, `Answer` (`RatingService`) |

Catalogue chưa có thư mục `dto`, cần tạo mới. Search và Event Notification không có controller nên không nằm trong task này.

## 3. Các bước

- [ ] Tạo nhánh theo domain: `feature/hai/i03` (Catalogue), `feature/hai/i05` (Booking), `feature/hai/i06` (Rating)
- [ ] Chuyển `ApiError` và các record ở mục 2 sang `dto`
- [ ] Chuyển `ApiExceptionHandler`, `CurrentProvider` sang `controller/http`
- [ ] Chỉ di chuyển và sửa import, **không đổi tên trường, không đổi logic**
- [ ] Chạy toàn bộ test của ba service

## 4. Xong khi

- [ ] `controller` chỉ còn controller và `http`; `service` không còn record `public`
- [ ] JSON trả về cho web giống hệt trước khi sửa
- [ ] Luong Chi Bach approve, merge; deploy xanh trước 12:00 trưa 28/12

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/04-implementation|Cách chia thư mục của I03]] · [[technical-documents/codestyles/01-pr-review-checklist|Checklist review PR]]
