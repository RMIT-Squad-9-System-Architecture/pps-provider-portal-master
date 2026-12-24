---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, backlog, pps]
aliases: [Sprint 5 Backlog, PLAN-M2-08 Backlog, Sprint 5 GitHub Backlog]
sprint: Sprint 5
sprint-start: 2026-12-21
sprint-end: 2026-12-29
status: Draft
created: 2026-12-19
updated: 2026-12-24
---
# 🏁 Sprint 5 GitHub Backlog

> [!abstract] TL;DR
> **Chỉ dùng để tạo issue trên GitHub Project.** 58 task, 166.5 h (57 từ Sprint Planning, thêm `S5-58` phát sinh 2026-12-23), xếp theo domain; 🔴 bắt buộc cho nghiệm thu 140 h, 🟡 được trễ 26.5 h. Mỗi task là sub-issue của US ở cột Cha.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|Screen Domains]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies|Dependencies]]

## 1. Quy ước

| Cột | Nghĩa |
|---|---|
| ID | `S5-NN`; tiêu đề issue `[S5-NN] <tên tiếng Anh>` |
| Cha | US mà task là sub-issue (PLAN-M2-02) |
| Mức | 🔴 bắt buộc trước deadline domain · 🟡 được trễ sang Sprint 6 |
| Assignee | Theo PIC domain (giao ở [[pps-provider-portal-master/meeting-minutes/sprint-5-21-12-2026/01-2026-12-21-sprint-planning\|Sprint 5 Planning 2026-12-21]]); I02 và việc chung là phi chức năng, để sau, chưa log board |
| Reviewer | Luong Chi Bach review mọi PR; I01 gửi PR sớm trước 22/12 23:59 |
| Field | Sprint = Sprint 5 · Status = Sprint Backlog · Milestone 2 · Deadline · Effort; checklist DoD từ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done\|05 DoD]] |

## 2. Backlog

### Việc chung

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-01 | Onboarding dev theo HO-M2-07 07 trong Sprint Planning | - | 🔴 | Để sau (phi chức năng) | Luong Chi Bach | 23/12 | 1 h |
| S5-02 | Đóng 7 task Sprint 3 còn mở; đóng M2-03.2, M2-11.3, M2-11.4 bằng bằng chứng UI mock | M2-12.1 #220 | 🔴 | Để sau (phi chức năng) | Luong Chi Bach | 23/12 | 1.5 h |
| S5-03 | Đồng bộ lịch PLAN-M2-03, PLAN-M2-04 (AGENTS §3j) | - | 🔴 | Để sau (phi chức năng) | Luong Chi Bach | 23/12 | 2 h |
| S5-04 | Sửa monitor Datadog "restart liên tục" | M2-12.1 #220 | 🟡 | Để sau (phi chức năng) | Luong Chi Bach | 24/12 | 0.5 h |
| S5-05 | `setup-db-viewer.ps1 -Via m1` lấy được CA | M2-12.1 #220 | 🟡 | Để sau (phi chức năng) | Luong Chi Bach | 27/12 | 1 h |
| S5-58 | Chạy CI và deploy trên runner tự host ở Máy 3 khi hết phút GitHub Actions (phát sinh 2026-12-23, [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index\|PLAN-M2-18]]) | M2-12.1 #220 | 🔴 | Luong Chi Bach | Luong Chi Bach | 24/12 | 6 h |

### I01 Auth & Profile

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| [S5-06](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/253) | Discovery 2 instance, heartbeat, eviction | M2-10.2 #215 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-07](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/254) | Gateway route `/api/v1/*`, CORS | M2-01.1 #159 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 3.5 h |
| [S5-08](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/255) | Gateway kiểm JWE, token thu hồi | M2-01.2 #160 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-09](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/256) | Security filter từng service, secret Gateway | M2-01.2 #160 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-10](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/257) | Rate limit IP, partner key, provider | M2-01.4 #162 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-11](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/258) | Partner key cho CP | M2-01.3 #161 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-12](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/259) | Đăng ký, shard, routing | M2-02.1 #164 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 5 h |
| [S5-13](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/260) | Kích hoạt qua email | M2-02.2 #165 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-14](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/261) | Đăng nhập email hoặc số điện thoại | M2-02.3 #166 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-15](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/262) | Khóa sau 5 lần sai | M2-02.4 #167 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-16](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/263) | Đăng xuất, thu hồi cả phiên | M2-02.5 #168 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-17](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/264) | Refresh token, cookie an toàn | M2-02.6 #169 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-18](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/265) | Đăng nhập Google | M2-02.7 #170 | 🟡 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-19](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/266) | Profile, loại hình provider | M2-02.9 #172 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-20](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/267) | Chuyển shard khi đổi quốc gia | M2-02.11 #174 | 🟡 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-21](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/268) | Logo lên R2, kiểm file | M2-02.10 #173 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-22](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/269) | `ProviderChanged` qua outbox | M2-02.12 #175 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-23](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/270) | Kafka principal, ACL mỗi service | M2-12.1 #220 | 🟡 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-24](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/271) | Kiểm thật đăng nhập, checklist bảo mật trên `main` | M2-02.5 #168 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 1 h |
| [S5-25](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/272) | Infra + seed Account | M2-13.1 #221 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 23/12 23:59 | 1 h |

