---
id: HO-M1-01
tags: [handoff, milestone-1, api-contract, pps]
aliases: [Handoff API Contract PP Side]
---
# 🤝 Handoff — API Contract phía PP

> [!abstract] Tóm tắt
> Phần PP của API contract (v0.2.0) đã **commit, merge và nộp**: PR #1 merge lúc 13:07 ngày 2026-11-20 (giờ VN), trước hạn TW-S06. Việc còn lại là bổ sung bằng chứng review (TW-M02), task trên board và các mục mở chuyển sang thiết kế C4. Ngày 2026-11-24 có thêm **draft 0.2.1** (CP nối PMS trực tiếp theo Forum D02; cache city trong bộ nhớ) đang nằm ở working tree, chờ mở PR và CP review.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|Folder Handoff]] · [[sandbox/handoffs/handoffs-milestone-1/00-index|Milestone 1 Handoffs]] · [[sandbox/status-tracking|Status Tracking]] · [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|Rationale]]

## Đã làm

| File trong `8knights-squad-room-scanner-api-contract` | Nội dung |
|---|---|
| `pp-provided/01-search-catalogue.md` | PP-API-01 đến PP-API-05 |
| `pp-provided/02-booking-payment.md` | PP-API-06 đến PP-API-11, vòng đời booking, redundancy, escrow |
| `pp-provided/03-event-suggestions.md` | PP-API-12 cho cả ba level |
| `pp-provided/04-cross-ecosystem-pms.md` | PP-API-13 (đề xuất Ultimo); draft 0.2.1 viết lại theo Forum D02 |
| `pp-expected/01` đến `03` | EXP-CP-01 đến EXP-CP-06 |
| `03-quality-attributes.md` | 6 thuộc tính × 2 ưu điểm + 2 hạn chế, rate limit |
| `04-pp-review-of-cp-draft.md` | Các mục review R-01 đến R-12 và checklist đạt điểm tối đa |
| `README.md`, `01-shared-types.md`, `02-kafka-topics.md` | Bảng matching, ma trận requirement, type và topic do PP đề xuất |

## Việc tiếp theo

| # | Việc | Owner |
|---|---|---|
| 1 | ✅ Đã xong: branch, commit, PR #1 (merge bởi `ddl0620`) và PR #2 (index) | Team PP |
| 2 | Ghi lại review của CP và cách xử lý R-01 đến R-12 (TW-M02); hiện PR chưa có review/comment chính thức | CP reviewer + PP owner |
| 3 | Tạo task "API contract" ở cột Documentation trên GitHub Project Board với assignee, deadline, estimate, DoD | Team PP |
| 4 | Chốt danh sách city và payment gateway với CP. Đề xuất city VN + TH (12 `cityCode`): [[design-rationales/geography-design-rationales/01-country-selection-rationale\|Country Selection Rationale]] · [[design-rationales/geography-design-rationales/03-administrative-division-model#3. Danh sách city đề xuất\|danh sách city]] | Cả squad |
| 5 | Vẽ C4 container diagram khớp các kết nối/protocol/topic của contract | Team PP |
| 6 | Cập nhật `README.md` của repo contract: dòng Version vẫn ghi "draft, awaiting CP review"; checklist trong `04-pp-review-of-cp-draft.md` (mục 7, 8) vẫn ghi Open | Team PP |
| 7 | Mở branch + PR cho draft 0.2.1 (4 file: `pp-provided/04-cross-ecosystem-pms.md`, `pp-provided/01-search-catalogue.md`, `README.md`, `01-shared-types.md`), nhờ CP review và ghi lại feedback (TW-M02). Lý do thay đổi: [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale\|Rationale D12, D13]] · [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale\|Rationale D02/D03]] | Team PP + CP reviewer (2026-11-25: 0.2.1 đã ở `main` và trong PR #3; việc còn lại là review PR #3, PQ-09) |
| 8 | Gửi CP [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|PMS Shared Design Rationale]] (PQ-42); nếu CP đồng ý PM8 thì sửa dòng "CP calculates, PP relays" qua PR #3 | Tran Dinh Hai |

## 🔗 Liên kết kiến thức
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
- [[assignment-requirements/milestone-1/01-milestone-1-overview|Milestone 1 Overview and Rubric]]
