---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-25
---
# 📝 PLAN-M2-11 - I01 Comment pps-catalogue-service#5

> [!abstract] TL;DR
> 1/1 comment đạt. Cột Approve là kết quả đối chiếu code, chưa phải approve trên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-catalogue-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/5), commit `f16b2ef` |
| Task | S5-09 |
| Đã đọc | Toàn bộ diff |
| Điểm ổn | Thiếu secret thì `prod` không khởi động; có test cho thiếu secret, thiếu token, token đúng và route đối tác |
| Chưa kiểm | Chưa chạy test; dựa vào CI xanh |
| Đối chiếu lại | Commit `b750c49` (2026-12-25), CI của PR xanh. Chỉ đọc code và test, không tự chạy test |

## Comment

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Nhat Minh | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `pom.xml:36`, `README.md:14`, `:21`, `.env.example`, `Dockerfile:5` | K10 | 🟡 Nên sửa | Comment ghi "see README" nhưng README không nhắc `PACKAGES_TOKEN`. Người mới clone chạy `./mvnw` sẽ không tải được `pps-security-lib`. Chạy local cũng cần `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS`, thiếu là service không khởi động, mà `.env.example` không có hai biến này | Thêm vào README cách đặt `PACKAGES_TOKEN`, link sang README của `pps-security-lib`. Thêm hai biến khóa vào `.env.example`, để trống. Sửa tên image trong `Dockerfile` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/5#issuecomment-8038872156) | **Đã sửa** ([`b750c49`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/commit/b750c49)) | Đã sửa ở b750c49: README có `PACKAGES_TOKEN`, cách đặt khóa token và mật khẩu database khi chạy local, lệnh build, link security-lib. `.env.example` thêm hai biến khóa (để trống). `Dockerfile` đã đúng tên image.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/5#issuecomment-8059763302), 2026-12-25) | ✅ Đạt. README có `PACKAGES_TOKEN`, lệnh `docker build --secret` và link `pps-security-lib`; `Dockerfile` đúng tên image; `.env.example` có `JWE_ENC_KEYS`, `JWT_VERIFY_PUBLIC_KEYS` để trống. Link README chỉ tới đúng mục sau khi pps-security-lib#2 merge |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
