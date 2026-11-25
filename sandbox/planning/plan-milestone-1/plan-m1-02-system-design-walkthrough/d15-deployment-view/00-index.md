---
id: PLAN-M1-02
design: D15
tags: [moc, planning, milestone-1, design-walkthrough, deployment, pps]
aliases: [PLAN-M1-02 D15, Deployment View (M2 Prep)]
---
# D15 - Deployment View (M2 Prep) - Mục lục

> [!abstract] Phạm vi
> Map container lên Máy 1 → 5, Docker hóa và đánh giá Kubernetes; chuẩn bị cho Milestone 2, không chấm ở Milestone 1.
>
> **Requirement:** DEP-U01 → DEP-U06, Forum D02 §4 · **Đầu ra cuối:** `technical-documents/c4/`, `technical-documents/devops/`
>
> **Đầu vào:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]] (phương án A thuần GCP **đã chốt 2026-11-25**, phân bổ máy gồm Máy 6, mạng)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D15.

| # | Note | Nội dung |
|---|---|---|

## 📥 Đầu vào đã chốt

| PQ | Nội dung | Trạng thái |
|---|---|---|
| PQ-22, PQ-27 | `vn` Máy 1, `th` Máy 2, standby Booking chéo máy; đặt 3 DB không shard ở đâu là việc của D15 ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale]]) | ✅ Chốt 2026-11-25 |
| PQ-31 | Squad 9 host Máy 5 ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM1]]) | 🟡 PP đề xuất, chờ CP + Squad 10 |

> [!warning] Chưa thống nhất
> Nơi đặt DB lệch giữa PQ-22, PQ-27 (Máy 1, 2) và phương án A (Máy 6): [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/02-pp-team|PLAN-M2-01 PQ-119]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|PLAN-M2-01 Service Placement & Capacity]]
