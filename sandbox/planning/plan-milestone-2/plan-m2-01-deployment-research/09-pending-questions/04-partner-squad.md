---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, pending-questions, pms, pps]
aliases: [PLAN-M2-01 Partner Squad Questions]
status: Active
created: 2026-11-24
updated: 2026-11-25
---
# 🟧 Squad đối tác (PMS)

> [!abstract] Tóm tắt
> Ba điểm về Máy 5 và Kafka liên squad. Nguyên tắc PP + CP đang dùng (PLAN-M1-02, 2026-11-24): tự chốt, không chờ đối tác, đối tác trễ thì dùng mock (Forum D02 §1b).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/03-cp-team|Team CP]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/05-closed-history|Đã chốt]]

| PQ | Câu hỏi | Giả định | Chặn |
|---|---|---|---|
| PQ-113 | Squad nào host Máy 5 (một máy chung cho hai squad)? | Squad mình host ở tài khoản C; nếu đối tác host thì bỏ Máy 5 khỏi C. PP đã đề xuất Squad 9 host ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PMS]] PM1), chờ CP + Squad 10 | GĐ3 |
| PQ-114 | Squad đối tác tới PMS qua Kafka nào? (a) listener ngoài SASL_SSL trên Kafka Máy 4, giới hạn IP; (b) Kafka riêng ở Máy 5; (c) PMS nối hai Kafka của hai squad | **(c)** theo đề xuất của PP 2026-11-25 (PM4, PLAN-M1-02 PQ-32), chờ CP + Squad 10; Máy 5 phải tới được Kafka của cả hai squad. Không được đồng ý thì lùi về (a); (b) không vừa 4 GB, phải nâng Máy 5 | GĐ3 |
| PQ-115 | Cách truy cập Máy 5 (REST/DB) của đối tác: IP allowlist + xác thực, peering hay Tailscale? (tài liệu nguồn 25/11 để ngỏ cả ba, theo thỏa thuận hai squad) | IP allowlist + xác thực | GĐ3 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|PLAN-M1-02 PQ-31, PQ-32 (Đã chốt)]]
