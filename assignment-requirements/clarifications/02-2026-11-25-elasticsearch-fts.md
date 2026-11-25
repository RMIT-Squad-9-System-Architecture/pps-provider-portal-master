---
id: CL-02
tags: [clarifications, assignment-requirements, full-text-search, elasticsearch, pps]
aliases: [CL-02, Elasticsearch for FTS, Xác nhận dùng Elasticsearch cho FTS]
status: 🔁 Đã áp dụng
recorded: 2026-11-25
---
# 🔎 CL-02 - Dùng Elasticsearch cho Full-Text Search

> [!abstract] Tóm tắt
> Dr. Tri Huynh xác nhận FTS không bị ràng buộc công nghệ. Nhóm có thể dùng Elasticsearch cho **PP-SEARCH-M01** 🎁 và cần giải thích được lựa chọn. Theo D05, PostgreSQL giữ dữ liệu gốc và Elasticsearch giữ chỉ mục tìm kiếm dựng từ dữ liệu đó.

**Điều hướng:** ⬆ [[assignment-requirements/clarifications/00-index|Clarifications]] · [[AGENTS|Project Rules]]

## 1. Bối cảnh và requirement liên quan

Squad 8, Hanoi Campus, môn ISYS3461 System Architecture and Design chọn Việt Nam và Thái Lan. Tên nhà cung cấp và phòng có thể dùng chữ Thái. Nhóm hỏi về quyền chọn công nghệ cho **PP-SEARCH-M01** 🎁 trong bối cảnh đó. Trạng thái bonus theo [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]].

## 2. Câu hỏi (nguyên văn)

> Hi Dr. Tri Huynh,
>
> My name is Nhat Minh, and I am representing squad 8 in Hanoi Campus for the ISYS3461 System Architecture and Design course. Our team would like to check whether we may use Elasticsearch for the Full-Text Search (FTS) feature (PP-SEARCH-M01).
>
> We use PostgreSQL as our database and have chosen Vietnam and Thailand as our two countries. Therefore, provider and room names may be in Thai, which uses a non-Latin script and has no spaces between words. Because of this, PostgreSQL's built-in FTS may not split Thai words correctly and could return poor results.
>
> May we use Elasticsearch instead for this feature? It would only be a search index built from our PostgreSQL data. PostgreSQL would remain our main database and the source of truth, and all data would still be written to and stored there.
>
> Looking forward to your response. Thank you!

## 3. Kênh, ngày và người trao đổi

| Hạng mục | Giá trị |
|---|---|
| Người hỏi | Nhat Minh, đại diện Squad 8 tại Hanoi Campus |
| Người trả lời | Dr. Tri Huynh |
| Kênh | Microsoft Teams |
| Ngày hỏi và ngày trả lời | 2026-11-25 |
| Ngày ghi nhận | 2026-11-25 |

## 4. Câu trả lời (nguyên văn)

> Hi Neko, there is no technology constraint on FTS, so you can use ElasticSearch, but make sure you can explain it.

## 5. Cách hiểu đã chốt

- Nhóm được dùng Elasticsearch cho PP-SEARCH-M01 và cần giải thích lý do chọn.
- Theo D05, dữ liệu gốc được ghi và lưu trong PostgreSQL. Elasticsearch phục vụ khớp chữ ở chế độ `ANY` bằng chỉ mục dẫn xuất, có thể dựng lại. Search Service tách từ tiếng Thái bằng ICU4J và dùng cùng các từ đã tách cho Elasticsearch và đường lùi PostgreSQL B1.

## 6. Tác động

| Tài liệu hoặc bước | Áp dụng |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline\|D01 Baseline]] | Ghi nhận xác nhận công nghệ cho PP-SEARCH-M01 🎁 |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7. Tìm kiếm\|D05 §7]] và [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]] | Dẫn nguồn xác nhận và mô tả vai trò của chỉ mục, dữ liệu gốc và B1 |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Lịch sử quyết định]] | Đóng PQ-56 với nguồn CL-02 |
| [[AGENTS#6.3. Hàng đợi tới hạn M1 (cập nhật 2026-11-25)\|Hàng đợi M1]] | D17 trích CL-02 trong report và chuẩn bị giải thích lựa chọn ở phần vấn đáp |

## 🔗 Liên kết kiến thức

- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9.4. Chuẩn bị vấn đáp|D05 §9.4 - Chuẩn bị vấn đáp]]
