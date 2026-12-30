---
id: PLAN-M2-43
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I04
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🔎 I04-TD - Kiểm trên main

> [!abstract] TL;DR
> Không deploy gì, nên làm được ngay và không cần chờ đợt merge chung.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/03-rollout/00-index|Rollout]]

Đăng nhập bằng tài khoản provider thật trên web, có ít nhất một phòng.

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Mở màn Discounts, xem tab Network | Request `/discounts` đi tới Gateway và trả `200` |
| 2 | Tạo gói thử, tải lại trang | Gói vẫn còn |
| 3 | Gán gói cho một phòng, mở bằng trình duyệt khác | Phòng vẫn có gói |
| 4 | Hủy gói | Phòng không còn gói |

Hỏng bước nào thì ghi thành lỗi và **không** đóng nợ. Lỗi phải sửa code thì làm theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]]: cùng tên nhánh, có agent kiểm và có `02-pr-review/`.

## Bằng chứng

Chưa chạy. Ghi ảnh và giờ kiểm ở đây, rồi đổi trạng thái TD-I04-02 trong sổ nợ I04 và đóng issue #313.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/08-technical-debt|Sổ nợ I04]]
