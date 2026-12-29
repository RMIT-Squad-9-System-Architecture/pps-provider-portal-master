---
id: PLAN-M2-29
tags: [moc, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [PLAN-M2-29, INF-TD-01 PayPal Sandbox]
status: Done
created: 2026-12-27
updated: 2026-12-29
---
# 🧾 PLAN-M2-29 - INF-TD-01 PayPal Sandbox (Mục lục)

> [!abstract] Phạm vi
> Booking hoàn tiền, thu tiền của khách squad khác, và PMS Integration thu phí gói qua PayPal Sandbox thật thay cho giả lập. Mô tả nợ: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]].

**PIC:** Luong Chi Bach (nhận từ Tran Dinh Hai 28/12) · **Hạn:** 29/12 23:59, 🟢 đã đóng · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#321](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/321)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/01-design\|Design]] | Hiện trạng, cách làm, rủi ro |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/00-index\|📁 PR Review]] | Review deploy#30, Booking#7; 3 PR sau merge khi chưa review (TD-2906) |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/00-index\|📁 Rollout]] | Secret cần có, deploy, kiểm, quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt\|Nợ còn lại]] | Nợ đã trả; 5 nợ đã tách sang PLAN-M2-37 → 41 |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/05-pending-questions/00-index\|📁 Pending Questions]] | 0 câu mở, 5 câu đã chốt |

## 📊 Trạng thái

🟢 **Đóng ngày 29/12** theo quyết định của Luong Chi Bach. 5 PR đã merge; Booking ở cả hai máy và PMS Integration chạy với PayPal Sandbox thật. Test tự động với Sandbox thật: Booking 6/6, PMS Integration 2/2.

> [!warning] Chưa có kết quả hoàn tiền thử trên server
> Bảng kết quả ở [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/05-guide-test-after-deploy|guide]] còn trống. Đợt test [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t05-bookings|T05]] có bước xem tiền hoàn trong PayPal Sandbox.

**Nợ còn lại đã tách thành việc riêng**, không làm trong plan này nữa:

| Nợ | Việc | Plan | Người làm | Issue |
|---|---|---|---|---|
| TD-2901 | Test PayPal trả lời quá 5 giây | [[sandbox/planning/plan-milestone-2/plan-m2-37-td-2901-paypal-timeout-test/00-index\|PLAN-M2-37]] | Tran Nhat Minh | [#339](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/339) |
| TD-2903 | Ghi nhận trả tay cho khách squad khác | [[sandbox/planning/plan-milestone-2/plan-m2-38-td-2903-manual-refund/00-index\|PLAN-M2-38]] | Tran Nhat Minh | [#340](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/340) |
| TD-2904 | Nhận webhook PayPal | [[sandbox/planning/plan-milestone-2/plan-m2-39-td-2904-paypal-webhook/00-index\|PLAN-M2-39]] | Tran Nhat Minh | [#341](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/341) |
| TD-2905 | Sửa hình còn tên `PARTNER_COLLECTED` | [[sandbox/planning/plan-milestone-2/plan-m2-40-td-2905-owner-collected-drawings/00-index\|PLAN-M2-40]] | Tran Nhat Minh | [#342](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/342) |
| TD-2906 | Người thứ hai đọc code thu tiền | [[sandbox/planning/plan-milestone-2/plan-m2-41-td-2906-second-review/00-index\|PLAN-M2-41]] | Tran Nhat Minh | [#343](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/343) |
