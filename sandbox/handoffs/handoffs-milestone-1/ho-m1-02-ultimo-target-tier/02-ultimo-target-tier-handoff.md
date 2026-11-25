---
id: HO-M1-02
tags: [handoff, milestone-1, ultimo, architecture, pps]
aliases: [Handoff Ultimo Target Tier]
---
# 🤝 Handoff — Cấp độ mục tiêu Ultimo

> [!abstract] Tóm tắt
> Từ 2026-11-21, mọi thiết kế và triển khai PP mặc định nhắm cấp Ultimo (AGENTS.md §3b). Handoff này liệt kê việc cần làm để các tài liệu và thiết kế hiện có khớp với quyết định đó.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/00-index|Folder Handoff]] · [[sandbox/handoffs/handoffs-milestone-1/00-index|Milestone 1 Handoffs]] · [[sandbox/status-tracking|Status Tracking]] · [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Rationale]]

## Đã làm

| Tài liệu | Thay đổi |
|---|---|
| [[AGENTS\|AGENTS.md]] | Thêm dòng "Cấp độ mục tiêu" ở §1 và quy tắc §3b |
| [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale\|Ultimo Target Tier Rationale]] | Bối cảnh, quyết định U1–U4, lựa chọn thay thế, rủi ro |
| [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale\|System Context and Service Decomposition Rationale]] | 2026-11-24: đề xuất D02 (C4 Context) + D03 (7 microservice Ultimo, Gateway, Discovery, Kafka) - chờ team duyệt |
| [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Deployment Hosting Rationale]] | 2026-11-24: đề xuất hosting và phân bổ máy M2 theo DEP-U01 → U06 (PLAN-M2-01); 2026-11-25: phương án A (GCP) đã chốt |

## Việc tiếp theo

| # | Việc | Owner |
|---|---|---|
| 1 | Thông báo quyết định cho team PP (và CP nếu ảnh hưởng tích hợp) ở stand-up kế tiếp | [CẦN ĐIỀN] |
| 2 | Rà sơ đồ C4 và data model hiện có: đủ BE-U*, FE-U*, đủ ID `PP-*-U*` và các ID cấp dưới không bị thay thế | [CẦN ĐIỀN] |
| 3 | Đối chiếu API contract v0.2.0 với các ID Ultimo còn thiếu | [CẦN ĐIỀN] |
| 4 | Ước lượng khối lượng M2 theo Ultimo trong `sandbox/planning/plan-milestone-1/` | [CẦN ĐIỀN] |

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/01-api-contract-pp-side-handoff|Handoff API Contract PP Side]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|System Context and Service Decomposition Rationale]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
