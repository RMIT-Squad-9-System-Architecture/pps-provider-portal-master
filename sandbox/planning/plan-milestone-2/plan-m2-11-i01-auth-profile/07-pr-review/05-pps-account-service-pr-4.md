---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-24
---
# 📝 PLAN-M2-11 - I01 Comment pps-account-service#4

> [!abstract] TL;DR
> 🔴 Yêu cầu sửa trước khi merge. 12 comment: 2 🔴, 8 🟡, 2 ⚪. Ở commit `ff32a62`: đã sửa RC-05, RC-06, RC-15; **hai lỗi 🔴 RC-01, RC-02 vẫn còn**. RC-01, RC-02, RC-16 đã viết trên PR nhưng review chưa submit.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4), review ở commit `37b555d`, review lại phần thay đổi ở `ff32a62` (2026-12-24) |
| Task | S5-09, S5-12 → S5-22 |
| Đã đọc | Toàn bộ code chính, migration, cấu hình; test chỉ đọc tên và vài ca liên quan |
| Điểm ổn | Mật khẩu và token chỉ lưu dạng hash; email sai và mật khẩu sai trả lời giống nhau; `providerId` chỉ lấy từ token; Google kiểm đủ chữ ký, audience, issuer, nonce, `email_verified`; outbox ghi cùng transaction |
| Chưa kiểm | Chưa chạy test hay tái hiện lỗi; RC-01 và RC-02 suy ra từ code. Google, mail, R2 chưa thử trên VM |

## Comment

Đường dẫn Java tính từ `src/main/java/com/roomscanner/pps/account/`. Comment còn mở ghi theo vị trí mới ở `ff32a62`; comment đã sửa giữ vị trí cũ ở `37b555d`.

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

