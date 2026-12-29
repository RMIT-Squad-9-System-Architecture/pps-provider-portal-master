---
id: PLAN-M2-40
tags: [moc, planning, milestone-2, sprint-6, technical-debt, pps]
aliases: [PLAN-M2-40, TD-2905 Sửa hình còn tên PARTNER_COLLECTED]
status: Draft
created: 2026-12-29
updated: 2026-12-29
---
# 🧾 PLAN-M2-40 - TD-2905 Sửa hình còn tên PARTNER_COLLECTED (Mục lục)

> [!abstract] Phạm vi
> Sửa ba hình còn dùng tên cũ `PARTNER_COLLECTED`. Tên đúng là `OWNER_COLLECTED`: Provider Portal chủ phòng tự thu tiền.

**PIC:** Tran Nhat Minh, nhận từ Luong Chi Bach ngày 29/12 · **Hạn:** 05/01 23:59, 2 h · **Reviewer:** Luong Chi Bach · **Issue:** [#342](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/342)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|Nợ còn lại của PLAN-M2-29]]

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]], sửa hình trong D04 và D18.

## 📊 Trạng thái

⬜ Chưa làm. Chỉ sửa tài liệu, không deploy nên không cần rollout.

| Hình | Phải sửa |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw\|ERD tổng]] | Đổi tên giá trị; hình chưa có bảng `owner_payment` |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw\|ERD của Booking]] | Như trên |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/04-partner-booking-view.excalidraw\|Hình booking đối tác]] | Sửa cả luồng: hình đang vẽ Squad 10 thu tiền và Booking không gọi PayPal |

Bản đã nộp ở Milestone 1 trong `submissions/` giữ nguyên.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29 PayPal Sandbox]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|Nợ còn lại của PLAN-M2-29]]
