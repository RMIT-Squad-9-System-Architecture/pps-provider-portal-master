---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-25
---
# 📝 PLAN-M2-11 - I01 Comment pps-discovery-service#4

> [!abstract] TL;DR
> 1/1 comment đạt. Cột Approve là kết quả đối chiếu code, chưa phải approve trên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4), commit `61ad72f` |
| Task | S5-06 |
| Đã đọc | Toàn bộ code chính, cấu hình; test chỉ đọc tên |
| Điểm ổn | Service chỉ đăng ký được đúng tên của mình; mật khẩu trống thì không khởi động |
| Chưa kiểm | Chưa tắt thử instance nào; ô kiểm tay trong PR cũng chưa tick |
| Đối chiếu lại | Commit `44be816` (2026-12-25), CI của PR xanh. Chỉ đọc code và test, không tự chạy test |

## Comment

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Nhat Minh | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `src/main/resources/application.yaml:69` | K1 | ⚪ Góp ý | PR ghi instance chết rời Eureka sau tối đa khoảng 20 giây. Theo cách Eureka hoạt động (chưa đo), hạn thật khoảng 2 lần lease, tức 30 giây, và mỗi lượt chỉ loại khoảng 15% registry. Mất 5 instance cùng lúc thì cần vài lượt | Sửa con số trong mô tả PR thành khoảng 35 giây (15 + 15 + 5). Muốn giữ 20 giây thì PIC phải đo: `docker kill` ít nhất 5 lần. Không cần sửa code | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4#discussion_r5047411660) | **Đã sửa** mô tả PR (2026-12-25) | Bách tính đúng, 20 giây là sai. Mình đo 10 lần trên máy local với `docker kill`: registry gỡ sau 26 đến 35 giây (trung bình 30), Gateway thôi thấy sau 33 đến 43 giây. Đã sửa mô tả PR. Chưa đo trên hai peer thật.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4#discussion_r5053483386), 2026-12-25) | ✅ Đạt. Mô tả PR ghi 26 đến 35 giây, đo 10 lần `docker kill`, nhiều hơn 5 lần đã yêu cầu. Chưa đo trên hai peer thật |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
