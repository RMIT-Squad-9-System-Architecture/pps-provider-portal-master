---
id: PLAN-M2-01
tags: [moc, planning, milestone-2, deployment, vm, pps]
aliases: [PLAN-M2-01 VM Options]
---
# VM Options - Mục lục

> [!abstract] Phạm vi
> Nơi đặt 10 máy của squad. **Phương án A (thuần GCP, 3 tài khoản) đã chốt 2026-11-25**; phương án B giữ lại làm hồ sơ so sánh, không triển khai. Note 03 lưu so sánh 4 phương án và chi phí của A.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> Phương án A (GCP) không còn dùng; hạ tầng chọn là Oracle (PQ-121). Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

## 📚 Danh sách

| # | Note | Nội dung | Trạng thái |
|---|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/01-option-a-gcp\|Option A - thuần GCP]] | 10 VM trên 3 tài khoản GCP Free Trial | ✅ **Đã chốt** 2026-11-25 (PQ-104) |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/02-option-b-aws-gcp\|Option B - AWS + GCP]] | 2 frontend trên AWS, 8 VM trên 2 tài khoản GCP | ⚫ Không chọn (hồ sơ) |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/03-comparison-and-cost\|Comparison & Cost]] | So sánh 4 phương án, lý do chọn A, chi phí và đệm credit của A | 📚 Căn cứ quyết định |

```mermaid
flowchart LR
    A["01 Option A<br/>đã chốt"] --> C["03 Comparison & Cost"]
    B["02 Option B<br/>không chọn"] -.-> C
    C --> R["Rationale 05"]
    style A fill:#1E8449,stroke:#145A32,color:#ffffff
    style B fill:#fdedec,stroke:#922B21,color:#1a1a1a
    style C fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style R fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|Roadmap]]
