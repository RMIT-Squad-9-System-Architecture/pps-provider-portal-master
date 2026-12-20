---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, backlog, pps]
aliases: [Sprint 5 Backlog, PLAN-M2-08 Backlog, Sprint 5 GitHub Backlog]
sprint: Sprint 5
sprint-start: 2026-12-23
sprint-end: 2026-12-29
status: Draft
created: 2026-12-19
updated: 2026-12-20
---
# 🏁 Sprint 5 GitHub Backlog

> [!abstract] TL;DR
> **Chỉ dùng để tạo issue trên GitHub Project.** 55 task, 150.5 h, xếp theo domain. Mỗi task là sub-issue của US ở cột Cha.
> Ba đợt deadline: **24/12** nền · **27/12** tính năng · **29/12 12:00** tích hợp, nghiệm thu.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-non-screen-backlog|Backlog không màn]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-dependencies|Dependencies]]

## 1. Quy ước

| Cột | Nghĩa |
|---|---|
| ID | `S5-NN`; tiêu đề issue `[S5-NN] <tên tiếng Anh>` |
| Cha | US mà task là sub-issue (PLAN-M2-02) |
| Assignee, Reviewer | `[CẦN ĐIỀN]`, Luong Chi Bach điền theo Epic |
| Field | Sprint = Sprint 5 · Status = Sprint Backlog · Milestone 2 · Deadline · Effort; checklist DoD từ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-definition-of-done\|06 DoD]] |

## 2. Backlog

### Việc chung

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-01 | Onboarding dev theo HO-M2-07 07 trong Sprint Planning | - | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 23/12 | 1 h |
| S5-02 | Đóng 7 task Sprint 3 còn mở | M2-12.1 #220 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 23/12 | 1 h |
| S5-03 | Đồng bộ lịch PLAN-M2-03, PLAN-M2-04 (AGENTS §3j) | - | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 23/12 | 2 h |
| S5-04 | Sửa monitor Datadog "restart liên tục" | M2-12.1 #220 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 0.5 h |
| S5-05 | `setup-db-viewer.ps1 -Via m1` lấy được CA | M2-12.1 #220 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 1 h |

### D01 Auth & Profile

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-06 | Discovery 2 instance, heartbeat, eviction | M2-10.2 #215 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 2 h |
| S5-07 | Gateway route qua Discovery | M2-01.1 #159 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 3 h |
| S5-08 | Gateway kiểm JWE, token thu hồi | M2-01.2 #160 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 4 h |
| S5-09 | Đăng ký, shard, routing | M2-02.1 #164 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 5 h |
| S5-10 | Kích hoạt qua email | M2-02.2 #165 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-11 | Đăng nhập email hoặc số điện thoại | M2-02.3 #166 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 4 h |
| S5-12 | Khóa sau 5 lần sai | M2-02.4 #167 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 2 h |
| S5-13 | Đăng xuất, thu hồi token | M2-02.5 #168 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 2 h |
| S5-14 | Refresh token | M2-02.6 #169 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-15 | Đăng nhập Google | M2-02.7 #170 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 4 h |
| S5-16 | Profile, loại hình provider | M2-02.9 #172 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-17 | Chuyển shard khi đổi quốc gia | M2-02.11 #174 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 4 h |
| S5-18 | Logo lên R2 | M2-02.10 #173 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-19 | `ProviderChanged` qua outbox | M2-02.12 #175 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 3 h |
| S5-20 | Kiểm thật chuỗi đăng nhập trên `main` (S11-7) | M2-02.5 #168 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 1 h |
| S5-21 | Infra + seed Account | M2-13.1 #221 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 1 h |

### D02 Tổng quan & thông báo

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-22 | Tổng quan nối API | Epic M2-11 #155 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 2 h |
| S5-23 | Chuông nối API | Epic M2-11 #155 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 1.5 h |

### D03 Properties

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-24 | Chi nhánh, API thành phố | M2-05.1 #183 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 5 h |
| S5-25 | Tạo phòng | M2-05.2 #184 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 4 h |
| S5-26 | Danh sách, chi tiết, sửa phòng | M2-05.3 #185 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 5 h |
| S5-27 | Tiện nghi | M2-05.6 #188 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 2 h |
| S5-28 | Ảnh phòng lên R2 | M2-05.5 #187 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 4 h |
| S5-29 | Lưu trữ phòng | M2-05.4 #186 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-30 | Infra + seed Catalogue | M2-13.1 #221 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 1.5 h |

### D04 Discounts

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-31 | Gói giảm giá | M2-05.7 #189 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-32 | Gói cho từng phòng | M2-05.7 #189 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 3 h |

### D05 Bookings

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-33 | Danh sách booking | M2-07.3 #200 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 4 h |
| S5-34 | Quyết định của lễ tân | M2-07.3 #200 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 4 h |
| S5-35 | Giữ phòng, inventory snapshot | M2-07.2 #199 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-36 | Hoàn tiền, gửi lại | M2-07.4 #201 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 3 h |
| S5-37 | Infra + seed Booking | M2-13.1 #221 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 1 h |

### D06 Ratings

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-38 | Điểm tổng, bình luận | M2-08.1 #206 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-39 | 3 hạng mục | M2-08.2 #207 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 3 h |
| S5-40 | Hỏi CP qua Kafka, gửi lại | M2-08.3 #208 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 3 h |
| S5-41 | Infra + seed Rating | M2-13.1 #221 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 0.5 h |

### D07 PMS

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-42 | Gói PMS: mua, gia hạn | M2-04.1 #178 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 5 h |
| S5-43 | Chặn khi gói hết hạn | M2-04.5 #182 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 2 h |
| S5-44 | Replica | M2-04.2 #179 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 4 h |
| S5-45 | Infra PMS Integration | M2-12.1 #220 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 0.5 h |

### Không màn

| ID | Việc | Cha | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-46 | Partner key cho CP | M2-01.3 #161 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 2 h |
| S5-47 | Search read model | M2-06.7 #197 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 4 h |
| S5-48 | Search theo từ khóa, thành phố, loại | M2-06.1 #191 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 4 h |
| S5-49 | Search tóm tắt, chi tiết provider | M2-06.2 #192 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 2 h |
| S5-50 | Search listing còn trống | M2-06.3 #193 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 3 h |
| S5-51 | Booking từ CP qua Kafka | M2-07.1 #198 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 5 h |
| S5-52 | Rating summary cho Search | M2-08.4 #209 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 2 h |
| S5-53 | Event nhận favorite từ CP | M2-09.1 #210 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 2 h |
| S5-54 | Event top 2 provider | M2-09.2 #211 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 3 h |
| S5-55 | Topic search, booking, event | M2-12.1 #220 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 1 h |

## 3. Tổng effort

| Nhóm | Task | Giờ |
|---|---|---|
| Việc chung | 5 | 5.5 h |
| D01 → D07 (7 domain màn) | 40 | 117 h |
| Không màn | 10 | 28 h |
| **Tổng** | **55** | **150.5 h** |

## 4. Issue trên GitHub Project

Chưa tạo. Tạo sau khi chốt PQ-901 và xong S5-03. Số issue điền vào bảng trên khi tạo.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview|PLAN-M2-04 Overview]] (quy ước board)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
