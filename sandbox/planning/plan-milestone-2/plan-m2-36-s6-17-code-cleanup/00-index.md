---
id: PLAN-M2-36
tags: [moc, planning, milestone-2, sprint-6, backend, refactor, pps]
aliases: [PLAN-M2-36, S6-17 Dọn code]
status: Done
created: 2026-12-28
updated: 2026-12-29
---
# 🧹 PLAN-M2-36 - S6-17 Dọn code cho thống nhất (Mục lục)

> [!abstract] Phạm vi
> Chia lại thư mục trong 5 service backend theo một kiểu chung: `domain` theo loại, record vào ra nằm ở `dto`, `controller` chỉ còn controller. **Chỉ chuyển chỗ code, không đổi logic.**

**PIC:** Luong Chi Bach (nhận từ Tran Dinh Hai 28/12) · **Hạn:** 29/12 23:59 (hạn cũ 28/12 12:00 đã trễ) · **Reviewer:** Tran Dinh Hai hoặc Tran Nhat Minh · **Issue:** [#310](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/310)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|PLAN-M2-21]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/01-scope-and-rules\|Phạm vi và quy tắc]] | Mỗi thư mục chứa gì, sửa ở đâu, xong khi nào |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/02-pending-questions/00-index\|📁 Pending Questions]] | 0 câu mở, 1 câu đã chốt |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/00-index\|📁 Rollout]] | Merge và deploy từng service, kiểm, quay lại |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture\|Module architecture]] | Cấu trúc thư mục đợt 2 cho 5 service, init cho PMS Integration; đối chiếu D10, D11, D20 |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/05-module-architecture-flow.excalidraw\|Sơ đồ module architecture]] | Sơ đồ Excalidraw nhúng trong note 04 |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/06-technical-debt\|Nợ còn lại]] | Còn TD-3601; TD-3602 → 3604 đã trả |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index\|📁 PR Review]] | 11 PR của hai đợt, bảng comment, phương án |

```mermaid
flowchart TB
    A["01 Phạm vi và quy tắc"] --> B["07 PR Review<br/>11 PR"] --> C["03 Rollout<br/>merge từng PR"] --> D["Đóng issue 310"]
    B -. "hỏi đáp" .-> Q["HO-M2-36"]
    style B fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style D fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 🧭 Design Source

Theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]. Dựa vào [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]]. Tầng L1, component, API, database và tin Kafka giữ nguyên nên không đổi design.

## 📊 Trạng thái

🟢 **Xong ngày 29/12.** Đã merge 11 PR của hai đợt và 5 PR trả nợ; các bản mới chạy ở Máy 1 và Máy 2, health check đạt, log không có `ERROR`. Các PR được merge khi chưa có ai approve trên GitHub. Chưa mở thử từng màn trên web, xem [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/01-merge-and-deploy|kết quả deploy]]. Trạng thái review: [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-36-s6-17-code-cleanup/00-index|HO-M2-36]] (log hỏi đáp khi review)
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index|PLAN-M2-29 PayPal Sandbox]] (Booking#7 đứng trên nhánh refactor này)
