---
id: PLAN-M2-04
tags: [planning, milestone-2, sprint, backlog, pps]
aliases: [PLAN-M2-04 Overview, Sprint Task Breakdown Overview]
status: Draft
created: 2026-12-09
updated: 2026-12-29
---
# 🧱 PLAN-M2-04 Overview - Từ lịch squad sang sprint

> [!abstract] Tóm tắt
> Mỗi tuần của PLAN-M2-03 là **một sprint** trên board: T1 → Sprint 3, T2 → Sprint 4, T3 → Sprint 5, T4 → Sprint 6, T5 → Sprint 7. Ngày thật lệch với tuần, xem mục 2. Epic và US được gán field **Sprint** là sprint mà chúng phải xong; chỉ sprint đang chạy mới tách task. PLAN-M2-03 là thượng nguồn: lịch, cổng hay việc của tuần đổi thì sửa plan này và board **cùng đợt**, ghi vào nhật ký ở mục 5.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|🏠 PLAN-M2-04]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/02-sprint-allocation|Sprint Allocation]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Căn cứ]] |
| 2 | [[#2. Tuần và sprint]] |
| 3 | [[#3. Quy tắc đồng bộ với PLAN-M2-03]] |
| 4 | [[#4. Quy ước trên board]] |
| 5 | [[#5. Nhật ký đồng bộ]] |

## 1. Căn cứ

| Nguồn | Dùng cho |
|---|---|
| [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan\|PLAN-M2-03 Squad Milestone Plan]] (bản 2026-12-09) | Tuần, chủ đề, việc Squad 9 theo tuần (§5), cổng G1 → G5 (§5.1), phụ thuộc D01 → D12 (§4), việc đồng bộ tuần đầu (§3) |
| [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories\|PLAN-M2-02 User Stories]] | 14 Epic (#145 → #158), 67 US (#159 → #225), wave W1 → W3 |
| [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap\|PLAN-M2-01 Roadmap]] | Task deploy theo GĐ (AGENTS §3f), không tách lại |
| [[meeting-minutes/sprint-3-07-12-2026/00-index\|Sprint 3 Meeting Minutes]] | Sprint 3 bắt đầu 07/12; biên bản là nguồn trạng thái thật của task (AGENTS §3h) |

## 2. Tuần và sprint

Lúc đầu mỗi tuần của PLAN-M2-03 là một sprint. Từ Sprint 4, ngày thật lệch với tuần, nên bảng này ghi cả hai (chốt lại 29/12).

| Sprint | Tuần PLAN-M2-03 | Ngày dự kiến | Ngày thật | Đã làm gì |
|---|---|---|---|---|
| **Sprint 3** | T1 | 07/12 → 15/12 | 07/12 → 15/12 | Nền móng, đồng bộ 3 squad |
| **Sprint 4** | T2 | 16/12 → 22/12 | 16/12 → 20/12 | Nền web app, đa ngôn ngữ |
| **Sprint 5** | T2, T3 | 23/12 → 29/12 | 21/12 → 29/12 | Code và deploy phần lớn tính năng |
| **Sprint 6** | T3, T4, T5 | 30/12 → 05/01 | 28/12 → 08/01 | PMS, việc còn lại, trả nợ, test một đợt, sửa lỗi |
| **Sprint 7** | T5 | 06/01 → 13/01 18:00 | 09/01 → 13/01 18:00 | Đóng băng, report, nộp, ôn thi |

Sprint 6 bắt đầu 28/12, trùng hai ngày cuối của Sprint 5, vì code Sprint 5 đã lên `main` từ 27/12. Các cổng G1 → G5 giữ ngày của PLAN-M2-03.

## 3. Quy tắc đồng bộ với PLAN-M2-03

Quy tắc bắt buộc ở AGENTS §3j; chi tiết áp dụng:

| # | PLAN-M2-03 đổi gì | Plan này và board phải đổi gì (cùng đợt) |
|---|---|---|
| 1 | Ngày hoặc số tuần (mục 1) | Bảng tuần → sprint ở mục 2; field Sprint của Epic, US, task; deadline task |
| 2 | Việc của Squad 9 trong một tuần (mục 5) | Sprint của US liên quan ở [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/02-sprint-allocation\|Sprint Allocation]]; nếu là sprint đang chạy thì thêm, sửa hoặc bỏ task trong backlog sprint |
| 3 | Cổng G1 → G5 (mục 5.1) | DoD của task gắn với cổng; sprint của US mà cổng đòi |
| 4 | Phụ thuộc D01 → D12 (mục 4) | Deadline task phía cung cấp không muộn hơn cột "Cần lúc"; ghi mã D trong task |
| 5 | Thêm việc mới không có US | Mở PQ ở `05-pending-questions/`; chỉ tạo US mới trên board khi người dùng đồng ý |

1. **Một chiều:** plan này không tự đổi lịch. Muốn đổi lịch thì sửa PLAN-M2-03 trước, rồi đồng bộ xuống đây.
2. **Task bỏ thì không xóa issue:** đóng với lý do "not planned" và ghi vào nhật ký, để không mất vết.
3. Sau mỗi lần đồng bộ: thêm dòng vào nhật ký (mục 5), cập nhật `updated` trong frontmatter và dòng PLAN-M2-04 ở [[sandbox/status-tracking|Status Tracking]].

## 4. Quy ước trên board

| Mục | Quy ước |
|---|---|
| Field Sprint | Thêm option Sprint 3 → Sprint 7 (giữ nguyên Sprint 1, 2). Epic và US: sprint **phải xong**. Task: sprint đang làm |
| Status | US và task của sprint đang chạy: Sprint Backlog. Còn lại: Product Backlog |
| Tiêu đề task | `[S<n>-NN] <tên>`, ví dụ `[S3-01]` |
| Quan hệ | Task là sub-issue của US; task không thuộc US nào thì làm sub-issue của Epic; việc điều phối squad không có cha |
| Milestone, Deadline, Effort (h) | "Milestone 2" · deadline của task · effort đề xuất |
| Assignee, Task Reviewer | **Chưa điền** (người dùng yêu cầu 2026-12-09); điền ở Sprint Planning theo biên bản (AGENTS §3h) |
| Nhãn | Theo loại việc: `design`, `enhancement`, `devops`, `integration`, `process` |

## 5. Nhật ký đồng bộ

| Ngày | Bản PLAN-M2-03 | Thay đổi ở plan này và board |
|---|---|---|
| 2026-12-09 | 01-squad-milestone-plan, `updated: 2026-12-09` (Gantt v3) | Tạo plan; thêm Sprint 3 → 7 vào field Sprint; gán sprint cho 14 Epic và 67 US; tạo 16 task Sprint 3 #228 → #243 (chưa giao người); #227 trùng S3-01, đã đóng |
| 2026-12-09 | Không đổi (hạn mới đều trước G1 15/12) | Theo [[meeting-minutes/sprint-3-07-12-2026/02-2026-12-09-sprint-planning\|Sprint 3 Planning 09/12]]: gán assignee + đổi deadline S3-01, 02, 04, 06, 07, 09, 11; tạo S3-17 CI/CD #245, S3-18 Domain #246, S3-19 DoD CI/CD #248 giao Luong Chi Bach (sub-issue #220, Sprint 3); biên bản lên board #247 |
| 2026-12-10 | Không đổi | Người dùng bỏ 9 task không có người nhận (S3-03, 05, 08, 10, 12 → 16; #230, #232, #235, #237, #239 → #243): đóng *not planned* kèm lý do, gỡ khỏi board; Sprint 3 còn 10 task |
| 2026-12-27 | Không đổi | Theo [[pps-provider-portal-master/meeting-minutes/sprint-6-27-12-2026/01-2026-12-27-sprint-planning\|Sprint 6 Planning 27/12]]: tạo 25 issue Sprint 6 #309 → #333; #299 → #302 và US #178, #179, #182 chuyển sang Sprint 6; 44 task Sprint 5 sang Done; #270, #271 đóng *not planned* vì gộp vào #311, #327; US đã deploy sang cột Deployment. Bảng ngày ở mục 2 chưa đổi, thuộc S6-02 #309 |
| 2026-12-29 | Thêm bảng ngày thật ở mục 1, `updated: 2026-12-29` | S6-02 #309: field Sprint của Epic #145, #148, #150, #151, #153 từ Sprint 5 sang Sprint 6 vì còn US của Sprint 6; #251 ghi Sprint 4. 67 US trên board không đổi (S3: 1, S4: 4, S5: 42, S6: 16, S7: 4); Sprint Allocation viết lại theo board |
| 2026-12-29 | Không đổi | Board theo lịch xếp lại 29/12 của PLAN-M2-21: #312, #313, #314, #315, #317, #318, #319 giao Luong Chi Bach, reviewer là Tran Dinh Hai hoặc Tran Nhat Minh; đổi hạn 16 issue. Đọc lại 29 issue Sprint 6: người làm và hạn đều khớp |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan|PLAN-M2-03 Squad Milestone Plan]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/01-overview|PLAN-M2-02 Overview]]
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/05-pending-questions/00-index|PLAN-M2-04 Pending Questions]]
