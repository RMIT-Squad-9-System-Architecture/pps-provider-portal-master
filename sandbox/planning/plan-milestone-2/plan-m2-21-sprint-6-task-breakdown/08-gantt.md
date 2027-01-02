---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, gantt, schedule, pps]
aliases: [Sprint 6 Gantt, Lịch Sprint 6]
status: In Progress
created: 2026-12-27
updated: 2027-01-02
---
# 📅 Sprint 6 - Gantt

> [!abstract] TL;DR
> **Tính tới 02/01/2027, 33 dòng việc có 7 dòng Xong, 5 dòng Đang làm, 21 dòng Chưa làm.** Có 5 dòng đã quá hạn: INF-TD-03, S6-17, S6-02, INF-TD-01 và I01-TD.
>
> **Trả hết nợ rồi mới test một đợt.** Việc 🔴 hết 02/01, riêng S6-07, 08 hết 04/01. Việc 🟡 và INF-TD-11 hết 05/01. Test T01 → T07: 06/01 → 07/01, sửa lỗi 08/01.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]]

![[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt-chart-v16.excalidraw.png|1100]]

*Lịch và trạng thái từng việc của Sprint 6, tính tới 02/01/2027. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt-chart-v16.excalidraw|mở bản Excalidraw]].*

## 1. Trạng thái từng việc

Bảng này là nơi duy nhất để sửa trạng thái bằng tay. Việc quá hạn và gần hạn nằm trên, việc đã xong nằm cuối.

