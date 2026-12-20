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
> **Chỉ dùng để tạo issue trên GitHub Project.** 57 task, 160.5 h, xếp theo domain; 🔴 bắt buộc cho nghiệm thu 134 h, 🟡 được trễ 26.5 h. Mỗi task là sub-issue của US ở cột Cha.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|Screen Domains]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies|Dependencies]]

## 1. Quy ước

| Cột | Nghĩa |
|---|---|
| ID | `S5-NN`; tiêu đề issue `[S5-NN] <tên tiếng Anh>` |
| Cha | US mà task là sub-issue (PLAN-M2-02) |
| Mức | 🔴 bắt buộc trước deadline domain · 🟡 được trễ sang Sprint 6 |
| Assignee | Theo PIC domain (giao 2026-12-21); D02 và việc chung chưa giao |
| Reviewer | `[CẦN ĐIỀN]`; D01 gửi PR sớm cho Luong Chi Bach trước 22/12 23:59 |
| Field | Sprint = Sprint 5 · Status = Sprint Backlog · Milestone 2 · Deadline · Effort; checklist DoD từ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done\|05 DoD]] |

## 2. Backlog

### Việc chung

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-01 | Onboarding dev theo HO-M2-07 07 trong Sprint Planning | - | 🔴 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 23/12 | 1 h |
| S5-02 | Đóng 7 task Sprint 3 còn mở; đóng M2-03.2, M2-11.3, M2-11.4 bằng bằng chứng UI mock | M2-12.1 #220 | 🔴 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 23/12 | 1.5 h |
| S5-03 | Đồng bộ lịch PLAN-M2-03, PLAN-M2-04 (AGENTS §3j) | - | 🔴 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 23/12 | 2 h |
| S5-04 | Sửa monitor Datadog "restart liên tục" | M2-12.1 #220 | 🟡 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 24/12 | 0.5 h |
| S5-05 | `setup-db-viewer.ps1 -Via m1` lấy được CA | M2-12.1 #220 | 🟡 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 27/12 | 1 h |

### D01 Auth & Profile

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-06 | Discovery 2 instance, heartbeat, eviction | M2-10.2 #215 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-07 | Gateway route `/api/v1/*`, CORS | M2-01.1 #159 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 3.5 h |
| S5-08 | Gateway kiểm JWE, token thu hồi | M2-01.2 #160 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-09 | Security filter từng service, secret Gateway | M2-01.2 #160 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-10 | Rate limit IP, partner key, provider | M2-01.4 #162 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-11 | Partner key cho CP | M2-01.3 #161 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-12 | Đăng ký, shard, routing | M2-02.1 #164 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 5 h |
| S5-13 | Kích hoạt qua email | M2-02.2 #165 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-14 | Đăng nhập email hoặc số điện thoại | M2-02.3 #166 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-15 | Khóa sau 5 lần sai | M2-02.4 #167 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-16 | Đăng xuất, thu hồi cả phiên | M2-02.5 #168 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-17 | Refresh token, cookie an toàn | M2-02.6 #169 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-18 | Đăng nhập Google | M2-02.7 #170 | 🟡 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-19 | Profile, loại hình provider | M2-02.9 #172 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-20 | Chuyển shard khi đổi quốc gia | M2-02.11 #174 | 🟡 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-21 | Logo lên R2, kiểm file | M2-02.10 #173 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-22 | `ProviderChanged` qua outbox | M2-02.12 #175 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-23 | Kafka principal, ACL mỗi service | M2-12.1 #220 | 🟡 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-24 | Kiểm thật đăng nhập, checklist bảo mật trên `main` | M2-02.5 #168 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 1 h |
| S5-25 | Infra + seed Account | M2-13.1 #221 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 23/12 23:59 | 1 h |

