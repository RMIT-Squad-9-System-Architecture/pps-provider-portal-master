---
tags: [forum-qna, pms, payment, escrow, interpretation, pps]
aliases: [Discussion 03 Interpretation]
---
# 🧭 Discussion 03 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> **Giảng viên chưa trả lời**; đây là quyết định của nhóm, không phải requirement từ forum. Người dùng chốt ngày 2026-11-25 theo cách hiểu đã thống nhất với team CP: quyền liên nền tảng theo **gói PMS của provider**, và khi làm escrow thì **chỉ làm escrow**. PQ-01, PQ-03 đóng; thiết kế không đổi. Giảng viên trả lời khác thì mở lại.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-03/00-index|🏠 Discussion 03]] · ← Prev [[assignment-requirements/forum-qna/discussion-03/01-questions|Questions]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ | Requirement |
|---|---|---|---|---|
| Q1 | "premium membership" | Là **gói PMS 200 USD/năm của provider** (`pms_subscription`), không phụ thuộc Premium của khách. Gói hết hạn thì PP ngừng chia sẻ phòng qua PMS | PP SRS 2.9 *"distinct from customer Premium membership"*; CP hiểu giống (CP `01-m1-requirements-review`: "gói PMS của provider"); người dùng chốt 2026-11-25 | PP-PMS-S01, PP-PMS-S02 |
| Q2 | Escrow và luồng Medium | Mọi booking có trả tiền dùng escrow (trừ booking `PARTNER_COLLECTED` của squad đối tác, PQ-13); **không** làm thêm thanh toán trực tiếp và payout riêng. Escrow là bonus theo [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]], nhóm vẫn làm | PP-MONEY-U01 *"replaces Medium direct payments..."*; Common Requirements *"demonstrate the replacement rather than both versions"*; CP K47, CP C9; người dùng chốt 2026-11-25 | PP-MONEY-M01, PP-MONEY-M02, PP-MONEY-U01 |

## 2. Tác động

| Tài liệu / việc | Hành động |
|---|---|
| Design D04, D06, D10, D11, API contract | Không đổi: đã thiết kế theo đúng cách hiểu này |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Pending Questions]] | PQ-01, PQ-03 chuyển sang Đã chốt |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling\|D01 Anomalies]] | A04, A09 đổi sang đã chốt |
| CP | CP còn ghi O1, O2 "chờ thầy trả lời"; báo CP là PP đã đóng hai câu này |

## 3. Nếu giảng viên trả lời khác

| Câu | Trả lời khác | Phải sửa |
|---|---|---|
| Q1 | Là Premium của khách | D01 note 01 → 03; luồng PMS lấy membership từ CP; báo CP và squad đối tác sửa PMS contract |
| Q2 | Phải có cả luồng Medium | M01, M02 về ✅ trong D01; data model, D10 và contract thêm nhánh `DIRECT`; cùng CP thêm lại (CP K47) |

Khi có trả lời: tạo `02-answer.md` nguyên văn, cập nhật note này và [[assignment-requirements/forum-qna/00-index|bảng Forum Q&A]]; nếu khác cách hiểu thì mở lại PQ tương ứng (AGENTS §3e.4).

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment 2026-11-24]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/01-escrow-vs-direct-payment|Term - Escrow vs Direct Payment]]
