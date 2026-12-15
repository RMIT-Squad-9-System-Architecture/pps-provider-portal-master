---
id: PLAN-M2-01
tags: [moc, planning, milestone-2, deployment, devops, pps]
aliases: [PLAN-M2-01, Deployment Research Index, Nghiên cứu deploy M2]
---
# Deployment Research - Mục lục

> [!abstract] Phạm vi
> Folder plan `PLAN-M2-01`: nghiên cứu và lập lộ trình deploy RoomScanner (Provider Portal, phần hạ tầng dùng chung với Customer Portal và PMS) ở cấp **Ultimo** cho Milestone 2. **Từ 2026-12-13 hạ tầng là Oracle Cloud** (10 VM ARM, 3 tài khoản, một môi trường main; PQ-121 → PQ-123, [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|note 10]]); phương án A (thuần GCP, chốt 2026-11-25) giữ làm lịch sử. Đầu vào là tài liệu "RoomScanner - Kế hoạch phân bổ và sử dụng VM (Ultimo)" (23/11/2026, bản chốt 25/11/2026). Làm việc **tuyến tính theo giai đoạn GĐ0 → GĐ7** ở [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|Roadmap]]; quy tắc vận hành ở [[AGENTS|AGENTS.md]] §3f.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note / Folder | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/01-overview\|Overview]] | Mục tiêu, căn cứ, trace requirement, trạng thái quyết định, đầu ra |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap\|Roadmap]] | **Giai đoạn GĐ0 → GĐ7**, điều kiện vào/ra, con trỏ giai đoạn hiện tại, nhật ký |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/00-index\|📁 VM Options]] | Phương án A (GCP, lịch sử), B, laptop; so sánh chi phí. Hạ tầng hiện tại ở note 10 |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity\|Service Placement & Capacity]] | Container nào ở máy nào, ngân sách RAM, thứ tự khởi động |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security\|Network & Security]] | VPC peering, ma trận luồng, firewall, domain/HTTPS, egress, secret |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus\|Kubernetes Bonus]] | DEP-U06 với k3s: điều kiện làm, thiết kế, phương án lùi |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/07-source-review\|Source Review]] | Đối chiếu tài liệu nguồn với requirement, D03, contract: 24 điểm DR-01 → DR-24 |
| 08 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills\|Risks & Drills]] | Rủi ro, kịch bản kiểm thử failover T01 → T12 làm bằng chứng |
| 09 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index\|📁 Pending Questions]] | **Sổ câu hỏi chờ chốt** của PLAN-M2-01 (PQ-101 trở đi) |
| 10 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure\|Hạ tầng Oracle]] | **Hạ tầng hiện tại**: mục đích, quyết định, 10 VM, phần thay phương án A, task S3-07, S3-17 → S3-20, rủi ro; bàn giao ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index\|HO-M2-01]] |

```mermaid
flowchart TB
    O["01 Overview"] --> R["02 Roadmap<br/>GĐ0 → GĐ7"]
    R --> V["03 VM Options"]
    R --> S["04 Placement"]
    R --> N["05 Network"]
    V & S & N --> K["06 Kubernetes"]
    V & S & N --> SR["07 Source Review"]
    SR --> PQ["09 Pending Questions"]
    K --> D["08 Risks & Drills"]
    PQ --> OR["10 Hạ tầng Oracle<br/>→ HO-M2-01"]
    style O fill:#1F618D,stroke:#154360,color:#ffffff
    style R fill:#1F618D,stroke:#154360,color:#ffffff
    style PQ fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style D fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style OR fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index|PLAN-M1-02 D15 - Deployment View]]
- [[technical-documents/devops/00-index|DevOps Documentation]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01 Hạ tầng Oracle]]
- [[assignment-requirements/milestone-2/01-milestone-2-overview|Milestone 2 Overview]]
