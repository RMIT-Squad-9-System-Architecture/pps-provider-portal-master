---
id: PLAN-M1-02
design: D11
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D11, BE Component 2 - PMS Integration, BE Component 2 - Room Catalogue & PMS Publish]
---
# D11 - BE Component 2 - PMS Integration - Mục lục

> [!abstract] Phạm vi
> Component diagram của service Room Catalogue: quản lý phòng, ảnh, phân loại, phục vụ search và publish phòng lên PMS qua Kafka.
>
> **Requirement:** ARCH-D02, ARCH-D04, ARCH-D05, PP-ROOM-*, PP-SEARCH-*, PP-PMS-*, BE-U09 · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D11.

| # | Note | Nội dung |
|---|---|---|

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]] - đầu vào: phần PMS (publish phòng, booking forward, PMS Integration Service); câu hỏi P7 quyết định PMS Integration Service vẽ trong D11 hay chỉ ở D14
- [[design-rationales/geography-design-rationales/03-administrative-division-model#4. Design pattern theo quốc gia|Geo Model §4]] - đầu vào S1-02: `CountryAddressPolicy` (Strategy) + `CountryPolicyRegistry` trong Catalogue
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[c4-rules/00-index|C4 Rules]]