| Việc | PIC | Deadline | Trạng thái | Bằng chứng |
|---|---|---|---|---|
| **INF-TD-03** Setup laptop | Tran Dinh Hai | 28/12 | Chưa làm, **quá hạn** | [#323](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/323) còn mở, chưa có bằng chứng đã cài |
| **S6-17** Dọn code | Luong Chi Bach | 29/12 | Đang làm, **quá hạn** | [#310](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/310) còn mở. Code đã merge và deploy 29/12 ([[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/00-index\|PLAN-M2-36]]), nhưng các PR chưa có ai approve |
| **S6-02** Đồng bộ lịch | Luong Chi Bach | 29/12 | Đang làm, **quá hạn** | [#309](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/309) còn mở. [provider-portal-master#337](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/337) đã merge 29/12 |
| **INF-TD-01** PayPal Sandbox | Luong Chi Bach | 29/12 | Đang làm, **quá hạn** | [#321](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/321) còn mở, board ghi Review. Plan đã đóng 29/12 ([[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index\|PLAN-M2-29]]), nhưng chưa thử hoàn tiền trên server |
| **I01-TD** Nợ của Auth | Tran Nhat Minh | 01/01 | Đang làm, **quá hạn** | [#311](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/311) còn mở. [deploy#29](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/29), [discovery-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/6) chưa merge; phần này Luong Chi Bach làm tiếp từ 31/12 ([[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/00-index\|PLAN-M2-49]]) |
| **I02** Tổng quan | Luong Chi Bach | 02/01 | Chưa làm | [#316](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/316) còn mở, chưa có PR |
| **S6-11** Bật gợi ý sự kiện | Luong Chi Bach | 02/01 | Chưa làm | [#319](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/319) còn mở, chưa bật ([[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/00-index\|PLAN-M2-46]]) |
| **TD-2906** Đọc lại code thu tiền | Tran Nhat Minh | 03/01 | Chưa làm | [#343](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/343) còn mở, chưa có kết quả đọc code |
| **S6-07, 08** Premium, API cho CP | Luong Chi Bach | 04/01 | Chưa làm | [#318](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/318) còn mở. Mới có specs, chưa có code ([[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/00-index\|PLAN-M2-50]], [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/00-index\|PLAN-M2-51]]) |
| **S6-04, 06** Search: tìm ANY, cache | Luong Chi Bach | 04/01 | Chưa làm | [#317](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/317) còn mở. Mới có specs, chưa có code ([[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/00-index\|PLAN-M2-48]]) |
| **TD-2901** Test PayPal quá 5 giây | Tran Nhat Minh | 05/01 | Chưa làm | [#339](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/339) còn mở. Bản nháp [booking-service#12](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/12) đã đóng, chưa merge |
| **TD-2903** Ghi nhận trả tay | Tran Nhat Minh | 05/01 | Chưa làm | [#340](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/340) còn mở. Bản nháp [booking-service#13](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/13) đã đóng, chưa merge |
| **TD-2905** Sửa ba hình tên cũ | Tran Nhat Minh | 05/01 | Chưa làm | [#342](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/342) còn mở, chưa có PR |
| **S6-10** PayPal: chuyển tiền | Luong Chi Bach | 05/01 | Chưa làm | [#318](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/318) còn mở, board ghi In-Progress. Hoàn tiền đã chạy, phần chuyển tiền chưa có code ([[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/00-index\|PLAN-M2-47]]) |
| **INF-TD-11** HTTPS Gateway → service | Luong Chi Bach | 05/01 | Chưa làm | [#326](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/326) còn mở. Mới có specs ([[sandbox/planning/plan-milestone-2/plan-m2-34-inf-td-11-internal-https/00-index\|PLAN-M2-34]]) |
| **I07** PMS | Tran Nhat Minh | 06/01 | Đang làm | [#299](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299), [#300](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/300), [#301](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/301), [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302), [#320](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/320) còn mở. [pms-integration-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/10), [provider-client#13](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/13), [deploy#36](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/36) là bản nháp |
| **T01** Test Auth & Profile | Luong Chi Bach | 06/01 | Chưa làm | [#327](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/327) còn mở, chưa chạy bước thử nào |
| **T02** Test Tổng quan & chuông | Luong Chi Bach | 06/01 | Chưa làm | [#328](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/328) còn mở, chưa chạy bước thử nào |
| **T03** Test Properties & Search | Luong Chi Bach | 06/01 | Chưa làm | [#329](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/329) còn mở, chưa chạy bước thử nào |
| **T04** Test Discounts | Luong Chi Bach | 06/01 | Chưa làm | [#330](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/330) còn mở, chưa chạy bước thử nào |
| **T05** Test Bookings | Luong Chi Bach | 07/01 | Chưa làm | [#331](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/331) còn mở, chưa chạy bước thử nào |
| **T06** Test Ratings & Event | Luong Chi Bach | 07/01 | Chưa làm | [#332](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/332) còn mở, chưa chạy bước thử nào |
| **T07** Test PMS (Minh tự plan) | Tran Nhat Minh | 07/01 | Chưa làm | [#333](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/333) còn mở, chưa chạy bước thử nào |
| **Sửa lỗi** màn Auth, PMS | Tran Nhat Minh | 08/01 | Chưa làm | Chưa có issue, chờ kết quả T01 và T07 |
| **Sửa lỗi** Tổng quan → Ratings | Luong Chi Bach | 08/01 | Chưa làm | Chưa có issue, chờ kết quả T02 → T06 |
| **TD-2904** Webhook PayPal | Tran Nhat Minh | Chưa xếp lịch | Chưa làm | [#341](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/341) ở Product Backlog |
| **INF-TD-05** Gói Datadog | Luong Chi Bach | 29/12 | Xong | [#325](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/325) đã đóng |
| **I04-TD** Nợ của Discounts | Luong Chi Bach | 29/12 | Xong | [#313](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/313) đã đóng |
| **I03-TD** Nợ của Properties | Luong Chi Bach | 30/12 | Xong | [#312](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/312) đã đóng. [catalogue-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/9), [search-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/10), [provider-client#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/11) đã merge |
| **I05-TD** Nợ của Bookings | Luong Chi Bach | 31/12 | Xong | [#314](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/314) đã đóng. [booking-service#14](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/14) đã merge |
| **I06-TD** Nợ của Ratings | Luong Chi Bach | 31/12 | Xong | [#315](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/315) đã đóng. [event-notification-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/10), [rating-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/10), [deploy#33](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/33) đã merge |
| **INF-TD-02** Quyền Kafka | Luong Chi Bach | 01/01 | Xong | [#322](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/322) đã đóng. [deploy#35](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/35) đã merge |
| **INF-TD-04** Số đo lên Datadog | Luong Chi Bach | 02/01 | Xong | [#324](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/324) đã đóng. [deploy#38](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/38), [search-service#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/11), [deploy#39](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/39) đã merge |

**Cách cập nhật:**

1. Sửa cột Trạng thái thành `Xong`, `Đang làm` hoặc `Chưa làm`. Xóa chữ "quá hạn" khi việc đã xong.
2. Chỉ ghi `Xong` khi PR đã được approve, merge và deploy, và issue đã đóng. Testing task chỉ xong khi không còn lỗi nào. Dán link PR hoặc issue vào cột Bằng chứng.
3. Sửa lại số đếm ở TL;DR. Hình không tự đổi theo bảng, nên cần nhờ Claude vẽ lại hình từ bảng này.

> [!note] Lịch xếp lại 29/12 và 02/01
> **Đổi hạn 02/01:** S6-07, S6-08 lùi từ 01/01 sang 04/01; S6-10 phải làm sau hai việc này nên lùi từ 03/01 sang 05/01. INF-TD-11 và đợt test giữ nguyên ngày.
>
> Từ 29/12 Luong Chi Bach nhận mọi việc còn lại của Tran Dinh Hai, trừ INF-TD-03. Cùng ngày, 5 nợ PayPal TD-29NN chuyển sang Tran Nhat Minh.

Mỗi dòng một PIC. Dòng `S6-xx` là việc mới của Sprint 6; phần Sprint 5 của I03 → I06 đã xong nên không có ở đây. Ai chờ ai: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|sơ đồ phụ thuộc]].

## 2. Ai làm gì

| PIC | Việc | Ngày | Chờ |
|---|---|---|---|
| Tran Nhat Minh | **I07** PMS | 28/12 → 06/01 | I03, I05, Shared PMS |
| Tran Nhat Minh | **I01-TD** Nợ của Auth | 31/12 → 01/01 | Không chờ ai |
| Tran Nhat Minh | **TD-2901** Test PayPal trả lời quá 5 giây 🟡 | 05/01 | - |
| Tran Nhat Minh | **TD-2903** Ghi nhận đã trả tay cho khách squad khác 🟡 | 04/01 → 05/01 | - |
| Tran Nhat Minh | **TD-2904** Nhận webhook PayPal 🎁 | Chưa xếp lịch, chỉ làm khi cần nhanh hơn | - |
| Tran Nhat Minh | **TD-2905** Sửa ba hình còn tên `PARTNER_COLLECTED` 🟡 | 05/01 | - |
| Tran Nhat Minh | **TD-2906** Đọc lại code thu tiền khách squad khác 🟡 | 02/01 → 03/01 | - (làm trước S6-16) |
| Tran Dinh Hai | **INF-TD-03** Setup laptop | 28/12 | - |
| Luong Chi Bach | **S6-17** Dọn code | 28/12 → 29/12 | - |
| Luong Chi Bach | **S6-02** Đồng bộ lịch | 29/12 | - |
| Luong Chi Bach | **INF-TD-01** PayPal Sandbox | 28/12 → 29/12 | - |
| Luong Chi Bach | **INF-TD-05** Gói Datadog | 29/12 | - |
| Luong Chi Bach | **I04-TD** Nợ của Discounts | 29/12 | - |
| Luong Chi Bach | **I03-TD** Nợ của Properties | 30/12 → 02/01 | S6-17 merge xong ở Catalogue |
| Luong Chi Bach | **I05-TD** Nợ của Bookings | 02/01 | I03-TD |
| Luong Chi Bach | **I06-TD** Nợ của Ratings | 02/01 | I03-TD |
| Luong Chi Bach | **INF-TD-02** Quyền Kafka | 31/12 | I07 (đủ topic, S5-57) |
| Luong Chi Bach | **S6-07, 08** Premium, API cho CP | 04/01 | I05-TD |
| Luong Chi Bach | **INF-TD-04** Số đo lên Datadog | 02/01 | INF-TD-02, INF-TD-05 |
| Luong Chi Bach | **I02** Tổng quan; **INF-TD-06** Trang `/privacy` | 02/01 | I07 (gói PMS, S5-54 có ngày 30/12) |
| Luong Chi Bach | **S6-11** Bật gợi ý sự kiện | 02/01 | I06-TD |
| Luong Chi Bach | **S6-10** PayPal: chuyển tiền ngày nhận phòng 🟡 | 05/01 | INF-TD-01, I05-TD, S6-07, 08 |
| Luong Chi Bach | **S6-04, 06** Search: tìm ANY, cache 🟡 | 04/01 | I03-TD |
| Luong Chi Bach | **INF-TD-11** HTTPS Gateway → service 🟡 | 05/01 | Mọi việc và nợ ở trên |
| Luong Chi Bach | **T01 → T04** Test Auth, Tổng quan, Properties, Discounts | 06/01 | Đã trả hết nợ, gồm I01-TD, 4 nợ TD-29NN có lịch và INF-TD-11 |
| Luong Chi Bach | **T05, T06** Test Bookings, Ratings | 07/01 | Như trên |
| Tran Nhat Minh | **T07** Test PMS (Minh tự plan) | 07/01 | I07, TD-2901, TD-2903, TD-2905, INF-TD-11 |
| Luong Chi Bach, Tran Nhat Minh | **Sửa lỗi**, thử lại: Minh sửa Auth, PMS; Bách sửa các màn còn lại | 08/01 | T01 → T07 |

**Done** khi PR được approve, merge, rồi deploy xanh. PR của Luong Chi Bach do Tran Dinh Hai hoặc Tran Nhat Minh approve ([[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]).

Tổng giờ: Tran Nhat Minh 48.5 h · Tran Dinh Hai 1 h · Luong Chi Bach 84.5 h.

Test `T0x` chỉ bắt đầu khi **mọi khối nợ và mọi việc của I01 → I06** đã merge, deploy (chốt 29/12). INF-TD-11 đổi cách gọi mọi service nên trả cuối cùng, ngay trước đợt test, để chỉ phải test một lần. Giờ sửa lỗi 08/01 chưa tính vì chưa biết có bao nhiêu lỗi; sau 09/01 chỉ sửa lỗi chặn demo.

## 3. Cần chú ý

| Việc | Vì sao |
|---|---|
| S6-17 dọn code đã trễ hạn 28/12 | 🟢 Đã merge và deploy xong ngày 29/12. I03-TD sửa cùng repo Catalogue nên làm sau |
| Luong Chi Bach 84.5 h, khoảng 8 h một ngày từ 29/12 tới 07/01 | Tới hết 02/01 còn việc 🔴 (trừ S6-07, 08) thì cắt S6-04, 06 trước, rồi phần chuyển tiền của S6-10, sang Sprint 7 |
| PayPal: PR hoàn tiền đã merge 28/12 | INF-TD-01 đóng 29/12. Còn phần chuyển tiền ngày nhận phòng (S6-10); hoàn tiền trên server kiểm ở T05 |
| Tran Nhat Minh thêm 8 h của TD-2901, TD-2903, TD-2905, TD-2906, trùng ngày với I07 | Đọc TD-2906 trước (03/01), vì S6-16 và S6-14 gọi tới code đó. Webhook TD-2904 không xếp lịch: cách tự hỏi PayPal hiện tại đã đủ |
| Ngày 04/01 có 15 h việc, ngày 05/01 có 14 h | 04/01: S6-07, 08 (7 h) và S6-04, 06 (8 h). 05/01: S6-10 (8 h) rồi tới INF-TD-11 (6 h). Không kịp thì theo luật cắt ở trên để 06/01 vẫn bắt đầu test |
| Shared PMS hoặc mock phải có trước 04/01 | I07 cần; Tran Nhat Minh tự xử lý (PQ-2101), chưa tính giờ |
| INF-TD-07 → 10 | Không trả ở Sprint 6, không chặn việc nào, không chặn đợt test |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/01-overview|Overview]]
