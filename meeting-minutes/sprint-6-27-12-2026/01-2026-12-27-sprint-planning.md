---
tags: [meeting-minutes, pps, sprint-planning, sprint-6]
aliases: [Sprint 6 Planning 2026-12-27, Sprint 6 Planning]
date: 2026-12-27
time: "Buổi tối"
meeting-type: Sprint Planning
channel: "Online"
milestone: Milestone-2
sprint: Sprint 6
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Sprint 6 Planning - 2026-12-27

> [!abstract] Tóm tắt
> Task chỉ Done khi đã merge và deploy. Mỗi domain một nhánh `feature/<name>/i<x>`, cùng tên ở mọi repo. Trong tuần Bách test và ghi lỗi, PIC của màn sửa. Code xong hết 02/01/2027, riêng PMS hết 07/01/2027. Anh Hải dọn code Catalogue, Booking, Rating trước 12:00 trưa 28/12.

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-6-27-12-2026/00-index|🏃 Sprint 6]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-5-21-12-2026/01-2026-12-21-sprint-planning|Sprint 5 Planning]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-12-27, buổi tối |
| Loại họp | Sprint Planning (Sprint 6) |
| Kênh | Online |
| Có mặt | 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s4041605)<br>4. Dao Duc Lam (Team 18, CP) |
| Vắng (lý do) | Không |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Định nghĩa Done
2. Quy tắc nhánh và PR
3. Bách test, ghi lỗi trong tuần
4. Việc dọn code của anh Hải
5. Giao việc Sprint 6 theo PLAN-M2-21

## 3. Stand-up: Did / Do / Blocks

Did lấy theo PR đã merge trên GitHub; Do lấy theo phần giao việc.

