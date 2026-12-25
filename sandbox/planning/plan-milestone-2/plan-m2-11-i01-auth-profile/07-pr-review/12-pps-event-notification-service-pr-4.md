---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-25
---
# 📝 PLAN-M2-11 - I01 Comment pps-event-notification-service#4

> [!abstract] TL;DR
> 1/1 comment đạt. Cột Approve là kết quả đối chiếu code, chưa phải approve trên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-event-notification-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/4), commit `1e0927d` |
| Task | S5-09 |
| Đã đọc | Toàn bộ code, cấu hình và test trong diff |
| Điểm ổn | Service không có API cho client nên chặn hết bằng `403`; có test |
| Chưa kiểm | Chưa chạy test; dựa vào CI xanh |
| Đối chiếu lại | Commit `4aec30f` (2026-12-25), CI của PR xanh. Chỉ đọc code và test, không tự chạy test |

## Comment

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Nhat Minh | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `pom.xml:35`, `README.md:14`, `:21`, `Dockerfile:5` | K10 | 🟡 Nên sửa | Comment ghi "see README" nhưng README không nhắc `PACKAGES_TOKEN`. Người mới clone chạy `./mvnw` sẽ không tải được `pps-security-lib` | Thêm vào README cách đặt `PACKAGES_TOKEN`, link sang README của `pps-security-lib`. Sửa tên image trong `Dockerfile` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/4#issuecomment-8038956407) | **Đã sửa** ([`4aec30f`](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/commit/4aec30f)) | Đã sửa ở 4aec30f: README có `PACKAGES_TOKEN`, mật khẩu database khi chạy local, lệnh build, link security-lib. `Dockerfile` đã đúng tên image.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/4#issuecomment-8059765537), 2026-12-25) | ✅ Đạt. README có `PACKAGES_TOKEN`, lệnh `docker build --secret` và link `pps-security-lib`; `Dockerfile` đúng tên image. Link README chỉ tới đúng mục sau khi pps-security-lib#2 merge |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
