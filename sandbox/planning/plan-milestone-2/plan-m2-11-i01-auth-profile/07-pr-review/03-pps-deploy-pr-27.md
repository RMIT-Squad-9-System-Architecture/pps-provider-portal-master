---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-25
---
# 📝 PLAN-M2-11 - I01 Comment pps-deploy#27

> [!abstract] TL;DR
> 2/2 comment đạt. RC-03 đạt theo cách ghi nợ: Eureka vẫn dùng `http://` tới khi TLS được bật ở PR riêng. Cột Approve là kết quả đối chiếu code, chưa phải approve trên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27), commit `c8aefa0` |
| Task | S5-25 |
| Đã đọc | Compose, env mẫu, script, test khói và runbook trong mô tả PR |
| Điểm ổn | ACL Redis khớp SDD Edge §7; self-preservation tắt đúng SDD §10; không còn chỗ nào dùng cổng 8080 đã gỡ |
| Chưa kiểm | Chưa chạy script nào trên VM; PR cũng ghi chưa thử trên VM |
| Đối chiếu lại | Commit `6b39d25` (2026-12-25), CI của PR xanh. Chỉ đọc code và test, không tự chạy test |

## Comment

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Nhat Minh | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `scripts/check-m6.sh:101` | K8 | ⚪ Góp ý | User `pp-account` trên Redis 6382 chỉ được kiểm quyền ghi `revoked:`. Bộ đếm khóa đăng nhập `login:fail:*` không được kiểm; thiếu quyền thì Account chỉ ghi log cảnh báo rồi chuyển sang đếm bằng database | Thêm `login:fail:` vào phép kiểm quyền ghi của 6382 | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27#discussion_r5047127266) | **Đã sửa** ([`b06da31`](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/commit/b06da31)) | Đã thêm đúng dòng đó ở b06da31; D05 đặt `login:fail:*` ở Token Revocation Store. Chưa chạy lại trên Máy 6.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27#discussion_r5053483039), 2026-12-25) | ✅ Đạt. `check-m6.sh` đã thử quyền ghi `login:fail:*` của `pp-account` trên 6382. Chưa chạy lại trên Máy 6 |
| 🔧 RC-03 | `machines/m1/compose.yaml:37`, `machines/m2/compose.yaml:37`, `machines/m4/compose.yaml:87` | K4 | 🟡 Nên sửa | `EUREKA_URLS` dùng `http://` nên mật khẩu Eureka không có TLS, trong khi SDD Edge §7 và D15 V5 yêu cầu TLS. Đường M1, M2 sang M4 đi qua Tailscale (đã mã hóa). Có từ trước PR này | Ghi vào technical debt kèm lý do chấp nhận, hoặc bật TLS cho Eureka | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27#discussion_r5047127279) | **Ghi nợ** TD-M2-I1-09, trả ở [pps-discovery-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/6) và [pps-deploy#29](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/29) (đang mở) | Mình chọn hướng 2: bật TLS cho Eureka ở PR riêng (RMIT-Squad-9-System-Architecture/pps-discovery-service#6 và #29), mặc định tắt. Cần Bách cấp cert: `scripts/sign-cert.sh pp-m4-eureka "$TS_M4" eureka-1 eureka-2`. Tới khi bật, chỗ lệch spec được ghi ở TD-M2-I1-09.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27#discussion_r5053483206), 2026-12-25) | ✅ Đạt để merge PR này: chỗ lệch spec đã ghi nợ và có PR trả nợ. `EUREKA_URLS` ở M1, M2, M4 vẫn là `http://`. Còn chờ Luong Chi Bach cấp chứng chỉ |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
