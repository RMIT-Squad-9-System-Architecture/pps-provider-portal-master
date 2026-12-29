---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🔎 INF-TD-02 - Kiểm trên main

> [!abstract] TL;DR
> Kiểm hai chiều: việc được phép thì vẫn chạy, việc không được phép thì bị từ chối.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Deploy cả đợt]]

Chạy bước 1 đến 5 sau S7, chạy lại tất cả sau S8.

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Xem log 7 service và Shared PMS | Không có lỗi đăng nhập, lỗi quyền |
| 2 | Xem tin dồn của mọi group `pp-*` | Về 0 |
| 3 | Đổi tên một phòng trên web | Search thấy tên mới |
| 4 | Nhờ CP tìm phòng, lấy giá, đặt, hủy; tải lại màn Ratings | Chạy trọn vòng |
| 5 | Nhờ Lam xem các luồng riêng của CP | CP xác nhận bình thường |
| 6 | Mỗi tài khoản `pp-*` thử ghi vào topic của service khác | Bị từ chối |
| 7 | Tài khoản PP thử đọc topic `cp.*`; `pms` thử đọc topic `pp.*` | Bị từ chối |
| 8 | Mỗi tài khoản `pp-*` thử tạo topic | Bị từ chối |
| 9 | Dùng `pms` từ một máy khác Máy 5 | Bị từ chối |

Bước 6 chỉ gửi khi quyền đã khóa, và gửi tin rỗng nội dung nghiệp vụ. Nếu quyền cấu hình sai, tin thử sẽ lọt vào topic thật, nên thử trên topic `.dlt` trước.

Kiểm riêng từng khối nợ: [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main|I03-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/03-rollout/01-verify-on-main|I04-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/02-verify-on-main|I05-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/03-rollout/02-verify-on-main|I06-TD]].

## Bằng chứng

Chưa chạy. Ghi kết quả script, xác nhận của Lam và giờ kiểm ở đây.
