---
tags: [forum-qna, search, pms, room, interpretation, pps]
aliases: [Discussion 05 Interpretation]
---
# 🧭 Discussion 05 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên ba điểm dưới đây là **requirement** (AGENTS §3e). Cả ba **khớp với thiết kế hiện tại**: Search trả provider rồi mới trả phòng của một provider, PMS đang được thiết kế như phần bắt buộc của Ultimo, và listing là một loại phòng có `quantity`. Không phải sửa design; chỉ thêm trích dẫn `Forum D05` vào rationale liên quan.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-05/00-index|🏠 Discussion 05]] · ← Prev [[assignment-requirements/forum-qna/discussion-05/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| Q1 | Kết quả search | PP trả cho CP **danh sách provider** khớp tiêu chí (kèm rating, khoảng giá), kể cả khi tiêu chí là của phòng. Danh sách phòng trống chỉ trả khi CP hỏi phòng của **một provider** đã chọn. Cách hiển thị do CP quyết định | *"provide the CP team the list of accommodation providers and their rooms. How those data are rendered? It is the CP's decision"*; *"they list the providers first with the rating and price range"* | PP-SEARCH-S01, S02, S03, M01 |
| Q2 | PMS | **Bắt buộc ở Ultimo**, không phải bonus. Nhóm thiết kế theo Ultimo (§3b) nên PMS là phần phải làm và phải làm chắc | *"PMS is a mandatory features for Ultimo"*; *"a solid PMS, we will see"* | PP-PMS-S01, S02, U-level PMS |
| Q3 | "quantity" | Một listing là **một loại phòng**; `quantity` là số phòng của loại đó (ví dụ 10 phòng "Princess Single Bed Room"). Phòng trống theo ngày = `quantity` trừ số đã giữ/đã xác nhận | *"the number of rooms available for a room type"* | PP-ROOM-S02, PP-SEARCH-S03 |

## 2. Tác động

| Tài liệu / việc | Hành động |
|---|---|
| D01 [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline\|Requirement baseline]] | Không đổi: PP-SEARCH-S02 trả provider, S03 trả listing phòng trống của một provider. Có thể ghi thêm căn cứ `Forum D05` |
| D04 ERD Catalogue, Search; [[technical-documents/external-systems/01-pp-kafka-message-catalog\|Kafka message catalog]] | Không đổi: listing đã có `quantity`, tồn kho theo đêm dùng `heldQuantity`/`confirmedQuantity` |
| D11 PMS Integration, report M1 | Không đổi phạm vi; khi viết report nêu rõ PMS là phần bắt buộc của Ultimo, trích `Forum D05` |
| API contract với CP | Không đổi: CP tự quyết hiển thị; nếu CP đang hiểu search trả phòng trực tiếp thì báo CP thread này |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Discussion 02 Interpretation]] — PMS phải kết nối giữa 4 team
