---
id: PLAN-M2-21
tags: [moc, planning, milestone-2, sprint-6, testing, pps]
aliases: [Sprint 6 Testing Tasks, Testing Tasks]
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 🧪 Sprint 6 - Testing Tasks (Mục lục)

> [!abstract] TL;DR
> Mỗi màn một testing task, thử trên web thật. **Done khi lỗi đã sửa, merge, deploy và không còn defect**, không phải khi thử xong một lượt.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/08-gantt|Gantt]]

## 1. Danh sách

**Điều kiện chung (chốt 29/12):** trả hết nợ, gồm INF-TD-11, rồi mới bắt đầu T01 → T06, làm một đợt 06/01 → 07/01. INF-TD-03 và INF-TD-07 → 10 không tính vào điều kiện này.

| ID | Màn | PIC | Ngày | Bắt đầu khi | Ghi kết quả ở |
|---|---|---|---|---|---|
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t01-auth-profile\|T01]] | Auth & Profile | Luong Chi Bach | 06/01 | I01-TD xong, INF-TD-02 đã bật | [[sandbox/planning/plan-milestone-2/plan-m2-22-t01-test-auth-profile/00-index\|PLAN-M2-22]] |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t02-dashboard-notifications\|T02]] | Tổng quan & chuông | Luong Chi Bach | 06/01 | I02 xong; I07 đã có gói PMS | [[sandbox/planning/plan-milestone-2/plan-m2-23-t02-test-dashboard-notifications/00-index\|PLAN-M2-23]] |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t03-properties\|T03]] | Properties & Search | Luong Chi Bach | 06/01 | I03 và I03-TD xong | [[sandbox/planning/plan-milestone-2/plan-m2-24-t03-test-properties/00-index\|PLAN-M2-24]] |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t04-discounts\|T04]] | Discounts | Luong Chi Bach | 06/01 | I04-TD xong, web đã tắt mock | [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/00-index\|PLAN-M2-25]] |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t05-bookings\|T05]] | Bookings | Luong Chi Bach | 07/01 | I05 và I05-TD xong; INF-TD-01 xong | [[sandbox/planning/plan-milestone-2/plan-m2-26-t05-test-bookings/00-index\|PLAN-M2-26]] |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t06-ratings\|T06]] | Ratings & Event | Luong Chi Bach | 07/01 | I06 và I06-TD xong | [[sandbox/planning/plan-milestone-2/plan-m2-27-t06-test-ratings/00-index\|PLAN-M2-27]] |
| [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t07-pms\|T07]] | PMS | Tran Nhat Minh | 07/01 | I07, TD-2901, TD-2903, TD-2905 xong | [[sandbox/planning/plan-milestone-2/plan-m2-28-t07-test-pms/00-index\|PLAN-M2-28]] |

## 2. Setup chung

- [ ] `app-pp.roomscanner.me` đang chạy bản mới nhất, mọi service `healthy`
- [ ] Đăng nhập được `owner.vn`, `owner.th` (mật khẩu ở account pool)
- [ ] Mở sẵn Datadog để xem log khi có lỗi
- [ ] Báo kênh squad trước khi gửi tin Kafka hoặc tắt service, vì server dùng chung với CP
- [ ] Dữ liệu tạo ra khi thử đặt tên bắt đầu bằng `TEST`

## 3. Khi gặp lỗi

```mermaid
flowchart LR
    A["Thử"] --> B{"Đạt?"}
    B -- "có" --> D["Done"]
    B -- "không" --> C["Ghi issue"] --> E["PIC của màn sửa"] --> F["Bách merge, deploy"] --> A
    style D fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style C fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

Luong Chi Bach test và ghi lỗi của T01 → T06. Ai sửa: Tran Nhat Minh với T01, Luong Chi Bach với T02 → T06. T07: Tran Nhat Minh vừa test vừa sửa. Thử lại cả bước bị lỗi lẫn các bước liên quan. Giờ fix chưa tính trong giờ test.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|Definition of Done]] · [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|Screen Acceptance]]
