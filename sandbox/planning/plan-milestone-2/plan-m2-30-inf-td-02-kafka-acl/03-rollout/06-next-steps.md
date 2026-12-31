---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: In Progress
created: 2026-12-31
updated: 2026-12-31
---
# 🧭 Rollout - Đang ở đâu, làm gì tiếp

> [!abstract] TL;DR
> Đã merge 8 PR, cả 7 service của PP đã dùng tài khoản Kafka riêng (31/12). Đã thử web CP. Đã đóng quyền cũ của CP và `pms`. Đã khóa `pp` và khởi động lại Kafka lần 2 lúc 16:40 ngày 31/12. Bài thử từ chối quyền đạt 38/38. Nợ INF-TD-02 đã đóng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code]]

## 1. Đã xong (31/12)

| Việc | Trạng thái |
|---|---|
| Khởi động lại Kafka ở Máy 4 với bộ phân quyền, lúc 01:53 | ✅ Chạy ổn |
| Tạo 8 tài khoản mới, cấp 226 quyền và 14 giới hạn ghi | ✅ Thử 7 tài khoản service: đạt 35/35 câu |
| Đưa mật khẩu mới vào `ENV_M1`, `ENV_M2` | ✅ |
| So 6 tiếng sử dụng thật với danh sách quyền | ✅ CP không dùng gì ngoài danh sách |

Service PP đã chuyển sang tài khoản riêng. CP **chưa đổi gì**. 6 tài khoản CP và `pms` chỉ còn quyền trong danh sách; `pp` đã khóa. Cấu hình Kafka trên Máy 4 lấy từ PR #35, đã merge.

## 2. Làm tiếp

| # | Việc | Ai |
|---|---|---|
| 1 ✅ | Merge lần lượt pps-deploy#33, Booking#14, Catalogue#9, Search#10, Event#10, Rating#10, client#11. Mỗi PR merge xong thì Claude kiểm service, ổn mới merge PR sau | Luong Chi Bach merge, Claude kiểm |
| 2 ✅ | Merge pps-deploy#35. Merge này không tự deploy gì | Luong Chi Bach |
| 3 ✅ | Deploy lại từng service trong 7 service có dùng Kafka, để chuyển sang tài khoản riêng | Claude |
| 4 ✅ | Luong Chi Bach thử web CP thay Lam, Claude so log với danh sách quyền: không có gì ngoài danh sách. Đăng ký, hủy đơn, gửi đánh giá chưa thử, chấp nhận sửa khi có lỗi | Luong Chi Bach, Claude |
| 5 ✅ | Đóng quyền cũ của 6 tài khoản CP và `pms`. Không khởi động lại Kafka; lỗi thì mở lại ngay | Luong Chi Bach đồng ý, Claude làm |
| 6 ✅ | Khóa hẳn: đóng `pp`, khởi động lại Kafka lần 2 | Báo Lam trước 30 phút, Luong Chi Bach đồng ý, Claude làm |
| 7 ✅ | Ghi bằng chứng, đóng nợ | Claude |

Việc 4 làm lúc nào cũng được, không phải chờ việc 1 đến 3. Hạn của cả đợt: 02/01 23:59.

## 3. Hai điều đổi so với kế hoạch

- **Không chờ người duyệt PR.** Ngày 31/12 Luong Chi Bach cho biết không có ai duyệt code, nên tự merge cả 8 PR. Căn cứ thay thế: CI xanh, test Kafka trên laptop, và hai agent đã review ([[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/02-pr-review/01-summary|tổng kết review]]). Lam đã xác nhận bảng quyền qua form, nhưng chưa review PR #35.
- **Merge #35 không phải chờ đóng quyền CP.** PR này chỉ cần tài khoản, quyền và secret có sẵn, và cả ba đã xong.

## 4. Việc nhỏ còn lại

- [x] Ghi mật khẩu `pms` (`PMS_KAFKA_SQUAD9_PASSWORD`) vào env pool, dòng 211, ngày 31/12. Chép từ PMS đang chạy ở Máy 5
- [ ] Tải file env pool mới lên bản chung của team
- [x] Sửa tên group trong contract: Luong Chi Bach đẩy thẳng lên `main` của repo contract ngày 31/12 (`29c0e30`), đã kiểm trên GitHub

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Deploy cả đợt]]
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main|Kiểm trên main và bằng chứng]]
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/04-rollback|Rollback]]
