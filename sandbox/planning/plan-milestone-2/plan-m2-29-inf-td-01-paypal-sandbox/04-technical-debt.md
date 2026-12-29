---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-29
---
# 🧾 PLAN-M2-29 - INF-TD-01 - Nợ còn lại

> [!abstract] TL;DR
> PayPal thật đã có trong code. Còn 5 chỗ làm gọn, **không chỗ nào chặn việc hoàn tiền cho khách của Customer Portal**. Mã TD-29NN.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/05-pending-questions/00-index|Pending Questions]]

## 1. Nợ được trả bằng plan này

| Mã | Nợ | Trả bằng |
|---|---|---|
| INF-TD-01, mã gốc TD-07 | Booking chưa có tài khoản PayPal Sandbox | [deploy#30](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/30), [deploy#31](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/31) và 2 key |
| TD-I05-01 | Hoàn tiền chạy qua PayPal giả lập | [Booking#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) |

**Không nằm trong plan này:** TD-I05-02, chuyển tiền cho provider ngày nhận phòng, làm ở S6-10.

## 2. Nợ còn lại

| Mã      | Nợ                                                                                                                                                                                     | Rủi ro                                                       | Trả khi                                                           | Plan |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | ----------------------------------------------------------------- | --- |
| TD-2901 | Chưa có test cho RC-04, PayPal trả lời quá 5 giây                                                                                                                                      | Ai đổi thời gian chờ thì CI không báo                        | Lần tới sửa `HttpPayPalClient` | [[sandbox/planning/plan-milestone-2/plan-m2-37-td-2901-paypal-timeout-test/00-index\|PLAN-M2-37]] |
| TD-2903 | PayPal từ chối hoàn cho khách squad khác thì người vận hành trả tay. Contract PMS phần 4 đòi ghi lại và báo về squad của khách; code đã có hàm `refundedByHand` nhưng chưa có cách gọi | Trả tay xong, squad kia vẫn thấy hoàn thất bại               | Khi có trường hợp thật; một API nội bộ là đủ, không cần giao diện | [[sandbox/planning/plan-milestone-2/plan-m2-38-td-2903-manual-refund/00-index\|PLAN-M2-38]] |
| TD-2904 | Chưa nhận webhook, Booking tự hỏi PayPal                                                                                                                                               | Biết khách đã trả trễ vài giây. Contract PMS phần 4 cho phép | Khi cần nhanh hơn | [[sandbox/planning/plan-milestone-2/plan-m2-39-td-2904-paypal-webhook/00-index\|PLAN-M2-39]] |
| TD-2905 | Hình ERD và hình màn booking đối tác còn tên cũ `PARTNER_COLLECTED`                                                                                                                    | Người đọc hình hiểu sai là squad kia thu tiền                | Lần vẽ lại hình tiếp theo | [[sandbox/planning/plan-milestone-2/plan-m2-40-td-2905-owner-collected-drawings/00-index\|PLAN-M2-40]] |
| TD-2906 | Booking#10, PMS Integration#7, deploy#31 merge khi chưa có người thứ hai đọc                                                                                                           | Lỗi chỉ lộ khi S6-14, S6-16, S5-54 gọi tới                   | Tran Nhat Minh đọc khi nối ba task này | [[sandbox/planning/plan-milestone-2/plan-m2-41-td-2906-second-review/00-index\|PLAN-M2-41]] |

TD-2901 và TD-2903: ngày 29/12 Luong Chi Bach chuyển cho Tran Nhat Minh, chưa làm. Các nợ khác giữ nguyên người làm.

TD-2902 (màn Bookings chưa hiện khoản hoàn của khách squad khác) đã bỏ ngày 29/12: spec không yêu cầu, xem PQ-2902.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/08-technical-debt|Nợ của I05]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/05-spec-check|Đối chiếu spec]]
