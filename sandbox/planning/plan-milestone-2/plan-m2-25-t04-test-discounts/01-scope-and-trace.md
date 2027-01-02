---
id: PLAN-M2-25
tags: [planning, milestone-2, sprint-6, testing, pps]
domain: I04
status: Draft
created: 2026-12-27
updated: 2027-01-02
---

# 🧪 PLAN-M2-25 - T04 Phạm vi và truy vết

> [!abstract] TL;DR
> Thử trọn vòng đời một gói giảm giá trên web thật: tạo, gán cho phòng ở hai nước, sửa, hủy. Không còn chờ code nào; chỉ còn vướng điều kiện chung "trả hết nợ rồi mới test".

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/00-index|PLAN-M2-25]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/03-test-design/00-index|Test design]]

**PIC:** Luong Chi Bach · **Hạn trên board:** 06/01 23:59 · **Ước tính trên board:** 1.5 h · **Issue:** [#330](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/330)

## 1. Vòng đời của gói và sáu bước thử

![[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/01-scope-and-trace-1-lifecycle.excalidraw.png]]

*Bước 2 theo quy tắc mới: chỉ nhận số nguyên từ 1 đến 99. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/01-scope-and-trace-1-lifecycle.excalidraw|mở bản Excalidraw]]*

Kết quả phải thấy của từng bước: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t04-discounts|T04 trong PLAN-M2-21]] §3.

## 2. Khách Premium phải thấy giá nào

Ví dụ phòng 100 USD một đêm:

```chart
type: line
labels: ["Trước khi gán", "Bước 3: gán gói 10%", "Bước 4: đổi thành 20%", "Bước 5: hủy gói"]
series:
  - title: Giá một đêm cho khách Premium (USD)
    data: [100, 90, 80, 100]
width: 75%
beginAtZero: true
```

> [!warning] T04 kiểm phần trăm giảm, không kiểm số tiền phải trả
> Booking hiện vẫn báo giá đủ cho khách Premium, vì S6-07 chưa làm. T04 chỉ xem CP nhận đúng phần trăm của gói. Số tiền phải trả thuộc bước 6 của [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/00-index|T05]].

## 3. Gói tới được web CP bằng đường nào

![[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/01-scope-and-trace-2-path-to-cp.excalidraw.png]]

*Booking không nằm trên đường này. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/01-scope-and-trace-2-path-to-cp.excalidraw|mở bản Excalidraw]]*

Sau khi bấm, chờ vài giây rồi mới xem bên CP, vì tin đi qua Kafka.

## 4. Đã thử một phần ngày 31/12

| Phần | Kết quả | Tính vào T04? |
|---|---|---|
| Tạo gói, tải lại trang | Đạt | Chạy lại ở bước 1 |
| Gán cho một phòng, CP hiện "Premium 10% off" | Đạt | Chưa đủ: bước 3 cần phòng ở cả VN và TH |
| Hủy gói, phòng về giá gốc | Đạt | Chưa đủ, như trên |
| Bước 2, 4, 6 | Chưa thử | |

Bằng chứng nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/03-rollout/01-verify-on-main|PLAN-M2-43 Kiểm trên main]].

## 5. Truy vết

| Bước | Requirement |
|---|---|
| 1, 2, 4 | PP-DISCOUNT-S01: tạo nhiều gói |
| 3 | PP-DISCOUNT-S01: chọn gói cho từng phòng |
| 5, 6 | PP-DISCOUNT-S01: gói có hiệu lực tới khi bị hủy |
| Đường tới CP | PP-DISCOUNT-S02: cung cấp chính sách của phòng |

## 6. Lưu ý khi chạy

- Tên gói bắt đầu bằng `TEST`. Trong lúc thử, khách trên web CP thấy hai phòng có giảm giá, nên hủy gói ngay khi xong.
- Không đụng tới gói "Premium Songkran" đang dùng.

## 7. Ngoài phạm vi

Tính tiền trong báo giá (S6-07) và cách CP trình bày giá.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index|PLAN-M2-14 I04 Discounts]] · [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS]] §2.8