### I02 Tổng quan & thông báo

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| S5-26 | Tổng quan nối API | Epic M2-11 #155 | 🔴 | Để sau (phi chức năng) | Luong Chi Bach | 29/12 12:00 | 2 h |
| S5-27 | Chuông nối API | Epic M2-11 #155 | 🔴 | Để sau (phi chức năng) | Luong Chi Bach | 29/12 12:00 | 1.5 h |

### I03 Properties & Search

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| [S5-28](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/273) | Chi nhánh, API thành phố | M2-05.1 #183 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 5 h |
| [S5-29](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/274) | Tạo phòng | M2-05.2 #184 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-30](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/275) | Danh sách, chi tiết, sửa phòng | M2-05.3 #185 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 5 h |
| [S5-31](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/276) | Tiện nghi | M2-05.6 #188 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-32](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/277) | Ảnh phòng lên R2, kiểm file | M2-05.5 #187 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-33](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/278) | Lưu trữ phòng | M2-05.4 #186 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-34](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/279) | Search read model | M2-06.7 #197 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-35](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/280) | Search theo từ khóa, thành phố, loại | M2-06.1 #191 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-36](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/281) | Search tóm tắt, chi tiết provider | M2-06.2 #192 | 🟡 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-37](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/282) | Search listing còn trống | M2-06.3 #193 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-38](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/283) | Infra + seed Catalogue, topic Search | M2-13.1 #221 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 2 h |

### I04 Discounts

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| [S5-39](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/284) | Gói giảm giá | M2-05.7 #189 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 26/12 12:00 | 3 h |
| [S5-40](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/285) | Gói cho từng phòng | M2-05.7 #189 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 26/12 12:00 | 3 h |

### I05 Bookings

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| [S5-41](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/286) | Danh sách booking | M2-07.3 #200 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-42](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/287) | Quyết định của lễ tân | M2-07.3 #200 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 4 h |
| [S5-43](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/288) | Giữ phòng, inventory snapshot | M2-07.2 #199 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-44](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/289) | Booking từ CP qua Kafka | M2-07.1 #198 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 5 h |
| [S5-45](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/290) | Hoàn tiền, gửi lại | M2-07.4 #201 | 🟡 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-46](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/291) | Infra + seed Booking | M2-13.1 #221 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 1 h |

### I06 Ratings & Event

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| [S5-47](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/292) | Điểm tổng, bình luận | M2-08.1 #206 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-48](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/293) | 3 hạng mục | M2-08.2 #207 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-49](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/294) | Hỏi CP qua Kafka, gửi lại | M2-08.3 #208 | 🟡 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-50](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/295) | Rating summary cho Search | M2-08.4 #209 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-51](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/296) | Event nhận favorite từ CP | M2-09.1 #210 | 🟡 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 2 h |
| [S5-52](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/297) | Event top 2 provider | M2-09.2 #211 | 🟡 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 3 h |
| [S5-53](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/298) | Infra + seed Rating, Event | M2-13.1 #221 | 🔴 | Tran Dinh Hai | Luong Chi Bach | 23/12 23:59 | 1 h |

### I07 PMS

| ID | Việc | Cha | Mức | Assignee | Reviewer | Deadline | Giờ |
|---|---|---|---|---|---|---|---|
| [S5-54](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) | Gói PMS: mua, gia hạn | M2-04.1 #178 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 27/12 12:00 | 5 h |
| [S5-55](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/300) | Chặn khi gói hết hạn | M2-04.5 #182 | 🟡 | Tran Nhat Minh | Luong Chi Bach | 27/12 12:00 | 2 h |
| [S5-56](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/301) | Replica | M2-04.2 #179 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 27/12 12:00 | 4 h |
| [S5-57](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302) | Infra PMS Integration | M2-12.1 #220 | 🔴 | Tran Nhat Minh | Luong Chi Bach | 27/12 12:00 | 0.5 h |

## 3. Tổng effort

| Nhóm | Task | Giờ |
|---|---|---|
| Việc chung | 6 | 12 h |
| I01 Auth & Profile | 20 | 58.5 h |
| I02 Tổng quan & thông báo | 2 | 3.5 h |
| I03 Properties & Search | 11 | 38 h |
| I04 Discounts | 2 | 6 h |
| I05 Bookings | 6 | 20 h |
| I06 Ratings & Event | 7 | 17 h |
| I07 PMS | 4 | 11.5 h |
| **Tổng** | **58** | **166.5 h** |

## 4. Issue trên GitHub Project

Tạo ngày 2026-12-21: 50 issue [#253](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/253) → [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302), mỗi issue là sub-issue của US ở cột Cha; field Sprint 5, Sprint Backlog, Deadline, Effort, Task Reviewer đã điền. Biên bản họp: [#303](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/303). I02 (S5-26, S5-27) và việc chung (S5-01 → S5-05) không tạo issue.

Phát sinh ngày 2026-12-24: [#306](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/306) `S5-58` (PLAN-M2-18), sub-issue của #220, đã ✅ Done trên board.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview|PLAN-M2-04 Overview]] (quy ước board)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
