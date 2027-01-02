---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, dependencies, pps]
aliases: [Sprint 6 Dependencies, PLAN-M2-21 Dependencies]
status: In Progress
created: 2026-12-27
updated: 2027-01-02
---
# 🔗 Sprint 6 - Phụ thuộc và thứ tự làm

> [!abstract] TL;DR
> I07 chờ nhiều nhất: I03, I05 và Shared PMS. Trong các khối nợ, I03-TD phải làm trước I05-TD và I06-TD; INF-TD-11 trả cuối cùng, xong mới test T01 → T07.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/03-github-backlog|GitHub Backlog]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]

## 1. Sơ đồ

![[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies-chart-v9.excalidraw|1000]]

| Ai | Chờ | Để có | Hiện trạng 27/12 |
|---|---|---|---|
| I07 PMS | I03 Properties | Event phòng, chi nhánh; **nút bật chia sẻ phòng** | Event đã có; Catalogue chưa có API bật `shared_to_pms`: S6-15 |
| I07 PMS | I05 Bookings | **Nhận quote, create, cancel từ PMS** và phát `pp.booking.status-changed` (D10 §5) | Booking mới có cột trong DB, chưa có listener: S6-16 |
| I07 PMS | Shared PMS | Nhận phòng, chuyển booking của partner | Mới có khung; Tran Nhat Minh tự xử lý (PQ-2101), được dùng mock theo D18 §11 |
| I07 PMS | I01 Auth | Event provider | ✅ Đã có trên `main` |
| I02 Tổng quan | I07 PMS | Trạng thái gói PMS | Chưa có |
| I05 Bookings | I04 Discounts | Gói giảm giá để trừ tiền | Đã có event |
| I05 Bookings | INF-TD-01 | Tài khoản PayPal Sandbox | 🟢 Xong 29/12, server đã nối PayPal Sandbox thật |
| S6-10 | S6-07, S6-08 | Cùng sửa Booking, nên S6-10 bắt đầu khi hai việc này đã lên `main` | Chưa làm; S6-07, S6-08 hạn 04/01, S6-10 hạn 05/01 |
| I05-TD | I03-TD | Lưu trữ phòng: TD-I05-10 làm cùng TD-I03-03 (PQ-4201) | Chưa làm |
| I06-TD | I03-TD | Không còn: cách lưu số lần thử lại để lại trong sổ nợ (PQ-4202) | Bỏ 30/12 |
| INF-TD-02 | I07 PMS | Topic mới của I07 phải thêm vào `access.txt` trước khi deploy | 🟢 Quyền đã bật 31/12 |
| INF-TD-04 | I03, I05 | Search, Kafka, outbox chạy trên `main` thì mới có gì để đo | ✅ Đã lên `main` 27/12 |
| INF-TD-04 | INF-TD-05 | Biết gói Datadog cho gửi bao nhiêu số đo riêng | Xong 29/12: gói sinh viên, 10 máy; trang của gói không ghi mức số đo riêng |
| INF-TD-04 | INF-TD-02 | Tài khoản Kafka chỉ đọc để đo tin dồn | 🟢 Đã tạo `pp-monitor` 31/12, dùng thật 02/01 |
| T01 → T06 | **Mọi khối nợ**, kể cả INF-TD-11, và mọi việc của I01 → I06 | Test một đợt, không phải thử lại vì nợ trả sau (chốt 29/12) | Xem [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index\|Testing Tasks]] |
| TD-2901 | INF-TD-01 | Code gọi PayPal của Booking để thêm test | 🟢 Bắt đầu được (29/12) |
| TD-2903 | INF-TD-01 | Hàm `refundedByHand` có sẵn trong Booking | 🟢 Bắt đầu được (29/12) |
| TD-2904 | Không chờ ai | Không ai chờ | Chưa xếp lịch |
| TD-2905 | Không chờ ai | Chỉ sửa hình | 🟢 Bắt đầu được (29/12) |
| TD-2906 | INF-TD-01 | Ba PR thu tiền đã merge để đọc lại | 🟢 Bắt đầu được (29/12) |
| I07 PMS (S6-16) | TD-2906 | Code thu tiền đã được người thứ hai đọc trước khi gọi tới | Chưa làm |
| T07 | I07, TD-2901, TD-2903, TD-2905, INF-TD-11 | PMS và nợ PayPal đã merge, deploy | Chưa làm |
| INF-TD-11 | Các khối nợ và việc khác của I01 → I06 | Đổi cách gọi mọi service nên trả cuối, ngay trước đợt test | Chưa làm |
| INF-TD-03, 06 → 10 | Không chờ ai | Cũng không ai chờ | Xem [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td\|INF-TD]] |

Các nợ TD-29NN làm song song với I07, không phải đợi I07 xong. INF-TD-01 đã đóng nên hình không vẽ mũi tên từ INF-TD-01 tới các nợ này.

TD-I03-03 và TD-I05-10 là một việc nằm ở cả hai service, phải làm cùng nhau. I04-TD không chờ khối nợ nào.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies|Dependencies Sprint 5]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
