---
id: PLAN-M1-02
design: D04
tags: [moc, planning, milestone-1, design-walkthrough, data-model, pps]
aliases: [PLAN-M1-02 D04, Data Model per Service]
---
# D04 - Data Model per Service - Mục lục

> [!abstract] Phạm vi
> Thiết kế entity, quan hệ, khóa cho từng service theo một ký hiệu ERD thống nhất với team CP và một quy ước tham chiếu liên service.
>
> **Requirement:** M1-D01, M1-P01, BE-U03, Forum D01 · **Đầu ra cuối:** `technical-documents/sdd/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw\|Provider Portal ERD all services]] | Bản tổng: 7 service đặt cạnh nhau + legend + bảng chung; draft v0.2.1 (2026-11-29), chờ team review và CP đồng ý ký hiệu |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough\|D04 Walkthrough]] | Danh mục bảng, tham chiếu liên service, mẫu thiết kế, độ phủ requirement |
| ↗ | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis\|Phân tích quyết định D04]] | Đã chuyển sang sổ câu hỏi PLAN-M1-02 (2026-11-24): 4 quyết định khóa 15 phút, hủy sau release escrow, thanh toán PMS, công cụ vẽ - đều đã chốt |
| 04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained\|Sharding Strategy Explained]] | Giải thích nguyên lý sharding, bản đồ shard 4 service, hai loại shard key, flow đăng ký / login / chuyển shard / search / booking, trade-off |
| 📁 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index\|ERD per Service]] | **Mỗi service một file** Excalidraw + file legend/bảng chung; stub của service khác nằm ngoài boundary |
| 📖 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index#📖 Field guide theo view\|Field guide theo view]] | Mỗi view ERD một note giải thích mục đích từng trường, quan hệ, stub, store (01 → 08) |
| 🤝 | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index\|HO-M1-03]] | ERD conventions cho CP + state machines SM-01 → SM-18 |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/03-administrative-division-model#2. Mô hình dữ liệu đề xuất|Geo Model §2]] - đầu vào S1-02: `Country`, `City`, `BranchAddress`, `country_shard_map` (VN + TH)
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
