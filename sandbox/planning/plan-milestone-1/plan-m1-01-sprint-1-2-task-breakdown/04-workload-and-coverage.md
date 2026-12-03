---
id: PLAN-M1-01
tags: [planning, milestone-1, workload, teamwork, tw-s07, pps]
aliases: [PLAN-M1-01 Workload, Workload and Coverage]
---
# ⚖️ Workload & Coverage - cân bằng task và TW-S07

> [!abstract] Tóm tắt
> Kiểm tra plan có chia **đều** và **đủ** không: mỗi người 29 h ở Sprint 1 và 39.5-40.5 h ở Sprint 2 (lệch ≤ 1 h); mỗi người có sản phẩm riêng ở cả 5 nhóm việc của TW-S07 (data model, kiến trúc, UX/UI, report, FE/BE); mỗi người vừa là owner vừa là reviewer của hai người còn lại (TW-M02). Cuối note là cách chia lại nếu team có thêm thành viên.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|🏠 PLAN-M1-01]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|Sprint 2 Backlog]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Tổng effort mỗi người]] |
| 2 | [[#2. Task theo người]] |
| 3 | [[#3. Ma trận TW-S07]] |
| 4 | [[#4. Cặp owner - reviewer]] |
| 5 | [[#5. Cách chia lại khi có thêm thành viên]] |

## 1. Tổng effort mỗi người

| Thành viên | Sprint 1 | Sprint 2 | Tổng | Số task owner (S1 + S2) |
|---|---|---|---|---|
| Luong Chi Bach | 31 h | 40.5 h | 71.5 h | 8 + 16 |
| Tran Nhat Minh | 28 h + S1-26 → S1-28 | 39.5 h | 67.5 h + [CẦN ĐIỀN] | 12 + 15 |
| Tran Dinh Hai | 29 h + S1-29 → S1-32 | 39.5 h | 68.5 h + [CẦN ĐIỀN] | 13 + 16 |
| **Tổng** | **88 h + design batch** | **119.5 h** | **207.5 h + design batch** | |

Task chung cả team (S2-27, S2-30, S2-31) tính 1 task cho mỗi người. `S1-24` (1 h) thêm ngày 2026-11-24 từ walkthrough D01 của PLAN-M1-02. Theo [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up|Stand-up 24/11]]: `S1-09` (1 h) chuyển từ Minh sang Bach; thêm design batch `S1-26` → `S1-31` và `S1-32` cho Minh, Hai - effort chưa ước lượng (`[CẦN ĐIỀN]`), biểu đồ dưới chỉ tính phần đã có số giờ.

```chart
type: bar
labels: [Luong Chi Bach, Tran Nhat Minh, Tran Dinh Hai]
series:
  - title: Sprint 1 (h)
    data: [31, 28, 29]
  - title: Sprint 2 (h)
    data: [40.5, 39.5, 39.5]
width: 70%
beginAtZero: true
```

Số task của Bach ở Sprint 1 ít hơn vì gồm hai task lớn trên đường găng (`S1-06` 8 h, `S1-20` 6 h); Minh và Hai nhận nhiều task nhỏ (tìm hiểu, biên bản, follow-up) để bù.

## 2. Task theo người

| Thành viên | Sprint 1 | Sprint 2 |
|---|---|---|
| Luong Chi Bach | S1-05 K8s findings · S1-06 Design draft · S1-09 Stand-up 1 (24/11) · review S1-26 → S1-32 · S1-12 Chủ trì retro · S1-17 DM cụm A · S1-20 BE container v1 · S1-23a Wireframe 2.1-2.3 · S1-24 Tin nhắn hỏi thầy | S2-01 DM v2 A · S2-04 Squad DM · S2-06 BE component #2 · S2-09 BE container v2 · S2-12a Trace · S2-13a Quality · S2-15 Setup report · S2-16 Chương Intro/BE · S2-20a Review · S2-23 Stand-up 3 · S2-25 Bộ trình bày · S2-26a Q&A · S2-27 · S2-30 · S2-31 · S2-32 Ước lượng M2 |
| Tran Nhat Minh | S1-02 Quốc gia · S1-03 Hosting · S1-04 Mock K8s · S1-13 Biên bản retro · S1-14 Chốt với CP · S1-16 PMS contract draft · S1-18 DM cụm B · S1-22 Traceability · S1-23b Wireframe 2.9-2.10 · S1-26 Design D05, D06 · S1-27 Design D08, D10, D11, D14 · S1-28 Design D17 | S2-02 DM v2 B · S2-05 BE component #1 · S2-08 FE headless · S2-11 PMS contract · S2-12b Trace · S2-13b Quality · S2-14 Traceability cuối · S2-17 Chương Data model · S2-20b Review · S2-24 Stand-up 4 · S2-26b Q&A · S2-27 · S2-28 Nộp bài · S2-30 · S2-31 |
| Tran Dinh Hai | S1-01 Mail thầy · S1-07 Setup board · S1-08 Project Charter · S1-10 Stand-up 2 · S1-11 Clarifications · S1-15 API contract follow-up · S1-19 DM cụm C · S1-21 FE container v1 · S1-23c Wireframe 2.4/2.6/2.8 · S1-29 Design D07, D09, D12, D13 · S1-30 Design D15 · S1-31 Design D18 · S1-32 Clear pending questions | S2-03 DM v2 C · S2-07 FE component #1 · S2-10 FE container v2 · S2-33 Wireframe v2 · S2-12c Trace · S2-13c Quality · S2-18 Chương FE/UX/Teamwork · S2-19 Checklist · S2-20c Review · S2-21 Contribution · S2-22 Evidence + audit · S2-26c Q&A · S2-27 · S2-29 Retro S2 · S2-30 · S2-31 |

## 3. Ma trận TW-S07

TW-S07 yêu cầu **mỗi** thành viên có sản phẩm nhận diện được hoặc feedback đáng kể cho **tất cả** 5 nhóm việc; Contribution Declaration (S2-21) lấy bằng chứng từ bảng này.

| Nhóm việc TW-S07 | Luong Chi Bach | Tran Nhat Minh | Tran Dinh Hai |
|---|---|---|---|
| 1. Data Model | S1-06, S1-17, S2-01, S2-04 | S1-18, S2-02, S2-17 | S1-19, S2-03, review S1-17 |
| 2. System Architecture | S1-06, S1-20, S2-06, S2-09 | S1-16, S2-05, S2-08, S2-11 | S1-21, S2-07, S2-10 |
| 3. UX/UI | - (S1-23a ⚫ bỏ 2026-12-02) | - (S1-23b ⚫ bỏ 2026-12-02) | S2-10, S2-08, S2-39 (S1-23c, S2-33 ⚫ bỏ 2026-12-02) |
| 4. Technical Report | S2-15, S2-16, S2-13a | S2-17, S2-13b, S2-14 | S2-18, S2-19, S2-13c |
| 5. FE / BE / Full Stack | Backend (BE container, BE component #2) | Full Stack (BE component #1 + FE headless) | Frontend (FE container, FE component #1) |

```mermaid
flowchart LR
    B["Luong Chi Bach"] --> DM["Data Model"] & AR["Architecture"] & UX["UX/UI"] & RP["Report"] & BE["Backend"]
    M["Tran Nhat Minh"] --> DM & AR & UX & RP & BE & FE["Frontend"]
    H["Tran Dinh Hai"] --> DM & AR & UX & RP & FE
    style B fill:#1F618D,stroke:#154360,color:#ffffff
    style M fill:#1E8449,stroke:#145A32,color:#ffffff
    style H fill:#6C3483,stroke:#4A235A,color:#ffffff
```

## 4. Cặp owner - reviewer

Reviewer luôn khác owner (TW-M02). Xoay vòng để mỗi người review cả mảng BE, FE và data model của người khác - giúp trả lời được câu hỏi phỏng vấn ngoài phần mình làm.

| Owner \ Reviewer | Luong Chi Bach | Tran Nhat Minh | Tran Dinh Hai |
|---|---|---|---|
| Luong Chi Bach | - | S1-05, S1-06, S1-12, S1-20, S2-04, S2-09, S2-13a, S2-16, S2-26a, S2-32 | S1-06, S1-17, S1-23a, S1-24, S2-01, S2-06, S2-12a, S2-15, S2-23, S2-25 |
| Tran Nhat Minh | S1-03, S1-04, S1-14, S1-16, S1-18, S1-23b, S2-02, S2-05, S2-11, S2-12b, S2-14, S2-24, S2-28 | - | S1-02, S1-09, S1-13, S1-22, S2-08, S2-13b, S2-17, S2-26b |
| Tran Dinh Hai | S1-01, S1-07, S1-10, S1-11, S1-21, S2-10, S2-13c, S2-18, S2-21, S2-26c, S2-29, S2-33 | S1-08, S1-15, S1-19, S1-23c, S2-03, S2-07, S2-12c, S2-19, S2-21, S2-22 | - |

Đọc theo hàng: owner; theo cột: người review. Ví dụ hàng "Tran Nhat Minh", cột "Luong Chi Bach" là các task Minh làm và Bach review.

## 5. Cách chia lại khi có thêm thành viên

Chỉ áp dụng khi có xác nhận thành viên mới (AGENTS §1 - không tự thêm tên).

| Bước | Hành động |
|---|---|
| 1 | Tạo cụm data model D bằng cách tách cụm B (2.8 Giảm giá + 2.9 PMS) hoặc cụm C (2.7 Rating + 2.10 Sự kiện) |
| 2 | Giao cho người mới một component diagram (ví dụ FE component #2 từ Minh) + một quality pair (tách 6 thuộc tính thành 4 phần) |
| 3 | Giao một phần wireframe, một chương report và một task quy trình (stand-up / evidence pack) để đủ 5 nhóm TW-S07 |
| 4 | Cập nhật bảng §1 → §4, các backlog và [[sandbox/status-tracking\|Status Tracking]] cùng đợt |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/01-overview|PLAN-M1-01 Overview]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|Sprint 1 Backlog]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|Sprint 2 Backlog]]
- [[assignment-requirements/vi/01-common-requirements-vi#4.2. Simplex - Quy trình, hồ sơ và đóng góp|Common Requirements §4.2 - TW-S07]]
- [[group-contract/pool/00-index|Pool - đóng góp thành viên]]
