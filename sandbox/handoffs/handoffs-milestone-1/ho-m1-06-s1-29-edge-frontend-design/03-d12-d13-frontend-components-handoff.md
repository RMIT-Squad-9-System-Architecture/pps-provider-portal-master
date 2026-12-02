---
id: HO-M1-06
tags: [handoffs, milestone-1, frontend, booking, headless-component, pps]
aliases: [D12 D13 Handoff]
status: in-progress
created: 2026-11-25
---
# 🤝 Bàn giao D12, D13 cho review và việc kế tiếp

> [!abstract] Tóm tắt
> D12 có walkthrough và component diagram v1; D13 có walkthrough và bản vẽ làm việc. B1 → B7, H1 → H7 team duyệt 2026-11-28 (PQ-59). Minh đã xác nhận API ở D10 (PQ-60, 2026-11-26); sơ đồ headless chính thức [[technical-documents/c4/07-component-headless|C4 07]] vẽ ngày 2026-11-30 (S2-08), chờ review.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]] · ← Prev [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/02-d09-frontend-container-handoff|D09 Handoff]]

## 1. Việc theo người

| Ai | Việc | Đọc |
|---|---|---|
| Bách | Review B1 → B7, H1 → H7 | [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale#2. Đề xuất\|Rationale FE 03 §2]] |
| Minh | ✅ Đã xác nhận API frontend ở D10 (PQ-60, 2026-11-26) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#5. API đề xuất cho frontend\|D12 §5]] |
| Hải | S2-08: đã vẽ sơ đồ số `07` ngày 2026-11-30 (ban đầu giao Minh), chờ review | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough#2. Các component\|D13 §2]] |
| Hải | S2-07: hoàn thiện sau review; ~~S1-23c wireframe theo D12 §4, §7~~ (bỏ 2026-12-02) | [[technical-documents/c4/06-component-booking-components\|C4 L3]] |

## 2. Design nào dùng gì

| Design | Phần |
|---|---|
| D10 | D12 §5, §6 |
| D14 | D12 §6 (duyệt booking, `504`) |
| D17 | D12 §10, D13 §5, §10; Rationale FE 03 §4, §5 |
| S2-10 | Tên component ở D12, D13 |

## 3. Kiểm thiết kế

| Kiểm | Kết quả |
|---|---|
| D12 | 18 element, 20 mũi tên, 0 cắt nhau, 0 chồng (script; v2, 2026-11-30) |
| D13 | 14 element, 14 mũi tên, 0 cắt nhau, 0 chồng (script) |
| Headless không có mũi tên tới service, store, Gateway | Đúng (H2) |
| API frontend | ✅ Đã đối chiếu với D10 và xác nhận ở PQ-60 ngày 2026-11-26 |
| Code, test | Chưa có, thuộc M2 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough|D13 Walkthrough]]
- [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]]
