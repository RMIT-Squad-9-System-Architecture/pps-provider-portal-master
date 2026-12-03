---
id: PLAN-M1-02
design: D16
tags: [moc, planning, milestone-1, design-walkthrough, data-model, pps]
aliases: [PLAN-M1-02 D16, Squad Data Model, Squad System Design & Data Model]
---
# D16 - Squad Data Model - Mục lục

> [!abstract] Phạm vi
> Gộp data model của Provider Portal với Customer Portal thành **một file Excalidraw** của squad, một ký hiệu thống nhất (Forum D01). Trang M1 sửa ngày 19/11 chỉ yêu cầu "the Squad's Data Model" và CP đã bỏ squad system design chung (CP K32), nên D16 **không** làm squad system design (CP alignment 2026-11-24, §8).
>
> **Cách gộp (CP C3, 2026-11-24):** Dat (CP T05) chép các file ERD per service của PP rồi thay stub bằng bảng thật của CP; Bach (PP) review trên PR; task S2-04 của PP gắn vào cùng PR để không làm trùng. CP gửi tên bảng thật để PP đổi các stub `customer`, `order`, `review`, `event_favorite` (CP C2).
>
> **Requirement:** M1-D01, Forum D01 Q4 · **Đầu ra cuối:** `technical-documents/sdd/`, report M1

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d16-squad-design-data-model/01-squad-data-model-walkthrough\|Squad Data Model Walkthrough]] | Bản gộp CP + PP đã merge (CP PR #126), tham chiếu liên team, trace test 21/21, hạn tích hợp |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/03-administrative-division-model#3. Danh sách city đề xuất|Geo Model §3]] - đầu vào S1-02: danh sách `cityCode` dùng chung CP + PP (✅ CP duyệt đủ 12 mã ngày 2026-11-24, CP C5)
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
