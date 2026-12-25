---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-25
---
# 📝 PLAN-M2-11 - I01 Comment pps-gateway-service#5

> [!abstract] TL;DR
> 3/3 comment đạt. RC-02 được làm luôn, không để nợ sang Sprint 6. Cột Approve là kết quả đối chiếu code, chưa phải approve trên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5), review ở commit `a8a3409`, đối chiếu lại các comment ở `0e634b5` (2026-12-24) |
| Task | S5-06, 07, 08, 10, 11 |
| Đã đọc | Toàn bộ filter, route và cấu hình; chưa đọc test |
| Điểm ổn | Route và timeout khớp SDD Edge; xóa header giả từ client; Redis thu hồi lỗi thì trả `503`, không cho qua; lệnh ghi đã gửi đi không bị thử lại; refresh và đăng xuất kiểm `Origin` và `X-PP-Client` |
| Chưa kiểm | Chưa chạy thử tải hay gọi thật |
| Đối chiếu lại | Commit `d3d86b6` (2026-12-25), CI của PR xanh. Chỉ đọc code và test, không tự chạy test |

## Comment

Đường dẫn Java tính từ `src/main/java/com/roomscanner/pps/gateway/`, theo vị trí mới ở `0e634b5`.

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Nhat Minh | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `filter/ApiRequestFilter.java:123` | K4, K7 | 🟡 Nên sửa | Giới hạn chung RL-8 (300 request/giây) được đếm trước giới hạn theo IP và trước khi kiểm token. Một IP gửi request rác hơn 300 lần/giây làm mọi người nhận `429`. SDD Edge §4 ghi RL-8 là "chặn cuối" | Kiểm giới hạn theo IP và token trước, đếm RL-8 sau cùng. Cân nhắc thêm giới hạn theo IP cho route cần đăng nhập | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5#discussion_r5047928158) | **Đã sửa** ([`b3ddf7c`](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/commit/b3ddf7c)) | Đã làm theo đề xuất ở b3ddf7c: việc đếm RL-8 chuyển vào `forward()`, chạy ngay trước `chain.filter` sau khi request qua giới hạn IP, token và giới hạn theo provider hoặc partner. Request không có token hay token sai bị từ chối trước, nên không ăn vào 300 request/giây chung.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5#discussion_r5055378630), 2026-12-25) | ✅ Đạt. RL-8 đếm trong `forward()`, sau mọi bước kiểm khác. Test 10 kiểu request bị từ chối đều không ăn vào hạn mức chung. Đánh đổi đã ghi ở Rationale 07: gửi token sai liên tục chỉ nhận `401`, không bị giới hạn theo IP |
| ✅ RC-02 | Toàn PR | K7 | 🟡 Nên sửa | Chưa có circuit breaker và health check theo từng instance. PIC đã ghi nợ sang Sprint 6 (M2-01.5) | Reviewer đồng ý hoãn, và ghi người làm vào technical debt |  | **Đã sửa** ([`b3ddf7c`](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/commit/b3ddf7c)), TD-M2-I1-01 đã cập nhật | Circuit breaker và health check theo từng instance mình làm luôn ở b3ddf7c, không để nợ sang Sprint 6 nữa (TD-M2-I1-01 đã cập nhật).<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5#issuecomment-8059762917), 2026-12-25) | ✅ Đạt. Có breaker riêng từng instance và health check qua `/actuator/health/readiness`, kèm `InstanceBreakerTests`. Chưa thử trên VM |
| ✅ RC-03 | `pom.xml:35`, `README.md:14`, `:21`, `Dockerfile:5` | K10 | 🟡 Nên sửa | Comment ghi "see README" nhưng README không nhắc `PACKAGES_TOKEN`. Người mới clone chạy `./mvnw` sẽ không tải được `pps-security-lib`. Lệnh `docker build` trong README cũng thiếu token; `Dockerfile` ghi nhầm tên image `pps-account-service` | Thêm vào README cách đặt `PACKAGES_TOKEN`, link sang README của `pps-security-lib` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5#issuecomment-8038446873) | **Đã sửa** ([`d3d86b6`](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/commit/d3d86b6)) | Đã sửa ở d3d86b6: README có `PACKAGES_TOKEN`, lệnh build và link security-lib; `Dockerfile` đã đúng tên image.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5#issuecomment-8059762471), 2026-12-25) | ✅ Đạt. README có `PACKAGES_TOKEN`, lệnh `docker build --secret` và link `pps-security-lib`; `Dockerfile` đúng tên image. Link README chỉ tới đúng mục sau khi pps-security-lib#2 merge |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
