---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, gantt, schedule, pps]
aliases: [Sprint 6 Gantt, Lịch Sprint 6]
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# 📅 Sprint 6 - Gantt

> [!abstract] TL;DR
> Code merge và deploy hết **02/01**; test xong 03/01, sửa lỗi hết 04/01. Riêng PMS của Tran Nhat Minh đóng hết **07/01**. Bắt đầu 28/12.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]]

![[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt-chart-v13.excalidraw|1100]]

Mỗi dòng một PIC. Dòng `S6-xx` là việc mới của Sprint 6; phần Sprint 5 của I03 → I06 đã xong nên không có ở đây. Ai chờ ai: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|sơ đồ phụ thuộc]].

## 1. Ai làm gì

| PIC | Việc | Ngày | Chờ |
|---|---|---|---|
| Tran Nhat Minh | **I01-TD** Nợ của Auth | 31/12 → 01/01 | INF-TD-02 (bật cùng lúc) |
| Tran Nhat Minh | **I07** PMS | 28/12 → 06/01 | I03, I05, Shared PMS |
| Tran Nhat Minh | **T07** Test PMS (Minh tự plan) | 07/01 | I07 |
| Tran Nhat Minh | **Sửa lỗi** màn Auth (Bách log) | 03/01 | T01 |
| Tran Dinh Hai | **S6-17** Dọn code: dto, controller | 28/12 | - |
| Tran Dinh Hai | **INF-TD-01** PayPal Sandbox | 28/12 | - |
| Tran Dinh Hai | **INF-TD-03** Setup laptop | 28/12 | - |
| Tran Dinh Hai | **I04-TD** Nợ của Discounts | 28/12 | - |
| Tran Dinh Hai | **I03-TD** Nợ của Properties | 28/12 → 29/12 | - |
| Tran Dinh Hai | **S6-04, 06** Search: tìm ANY, cache | 30/12 | I03-TD |
| Tran Dinh Hai | **I05-TD** Nợ của Bookings | 31/12 | I03-TD |
| Tran Dinh Hai | **I06-TD** Nợ của Ratings | 31/12 | I03-TD |
| Tran Dinh Hai | **S6-11** Bật gợi ý sự kiện | 01/01 | I06-TD |
| Tran Dinh Hai | **S6-07, 08, 10** Premium, API cho CP, PayPal | 01/01 → 02/01 | INF-TD-01, I05-TD |
| Tran Dinh Hai | **Sửa lỗi ** Properties → Ratings (Bách log) | 29/12 → 04/01 | T03 → T06 |
| Luong Chi Bach | **INF-TD-05** Gói Datadog | 28/12 | - |
| Luong Chi Bach | **I02** Tổng quan | 30/12 → 31/12 | I07 (gói PMS, có ngày 30/12) |
| Luong Chi Bach | **INF-TD-02** Quyền Kafka | 01/01 | I07 (đủ topic, có ngày 28/12) |
| Luong Chi Bach | **INF-TD-04** Số đo lên Datadog | 02/01 | INF-TD-02, INF-TD-05 |
| Luong Chi Bach | **T04** Test Discounts | 29/12 | I04-TD |
| Luong Chi Bach | **T03** Test Properties & Search | 31/12 | I03, I03-TD |
| Luong Chi Bach | **T02** Test Tổng quan & chuông | 01/01 | I02 |
| Luong Chi Bach | **T01** Test Auth & Profile | 02/01 | I01-TD, INF-TD-02 |
| Luong Chi Bach | **T05** Test Bookings | 03/01 | I05, I05-TD |
| Luong Chi Bach | **T06** Test Ratings & Event | 03/01 | I06, I06-TD |
| Luong Chi Bach | **INF-TD-11** HTTPS Gateway → service | 05/01 | T01 → T06 |

**Done** khi Luong Chi Bach approve và merge PR, rồi deploy xanh ([[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]).

Tổng giờ: Tran Nhat Minh 40.5 h · Tran Dinh Hai 52.5 h · Luong Chi Bach 33 h.

Test `T0x` chỉ bắt đầu khi mọi việc và nợ của màn đó đã merge, deploy. 04/01 để sửa lỗi T05, T06 và thử lại. Hàng "Sửa lỗi" là thời gian Tran Dinh Hai và Tran Nhat Minh chừa ra để sửa lỗi Luong Chi Bach ghi, chưa tính giờ vì chưa biết có bao nhiêu lỗi. INF-TD-11 làm 05/01, vì nó đổi cách gọi mọi service nên không làm lúc đang test.

## 2. Cần chú ý

| Việc | Vì sao |
|---|---|
| S6-17 dọn code, hạn 12:00 trưa 28/12, tính cả merge và deploy | Tran Dinh Hai gửi PR sớm trong sáng 28/12 để Luong Chi Bach kịp review; các việc khác của ngày 28/12 dời sang chiều |
| Tran Dinh Hai quá tải: gần 9 h một ngày từ 28/12 tới hết 02/01 | Trễ thì lùi S6-04, 06 (Search) hoặc phần chuyển tiền của S6-10 trước, vì đều là 🟡 |
| PayPal: merge deploy #30, đưa key vào `ENV_M1`, `ENV_M2`, rồi merge Booking #7 | Luong Chi Bach làm. Tran Dinh Hai đã tạo app và viết code hoàn tiền; còn chuyển tiền ngày nhận phòng |
| Shared PMS hoặc mock phải có trước 04/01 | I07 cần; Tran Nhat Minh tự xử lý (PQ-2101), chưa tính giờ |
| Trễ PayPal quá 31/12 | Giữ PayPal giả |
| INF-TD-06 → 10 | Không xếp lịch, không chặn việc nào |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/01-overview|Overview]]
