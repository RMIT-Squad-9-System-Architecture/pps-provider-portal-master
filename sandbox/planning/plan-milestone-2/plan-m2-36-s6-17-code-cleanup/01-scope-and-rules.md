---
id: PLAN-M2-36
tags: [planning, milestone-2, sprint-6, backend, refactor, pps]
aliases: [S6-17, Dọn code dto và controller]
status: In Progress
created: 2026-12-28
updated: 2026-12-29
---
# 📐 S6-17 - Phạm vi và quy tắc

> [!abstract] TL;DR
> Kế hoạch 27/12 chỉ có Catalogue, Booking, Rating. Khi làm, Tran Dinh Hai gom luôn `domain` theo loại và làm thêm Search, Event Notification, nên thành **5 repo, 5 PR**, cùng nhánh `feature/hai/domain-folders`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/00-index|🏠 PLAN-M2-36]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]]

## 1. Quy tắc

| Thư mục | Chỉ chứa |
|---|---|
| `controller` | Các class `XxxController` |
| `controller/http` | Phần hỗ trợ HTTP: `ApiExceptionHandler`, `CurrentProvider` (theo Account Service) |
| `dto/request` | Dữ liệu đi vào |
| `dto/response` | Dữ liệu đi ra, gồm `ApiError` |
| `domain/enums` | Danh sách giá trị cố định |
| `domain/model` | Dữ liệu nghiệp vụ và luật của nó |
| `domain/exception` | Lỗi khi vi phạm luật nghiệp vụ |
| `domain/validation` | Kiểm và chuẩn hóa giá trị |
| `service` | Class nghiệp vụ; record trả ra ngoài service chuyển sang `dto` |

Record chỉ dùng trong một class và để `private` thì giữ nguyên. Service không có loại nào thì không tạo thư mục đó.

> [!warning] Account là mẫu cho cách chia thư mục, chưa phải mẫu cho `dto`
> Account Service **không có** thư mục `dto`: record còn nằm trong controller và service, thân lỗi ghép bằng `Map`. Hai đợt đầu không sửa Account; phần này đã trả ở TD-3602, [Account#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/7).

## 2. Đã chuyển gì

| Service | `domain` theo loại | Record sang `dto` | `controller/http` |
|---|---|---|---|
| Event Notification | ✅ | Không có record cần chuyển | Không có controller |
| Rating | ✅ | `ApiError`, `Waiting`, `Answered`, `CommentPage`, `Answer`, `RatingView` | ✅ |
| Search | ✅ | `CpRequests`, `TopProvidersRequest`, `CpAnswer` (chia `request`, `response`) | Không có controller |
| Catalogue | ✅ | `ApiError`, 17 record từ 4 controller, 4 record từ 2 service | ✅ |
| Booking | ✅ | `ApiError`, 6 record từ `BookingController`, `CpRequests`, `CpAnswer` | ✅ |

Hai chỗ chuyển thêm:

| Service | Chuyển | Vì sao |
|---|---|---|
| Rating | `Comment`: từ `ReviewRepository` sang `domain/model` | Để `dto` không phụ thuộc `repository` |
| Booking | 3 class PayPal: từ `client` sang `client/paypal` | Mỗi hệ thống bên ngoài một thư mục |

## 3. Xong khi

- [x] `controller` chỉ còn controller và `http`; `service` không còn record `public` (kiểm 28/12)
- [x] Không đổi logic: so từng dòng code với `main`, chỉ 5 dòng khác, đều là cách gọi tên record (kiểm 28/12)
- [x] Test của cả 5 service xanh trên CI
- [x] 5 PR đã merge (29/12), cùng 6 PR đợt 2 và 5 PR trả nợ. Không PR nào có approve trên GitHub
- [x] 5 service deploy xanh, health check đạt, log không có `ERROR` (29/12)
- [ ] Mở thử từng màn theo bước [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/02-verify-on-main|Kiểm trên main]]
- [x] Sửa đường dẫn thư mục cũ trong [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/04-implementation|bản đồ code của I03]] và [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/04-implementation|I05]]

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/10-s6-17-code-cleanup|Note S6-17 trong PLAN-M2-21]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
