---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-24
---
# 📝 PLAN-M2-11 - I01 Comment pps-gateway-service#5

> [!abstract] TL;DR
> Không có lỗi chặn merge. 3 comment: 0 🔴, 3 🟡, 0 ⚪. RC-03 đã đăng lên PR (2026-12-24). RC-01 đã viết trên PR nhưng review chưa submit. RC-02 không đăng vì đã có trong technical debt. Ở commit `0e634b5` **chưa comment nào được sửa**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5), review ở commit `a8a3409`, đối chiếu lại các comment ở `0e634b5` (2026-12-24) |
| Task | S5-06, 07, 08, 10, 11 |
| Đã đọc | Toàn bộ filter, route và cấu hình; chưa đọc test |
| Điểm ổn | Route và timeout khớp SDD Edge; xóa header giả từ client; Redis thu hồi lỗi thì trả `503`, không cho qua; lệnh ghi đã gửi đi không bị thử lại; refresh và đăng xuất kiểm `Origin` và `X-PP-Client` |
| Chưa kiểm | Chưa chạy thử tải hay gọi thật |

## Comment

Đường dẫn Java tính từ `src/main/java/com/roomscanner/pps/gateway/`, theo vị trí mới ở `0e634b5`.

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| ❌ RC-01 | `filter/ApiRequestFilter.java:123` | K4, K7 | 🟡 Nên sửa | Giới hạn chung RL-8 (300 request/giây) được đếm trước giới hạn theo IP và trước khi kiểm token. Một IP gửi request rác hơn 300 lần/giây làm mọi người nhận `429`. SDD Edge §4 ghi RL-8 là "chặn cuối" | Kiểm giới hạn theo IP và token trước, đếm RL-8 sau cùng. Cân nhắc thêm giới hạn theo IP cho route cần đăng nhập | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5#discussion_r5047928158) | **Chưa sửa**. Đã viết trên PR, chờ Submit review |
| ❌ RC-02 | Toàn PR | K7 | 🟡 Nên sửa | Chưa có circuit breaker và health check theo từng instance. PIC đã ghi nợ sang Sprint 6 (M2-01.5) | Reviewer đồng ý hoãn, và ghi người làm vào technical debt | | **Chưa sửa**. Không đăng: đã ghi TD-M2-I1-01 ở [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt\|Technical Debt I01]], trả ở Sprint 6 |
| ❌ RC-03 | `pom.xml:35`, `README.md:14`, `:21`, `Dockerfile:5` | K10 | 🟡 Nên sửa | Comment ghi "see README" nhưng README không nhắc `PACKAGES_TOKEN`. Người mới clone chạy `./mvnw` sẽ không tải được `pps-security-lib`. Lệnh `docker build` trong README cũng thiếu token; `Dockerfile` ghi nhầm tên image `pps-account-service` | Thêm vào README cách đặt `PACKAGES_TOKEN`, link sang README của `pps-security-lib` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5#issuecomment-8038446873) | **Chưa sửa**. Đã đăng |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
