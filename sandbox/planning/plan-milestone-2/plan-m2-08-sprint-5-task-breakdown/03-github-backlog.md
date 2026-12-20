---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, backlog, pps]
aliases: [Sprint 5 Backlog, PLAN-M2-08 Backlog, Sprint 5 GitHub Backlog]
sprint: Sprint 5
sprint-start: 2026-12-23
sprint-end: 2026-12-29
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🏁 Sprint 5 GitHub Backlog - 23/12 → 29/12/2026

> [!abstract] TL;DR
> **Note này chỉ để tạo issue trên GitHub Project.** Giao việc theo mảng: [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|02 Epic Breakdown]]. 40 task, **116.5 h** đề xuất, chia 10 nhóm theo service. Mỗi task là sub-issue của một US (lát cắt dọc FE + BE, PLAN-M2-02 Overview quy tắc 1). Ba đợt deadline: **24/12** nền (route, đăng nhập, web app, event gốc), **27/12** tính năng, **29/12 12:00** tích hợp, seed, kiểm trên `main`. Ngày sprint chờ PQ-901.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index|Epic Breakdown]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies|Dependencies]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Quy ước cột]] |
| 2 | [[#2. Backlog theo nhóm]] |
| 3 | [[#3. Tổng effort]] |
| 4 | [[#4. Issue trên GitHub Project]] |

## 1. Quy ước cột

| Cột | Nghĩa |
|---|---|
| ID | `S5-NN`, tiêu đề issue `[S5-NN] <tên tiếng Anh>` (PLAN-M2-04 Overview §4) |
| Cha | US (hoặc Epic khi không có US khớp) mà task là sub-issue |
| Owner Epic | Theo [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories\|PLAN-M2-02]]; chỉ để tham khảo khi chia việc |
| Assignee, Reviewer | `[CẦN ĐIỀN]` tới khi có biên bản Sprint Planning (AGENTS §3h, §3j.5) |
| Deadline | Đợt 1 `24/12`, đợt 2 `27/12`, đợt 3 `29/12 12:00` |
| Phụ thuộc | Chi tiết ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies\|03 Dependencies]]; DoD ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done\|04 DoD]] |

## 2. Backlog theo nhóm

### 2.1. A. Khởi động sprint

| ID    | Task                                                                           | Cha          | Owner Epic     | Assignee   | Reviewer   | Deadline | Effort |
| ----- | ------------------------------------------------------------------------------ | ------------ | -------------- | ---------- | ---------- | -------- | ------ |
| S5-01 | Onboarding dev theo HO-M2-07 07 trong Sprint Planning                          | -            | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 23/12    | 1 h    |
| S5-02 | Đóng 7 task Sprint 3 còn mở (completed kèm bằng chứng hoặc chuyển tiếp)        | M2-12.1 #220 | [CẦN ĐIỀN]     | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 23/12    | 1 h    |
| S5-03 | Đồng bộ lịch: sửa PLAN-M2-03, PLAN-M2-04 theo Sprint 3, 4 thực tế (AGENTS §3j) | -            | [CẦN ĐIỀN]     | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 23/12    | 2 h    |

### 2.2. B. Gateway và Discovery

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-04 | Gateway route tới Account, Catalogue, Booking, Rating, PMS Integration qua Discovery | M2-01.1 #159 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 3 h |
| S5-05 | Gateway kiểm JWE và token đã thu hồi | M2-01.2 #160 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 4 h |
| S5-06 | Partner key cho REST của CP | M2-01.3 #161 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 2 h |
| S5-07 | Discovery: 2 instance có credential, đăng ký, heartbeat, loại instance chết (gồm M2-10.1) | M2-10.2 #215 | Tran Dinh Hai | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 2 h |

### 2.3. C. Account

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-08 | Đăng ký email, mật khẩu (trang + API) | M2-02.1 #164 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 5 h |
| S5-09 | Kích hoạt tài khoản qua email (Resend) | M2-02.2 #165 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 3 h |
| S5-10 | Đăng nhập email hoặc số điện thoại, cấp JWE | M2-02.3 #166 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 4 h |
| S5-11 | Đăng xuất, ghi token vào Redis thu hồi | M2-02.5 #168 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 2 h |
| S5-12 | Xem, sửa profile | M2-02.9 #172 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 3 h |
| S5-13 | Phát `ProviderChanged` qua outbox | M2-02.12 #175 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 3 h |
| S5-14 | Kiểm thật đăng nhập, đăng xuất trên `main` (S11-7 của PLAN-M2-07) | M2-02.5 #168 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 29/12 12:00 | 1 h |

### 2.4. D. Web app nền

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-15 | App shell, routing, auth guard, responsive | M2-11.1 #216 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 4 h |
| S5-16 | API client và state layer (tầng D09, gắn token) | M2-11.2 #217 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 4 h |
| S5-17 | Ngôn ngữ trên URL `/en`, `/vi`, `/th` và nút đổi | M2-03.1 #176 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 2 h |
| S5-18 | Trang `/privacy` và homepage cho Google OAuth (TD-08) | Epic M2-11 #155 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 2 h |

### 2.5. E. Room Catalogue

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-19 | Tạo chi nhánh VN, TH, phát event chi nhánh | M2-05.1 #183 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 4 h |
| S5-20 | Tạo listing có số lượng, phát event listing | M2-05.2 #184 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 4 h |
| S5-21 | Danh sách, chi tiết, cập nhật phòng và tình trạng trống | M2-05.3 #185 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 4 h |
| S5-22 | Lưu trữ phòng (archive) | M2-05.4 #186 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 3 h |
| S5-23 | Upload nhiều ảnh mỗi phòng lên R2 | M2-05.5 #187 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 4 h |
| S5-24 | API danh sách thành phố cho CP | M2-05.8 #190 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 2 h |

### 2.6. F. Search

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-25 | Read model từ snapshot Kafka (provider, listing, inventory, rating) | M2-06.7 #197 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 4 h |
| S5-26 | Tìm provider theo từ khóa, thành phố, loại qua Kafka | M2-06.1 #191 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 29/12 12:00 | 4 h |
| S5-27 | Trả tóm tắt và chi tiết provider | M2-06.2 #192 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 29/12 12:00 | 2 h |
| S5-28 | Trả listing còn trống của provider kèm ảnh | M2-06.3 #193 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 29/12 12:00 | 3 h |

### 2.7. G. Booking

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-29 | Tạo booking từ CP qua Kafka (quote, eligibility, create) | M2-07.1 #198 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 5 h |
| S5-30 | Giữ phòng tới khi lễ tân quyết định, gửi inventory snapshot | M2-07.2 #199 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 3 h |
| S5-31 | Duyệt, từ chối, hủy, lưu trữ booking (trang lễ tân + API) | M2-07.3 #200 | Tran Nhat Minh | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 29/12 12:00 | 5 h |

### 2.8. H. Rating và Event Notification

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-32 | Hiện rating tổng và bình luận | M2-08.1 #206 | Tran Dinh Hai | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 3 h |
| S5-33 | Phát rating summary cho Search | M2-08.4 #209 | Tran Dinh Hai | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 2 h |
| S5-34 | Nhận dữ liệu sự kiện và thành phố từ CP | M2-09.1 #210 | Tran Dinh Hai | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 2 h |
| S5-35 | Trả 2 provider điểm cao nhất của một thành phố | M2-09.2 #211 | Tran Dinh Hai | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 29/12 12:00 | 3 h |

### 2.9. I. PMS Integration

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-36 | Giữ replica provider, branch, listing từ event | M2-04.2 #179 | Tran Nhat Minh, Tran Dinh Hai | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 29/12 12:00 | 4 h |

### 2.10. J. Infra và dữ liệu

| ID | Task | Cha | Owner Epic | Assignee | Reviewer | Deadline | Effort |
|---|---|---|---|---|---|---|---|
| S5-37 | Tạo topic Kafka trên Máy 4 theo yêu cầu của từng service (2026-12-19: gộp vào từng Epic, PIC tự làm) | M2-12.1 #220 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 2 h |
| S5-38 | Seed data VN, TH cho luồng chính (2026-12-19: mỗi PIC seed service của mình) | M2-13.1 #221 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 29/12 12:00 | 4 h |
| S5-39 | Sửa monitor Datadog "restart liên tục" (bỏ container `*-init-*`, tự về OK khi mất dữ liệu) | M2-12.1 #220 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 24/12 | 0.5 h |
| S5-40 | `setup-db-viewer.ps1 -Via m1` lấy được CA khi không có tài khoản Máy 6 | M2-12.1 #220 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 27/12 | 1 h |

## 3. Tổng effort

Theo owner Epic (chưa phải assignee). Lệch tải lớn: xem PQ-902.

| Owner Epic | Task | Effort |
|---|---|---|
| Luong Chi Bach | S5-01, S5-04 → S5-06, S5-08 → S5-14, S5-17 | 33 h |
| Tran Nhat Minh | S5-19 → S5-31 | 47 h |
| Tran Dinh Hai | S5-07, S5-32 → S5-35 | 12 h |
| Tran Nhat Minh, Tran Dinh Hai | S5-36 | 4 h |
| [CẦN ĐIỀN] (Epic M2-11, M2-12, M2-13 chưa có owner) | S5-02, S5-03, S5-15, S5-16, S5-18, S5-37 → S5-40 | 20.5 h |
| **Tổng** | 40 task | **116.5 h** |

```chart
type: bar
labels: [Bach, Minh, Hai, "Minh + Hai", "Chưa có owner"]
series:
  - title: Effort đề xuất (giờ)
    data: [33, 47, 12, 4, 20.5]
beginAtZero: true
width: 80%
```

## 4. Issue trên GitHub Project

Chưa tạo. Tạo sau khi PQ-901 → PQ-904 chốt và S5-03 xong (AGENTS §3j.2). Mỗi issue: tiêu đề `[S5-NN] ...`, sub-issue của cột "Cha", field Sprint = Sprint 5, Status = Sprint Backlog, Milestone 2, Deadline, Effort, nhãn theo loại việc, checklist DoD từ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done\|04 DoD]]. Bảng số issue điền vào đây khi tạo.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|Sprint 3 Backlog]] (mẫu cấu trúc)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]] (nhánh, PR, deploy)