| Người | Did | Do | Blocks | GitHub task |
|---|---|---|---|---|
| Luong Chi Bach | Review, merge PR của I01, I03 → I06; lập PLAN-M2-21 | I02, nợ hạ tầng, test T01 → T06 | Không | [#316](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/316), [#322](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/322), [#324](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/324) → [#326](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/326), [#327](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/327) → [#332](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/332) |
| Tran Nhat Minh | I01 Auth & Profile: merge, deploy 25/12 | I07 PMS, nợ của I01, test T07 | Cần Shared PMS hoặc mock trước 04/01, tự xử lý | [#299](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) → [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302), [#311](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/311), [#320](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/320), [#333](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/333) |
| Tran Dinh Hai | I03 → I06: merge, deploy 27/12, chậm so với hạn 23/12 và 26/12 | Dọn code, nợ của I03 → I06, phần mới của Search và Booking | PayPal chờ Bách merge deploy #30 và đưa key lên server | [#310](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/310), [#312](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/312) → [#315](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/315), [#317](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/317) → [#319](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/319), [#321](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/321), [#323](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/323) |
| Dao Duc Lam (CP) | Dự họp, không báo cáo task PP | Không nhận task PP | Không | Không |

## 4. Nội dung thảo luận

Ghi raw theo nội dung ghi nhận trong buổi họp:

```text
1-Vấn đề DOD --> gửi code không phải là done --> mà phải là merged và deployed
--> Anh Hải chậm tiến độ.

2-Vấn đề PR:
Bản thân mình đã breakdown cục task to rồi thì làm ơn đừng breakdown task nhỏ nữa --> Khi tạo branch thì fearture/<name>/i<x>, đặt tất cả các branch cùng tển cho dễ.

3-trong tuần Bách sẽ testing + log defects --> anh em cần sẵn sàng giải quyết.

4- Task của anh Hải (Deadline: 12h trưa mai)

dọn trong thư mục controleer sao lại để APIError Record --> phải ném vào dto --> tương tự áp dụng cho dto, service cho nó consistent

(lấy account service làm gold standards)
```

> [!note] Bổ sung theo PLAN-M2-21 (Luong Chi Bach chốt 2026-12-27)
> - "12h trưa mai" = 12:00 ngày 28/12/2026. Việc này là S6-17.
> - PIC của màn sửa lỗi: Tran Nhat Minh với Auth; Tran Dinh Hai với Properties, Discounts, Bookings, Ratings; Luong Chi Bach với Tổng quan. PMS do Tran Nhat Minh tự test, tự sửa.
> - Số giờ là ước tính trong plan: Minh 40.5 h, Hải 52.5 h, Bách 33 h, chưa gồm giờ sửa lỗi.

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Gửi code chưa phải là Done; Done là đã merge và deploy. Bách approve và merge | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done\|DoD Sprint 6]] |
| 2 | Nhánh `feature/<name>/i<x>`, cùng tên ở mọi repo; không chia nhỏ task đã được chia | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done\|DoD Sprint 6]] |
| 3 | Bách test và ghi lỗi trong tuần; PIC của màn sửa; test Done khi không còn lỗi | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index\|Testing Tasks]] |
| 4 | Dọn `controller`, `service`, `dto` theo mẫu Account Service | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/10-s6-17-code-cleanup\|S6-17]] |
| 5 | Code merge, deploy hết 02/01/2027; PMS hết 07/01/2027 | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt\|Gantt]] |
| 6 | HTTP giữa Gateway và service lệch design, coi là nợ kỹ thuật và trả trong Sprint 6 | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td\|INF-TD-11]] |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | S6-17: Dọn code: record vào `dto`, `controller` chỉ còn controller (Catalogue, Booking, Rating) | Tran Dinh Hai | 2026-12-28, 12:00 | 4 h | [#310](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/310) |
| 2 | I03-TD: Trả nợ của Properties & Search | Tran Dinh Hai | 2026-12-29, 23:59 | 11.5 h | [#312](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/312) |
| 3 | I04-TD: Trả nợ của Discounts | Tran Dinh Hai | 2026-12-28, 23:59 | 1 h | [#313](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/313) |
| 4 | I05-TD: Trả nợ của Bookings | Tran Dinh Hai | 2026-12-31, 23:59 | 4 h | [#314](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/314) |
| 5 | I06-TD: Trả nợ của Ratings & Event | Tran Dinh Hai | 2026-12-31, 23:59 | 5 h | [#315](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/315) |
| 6 | S6-04, S6-06: Search: tìm ANY, cache theo thành phố | Tran Dinh Hai | 2026-12-30, 23:59 | 8 h | [#317](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/317) |
| 7 | S6-07, S6-08, S6-10: Booking: giảm giá Premium, API trạng thái cho CP, PayPal Sandbox | Tran Dinh Hai | 2027-01-02, 23:59 | 15 h | [#318](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/318) |
| 8 | S6-11: Bật gửi gợi ý sự kiện cho CP | Tran Dinh Hai | 2027-01-01, 23:59 | 1 h | [#319](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/319) |
| 9 | INF-TD-01: PayPal Sandbox cho Booking | Tran Dinh Hai | 2026-12-28, 23:59 | 2 h | [#321](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/321) |
| 10 | INF-TD-03: Setup laptop của Hải | Tran Dinh Hai | 2026-12-28, 23:59 | 1 h | [#323](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/323) |
| 11 | I01-TD: Trả nợ của Auth & Profile | Tran Nhat Minh | 2027-01-01, 23:59 | 9 h | [#311](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/311) |
| 12 | S6-13 → S6-16: PMS: chia phòng, chuyển booking của partner | Tran Nhat Minh | 2027-01-06, 23:59 | 16 h | [#320](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/320) |
| 13 | T07: Test PMS | Tran Nhat Minh | 2027-01-07, 23:59 | 4 h | [#333](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/333) |
| 14 | S5-54 → S5-57: PMS mang sang từ Sprint 5: mua gói, chặn khi hết hạn, bản sao dữ liệu, hạ tầng | Tran Nhat Minh | 2027-01-03, 23:59 (S5-57: 28/12, S5-54: 30/12) | 11.5 h | [#299](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) → [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302) |
| 15 | S6-02: Đồng bộ lịch PLAN-M2-03, PLAN-M2-04 với Sprint 5, 6 | Luong Chi Bach | 2026-12-28, 23:59 | 2 h | [#309](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/309) |
| 16 | I02 Tổng quan và chuông nối API thật | Luong Chi Bach | 2026-12-31, 23:59 | 3.5 h | [#316](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/316) |
| 17 | INF-TD-02: Quyền Kafka riêng từng service | Luong Chi Bach | 2027-01-01, 23:59 | Tính trong I01-TD | [#322](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/322) |
| 18 | INF-TD-04: Số đo nghiệp vụ trên Datadog | Luong Chi Bach | 2027-01-02, 23:59 | 4 h | [#324](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/324) |
| 19 | INF-TD-05: Chọn gói Datadog | Luong Chi Bach | 2026-12-28, 23:59 | 1 h | [#325](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/325) |
| 20 | INF-TD-11: HTTPS giữa Gateway và service | Luong Chi Bach | 2027-01-05, 23:59 | 6 h | [#326](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/326) |
| 21 | T01: Test Auth & Profile | Luong Chi Bach | 2027-01-02, 23:59 | 3 h | [#327](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/327) |
| 22 | T02: Test Tổng quan & chuông | Luong Chi Bach | 2027-01-01, 23:59 | 1.5 h | [#328](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/328) |
| 23 | T03: Test Properties & Search | Luong Chi Bach | 2026-12-31, 23:59 | 3 h | [#329](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/329) |
| 24 | T04: Test Discounts | Luong Chi Bach | 2026-12-29, 23:59 | 1.5 h | [#330](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/330) |
| 25 | T05: Test Bookings | Luong Chi Bach | 2027-01-03, 23:59 | 5 h | [#331](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/331) |
| 26 | T06: Test Ratings & Event | Luong Chi Bach | 2027-01-03, 23:59 | 2.5 h | [#332](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/332) |

> [!note] Đổi sau họp (Luong Chi Bach quyết định)
> - 28/12: S6-17, S6-10, INF-TD-01 chuyển từ Tran Dinh Hai sang Luong Chi Bach.
> - 29/12: mọi việc còn lại của Tran Dinh Hai chuyển sang Luong Chi Bach, trừ INF-TD-03. Trả hết nợ rồi mới test một đợt.
> - Bảng trên giữ nguyên như lúc họp; PIC và deadline mới ở [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt|Gantt]].

## 7. Blockers cần escalate

- Báo CP trước khi bật quyền Kafka ([#322](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/322)) và trước khi tắt một bản Booking để test ([#331](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/331)).
- PMS cần Shared PMS hoặc mock trước 04/01/2027; anh Minh tự xử lý.
- Anh Hải nặng nhất (52.5 h); trễ thì lùi phần Search ([#317](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/317)) trước.

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04) - [#334](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/334) (cột Documentation)
- [x] Tạo GitHub task cho mọi action item (assignee, deadline, effort, reviewer): 25 issue [#309](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/309) → [#333](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/333); [#299](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) → [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302) chuyển sang Sprint 6
- [x] Dọn board: 44 task Sprint 5 đã merge, deploy sang Done; [#270](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/270), [#271](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/271) đóng vì gộp vào task mới
- [x] Ghi rationale nếu có quyết định kỹ thuật: không có quyết định mới, INF-TD-11 làm theo design D15 có sẵn
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-6-27-12-2026/00-index|Sprint 6 index]] và [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes index]]

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21 Sprint 6 Task Breakdown]]
- [[pps-provider-portal-master/meeting-minutes/sprint-5-21-12-2026/00-index|Sprint 5 - Meeting Minutes]]
