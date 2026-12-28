---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-28
---
# PLAN-M2-29 - INF-TD-01 - Kiểm trên main

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]

Hướng dẫn từng bước: [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/05-guide-test-after-deploy|Guide test PayPal sau khi deploy]].

## Smoke test

### INF-TD-01 PayPal

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Xem log lúc khởi động của Booking ở **cả Máy 1 và Máy 2** | `Refunds go to https://api-m.sandbox.paypal.com` |
| 2 | Nhờ CP đặt và trả tiền một booking thử bằng PayPal Sandbox, rồi hủy ở màn Bookings | Trạng thái hoàn tiền thành công; mã hoàn **không** bắt đầu bằng `SIM-`. Đừng dùng booking mẫu: PayPal không có giao dịch của chúng |
| 3 | Mở tài khoản PayPal Sandbox | Có giao dịch hoàn đúng số tiền |
| 4 | Xem log lúc khởi động của PMS Integration ở Máy 2 | `Payments go to https://api-m.sandbox.paypal.com` |
| 5 | Hủy một booking mẫu cũ ở màn Bookings | Không báo "Hoàn tiền thất bại" (RC-06) |

Luồng của bước 2 và 3 đã chạy đúng trên laptop với PayPal Sandbox thật (28/12, `PayPalSandboxE2ETests`), thẻ thử đứng thay CP. **Trên server chưa ai thử**, và đó là bằng chứng để đóng INF-TD-01.

## Log và Datadog

| Dòng log | Nghĩa là |
|---|---|
| `PAYPAL_CLIENT_ID or PAYPAL_CLIENT_SECRET is not set` | Key chưa tới server, các khoản hoàn đang nằm chờ: làm lại bước cập nhật secret, rồi deploy lại Booking |
| `PayPal rejects the keys: ...` | Key sai. Dòng `Refunds go to ...` chỉ cho biết là có key, không cho biết key đúng |
| `No result of PayPal for ...` | Chưa có kết quả, Booking tự hỏi lại mỗi phút |
| `Circuit breaker paypal: ...` | PayPal lỗi nhiều lần, đang tạm ngừng gọi |

## Bằng chứng
