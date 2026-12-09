---
id: PLAN-M2-03
tags: [moc, planning, milestone-2, squad, roadmap, pps]
aliases: [PLAN-M2-03, Squad Milestone Planning, Kế hoạch 3 squad M2]
status: Draft
created: 2026-12-09
updated: 2026-12-09
---
# 🗓️ PLAN-M2-03 - Squad Milestone Planning (Mục lục)

> [!abstract] Phạm vi
> Kế hoạch **high level** cho Milestone 2 (hạn **13/01/2027 18:00**) chia thành **5 tuần**: 4 tuần làm việc + 1 tuần cuối dự phòng để ôn thi. Điều phối **3 squad** (Squad 9, Squad 10, Squad 4) dùng chung PMS: **tuần đầu đồng bộ**, sau đó **làm async** và chỉ chờ nhau ở phụ thuộc chặn; đồng bộ contract khi bên kia chưa implement xong.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan\|Squad Milestone Plan]] | Lịch 5 tuần, đồng bộ tuần đầu, bảng phụ thuộc, việc của từng squad theo tuần, cổng, đồng bộ contract, nhịp điều phối async |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/02-pending-questions/00-index\|Pending Questions]] | Câu hỏi mở của plan, mã từ PQ-301 |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/03-gantt-m2-5-weeks-v3.excalidraw\|Gantt 5 tuần v3]] | Gantt Excalidraw: đồng bộ tuần đầu (kể cả các team đánh giá design change theo PMS), việc của 3 squad theo ngày (đánh dấu phụ thuộc chặn), cổng G1 → G5, mốc contract, vùng tolerance và tuần ôn thi |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/04-squad-coordination-v2.excalidraw\|Squad Coordination v2]] | Sơ đồ Excalidraw: Squad 9 giữ PMS, Squad 10 và Squad 4 nhận contract, mock, PMS thật và phản hồi async qua PR; tuần đầu sync, từ T2 async |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/05-contract-sync-v2.excalidraw\|Contract Sync v2]] | Sơ đồ Excalidraw: contract-first, mock sinh từ spec, CI hai phía, thang tích hợp mock → v1.0 → v1.1 |

```mermaid
flowchart LR
    P["01 Squad Milestone Plan"] --> Q["02 Pending Questions"]
    P -. "deploy theo" .-> D["PLAN-M2-01 Deployment"]
    P -. "tính năng theo" .-> E["PLAN-M2-02 Epic và US"]
    style P fill:#1F618D,stroke:#154360,color:#ffffff
    style Q fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style D fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style E fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

> [!warning] Đổi plan này thì đổi PLAN-M2-04
> [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|PLAN-M2-04 Sprint Task Breakdown]] và board đi theo lịch ở đây. Sửa tuần, ngày, cổng, phụ thuộc hay việc theo tuần thì đồng bộ PLAN-M2-04 và board cùng đợt (AGENTS §3j).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|PLAN-M2-04 Sprint Task Breakdown]] - hạ nguồn: sprint, Epic/US theo sprint, task
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]] - nguồn duy nhất cho việc deploy (AGENTS §3f)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/00-index|PLAN-M2-02 Epic & User Story Breakdown]] - phạm vi tính năng
- [[assignment-requirements/milestone-2/01-milestone-2-overview|Milestone 2 Overview]]
