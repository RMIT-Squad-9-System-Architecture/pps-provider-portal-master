---
id: PLAN-M1-02
design: D01
tags: [moc, planning, milestone-1, design-walkthrough, traceability, pps]
aliases: [PLAN-M1-02 D01, Requirement Baseline & Traceability]
---
# D01 - Requirement Baseline & Traceability - Mục lục

> [!abstract] Phạm vi
> Chốt danh sách đủ ID PP-* cấp Ultimo và ID cấp dưới còn hiệu lực, cách xử lý điểm bất thường của SRS, và ma trận ID → service → entity → sơ đồ dùng xuyên suốt D02 → D17.
>
> **Requirement:** AGENTS §3b.2, M1-P01 · **Đầu ra cuối:** `technical-documents/SRS/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Bản nháp walkthrough D01 tạo ngày 2026-11-24 - **đề xuất, chờ team review**; chưa chuyển sang `technical-documents/SRS/`.

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline\|Requirement Baseline]] | Đủ 62 ID `PP-*` (đối chiếu PDF); hiệu lực ở Ultimo: 54 ✅, 3 ◐, 4 🔁, 1 🔀 |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling\|Xử lý điểm bất thường SRS]] | 13 điểm bất thường A01 → A13, cách hiểu đề xuất (câu hỏi giảng viên đã chuyển sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions\|Pending Questions]]) |
| 03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|Traceability Matrix]] | ID → service → entity → kênh → sơ đồ cho 58 ID cần thể hiện + ID kiến trúc; ma trận ngược sơ đồ → ID (lỗ hổng G01 → G11 đã chuyển sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Pending Questions]]) |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/04-lecturer-messages/00-index\|📁 Lecturer Messages]] | Tin nhắn hỏi giảng viên: Q-01, Q-03 đã đăng (Forum D03); Q-02, Q-04 đã đăng (Forum D04) |

```mermaid
flowchart LR
    A["01 Baseline<br/>62 ID + hiệu lực"] --> B["02 Bất thường<br/>A01 → A13"]
    B --> C["03 Matrix<br/>ID → service → entity → sơ đồ"]
    C -. "cập nhật sau mỗi design" .-> D["D02 → D17"]
    style A fill:#1F618D,stroke:#154360,color:#ffffff
    style C fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