> [!note] Đã review phần thay đổi `37b555d` đến `ff32a62`
> Cấu trúc đúng tầng L1, các folder trong `service/` không gọi vòng. `ShardMover` chỉ chuyển SQL sang repository. Chỉ đọc code, không tự chạy test; CI `verify` của PR đã qua.

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| ❌ RC-01 | `service/auth/SessionService.java:351` | K3, K4 | 🔴 Chặn | Đăng xuất và refresh cùng dùng khóa `FOR SHARE` nên không chặn nhau. Refresh vừa thay token cũ nhưng chưa commit thì lệnh thu hồi không thấy token mới và bỏ sót nó. Khi key `revoked:sid` hết hạn, token mới lại refresh được, nên phiên sống lại dù đã đăng xuất. Nhánh phát hiện token bị đánh cắp dùng chung hàm này nên cũng bị | Trong `revokeInShard` dùng `lockForUpdate` thay cho `lockForChildren`. Thêm test refresh và đăng xuất chạy song song | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#discussion_r5042630083) | **Chưa sửa**. Đã viết trên PR, chờ Submit review |
| ❌ RC-02 | `service/profile/LogoService.java:167`, `:73` | K4, K9 | 🔴 Chặn | `reader.read(0)` mở ảnh nguyên cỡ: ảnh 40 megapixel tốn khoảng 160 MB RAM, và không giới hạn số ảnh mở cùng lúc. Container có 768 MB, heap khoảng 576 MB, `-XX:+ExitOnOutOfMemoryError` tắt service khi hết RAM. Chạy thử riêng với heap 576 MB: 4 ảnh PNG 151 KB cùng lúc là hết RAM. Một tài khoản có thể làm gián đoạn đăng nhập của mọi người | Thu nhỏ ngay lúc đọc bằng `setSourceSubsampling`; mỗi lúc chỉ xử lý 1 ảnh, chờ quá vài giây thì `503`. Giữ `MAX_PIXELS` theo D19. Mẫu: `ImageProcessor.java` ở Catalogue #4. Sửa test `LogoServiceTests.java:69`, thêm test upload song song | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#discussion_r5042785480) | **Chưa sửa**. Đã viết trên PR, chờ Submit review |
| ❌ RC-03 | `service/profile/ProfileService.java:95`, `:98`, `:102` | K6 | ⚪ Góp ý | Ghi chú và code nói khác nhau: ghi chú dòng 95 nói trường không gửi thì giữ nguyên, nhưng thiếu `payee` hoặc `description` thì bị xóa. Web hiện gửi đủ nên chưa gây lỗi | Sửa câu ghi chú cho đúng với code. Không đổi code, vì web gửi `payee: null` để xóa mã PayPal | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#issuecomment-8037138962) | **Chưa sửa**. Đã đăng |
| ❌ RC-04 | `service/auth/internal/AccessTokenIssuer.java:60` | K7 | 🟡 Nên sửa | Thiếu `JWT_SIGNING_PRIVATE_KEY` hoặc `JWE_ACTIVE_KID` sai thì service vẫn khởi động và báo `healthy`, tới lúc đăng nhập mới lỗi 500. Deploy hỏng nhưng không tự quay lui | Ở profile `prod`, kiểm hai giá trị này trong constructor và dừng khởi động | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#issuecomment-8037196618) | **Chưa sửa**. Đã đăng |
| ✅ RC-05 | `profile/ProfileService.java:125`, `:161`, `profile/LogoService.java:128` | K2 | 🟡 Nên sửa | Service viết SQL trực tiếp, trái luồng Controller → Service → Repository | Chuyển các câu SQL này vào `AccountRepository` và `DirectoryRepository` | | **Đã sửa** ([`7541115`](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/commit/7541115), 2026-12-24) |
| ✅ RC-06 | `service/ShardMover.java` | K6 | 🟡 Nên sửa | 591 dòng, gộp trạng thái chuyển, khóa, SQL sao chép bảng và cảnh báo. Khó đọc và khó sửa an toàn | Tách SQL ra `ShardMigrationRepository`, giữ lại phần điều khiển các bước | | **Đã sửa** ([`7541115`](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/commit/7541115), 2026-12-24): tách ra `ShardMoveRepository`, `AccountRowsRepository`; còn 436 dòng |
| ❌ RC-07 | `repository/messaging/OutboxRepository.java:92` | K3, K9 | 🟡 Nên sửa | Dòng outbox đã gửi không bao giờ bị xóa. Dòng mail chứa địa chỉ email nên dữ liệu cá nhân cũng nằm lại mãi. `login_attempt` cũng chưa có job dọn (D04 R11 đề xuất giữ 90 ngày) | Thêm job dọn hằng ngày như `RefreshTokenCleaner`, hoặc ghi technical debt kèm thời hạn giữ | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#issuecomment-8037759888) | **Chưa sửa**. Đã đăng |
| ❌ RC-08 | `service/sharding/ShardMover.java:85` | K7 | 🟡 Nên sửa | Đổi quốc gia khi database im lặng trả `503` sau khoảng 15 giây, còn Gateway chỉ chờ 5 giây. PIC đã ghi nợ nhưng chưa có người làm và hạn | Chốt người làm và sprint trong technical debt | | **Chưa sửa**. Nháp |
| ❌ RC-09 | `pom.xml:37`, `README.md:15`, `:21` | K10 | 🟡 Nên sửa | Comment ghi "see README" nhưng README không nhắc `PACKAGES_TOKEN`. Người mới clone chạy `./mvnw` sẽ không tải được `pps-security-lib`. Lệnh `docker build` trong README cũng thiếu token | Thêm vào README cách đặt `PACKAGES_TOKEN`, link sang README của `pps-security-lib` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#issuecomment-8037815309) | **Chưa sửa**. Đã đăng |
| ✅ RC-15 | `auth/`, `profile/`, `controller/package-info.java` | K2 | 🟡 Nên sửa | Cấu trúc package trộn hai cách chia. README và S3-04 yêu cầu chia theo tầng L1, nhưng `controller/` rỗng, còn `auth/` và `profile/` chứa cả controller, service lẫn phần kết nối Google, Redis, R2. Đăng ký nằm ở `service/` trong khi đăng nhập nằm ở `auth/`. Luồng gọi vẫn đúng: controller không gọi thẳng repository | Chuyển 3 controller vào `controller/`; service vào `service/auth/`, `service/profile/`; phần kết nối bên ngoài vào `client/`; cập nhật README. Làm ở commit riêng, không đổi logic | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#issuecomment-8022430009) | **Đã sửa** ([`7541115`](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/commit/7541115) đến [`0418445`](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/commit/0418445), 2026-12-24) |
| ❌ RC-16 | `service/profile/LogoService.java:174` | K6 | ⚪ Góp ý | `throw e instanceof ApiException refused ? refused : unreadable()` khó đọc và thừa: trong khối `try` code chỉ tự ném `unreadable()` | Tách phần mở ảnh ra hàm `decode()`; `read()` chỉ còn các `if` kiểm tra và một `catch` ném `unreadable()`. Làm cùng lúc với RC-02 | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#discussion_r5042764489) | **Chưa sửa**. Đã viết trên PR, chờ Submit review |
| RC-19 | `service/profile/ProfileService.java:85` đến `:145` | K6 | 🟡 Nên sửa | Hàm `update()` dài 60 dòng, làm 5 việc: kiểm request, tính giá trị mới, xem có chuyển shard không, lưu, chuyển shard. `Runnable save` khai báo một chỗ chạy chỗ khác, `? :` lồng nhau, `updateProfile` nhận 9 tham số | Tách thành hàm nhỏ, mỗi hàm một việc, để hàm chính đọc như văn xuôi; gom giá trị mới vào record `ProfileChanges`. Giữ nguyên hành vi | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4#issuecomment-8036938313) | Đã đăng |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-09-account-rc-01|QA-09 Giải trình RC-01]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-10-account-rc-02|QA-10 Giải trình RC-02]]
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
