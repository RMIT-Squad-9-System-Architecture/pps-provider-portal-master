---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, pending-questions, customer-portal, pps]
aliases: [PLAN-M2-01 CP Team Questions]
status: Active
created: 2026-11-24
updated: 2026-11-25
---
# 🟩 Team CP

> [!abstract] Tóm tắt
> Ba điểm cần chốt cùng CP vì Máy 4 dùng chung và phương án hosting áp dụng cho cả squad. CP đã ghi nhận dùng chung Máy 4 (CP K09) và định deploy 5 máy (CP K10) - nguồn: `cps-customer-portal-master/design-rationales/01-decisions-log.md`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/02-pp-team|Team PP]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/04-partner-squad|Squad đối tác]]

| PQ | Câu hỏi | Giả định / đề xuất | Chặn |
|---|---|---|---|
| PQ-110 | Trên Máy 4: hai Gateway + Eureka riêng mỗi team, hay dùng chung? Chia 443 thế nào? | Giữ **Gateway riêng** (contract có hai URL), **Eureka chung** 2 peer với credential riêng mỗi team; reverse proxy chia theo hostname | GĐ1 (ảnh hưởng cỡ Máy 4) |
| PQ-111 | CP xác nhận phương án A (tài liệu nguồn chốt 2026-11-25), region Singapore, dải 10.10.0.0/24, và ai là chủ tài khoản A (đủ điều kiện Free Trial, DR-23)? | Theo tài liệu nguồn; chưa có bằng chứng CP xác nhận | GĐ1 |
| PQ-112 | Số service và instance của CP trên Máy 1, 2, 6 của CP | CP tự tính; PP chỉ cần phần trên Máy 4 | GĐ3 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|Service Placement & Capacity]]
- [[communications-chanel/00-index|Communications Channel]]
