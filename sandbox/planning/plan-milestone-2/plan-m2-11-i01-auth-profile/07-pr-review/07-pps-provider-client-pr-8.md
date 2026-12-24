---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-24
---
# 📝 PLAN-M2-11 - I01 Comment pps-provider-client#8

> [!abstract] TL;DR
> 🔴 Yêu cầu sửa trước khi merge. 2 comment: 1 🔴, 1 🟡, 0 ⚪. RC-01, RC-02 đã đăng lên PR. **RC-02 cần cập nhật cả spec** (SDD 01 §2).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8), commit `d915fde` |
| Task | Phần màn của I01 |
| Đã đọc | Phiên đăng nhập, HTTP, form auth, profile, nginx và CSP; test chỉ đọc tên |
| Điểm ổn | Access token chỉ ở bộ nhớ; Google dùng PKCE, `state`, `nonce`; token trong link bị gỡ khỏi thanh địa chỉ và không vào access log; chỉ tự thử lại request đọc |
| Chưa kiểm | Chưa mở trình duyệt; RC-01 tái hiện bằng test tạm với server giả |

## Comment

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| ❌ RC-01 | `src/security/useSessionBootstrap.ts:18` | K3, K4 | 🔴 Chặn | Tab 1 đăng nhập tài khoản A, tab 2 đăng nhập tài khoản B mà không đăng xuất. Token của tab 1 hết hạn thì refresh bằng cookie của B; code chỉ lấy `accessToken`, không so `providerId`, rồi `HttpUtil.ts:93` gửi lại request cũ. Đã tái hiện bằng test tạm: logo của A được gửi bằng token của B, màn hình vẫn ghi A. Lưu hồ sơ thường bị `PHONE_TAKEN` chặn | So `result.tokens.providerId` với `session.providerId`. Khác thì đóng phiên của tab, trả `false` để không gửi lại, không gọi `tellSignedOut()`. Thêm test | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8#discussion_r5045445090) | **Chưa sửa**. Đã đăng |
| ❌ RC-02 | `src/http/HttpUtil.ts:40` | K5 | 🟡 Nên sửa | Mọi request hết giờ sau 15 giây, còn Gateway cho upload logo 30 giây. Mạng chậm thì web báo lỗi trong khi server vẫn có thể lưu xong. Dòng này có từ trước PR | Đặt timeout riêng khoảng 35 giây cho upload. **Cập nhật spec:** SDD 01 §2 thêm quy tắc web chờ lâu hơn Gateway | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8#issuecomment-8038781410) | **Chưa sửa** code và spec. Đã đăng |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-11-client-rc-01|QA-11 Giải trình RC-01]]
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
