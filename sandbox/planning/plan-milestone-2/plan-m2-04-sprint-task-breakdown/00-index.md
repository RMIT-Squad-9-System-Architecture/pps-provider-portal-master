---
id: PLAN-M2-04
tags: [moc, planning, milestone-2, sprint, backlog, pps]
aliases: [PLAN-M2-04, Sprint Task Breakdown M2, Breakdown task M2]
status: Draft
created: 2026-12-09
updated: 2026-12-09
---
# 🧱 PLAN-M2-04 - Sprint Task Breakdown (Mục lục)

> [!abstract] Phạm vi
> Chuyển lịch 5 tuần của [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|PLAN-M2-03]] thành **sprint trên board**: mỗi tuần T1 → T5 là một sprint (Sprint 3 → Sprint 7), mỗi Epic và US của [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/00-index|PLAN-M2-02]] được xếp vào sprint phải xong, và **sprint đang chạy (Sprint 3)** được tách thành task. Plan này **đi sau PLAN-M2-03**: PLAN-M2-03 đổi thì plan này và board đổi cùng đợt (AGENTS §3j). Chưa giao người: assignee và reviewer để `[CẦN ĐIỀN]` (người dùng yêu cầu 2026-12-09).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/01-overview\|Overview]] | Căn cứ, bảng tuần → sprint, quy tắc đồng bộ với PLAN-M2-03, quy ước board, nhật ký đồng bộ |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/02-sprint-allocation\|Sprint Allocation]] | 14 Epic và 67 US xếp vào Sprint 3 → Sprint 7 theo tuần của PLAN-M2-03 |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog\|Sprint 3 Backlog]] | 16 task của Sprint 3 (T1 nền móng + đồng bộ 3 squad), DoD từng task, issue trên board |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/05-pending-questions/00-index\|Pending Questions]] | Câu hỏi mở, mã từ PQ-401 |

Mã 04 để dành cho backlog sprint kế tiếp (Sprint 4), tạo ở Sprint Planning của sprint đó.

> [!note] Từ Sprint 5 (2026-12-19)
> Sprint 3, 4 chỉ kịp infra và PMS Integration, không có backlog Sprint 4. Backlog Sprint 5 nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]]; bảng tuần → sprint và Sprint Allocation ở đây chờ đồng bộ (task S5-03).

```mermaid
flowchart LR
    M3["PLAN-M2-03 lịch 5 tuần"] -->|"đổi thì đổi theo"| O["01 Overview"]
    O --> A["02 Sprint Allocation"] --> B["03 Sprint 3 Backlog"]
    E["PLAN-M2-02 Epic và US"] --> A
    B --> Q["05 Pending Questions"]
    style M3 fill:#1F618D,stroke:#154360,color:#ffffff
    style O fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style A fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style B fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style E fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style Q fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|PLAN-M2-03 Squad Milestone Planning]] - nguồn lịch, thượng nguồn của plan này
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/00-index|PLAN-M2-02 Epic & User Story Breakdown]] - nguồn Epic và US
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]] - task deploy đi theo giai đoạn GĐ
- [[meeting-minutes/sprint-3-07-12-2026/00-index|Sprint 3 Meeting Minutes]]
