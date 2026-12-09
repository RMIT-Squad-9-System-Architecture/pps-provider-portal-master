---
id: PLAN-M2-04
tags: [planning, milestone-2, sprint-3, backlog, pps]
aliases: [Sprint 3 Backlog, PLAN-M2-04 Sprint 3]
sprint: Sprint 3
sprint-start: 2026-12-07
sprint-end: 2026-12-15
status: Draft
created: 2026-12-09
updated: 2026-12-09
---
# 🏁 Sprint 3 Backlog - 07/12 → 15/12/2026

> [!abstract] Tóm tắt
> Sprint 3 là tuần T1 của PLAN-M2-03: **nền móng + đồng bộ 3 squad**. 19 task (53 h đề xuất, chưa tính S3-17 → S3-19) chia 4 nhóm: web app nền (branding → repo FE → shell), backend và deploy (skeleton, Compose, git flow, GĐ1 → GĐ2), contract PMS (v1.0, mock, đánh giá design change, quy ước PR, seed ID), điều phối squad (kickoff, kênh chung, cổng G1). Mọi task kết thúc ở **G1 ngày 15/12**. Assignee giao ở Sprint 3 Planning 09/12; reviewer còn `[CẦN ĐIỀN]`.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|🏠 PLAN-M2-04]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/02-sprint-allocation|Sprint Allocation]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/05-pending-questions/00-index|Pending Questions]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sprint goal]] |
| 2 | [[#2. Backlog]] |
| 3 | [[#3. Thứ tự và phụ thuộc]] |
| 4 | [[#4. DoD từng task]] |
| 5 | [[#5. Issue trên GitHub Project]] |

## 1. Sprint goal

Sprint goal = điều kiện qua cổng **G1** của [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan#5.1. Cổng cuối tuần|PLAN-M2-03 §5.1]].

| # | Kết quả cuối Sprint 3 | Task |
|---|---|---|
| G1.1 | Có branding; repo FE chạy local, có shell và route bảo vệ | S3-01 → S3-03 |
| G1.2 | Repo BE chạy local bằng một lệnh; git flow và CI chạy trên PR | S3-04 → S3-06 |
| G1.3 | VM tạo xong theo PLAN-M2-01 (GĐ1 → GĐ2) | S3-07, S3-08 |
| G1.4 | Team 17 có kết quả đánh giá design change theo PMS (hoặc "không đổi") | S3-11 |
| G1.5 | Contract PMS v1.0 có approve của cả 3 squad và đã merge; mock chạy được | S3-09, S3-10, S3-12, S3-13 |
| G1.6 | Họp kickoff và họp chốt G1 có biên bản; kênh chung và mẫu cập nhật sẵn cho async từ Sprint 4 | S3-14 → S3-16 |

## 2. Backlog

Cột "Cha" là issue mà task là sub-issue (US, hoặc Epic khi không có US khớp). Cột "Phụ thuộc" dùng mã D của PLAN-M2-03 §4.

### 2.1. Web app nền (US M2-11.1)

| ID | Task | Cha | Assignee | Reviewer | Deadline | Effort | Phụ thuộc |
|---|---|---|---|---|---|---|---|
| S3-01 | Bộ branding PP: màu, font, logo, design token | M2-11.1 #216 | Luong Chi Bach | [CẦN ĐIỀN] | 10/12 13:00 | 3 h | D01 (bên cung cấp) |
| S3-02 | Khởi tạo repo FE từ branding token (tầng D09) | M2-11.1 #216 | Luong Chi Bach | [CẦN ĐIỀN] | 12/12 21:00 | 4 h | D01 |
| S3-03 | ~~Shell layout và route bảo vệ (khung)~~ ❌ bỏ (10/12) | M2-11.1 #216 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 14/12 | 4 h | - |

### 2.2. Backend và deploy (US M2-12.1)

| ID | Task | Cha | Assignee | Reviewer | Deadline | Effort | Phụ thuộc |
|---|---|---|---|---|---|---|---|
| S3-04 | Skeleton BE: 7 service + Gateway + Discovery, theo L1 | M2-12.1 #220 | Luong Chi Bach | [CẦN ĐIỀN] | 12/12 21:00 | 6 h | - |
| S3-05 | ~~Chạy cả stack local bằng một lệnh Docker Compose~~ ❌ bỏ (10/12) | M2-12.1 #220 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 14/12 | 4 h | - |
| S3-06 | Git flow của team: nhánh, PR template, review, CI trên PR | M2-12.1 #220 | Luong Chi Bach | [CẦN ĐIỀN] | 09/12 23:30 | 3 h | - |
| S3-07 | Deploy GĐ1 (tài khoản, VPC, VM) theo PLAN-M2-01 | M2-12.1 #220 | Tran Nhat Minh | [CẦN ĐIỀN] | 13/12 | 4 h | D09 🔴 (PQ-105, 106, 111) |
| S3-08 | ~~Deploy GĐ2 (skeleton trên một máy, đo lần đầu) theo PLAN-M2-01~~ ❌ bỏ (10/12) | M2-12.1 #220 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 15/12 | 4 h | D09 🔴, sau S3-07 |
| S3-17 | CI/CD GitHub Actions (tách từ S3-06) | M2-12.1 #220 | Tran Dinh Hai | [CẦN ĐIỀN] | 13/12 09:00 | [CẦN ĐIỀN] | Sau S3-02, S3-04, S3-19 |
| S3-18 | Domain cho môi trường dev và main, ưu tiên GitHub Education | M2-12.1 #220 | Tran Dinh Hai | [CẦN ĐIỀN] | 12/12 21:00 | [CẦN ĐIỀN] | - |
| S3-19 | Viết DoD cho CI/CD (S3-17) | M2-12.1 #220 | Luong Chi Bach | [CẦN ĐIỀN] | [CẦN ĐIỀN] | [CẦN ĐIỀN] | - |

### 2.3. Contract PMS (Epic M2-04, US M2-13.1)

| ID | Task | Cha | Assignee | Reviewer | Deadline | Effort | Phụ thuộc |
|---|---|---|---|---|---|---|---|
| S3-09 | Contract PMS v1.0: OpenAPI + JSON Schema có ví dụ trong `pms-master` (PR mở trước 11/12, merge 15/12) | Epic M2-04 #148 | Tran Nhat Minh (PIC PMS) | Mỗi squad ≥ 1 người | 13/12 09:00 | 6 h | D02 (bên cung cấp), D12 |
| S3-10 | ~~Mock PMS sinh từ spec v1.0 + tên biến môi trường PMS/mock~~ ❌ bỏ (10/12) | Epic M2-04 #148 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 15/12 | 4 h | D02 |
| S3-11 | Team 17 đánh giá design change theo contract PMS v1.0 | Epic M2-04 #148 | Tran Nhat Minh | [CẦN ĐIỀN] | 13/12 09:00 | 3 h | D12 |
| S3-12 | ~~Quy ước PR và version cho `pms-master` (review 24 giờ, changelog, v1.x chỉ thêm)~~ ❌ bỏ (10/12) | Epic M2-04 #148 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 11/12 | 1.5 h | D11 |
| S3-13 | ~~Bộ seed ID chung (khách sạn, phòng, provider)~~ ❌ bỏ (10/12) | M2-13.1 #221 | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 14/12 | 2 h | D03 |

### 2.4. Điều phối squad (không có cha)

| ID | Task | Cha | Assignee | Reviewer | Deadline | Effort | Phụ thuộc |
|---|---|---|---|---|---|---|---|
| S3-14 | ~~Họp sync: kickoff 10/12 và chốt G1 15/12, có biên bản~~ ❌ bỏ (10/12) | - | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 15/12 | 3 h | PQ-306 (lịch họp) |
| S3-15 | ~~Kênh chung và mẫu cập nhật tiến độ hằng tuần~~ ❌ bỏ (10/12) | - | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 11/12 | 1 h | - |
| S3-16 | ~~Checklist cổng G1~~ ❌ bỏ (10/12) | - | [CẦN ĐIỀN] | [CẦN ĐIỀN] | 15/12 | 0.5 h | Mọi task trên |

**Tổng effort đề xuất:** 53 h (web app 11 h, backend và deploy 21 h, contract PMS 16.5 h, điều phối 4.5 h).

## 3. Thứ tự và phụ thuộc

```mermaid
flowchart LR
    S01["S3-01 Branding"] --> S02["S3-02 Repo FE"] --> S03["S3-03 Shell"]
    S04["S3-04 Skeleton BE"] --> S05["S3-05 Compose"]
    S06["S3-06 Git flow, CI"]
    S07["S3-07 GĐ1"] --> S08["S3-08 GĐ2"]
    S12["S3-12 Quy ước PR"] --> S09["S3-09 Contract v1.0"]
    S13["S3-13 Seed ID"] --> S09
    S11["S3-11 Design change"] --> S09
    S09 --> S10["S3-10 Mock"]
    S14["S3-14 Họp sync"] --> S16["S3-16 Cổng G1"]
    S03 --> S16
    S05 --> S16
    S06 --> S16
    S08 --> S16
    S10 --> S16
    S15["S3-15 Kênh chung"] --> S16
    style S07 fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style S08 fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style S09 fill:#1F618D,stroke:#154360,color:#ffffff
    style S16 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

| Đường găng | Lý do | Nếu trễ (theo PLAN-M2-03 §4) |
|---|---|---|
| S3-11 → S3-09 → S3-10 | Squad 10, Squad 4 code theo v1.0 và mock từ Sprint 4 (D02) | Dùng contract draft 0.1 và mock tạm tới khi v1.0 merge |
| S3-07 → S3-08 | Bị chặn bởi PQ-105, 106, 111 (D09) | Chạy skeleton trên một máy (GĐ2) lâu hơn; báo người dùng |
| S3-01 → S3-02 | FE khởi tạo từ branding (D01) | Khởi tạo FE với token tạm, thay sau |

## 4. DoD từng task

DoD chung: PR có review, CI xanh, tài liệu liên quan cập nhật cùng đợt (AGENTS §4). DoD riêng (giống checklist trong issue):

| ID | DoD riêng |
|---|---|
| S3-01 | ☐ Màu, font, logo, token liệt kê trong `documents/system-branding/00-index.md` ☐ File token import được vào repo FE ☐ Một thành viên review |
| S3-02 | ☐ Repo trong organization, có README và cấu trúc tầng D09 ☐ Đã import token ☐ Chạy local được |
| S3-03 | ☐ Layout chạy trên mobile và desktop ☐ Route bảo vệ chuyển về trang login khi thiếu token ☐ Merge qua PR có review |
| S3-04 | ☐ Mỗi service một project có health endpoint ☐ Cấu trúc package theo L1 ☐ Build và chạy local được |
| S3-05 | ☐ `docker compose up` chạy Kafka, DB và mọi skeleton ☐ Health endpoint trả lời ☐ Các bước ghi trong README |
| S3-06 | ☐ Quy ước nhánh và PR template đã commit ☐ Bảo vệ `main`, cần 1 review ☐ Git flow `develop` → `main` ghi trong tài liệu (CI chuyển sang S3-17) |
| S3-17 | ☐ [CẦN ĐIỀN: lấy từ S3-19] |
| S3-18 | ☐ Môi trường dev có tên miền riêng ☐ Môi trường main (release) có tên miền riêng |
| S3-19 | ☐ Checklist DoD ghi vào S3-17 #245 ☐ Người làm S3-17 (Tran Dinh Hai) đọc và đồng ý |
| S3-07 | ☐ Đủ điều kiện vào GĐ1 (PQ-105, 106, 111 đóng) ☐ Bằng chứng ra GĐ1 ghi ở roadmap PLAN-M2-01 ☐ Con trỏ, sổ PQ, Status Tracking cập nhật cùng đợt |
| S3-08 | ☐ Bằng chứng ra GĐ2 ghi ở roadmap ☐ Số CPU, RAM đo được ghi cạnh ước tính ☐ Con trỏ và Status Tracking cập nhật |
| S3-09 | ☐ PR mở trong `pms-master` trước 11/12 ☐ Mọi endpoint và event có ví dụ dùng seed ID chung ☐ Có approve của mỗi squad ☐ Merge, tag v1.0 ngày 15/12, có changelog |
| S3-10 | ☐ Mock chạy bằng một lệnh, đủ endpoint trong spec ☐ Phát event mẫu theo schema ☐ Tên biến URL PMS và mock ghi trong `technical-documents/devops/` |
| S3-11 | ☐ Danh sách design change (hoặc "không đổi") gửi trên kênh squad ☐ Đổi lớn có rationale nháp ☐ Kết quả đưa vào PR v1.0 |
| S3-12 | ☐ Mục CONTRIBUTING hoặc README trong `pms-master` ☐ 3 squad đồng ý ở kickoff |
| S3-13 | ☐ Danh sách ID commit cạnh spec trong `pms-master` ☐ Dùng trong ví dụ v1.0 |
| S3-14 | ☐ Biên bản hai buổi trong `meeting-minutes/sprint-3-07-12-2026/` theo mẫu ☐ Ngày các phụ thuộc chặn được xác nhận, PLAN-M2-03 cập nhật ☐ Biên bản lên board trong 24 giờ |
| S3-15 | ☐ Kênh ghi trong `communications-chanel/` ☐ Mẫu đăng trên kênh |
| S3-16 | ☐ Đủ 6 điều kiện G1 ở mục 1 |

## 5. Issue trên GitHub Project

Tạo ngày 2026-12-09 trên repo `pps-provider-portal-master`: Status **Sprint Backlog**, Sprint **Sprint 3**, milestone "Milestone 2", Deadline và Effort (h) như bảng mục 2, chưa có assignee và Task Reviewer.

| ID | Issue | Nhãn | Sub-issue của |
|---|---|---|---|
| S3-01 | [#228](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/228) | `design` | #216 |
| S3-02 | [#229](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/229) | `enhancement` | #216 |
| S3-03 | [#230](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/230) | `enhancement` | #216 |
| S3-04 | [#231](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/231) | `devops` | #220 |
| S3-05 | [#232](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/232) | `devops` | #220 |
| S3-06 | [#233](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/233) | `devops` | #220 |
| S3-07 | [#234](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/234) | `devops` | #220 |
| S3-08 | [#235](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/235) | `devops` | #220 |
| S3-09 | [#236](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/236) | `integration` | #148 |
| S3-10 | [#237](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/237) | `integration` | #148 |
| S3-11 | [#238](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/238) | `design` | #148 |
| S3-12 | [#239](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/239) | `process` | #148 |
| S3-13 | [#240](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/240) | `integration` | #221 |
| S3-14 | [#241](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/241) | `process` | - |
| S3-15 | [#242](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/242) | `process` | - |
| S3-16 | [#243](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/243) | `process` | - |
| S3-17 | [#245](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/245) | `devops` | #220 |
| S3-18 | [#246](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/246) | `devops` | #220 |
| S3-19 | [#248](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/248) | `devops` | #220 |

**Cập nhật 2026-12-09 theo [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning|Sprint 3 Planning]] (§3h):** gán assignee và đổi deadline cho S3-01, 02, 04, 06, 07, 09, 11 trên board; tạo S3-17 (#245), S3-18 (#246), S3-19 (#248, DoD CI/CD, task riêng theo người dùng) trong Sprint 3. Các hạn mới đều sớm hơn G1 (15/12) nên không đổi lịch PLAN-M2-03. Biên bản lên board ở #247.

**Cập nhật 2026-12-10 (người dùng quyết định):** bỏ 9 task không ai nhận ở Sprint Planning: S3-03 #230, S3-05 #232, S3-08 #235, S3-10 #237, S3-12 #239, S3-13 #240, S3-14 #241, S3-15 #242, S3-16 #243. Các issue này đóng *not planned* kèm lý do và gỡ khỏi board (§3j.4). Phụ thuộc S3-09 ← S3-12, S3-13 và S3-07 → S3-08 không còn. Sprint 3 còn 10 task.

#227 là bản trùng của S3-01 do chạy lại script, đã đóng (not planned) và gỡ khỏi board.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan|PLAN-M2-03 Squad Milestone Plan]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
- [[meeting-minutes/sprint-3-07-12-2026/00-index|Sprint 3 Meeting Minutes]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/03-sprint-2-backlog|PLAN-M1-01 Sprint 2 Backlog]] - mẫu trình bày backlog
