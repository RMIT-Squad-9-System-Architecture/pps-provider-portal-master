---
id: HO-M2-01
tags: [moc, handoffs, milestone-2, deployment, devops, oracle, pps]
aliases: [HO-M2-01, Oracle Infrastructure Handoff]
---
# HO-M2-01 - Hạ tầng Oracle và chiến lược deploy - Mục lục

> [!abstract] Phạm vi
> Bàn giao hạ tầng M2 trên Oracle Cloud (thay phương án A thuần GCP): 10 VM của squad, một môi trường main, 4 VM trong tài khoản PP đã dựng ngày 2026-12-13 (IAM, quota, budget, Docker, SSH), đầu ra cho CI/CD (quy tắc deploy, biến hạ tầng), việc còn chờ và tài liệu đã đồng bộ. Plan gốc: [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|PLAN-M2-01 §10]].

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/00-index|Milestone 2 Handoffs]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Tài liệu | Nội dung |
|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff\|Oracle Infrastructure Handoff]] | Hiện trạng 10 VM, việc đã làm, đầu ra cho CI/CD (quy tắc deploy R1 → R9, biến hạ tầng), việc còn chờ W1 → W10, tài liệu đã đồng bộ L1 → L6 |
| 02 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9\|Final Plan hạ tầng M2]] | Bản chốt phía PP gửi CP ngày 2026-12-13, cập nhật 2026-12-14 (một môi trường main, `roomscanner.me`) |
| 03 | [Chia máy cho team PP và CP (xlsx)](03-chia-may-pp-cp.xlsx) | Bảng phân bổ 10 VM, khớp mục 2 của Final Plan |
| 04 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/04-oracle-infrastructure-overview.excalidraw\|Sơ đồ tổng quan hạ tầng]] | Excalidraw kiểu C4 Deployment như Figure 10 report M1: PP trái, phần dùng chung giữa, CP phải; không ghi tài khoản; dùng được cho report M2 |
| 05 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide\|Tra cứu máy và cách truy cập]] | Tên 10 máy (`<team>-<số máy>-<vai trò>`), user SSH từng máy, địa chỉ lấy ở đâu, lệnh SSH và kiểm tra Tailscale; dành cho CI/CD và session mới |
| 06 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/00-index\|Runbook theo người]] | Context hạ tầng chung và việc còn lại của từng người (`bach/`, `minh/`, `hai/`), mục chưa chốt ghi TBD |
| 07 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/07-dns-cloudflare-migration/00-index\|📁 Chuyển DNS sang Cloudflare]] | 2026-12-18: lý do (R2 custom domain, PQ-819), nhật ký từng bước, rủi ro, quay lui, ý cho report |

## 🧭 Thứ tự đọc

```mermaid
flowchart LR
    P["PLAN-M2-01 §10<br/>Hạ tầng Oracle"] --> D["04 Sơ đồ<br/>tổng quan"]
    D --> H["01 Handoff<br/>§2 → §3 hiện trạng"]
    H --> C["01 Handoff §4<br/>đầu ra cho CI/CD"]
    C --> W["01 Handoff §5<br/>việc còn chờ"]
    W --> F["02 Final Plan<br/>+ 03 bảng chia máy"]
    style P fill:#1F618D,stroke:#154360,color:#ffffff
    style C fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style W fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style F fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 📦 Output
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan hạ tầng M2 squad 9]]
- [Chia máy cho team PP và CP (xlsx)](03-chia-may-pp-cp.xlsx)
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/04-oracle-infrastructure-overview.excalidraw|Sơ đồ tổng quan hạ tầng (Excalidraw)]]

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|PLAN-M2-01 §10 Hạ tầng Oracle]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/00-index|HO-M1-11 D15 Deployment View]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Rationale 05 Hosting]]
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment - Provider Portal]]
