---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, backlog, pps]
aliases: [Sprint 6 Backlog, PLAN-M2-21 Backlog]
status: Draft
created: 2026-12-27
updated: 2026-12-27
---
# 🏁 Sprint 6 GitHub Backlog

> [!abstract] TL;DR
> **Chỉ dùng để tạo issue sau Sprint 6 Planning.** Tạo mới 11 issue `[S6-NN]` và 5 issue `[I0x-TD]`, 6 issue `[INF-TD-NN]`; 6 task `S5-NN` giữ issue cũ, đổi field Sprint sang Sprint 6. Tổng 101.5 h.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index|Screen Domains]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]]

## 1. Quy ước

| Mục | Nội dung |
|---|---|
| Tiêu đề | `[S6-NN] <tên tiếng Anh>`, `[I03-TD] Pay the technical debt of Properties & Search` |
| Cha | US ở cột Cha; khối nợ không có US cha |
| Reviewer | Luong Chi Bach, như Sprint 5 |
| Field | Sprint 6 · Sprint Backlog · Milestone 2 · Deadline · Effort |
| S5-23 | [#270](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/270) đóng khi TD-M2-I1-07 trong I01-TD xong |

## 2. Backlog

### Việc chung

| ID | Việc | Cha | Mức | Assignee đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S6-02 | Đồng bộ lịch PLAN-M2-03, PLAN-M2-04 với Sprint 5, 6 (thay S5-03 chưa làm) | - | 🔴 | Luong Chi Bach | 28/12 23:59 | 2 h |
| INF-TD-01 | PayPal Sandbox | - | 🔴 | Tran Dinh Hai | 28/12 23:59 | 2 h |
| INF-TD-02 | Quyền Kafka | - | 🔴 | Luong Chi Bach | 01/01 23:59 | tính trong I01-TD |
| INF-TD-03 | Setup laptop | - | 🔴 | Tran Dinh Hai | 28/12 23:59 | 1 h |
| INF-TD-04 | Số đo lên Datadog | - | 🔴 | Luong Chi Bach | 02/01 23:59 | 4 h |
| INF-TD-05 | Gói Datadog | - | 🔴 | Luong Chi Bach | 28/12 23:59 | 1 h |
| INF-TD-11 | HTTPS Gateway → service | - | 🟡 | Luong Chi Bach | 05/01 23:59 | 6 h |

### I01 Auth & Profile

| ID | Việc | Cha | Mức | Assignee đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| I01-TD | Trả nợ: TD-M2-I1-02, TD-M2-I1-07, TD-M2-I1-09, TD-M2-I1-10 | - | 🔴 | Tran Nhat Minh | 01/01 23:59 | 9 h |

### I02 Tổng quan & thông báo

| ID | Việc | Cha | Mức | Assignee đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-26 | Tổng quan nối API: công suất, điểm, gói PMS | Epic M2-11 | 🔴 | Luong Chi Bach | 31/12 23:59 | 2 h |
| S5-27 | Chuông nối API: booking chờ, PMS sắp hết hạn, đánh giá mới | Epic M2-11 | 🔴 | Luong Chi Bach | 31/12 23:59 | 1.5 h |

### I03 Properties & Search

| ID | Việc | Cha | Mức | Assignee đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S6-04 | Search `matchMode=ANY` đọc Elasticsearch, dự phòng PostgreSQL 🎁 (trả TD-I03-07) | M2-06.4 [#194](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/194) | 🟡 | Tran Dinh Hai | 30/12 23:59 | 4 h |
| S6-06 | Cache Redis theo thành phố cho Search (trả TD-I03-09; phần chọn shard đã có trong Search #5) | M2-06.6 [#196](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/196) | 🟡 | Tran Dinh Hai | 30/12 23:59 | 4 h |
| I03-TD | Trả nợ: TD-I03-02, TD-I03-03, TD-I03-05, TD-I03-06, TD-I03-10, TD-I03-12, TD-I03-11 | - | 🟡 | Tran Dinh Hai | 29/12 23:59 | 11.5 h |

### I04 Discounts

| ID | Việc | Cha | Mức | Assignee đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| I04-TD | Trả nợ: TD-I04-02 | - | 🔴 | Tran Dinh Hai | 28/12 23:59 | 1 h |

### I05 Bookings

| ID | Việc | Cha | Mức | Assignee đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S6-07 | Trừ giảm giá Premium trong báo giá (trả TD-I04-01, TD-I05-03) | M2-07.6 [#203](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/203) | 🔴 | Tran Dinh Hai | 02/01 23:59 | 4 h |
| S6-08 | API trạng thái booking cho CP (PP-API-09) | M2-07.8 [#205](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/205) | 🔴 | Tran Dinh Hai | 02/01 23:59 | 3 h |
| S6-10 | PayPal Sandbox thật: hoàn tiền, chuyển tiền ngày nhận phòng 🎁 (trả TD-I05-01, TD-I05-02) | M2-07.5 [#202](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/202) | 🟡 | Tran Dinh Hai | 02/01 23:59 | 8 h |
| I05-TD | Trả nợ: TD-I05-05, TD-I05-06, TD-I05-09, TD-I05-10 | - | 🟡 | Tran Dinh Hai | 31/12 23:59 | 4 h |

### I06 Ratings & Event

| ID | Việc | Cha | Mức | Assignee đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S6-11 | Bật gửi gợi ý sự kiện cho CP 🎁 (code đã có, công tắc đang tắt) | M2-09.3 [#212](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/212) | 🟡 | Tran Dinh Hai | 01/01 23:59 | 1 h |
| I06-TD | Trả nợ: TD-I06-04, TD-I06-06, TD-I06-08 | - | 🟡 | Tran Dinh Hai | 31/12 23:59 | 5 h |

### I07 PMS

| ID | Việc | Cha | Mức | Assignee đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| [S5-57](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302) | Infra: topic, biến môi trường | M2-12.1 | 🔴 | Tran Nhat Minh | 28/12 23:59 | 0.5 h |
| [S5-54](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) | Mua, gia hạn, tự động gia hạn, lịch sử thanh toán (PayPal giả) | M2-04.1 | 🔴 | Tran Nhat Minh | 30/12 23:59 | 5 h |
| [S5-55](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/300) | Gói hết hạn thì chặn thao tác PMS | M2-04.5 | 🟡 | Tran Nhat Minh | 03/01 23:59 | 2 h |
| [S5-56](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/301) | Bản sao provider, chi nhánh, phòng từ event | M2-04.2 | 🔴 | Tran Nhat Minh | 03/01 23:59 | 4 h |
| S6-13 | Chia phòng lên Shared PMS, gỡ phòng | M2-04.3 [#180](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/180) | 🔴 | Tran Nhat Minh | 04/01 23:59 | 4 h |
| S6-14 | Chuyển booking của partner sang Booking, trả kết quả | M2-04.4 [#181](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/181) | 🔴 | Tran Nhat Minh | 06/01 23:59 | 5 h |
| S6-15 | API và nút bật chia sẻ phòng lên PMS (Catalogue, web) | M2-04.3 [#180](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/180) | 🔴 | Tran Nhat Minh | 04/01 23:59 | 2 h |
| S6-16 | Booking nhận quote, create, cancel từ PMS, phát `pp.booking.status-changed` | M2-04.4 [#181](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/181) | 🔴 | Tran Nhat Minh | 05/01 23:59 | 5 h |

## 3. Testing Tasks

Tạo issue `[T0x]`; Done theo K1, K2 của [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]. "Thay cho" là mã cũ đã gộp vào, issue cũ trên board giữ nguyên.

| ID | Màn | Mức | Assignee | Deadline | Giờ | Thay cho |
|---|---|---|---|---|---|---|
| T01 | Auth & Profile | 🔴 | Luong Chi Bach | 02/01 23:59 | 3 h | S5-24, S6-03 |
| T02 | Tổng quan & chuông | 🔴 | Luong Chi Bach | 01/01 23:59 | 1.5 h | - |
| T03 | Properties & Search | 🔴 | Luong Chi Bach | 31/12 23:59 | 3 h | S6-05, S6-01 |
| T04 | Discounts | 🔴 | Luong Chi Bach | 29/12 23:59 | 1.5 h | - |
| T05 | Bookings | 🔴 | Luong Chi Bach | 03/01 23:59 | 5 h | S6-09, S6-01 |
| T06 | Ratings & Event | 🔴 | Luong Chi Bach | 03/01 23:59 | 2.5 h | S6-12, S6-01 |
| T07 | PMS | 🔴 | Tran Nhat Minh | 07/01 23:59 | Minh tự ước | S6-01 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-github-backlog|Sprint 5 GitHub Backlog]]
