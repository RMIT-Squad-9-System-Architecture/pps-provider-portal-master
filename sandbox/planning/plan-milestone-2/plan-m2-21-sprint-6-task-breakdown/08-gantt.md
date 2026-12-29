---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, gantt, schedule, pps]
aliases: [Sprint 6 Gantt, Lịch Sprint 6]
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 📅 Sprint 6 - Gantt

> [!abstract] TL;DR
> **Trả hết nợ rồi mới test một đợt.** Việc 🔴 hết 02/01, việc 🟡 hết 04/01, INF-TD-11 05/01. Test T01 → T07: 06/01 → 07/01, sửa lỗi 08/01.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]]

![[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt-chart-v13.excalidraw|1100]]

> [!note] Lịch xếp lại 29/12
> Từ 29/12 Luong Chi Bach nhận mọi việc còn lại của Tran Dinh Hai, trừ INF-TD-03. Cùng ngày, 5 nợ PayPal TD-29NN chuyển sang Tran Nhat Minh.

Mỗi dòng một PIC. Dòng `S6-xx` là việc mới của Sprint 6; phần Sprint 5 của I03 → I06 đã xong nên không có ở đây. Ai chờ ai: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|sơ đồ phụ thuộc]].

## 1. Ai làm gì

| PIC | Việc | Ngày | Chờ |
|---|---|---|---|
| Tran Nhat Minh | **I07** PMS | 28/12 → 06/01 | I03, I05, Shared PMS |
| Tran Nhat Minh | **I01-TD** Nợ của Auth | 31/12 → 01/01 | INF-TD-02 (bật cùng lúc) |
| Tran Nhat Minh | **TD-2901** Test PayPal trả lời quá 5 giây 🟡 | 05/01 | - |
| Tran Nhat Minh | **TD-2903** Ghi nhận đã trả tay cho khách squad khác 🟡 | 04/01 → 05/01 | - |
| Tran Nhat Minh | **TD-2904** Nhận webhook PayPal 🎁 | Chưa xếp lịch, chỉ làm khi cần nhanh hơn | - |
| Tran Nhat Minh | **TD-2905** Sửa ba hình còn tên `PARTNER_COLLECTED` 🟡 | 05/01 | - |
| Tran Nhat Minh | **TD-2906** Đọc lại code thu tiền khách squad khác 🟡 | 02/01 → 03/01 | - (làm trước S6-16) |
| Tran Dinh Hai | **INF-TD-03** Setup laptop | Hạn 28/12 đã qua, còn mở | - |
| Luong Chi Bach | **S6-17** Dọn code 🟢 | 28/12 → 29/12 | - |
| Luong Chi Bach | **S6-02** Đồng bộ lịch (đã sửa board và plan, chờ merge PR #337) | 29/12 | - |
| Luong Chi Bach | **INF-TD-01** PayPal Sandbox 🟢 | 28/12 → 29/12 | - |
| Luong Chi Bach | **INF-TD-05** Gói Datadog 🟢 | 29/12 | - |
| Luong Chi Bach | **I04-TD** Nợ của Discounts | 29/12 | - |
| Luong Chi Bach | **I03-TD** Nợ của Properties | 29/12 → 30/12 | S6-17 merge xong ở Catalogue |
| Luong Chi Bach | **I05-TD** Nợ của Bookings | 31/12 | I03-TD |
| Luong Chi Bach | **I06-TD** Nợ của Ratings | 31/12 | I03-TD |
| Luong Chi Bach | **INF-TD-02** Quyền Kafka | 01/01 | I07 (đủ topic, S5-57), làm cùng I01-TD |
| Luong Chi Bach | **S6-07, 08** Premium, API cho CP | 01/01 | I05-TD |
| Luong Chi Bach | **INF-TD-04** Số đo lên Datadog | 02/01 | INF-TD-02, INF-TD-05 |
| Luong Chi Bach | **I02** Tổng quan; **INF-TD-06** Trang `/privacy` | 02/01 | I07 (gói PMS, S5-54 có ngày 30/12) |
| Luong Chi Bach | **S6-11** Bật gợi ý sự kiện | 02/01 | I06-TD |
| Luong Chi Bach | **S6-10** PayPal: chuyển tiền ngày nhận phòng 🟡 | 03/01 | INF-TD-01, I05-TD |
| Luong Chi Bach | **S6-04, 06** Search: tìm ANY, cache 🟡 | 04/01 | I03-TD |
| Luong Chi Bach | **INF-TD-11** HTTPS Gateway → service 🟡 | 05/01 | Mọi việc và nợ ở trên |
| Luong Chi Bach | **T01 → T04** Test Auth, Tổng quan, Properties, Discounts | 06/01 | Đã trả hết nợ, gồm I01-TD, 4 nợ TD-29NN có lịch và INF-TD-11 |
| Luong Chi Bach | **T05, T06** Test Bookings, Ratings | 07/01 | Như trên |
| Tran Nhat Minh | **T07** Test PMS (Minh tự plan) | 07/01 | I07, TD-2901, TD-2903, TD-2905, INF-TD-11 |
| Luong Chi Bach, Tran Nhat Minh | **Sửa lỗi**, thử lại: Minh sửa Auth, PMS; Bách sửa các màn còn lại | 08/01 | T01 → T07 |

**Done** khi PR được approve, merge, rồi deploy xanh. PR của Luong Chi Bach do Tran Dinh Hai hoặc Tran Nhat Minh approve ([[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]).

Tổng giờ: Tran Nhat Minh 48.5 h · Tran Dinh Hai 1 h · Luong Chi Bach 84.5 h.

Test `T0x` chỉ bắt đầu khi **mọi khối nợ và mọi việc của I01 → I06** đã merge, deploy (chốt 29/12). INF-TD-11 đổi cách gọi mọi service nên trả cuối cùng, ngay trước đợt test, để chỉ phải test một lần. Giờ sửa lỗi 08/01 chưa tính vì chưa biết có bao nhiêu lỗi; sau 09/01 chỉ sửa lỗi chặn demo.

## 2. Cần chú ý

| Việc | Vì sao |
|---|---|
| S6-17 dọn code đã trễ hạn 28/12 | 🟢 Đã merge và deploy xong ngày 29/12. I03-TD sửa cùng repo Catalogue nên làm sau |
| Luong Chi Bach 84.5 h, khoảng 8 h một ngày từ 29/12 tới 07/01 | Tới hết 02/01 còn việc 🔴 thì cắt S6-04, 06 trước, rồi phần chuyển tiền của S6-10, sang Sprint 7 |
| PayPal: PR hoàn tiền đã merge 28/12 | INF-TD-01 đóng 29/12. Còn phần chuyển tiền ngày nhận phòng (S6-10); hoàn tiền trên server kiểm ở T05 |
| Tran Nhat Minh thêm 8 h của TD-2901, TD-2903, TD-2905, TD-2906, trùng ngày với I07 | Đọc TD-2906 trước (03/01), vì S6-16 và S6-14 gọi tới code đó. Webhook TD-2904 không xếp lịch: cách tự hỏi PayPal hiện tại đã đủ |
| Shared PMS hoặc mock phải có trước 04/01 | I07 cần; Tran Nhat Minh tự xử lý (PQ-2101), chưa tính giờ |
| INF-TD-07 → 10 | Không trả ở Sprint 6, không chặn việc nào, không chặn đợt test |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/01-overview|Overview]]
