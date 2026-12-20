---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, dashboard, notification, pps]
aliases: [I02 Tổng quan & thông báo, Sprint 5 Dashboard]
domain: I02
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 📊 I02 Tổng quan & thông báo

> [!abstract] TL;DR
> Tổng quan và chuông chỉ gom dữ liệu của I03, I05, I06, I07, không cần service mới. Làm sau cùng.
> **2 task · 3.5 h · PIC Để sau (phi chức năng) · Reviewer Luong Chi Bach**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile|I01 Auth]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties|I03 Properties]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-12-i02-dashboard-notifications/00-index|PLAN-M2-12]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    P["I03 Phòng, số trống"] --> DB["📊 Tổng quan<br/>S5-26"]
    R["I06 Rating summary"] --> DB
    M["I07 Gói PMS"] --> DB
    B["I05 Booking chờ duyệt"] --> BELL["🔔 Chuông<br/>S5-27"]
    M --> BELL
    R --> BELL
    style DB fill:#1F618D,stroke:#154360,color:#ffffff
    style BELL fill:#1F618D,stroke:#154360,color:#ffffff
```

## 2. Việc

Mức: 🔴 bắt buộc cho nghiệm thu 29/12 · 🟡 được trễ sang Sprint 6.

| ID | Việc | US | Loại | Mức | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-26 | Tổng quan nối API: công suất, điểm, gói PMS | Epic M2-11 | Màn | 🔴 | 29/12 12:00 | 2 h |
| S5-27 | Chuông nối API: booking chờ, PMS sắp hết hạn, đánh giá mới | Epic M2-11 | Màn | 🔴 | 29/12 12:00 | 1.5 h |
| | **Tổng** | | | | | **3.5 h** |

## 3. Chi tiết task

### S5-26 Tổng quan

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | 3 ô (công suất %, điểm trung bình, ngày còn lại của gói PMS) và 2 biểu đồ (công suất theo chi nhánh, phân bố sao) |
| 🔧 Sửa | `usePropertyOverview`, `useRatingSummary`, `PmsKpi` dùng API thật |
| 🔍 Kiểm | Số khớp màn Properties, Ratings, PMS; `owner.global` thấy trạng thái trống |

### S5-27 Chuông

| Phần | Nội dung |
|---|---|
| 🖥️ Màn | Danh sách từ booking chờ duyệt, cảnh báo PMS, đánh giá mới |
| 📌 Quy tắc | Không lưu trạng thái đã đọc: dòng tự mất khi việc đã xử lý (PQ-1905, phương án c) |
| 🔍 Kiểm | Duyệt booking thì dòng của nó biến mất, số trên chấm giảm |

## 4. Xong khi

- [ ] Tổng quan, chuông chạy bằng dữ liệu thật, không còn gọi mock
- [ ] Mục 0, 0b ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[design-rationales/frontend-design-rationales/04-provider-dashboard-rationale|Rationale FE 04 Provider Dashboard]]
- [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/05-pending-questions/00-index|PLAN-M2-09 Pending Questions]] (PQ-1905)