### D02 Tổng quan & thông báo

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-26 | Tổng quan nối API | Epic M2-11 #155 | 🔴 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 2 h |
| S5-27 | Chuông nối API | Epic M2-11 #155 | 🔴 | `[CẦN ĐIỀN]` | `[CẦN ĐIỀN]` | 29/12 12:00 | 1.5 h |

### D03 Properties & Search

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-28 | Chi nhánh, API thành phố | M2-05.1 #183 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 5 h |
| S5-29 | Tạo phòng | M2-05.2 #184 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-30 | Danh sách, chi tiết, sửa phòng | M2-05.3 #185 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 5 h |
| S5-31 | Tiện nghi | M2-05.6 #188 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-32 | Ảnh phòng lên R2, kiểm file | M2-05.5 #187 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-33 | Lưu trữ phòng | M2-05.4 #186 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-34 | Search read model | M2-06.7 #197 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-35 | Search theo từ khóa, thành phố, loại | M2-06.1 #191 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-36 | Search tóm tắt, chi tiết provider | M2-06.2 #192 | 🟡 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-37 | Search listing còn trống | M2-06.3 #193 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-38 | Infra + seed Catalogue, topic Search | M2-13.1 #221 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |

### D04 Discounts

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-39 | Gói giảm giá | M2-05.7 #189 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 26/12 12:00 | 3 h |
| S5-40 | Gói cho từng phòng | M2-05.7 #189 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 26/12 12:00 | 3 h |

### D05 Bookings

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-41 | Danh sách booking | M2-07.3 #200 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-42 | Quyết định của lễ tân | M2-07.3 #200 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 4 h |
| S5-43 | Giữ phòng, inventory snapshot | M2-07.2 #199 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-44 | Booking từ CP qua Kafka | M2-07.1 #198 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 5 h |
| S5-45 | Hoàn tiền, gửi lại | M2-07.4 #201 | 🟡 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-46 | Infra + seed Booking | M2-13.1 #221 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 1 h |

### D06 Ratings & Event

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-47 | Điểm tổng, bình luận | M2-08.1 #206 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-48 | 3 hạng mục | M2-08.2 #207 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-49 | Hỏi CP qua Kafka, gửi lại | M2-08.3 #208 | 🟡 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-50 | Rating summary cho Search | M2-08.4 #209 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-51 | Event nhận favorite từ CP | M2-09.1 #210 | 🟡 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 2 h |
| S5-52 | Event top 2 provider | M2-09.2 #211 | 🟡 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 3 h |
| S5-53 | Infra + seed Rating, Event | M2-13.1 #221 | 🔴 | Tran Dinh Hai | `[CẦN ĐIỀN]` | 23/12 23:59 | 1 h |

### D07 PMS

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-54 | Gói PMS: mua, gia hạn | M2-04.1 #178 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 27/12 12:00 | 5 h |
| S5-55 | Chặn khi gói hết hạn | M2-04.5 #182 | 🟡 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 27/12 12:00 | 2 h |
| S5-56 | Replica | M2-04.2 #179 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 27/12 12:00 | 4 h |
| S5-57 | Infra PMS Integration | M2-12.1 #220 | 🔴 | Tran Nhat Minh | `[CẦN ĐIỀN]` | 27/12 12:00 | 0.5 h |

## 3. Tổng effort

| Nhóm | Task | Giờ |
|---|---|---|
| Việc chung | 5 | 6 h |
| D01 Auth & Profile | 20 | 58.5 h |
| D02 Tổng quan & thông báo | 2 | 3.5 h |
| D03 Properties & Search | 11 | 38 h |
| D04 Discounts | 2 | 6 h |
| D05 Bookings | 6 | 20 h |
| D06 Ratings & Event | 7 | 17 h |
| D07 PMS | 4 | 11.5 h |
| **Tổng** | **57** | **160.5 h** |

## 4. Issue trên GitHub Project

Chưa tạo. Tạo sau khi chốt PQ-901 và xong S5-03. Số issue điền vào bảng trên khi tạo.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview|PLAN-M2-04 Overview]] (quy ước board)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
