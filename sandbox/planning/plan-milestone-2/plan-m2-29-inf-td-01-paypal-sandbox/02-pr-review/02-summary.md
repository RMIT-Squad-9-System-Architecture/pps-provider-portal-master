---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-27
updated: 2026-12-28
---
# 📋 INF-TD-01 - Tóm tắt review

> [!abstract] TL;DR
> deploy#30 **merge được**. Booking#7: **cả 5 comment đã sửa và kiểm lại đạt** ở `d0fb779` (28/12), CI xanh, **chờ Luong Chi Bach bấm approve**. Trên GitHub 5 comment vẫn đang mở. RC-06 (nháp, chưa đăng) đã sửa ở Booking#10. Có thêm 3 PR mới chưa ai review. Giải thích từng chỗ sửa: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-04-refund-code-walkthrough|QA-04 tới QA-09]]. Đối chiếu với requirements và PMS: [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/05-spec-check|Đối chiếu spec]]. **Bảng dưới đây là nơi duy nhất ghi trạng thái review.**

> [!warning] Chỉ reviewer viết ở folder này
> PIC (Luong Chi Bach) sửa code và trả lời comment **trên PR**, không viết vào đây (AGENTS §3m).

> [!warning] Ai cập nhật
> Claude cập nhật ngày 28/12 theo yêu cầu của Luong Chi Bach. Luong Chi Bach quyết định tự review và tự approve Booking#7; Claude kiểm giúp. PR do Tran Dinh Hai mở, nhưng commit sửa `d0fb779` là của Luong Chi Bach, nên phần này chưa có người thứ hai đọc.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/01-pr-list-and-merge-order|Danh sách PR]]

Trạng thái: ⚪ Chưa review · 🟡 Đang review · 🔴 Yêu cầu sửa · 🟢 Approved · 🔵 Đã merge.

| # | PR | Task | Trọng tâm | 🔴 | 🟡 | ⚪ | Đạt | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| 1 | [pps-deploy#30](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/30) | INF-TD-01 | K4 không lộ key, K10 thiếu key không hỏng deploy | 0 | 0 | 0 | 0/0 | 🟡 Đọc xong, chờ Bách approve |
| 2 | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) | INF-TD-01, một phần S6-10 | K3 không hoàn tiền hai lần, K7 PayPal lỗi | 1 | 2 | 3 | 5/6, RC-06 sửa ở Booking#10 | 🟡 Kiểm lại đạt, chờ Bách approve |
| 3 | [pps-booking-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10) | INF-TD-01 (L2) | K3 không mất tiền, không trả hai lần; K1 đúng contract PMS phần 4 | - | - | - | - | ⚪ Chưa review |
| 4 | [pps-pms-integration-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/7) | INF-TD-01 (L4) | K7 PayPal lỗi | - | - | - | - | ⚪ Chưa review |
| 5 | [pps-deploy#31](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/31) | INF-TD-01 | K4 không lộ key | - | - | - | - | ⚪ Chưa review |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA (HO-M2-29)]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
