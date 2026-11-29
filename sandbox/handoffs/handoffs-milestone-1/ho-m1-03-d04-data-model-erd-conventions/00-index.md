---
id: HO-M1-03
tags: [moc, handoff, milestone-1, data-model, erd, pps]
aliases: [HO-M1-03, HO-M1-03 D04 Data Model and ERD Conventions]
---
# HO-M1-03 — D04 Data Model, ERD Conventions & State Machines

> [!abstract] Phạm vi
> Folder handoff `HO-M1-03`: bàn giao ERD per service của Provider Portal (D04 v0.1, hình hiện tại v0.2.1 từ 2026-11-29), quy ước ERD để team CP vẽ giống, và state machine của mọi cột trạng thái. Liên quan `PLAN-M1-02` (D04) và `HO-M1-01` (API contract). Trạng thái theo dõi tại [[sandbox/status-tracking|Status Tracking]].

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/00-index|Milestone 1 Handoffs]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Tài liệu | Nội dung |
|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/01-d04-data-model-handoff\|Handoff D04]] | Đã làm, nội dung gửi CP, việc tiếp theo |
| 02 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Design Conventions]] | Ký hiệu crow's foot, cột khóa, kiểu `ENUM(...)`, đặt tên, mẫu bảng, bố cục, checklist |
| 03 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/03-erd-conventions-sample.excalidraw\|ERD Conventions Sample]] | Sơ đồ Excalidraw mẫu để CP copy: legend + ví dụ một service, stub nằm ngoài boundary |
| 04 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines\|State Machines]] | SM-01 → SM-18 dạng bảng, liên kết chéo |

```mermaid
flowchart LR
    H["01 Handoff"] --> C["02 Conventions"] --> L["03 Legend diagram"]
    H --> S["04 State machines"]
    C -.-> E["ERD D04"]
    S -.-> E
    style H fill:#1F618D,stroke:#154360,color:#ffffff
    style E fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index|D04 Data Model per Service]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service Rationale]]
- [[sandbox/status-tracking|Status Tracking]]
