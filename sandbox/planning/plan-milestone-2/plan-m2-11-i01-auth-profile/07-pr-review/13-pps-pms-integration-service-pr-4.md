---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-24
---
# 📝 PLAN-M2-11 - I01 Comment pps-pms-integration-service#4

> [!abstract] TL;DR
> Không có lỗi chặn merge. 1 comment: 0 🔴, 1 🟡, 0 ⚪. RC-01 đã đăng lên PR (2026-12-24).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-pms-integration-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/4), commit `a41279f` |
| Task | S5-09 |
| Đã đọc | Toàn bộ code và cấu hình trong diff; so với Catalogue |
| Điểm ổn | Cấu hình filter giống Catalogue, không mở route đối tác |
| Chưa kiểm | Chưa chạy test; dựa vào CI xanh |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| RC-01 | `pom.xml:35`, `README.md:14`, `:21`, `.env.example`, `Dockerfile:5` | K10 | 🟡 Nên sửa | Comment ghi "see README" nhưng README không nhắc `PACKAGES_TOKEN`. Người mới clone chạy `./mvnw` sẽ không tải được `pps-security-lib`. Chạy local cũng cần `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS`, thiếu là service không khởi động, mà `.env.example` không có hai biến này | Thêm vào README cách đặt `PACKAGES_TOKEN`, link sang README của `pps-security-lib`. Thêm hai biến khóa vào `.env.example`, để trống. Sửa tên image trong `Dockerfile` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/4#issuecomment-8038955931) | Đã đăng |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
