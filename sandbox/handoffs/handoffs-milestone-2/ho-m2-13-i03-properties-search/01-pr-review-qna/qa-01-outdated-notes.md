---
id: HO-M2-13
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I03
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-01 - RC-02 của #304: năm chỗ nào trong note ghi khác thiết kế?

> [!abstract] TL;DR
> Đây là lỗi **tài liệu**, code đã đúng cả năm chỗ. Không chặn merge, nhưng người đọc sau dễ hiểu sai. Riêng chỗ "một nước lỗi" có thêm một việc: hai tài liệu M1 đang nói ngược nhau.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/01-qna-log|QnA Log]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-02-invalid-request-code|QA-02]]

**PR:** [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/03-pps-provider-portal-master-pr-304|RC-02]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-01-outdated-notes.excalidraw]]

## 2. Từng chỗ

| # | Note | Vì sao biết note sai |
|---|---|---|
| 1 | [I03 01-scope:36](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/blob/bd814a8/sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/01-scope-and-trace.md?plain=1#L36) | Catalogue#4 đã có I04 và gửi giảm giá trong sự kiện |
| 2 | [I05 01-flows:55](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/blob/bd814a8/sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/01-flows.md?plain=1#L55) | Note API của chính I05 (dòng 43) ghi khóa là `orderId`, theo D05 §5.3 và D06 §4.4 |
| 3 | [I05 04-security:33](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/blob/bd814a8/sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/04-security-and-edge.md?plain=1#L33) | Note API của I05 (dòng 23), D10, D12 đều ghi trả nước còn lại kèm `unavailableCountries` |
| 4 | [I06 01-flows:19](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/blob/bd814a8/sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/01-flows.md?plain=1#L19) | PQ-1603 đã chốt mở màn là hỏi CP |
| 5 | [I06 05-frontend:21](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/blob/bd814a8/sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/05-frontend.md?plain=1#L21) | PQ-1603 chốt Dashboard chỉ đọc bản đã lưu; web đang gọi `/ratings/me/saved` |

Ở chỗ 3, dòng đó gộp hai việc. Phần "hỏi quyền đánh giá" trả lỗi là đúng, chỉ phần "xem danh sách" cần sửa.

## 3. Hai tài liệu M1 nói ngược nhau

Khi database của một nước hỏng, màn danh sách booking nên làm gì?

| Tài liệu M1 | Ghi gì |
|---|---|
| D05 §4.2, D04 (note sharding), SDD 02 | Báo lỗi, không trả danh sách thiếu |
| D10, D12, C4 của Booking | Hiện nước còn lại, ghi rõ nước nào đang lỗi |

Nên theo dòng dưới: PQ-60 đã chốt API này cho đúng màn đó, có `unavailableCountries` (Tran Nhat Minh xác nhận 2026-11-26). Code Booking và web đang làm theo cách này.

> [!warning] Chưa làm
> D05, D04 và SDD 02 cần thêm ngoại lệ cho màn danh sách booking. Việc này nằm ngoài #304, chờ Luong Chi Bach quyết.

## 4. Cách sửa

Anh Hải sửa năm chỗ trong bảng ở mục 2. Không phải sửa code.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 Booking Components]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]]
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/02-pending-questions/02-closed-history|PQ đã chốt của I06]]
