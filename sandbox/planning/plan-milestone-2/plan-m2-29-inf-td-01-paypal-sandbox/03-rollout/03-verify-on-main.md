---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-27
---
# PLAN-M2-29 - INF-TD-01 - Kiểm trên main

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index|Rollout]]

## Smoke test

### INF-TD-01 PayPal

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Xem log lúc khởi động của Booking ở **cả Máy 1 và Máy 2** | `Refunds go to https://api-m.sandbox.paypal.com` |
| 2 | Nhờ CP đặt và trả tiền một booking thử bằng PayPal Sandbox, rồi hủy ở màn Bookings | Trạng thái hoàn tiền thành công; mã hoàn **không** bắt đầu bằng `SIM-` |
| 3 | Mở tài khoản PayPal Sandbox | Có giao dịch hoàn đúng số tiền |

Bước 2 và 3 chưa ai thử, là bằng chứng để đóng INF-TD-01.

## Log và Datadog

| Dòng log | Nghĩa là |
|---|---|
| `PAYPAL_CLIENT_ID or PAYPAL_CLIENT_SECRET is not set` | Key chưa tới server: làm lại bước cập nhật secret, rồi deploy lại Booking |
| `No answer of PayPal for ...` lặp lại, có `401` | Key sai |
| `Circuit breaker paypal: ...` | PayPal lỗi nhiều lần, đang tạm ngừng gọi |

## Bằng chứng
