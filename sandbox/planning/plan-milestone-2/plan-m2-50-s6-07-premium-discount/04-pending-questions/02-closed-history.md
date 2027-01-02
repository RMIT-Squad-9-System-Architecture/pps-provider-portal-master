---
id: PLAN-M2-50
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🗃️ PLAN-M2-50 - Lịch sử đã chốt

> [!abstract] TL;DR
> 2 câu đã chốt ngày 02/01 bằng cùng một cách: màn Discounts chỉ nhận số nguyên từ 1 đến 99.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/04-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/04-pending-questions/01-open-questions|Câu hỏi mở]]

| Mã | Câu hỏi | Kết quả | Nguồn |
|---|---|---|---|
| PQ-5001 | PP cho tạo gói có số lẻ như 12.5%, nhưng trang thanh toán của CP chỉ đọc số nguyên nên ghi 12%. Xử lý thế nào? | **Màn Discounts chỉ nhận số nguyên từ 1 đến 99.** CP không phải sửa, design M1, contract và database không đổi. Thay phần "hai số lẻ" của [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/02-pending-questions/02-closed-history\|PQ-1402]] trên web | Luong Chi Bach 2027-01-02 |
| PQ-5002 | Gói 100% làm khách phải trả 0 USD, mà PayPal không thu được 0 USD. Xử lý thế nào? | **Cùng cách trên:** tối đa 99, nên không tạo được gói 100% trên web | Luong Chi Bach 2027-01-02 |

> [!note] Chỉ chặn trên web
> API của Catalogue vẫn nhận tới 100% và hai số lẻ như design M1. Ai gọi thẳng API thì vẫn tạo được gói số lẻ hoặc gói 100%.

## Căn cứ của PQ-5001

Kiểm 02/01 trên code CP mới nhất (`dd24cd9`, 01/01):

| Chỗ | Kết quả |
|---|---|
| Trang tìm phòng của CP | 🟢 Đọc được số lẻ |
| Trang thanh toán của CP | 🔴 `QuoteSnapshot.Discount` khai phần trăm là `int`. Chạy thử: PP gửi 12.5 thì CP đọc thành 12, gửi 0.5 thì thành 0. Số tiền giảm vẫn đúng |
| Gửi dạng chữ `"12.5"` | 🔴 CP từ chối cả báo giá, khách không đặt được. Không dùng cách này |
| Design của PP | Catalogue field guide cho hai số lẻ (`NUMERIC(5,2)`) |
| Contract | Ghi hai kiểu: `01-shared-types.md` cho hai số lẻ, EXP-PP-05 và `cp-provided/09` ghi số nguyên. CP làm đúng theo phần của mình |
