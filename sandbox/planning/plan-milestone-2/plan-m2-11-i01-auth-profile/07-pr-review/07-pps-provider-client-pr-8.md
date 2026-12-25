---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-25
---
# 📝 PLAN-M2-11 - I01 Comment pps-provider-client#8

> [!abstract] TL;DR
> 2/2 comment đạt, **không còn lỗi 🔴**. Cột Approve là kết quả đối chiếu code, chưa phải approve trên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8), commit `d915fde` |
| Task | Phần màn của I01 |
| Đã đọc | Phiên đăng nhập, HTTP, form auth, profile, nginx và CSP; test chỉ đọc tên |
| Điểm ổn | Access token chỉ ở bộ nhớ; Google dùng PKCE, `state`, `nonce`; token trong link bị gỡ khỏi thanh địa chỉ và không vào access log; chỉ tự thử lại request đọc |
| Chưa kiểm | Chưa mở trình duyệt; RC-01 tái hiện bằng test tạm với server giả |
| Đối chiếu lại | Commit `243564e` (2026-12-25), CI của PR xanh. Chỉ đọc code và test, không tự chạy test |

## Comment

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Nhat Minh | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `src/security/useSessionBootstrap.ts:18` | K3, K4 | 🔴 Chặn | Tab 1 đăng nhập tài khoản A, tab 2 đăng nhập tài khoản B mà không đăng xuất. Token của tab 1 hết hạn thì refresh bằng cookie của B; code chỉ lấy `accessToken`, không so `providerId`, rồi `HttpUtil.ts:93` gửi lại request cũ. Đã tái hiện bằng test tạm: logo của A được gửi bằng token của B, màn hình vẫn ghi A. Lưu hồ sơ thường bị `PHONE_TAKEN` chặn | So `result.tokens.providerId` với `session.providerId`. Khác thì đóng phiên của tab, trả `false` để không gửi lại, không gọi `tellSignedOut()`. Thêm test | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8#discussion_r5045445090) | **Đã sửa** ([`5307d5f`](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/commit/5307d5f)) | Đã sửa ở 5307d5f:<br>- Request không bao giờ được gửi lại bằng token của tài khoản khác (bước 7 trong bảng).<br>- Nếu refresh trả về `providerId` khác (bước 6), tab đó xóa dữ liệu trên trang và báo đã có tài khoản khác đăng nhập. Nó không gọi logout, nên tài khoản kia vẫn đăng nhập.<br>- Các tab khác được báo ngay khi có đăng nhập mới.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8#discussion_r5053482761), 2026-12-25) | ✅ Đạt. So `providerId` sau khi refresh; khác thì đóng phiên của tab, không gửi lại request, không đăng xuất tài khoản kia. Có test cho hai tab. Chưa thử tay trên trình duyệt |
| ✅ RC-02 | `src/http/HttpUtil.ts:40` | K5 | 🟡 Nên sửa | Mọi request hết giờ sau 15 giây, còn Gateway cho upload logo 30 giây. Mạng chậm thì web báo lỗi trong khi server vẫn có thể lưu xong. Dòng này có từ trước PR | Đặt timeout riêng khoảng 35 giây cho upload. **Cập nhật spec:** SDD 01 §2 thêm quy tắc web chờ lâu hơn Gateway | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8#issuecomment-8038781410) | **Đã sửa** code ([`243564e`](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/commit/243564e)) và spec (SDD 01 §2) | Đã sửa ở 243564e: upload logo chờ 35 giây, request thường vẫn 15 giây; lưu mà không rõ kết quả thì đọc lại hồ sơ. Quy tắc "web chờ lâu hơn Gateway" đã ghi ở SDD Edge §2. Upload ảnh phòng sau này cần làm tương tự.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8#issuecomment-8059759528), 2026-12-25) | ✅ Đạt. Upload logo chờ 35 giây, request khác 15 giây, có test. SDD 01 §2 đã ghi quy tắc web chờ lâu hơn Gateway |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-11-client-rc-01|QA-11 Giải trình RC-01]]
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
