---
id: PLAN-M1-02
design: D09
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D09, Frontend Architecture & Container Diagram]
---
# D09 - Frontend Architecture & Container Diagram - Mục lục

> [!abstract] Phạm vi
> Kiến trúc frontend headless với tầng UI / hook / service / state và đúng một frontend container diagram.
>
> **Requirement:** ARCH-D01, FE-U01, FE-U02, FE-L01 → FE-L05 · **Đầu ra cuối:** `technical-documents/c4/`, `design-rationales/frontend-design-rationales/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough\|Walkthrough]] | Mức vẽ, quy tắc phụ thuộc, bốn tầng, headless, state, phiên, lỗi, màn hình, vấn đáp |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design\|Đa ngôn ngữ (i18n)]] | F11: `en`, `vi`, `th`; ngôn ngữ ở đầu URL; nhãn trong `en.ts`, `vi.ts`, `th.ts`; chỉ ở client (2026-12-01, chờ review) |
| - | [[technical-documents/c4/03-container-frontend.excalidraw\|Frontend Container (Excalidraw)]] | Sơ đồ **chính thức** v1, nằm ở `technical-documents/c4/` (AGENTS §3a.5); đã nhúng trong walkthrough §3 |

Đầu ra chính thức: [[technical-documents/c4/03-container-frontend|C4 L2 - Frontend Container]] (sơ đồ Excalidraw v1) · [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]] (lý do) · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/02-d09-frontend-container-handoff|HO-M1-06 D09]] (bàn giao).

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D07 | Access JWE trong bộ nhớ, refresh bằng cookie HttpOnly, một tab refresh tại một thời điểm, xử lý từng mã lỗi, CORS ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#6. Token và phiên đăng nhập\|D07]]) | ✅ E1, E2 chốt 2026-11-25 · ✅ phần còn lại 2026-11-28 (PQ-61) |

## 🔗 Liên kết kiến thức
- [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]]
- [[technical-documents/c4/03-container-frontend|C4 L2 - Frontend Container]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[c4-rules/00-index|C4 Rules]]
