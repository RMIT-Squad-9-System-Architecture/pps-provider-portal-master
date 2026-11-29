---
tags: [forum-qna, pms, payment, escrow, interpretation, pps]
aliases: [Discussion 03 Interpretation]
---
# 🧭 Discussion 03 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS §3e). Cả hai quyết định nhóm chốt ngày 2026-11-25 (theo cách hiểu thống nhất với team CP) khớp với câu trả lời: quyền liên nền tảng theo **gói PMS của provider**, và nhóm làm escrow nên **không làm thêm luồng thanh toán Medium** cho các booking dùng escrow. Thiết kế không đổi. Ở Milestone 1 escrow là phần tùy chọn (bonus).

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-03/00-index|🏠 Discussion 03]] · ← Prev [[assignment-requirements/forum-qna/discussion-03/02-answer|Answer]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| Q1 | "premium membership" | Là **gói PMS 200 USD/năm của provider** (`pms_subscription`). Premium 100 USD của khách không ảnh hưởng quyền truy cập phòng trên PMS. Gói của provider hết hạn thì mọi nền tảng tham gia PMS không còn truy cập được phòng của provider đó | *"It is different from the 100 USD subscription of a Customer."* · *"only when an accommodation provider's subscription ends, their rooms are no longer accessible to all platforms joining the PMS."* | PP-PMS-S01, PP-PMS-S02 |
| Q2 | Escrow và luồng Medium | Ở Milestone 2, escrow thay luồng thanh toán Medium. Ở Milestone 1, escrow là tùy chọn. Nhóm làm escrow nên giữ quyết định: mọi booking có trả tiền dùng escrow (trừ `PARTNER_COLLECTED`, PQ-13), không làm thêm thanh toán trực tiếp và payout riêng. Escrow vẫn là bonus ([[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]]) | *"Escrow payment indeed replaces the Medium payment in Milestone 2. For Milestone 1, escrow remains an optional payment scheme."* · PP SRS v1.2 §2.6.3: *"When selected, escrow replaces the Medium direct-payment and separate return-payout workflow for the affected bookings."* | PP-MONEY-M01, PP-MONEY-M02, PP-MONEY-U01 |

## 2. Hai điểm câu trả lời không nói tới

| Điểm | Giới hạn |
|---|---|
| Booking đã tạo trước khi gói PMS hết hạn (PM11) | Giảng viên nói phòng không còn truy cập được khi gói hết hạn, nên **chặn booking mới đã được xác nhận**. Việc booking đã tạo trước đó vẫn đi tiếp tới khi xong **vẫn là cách nhóm hiểu** |
| Nếu nhóm bỏ escrow | Câu *"When selected"* chỉ thay luồng Medium khi chọn escrow. Bỏ escrow thì phải thiết kế PP-MONEY-M01, PP-MONEY-M02, và việc bỏ bonus là hạ cấp, phải hỏi người dùng (AGENTS §3b.5) |

## 3. Bản yêu cầu sửa đổi

Giảng viên nhắc bản yêu cầu đã sửa: *"I make the changes to the amended requirements and uploaded on Milestone 1."* Ngày 2026-11-29 đã đọc phần liên quan của PP SRS v1.2 (bản trong `pms-master`, PR #4): trang Amendment ghi escrow, thông báo sự kiện favorite và full-text search là bonus ở Milestone 1; §2.6.3 và PP-MONEY-U01 như trích ở §1. **Repo này còn giữ PP SRS v1.0**; việc thay PDF và rà các thay đổi khác chưa làm.

## 4. Tác động

| Tài liệu (owner) | Tác động | Trạng thái |
|---|---|---|
| Design D04, D06, D10, D11, API contract | Không đổi: đã thiết kế theo đúng cách hiểu này | - |
| Sổ PQ, dependency matrix, status-tracking, AGENTS §3e.5 | PQ-01, PQ-03 ghi thêm xác nhận của giảng viên | 🔁 Đã áp dụng 2026-11-29 |
| D18 walkthrough, contract draft, Rationale tích hợp 04, HO-M1-12 (Tran Dinh Hai) | Điểm chờ giảng viên ở PM11 thu hẹp còn booking đã tạo trước khi hết hạn | 🔁 Đã áp dụng 2026-11-29 |
| D01 anomalies A04, A09; D11 walkthrough; report M1 (Luong Chi Bach, Tran Nhat Minh) | Còn ghi giảng viên chưa trả lời | Đề nghị ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/01-d18-pms-shared-design-handoff#7. Đề nghị cập nhật sau Forum D03 (2026-11-29)\|HO-M1-12 §7]] |
| CP | CP còn ghi O1, O2 "chờ thầy trả lời" | Báo CP |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment 2026-11-24]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/01-escrow-vs-direct-payment|Term - Escrow vs Direct Payment]]
