---
id: PLAN-M1-02
design: D13
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D13, FE Component 2 - Headless Component]
---
# D13 - FE Component 2 - Headless Component - Mục lục

> [!abstract] Phạm vi
> Component diagram của headless component đi kèm D12: tách behavior tái sử dụng khỏi phần render theo page.
>
> **Requirement:** ARCH-D03, FE-U01, FE-U02 · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough\|Walkthrough]] | Component, hợp đồng headless table, hành vi khó, bằng chứng FE-U01, kiểm thử, vấn đáp |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/02-headless-components-view.excalidraw\|Headless Components View]] | Sơ đồ Excalidraw **bản làm việc**, đầu vào của sơ đồ chính thức [[technical-documents/c4/07-component-headless\|C4 07]] (S2-08, #37) |
| - | [[technical-documents/c4/07-component-headless\|C4 07]] | Sơ đồ **chính thức** (S2-08), v1 2026-11-30, chờ review |

Lý do: [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]] · Bàn giao: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/03-d12-d13-frontend-components-handoff|HO-M1-06 D12, D13]].

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D09 | Phóng to **Headless Components**, trọng tâm `useHeadlessTable`; không service, không nghiệp vụ ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#5. Headless cho FE-U01, FE-U02\|D09]]) | ✅ Team duyệt 2026-11-28 (PQ-58) |
| D12 | Loader, hành động và template mà Booking Workflow truyền ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#3. Các component\|D12]]) | ✅ Team duyệt 2026-11-28 (PQ-59) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[c4-rules/00-index|C4 Rules]]
