---
id: PLAN-M2-08
tags: [moc, planning, milestone-2, sprint, sprint-5, backlog, pps]
aliases: [PLAN-M2-08, Sprint 5 Task Breakdown, Breakdown Sprint 5]
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🧱 PLAN-M2-08 - Sprint 5 Task Breakdown (Mục lục)

> [!abstract] Phạm vi
> Sprint 3, 4 chỉ kịp infra và PMS. Sprint 5 (23/12 → 29/12) làm US W1 để luồng chính chạy trên `main`. Giao việc theo bảng ngay dưới.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 👥 Giao việc theo Epic

Mỗi PIC làm **trọn một Epic**: frontend, backend, infra (topic, biến môi trường, seed của service mình).

| Epic                                              | Giờ         | PIC             |
| ------------------------------------------------- | ----------- | --------------- |
| M2-01 Gateway                                     | 9.5 h       | Luong Chi Bach  |
| M2-02 Account                                     | 24 h        | Luong Chi Bach  |
| M2-03 i18n                                        | 2 h         | Luong Chi Bach  |
| M2-04 PMS Integration                             | 4.5 h       | Tran Dinh Hai * |
| M2-05 Catalogue                                   | 22.5 h      | Tran Nhat Minh  |
| M2-06 Search                                      | 13.5 h      | Tran Nhat Minh  |
| M2-07 Booking                                     | 14 h        | Tran Dinh Hai * |
| M2-08 Rating                                      | 5.5 h       | Tran Dinh Hai   |
| M2-09 Event Notification                          | 5.5 h       | Tran Dinh Hai   |
| M2-10 Discovery                                   | 2 h         | Tran Dinh Hai   |
| M2-11 Web app nền                                 | 8 h         | Luong Chi Bach  |
| Việc chung (onboarding, lịch, monitor, script DB) | 5.5 h       | Luong Chi Bach  |
| **Tổng**                                          | **116.5 h** |                 |

\* Đổi so với PLAN-M2-02 (đã assign trên GitHub 2026-12-19 theo yêu cầu Luong Chi Bach; Epic và user story con cùng PIC; M2-12, M2-13 giao Bach điều phối, M2-14 báo cáo để chung cả team): M2-07 Booking từ Minh sang Hai để cân tải; M2-04 PMS về một PIC. M2-11 Web app nền đã làm 2026-12-19 ([pps-provider-client#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/5), đã merge, deploy 2026-12-19); M2-03 i18n đã có sẵn trên `main`. Tải: Bach 49 h (đã xong 10 h: M2-11 8 h, M2-03 2 h; còn 39 h), Minh 36 h, Hai 31.5 h.

Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/01-m2-01-gateway|M2-01]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/02-m2-02-account|M2-02]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/03-m2-03-i18n|M2-03]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/04-m2-04-pms-integration|M2-04]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/05-m2-05-catalogue|M2-05]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/06-m2-06-search|M2-06]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/07-m2-07-booking|M2-07]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/08-m2-08-rating|M2-08]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/09-m2-09-event-notification|M2-09]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/10-m2-10-discovery|M2-10]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/11-m2-11-web-app|M2-11]]

Plan từng Epic (PIC ghi note vào đây): [[sandbox/planning/plan-milestone-2/plan-m2-09-epic-m2-01-gateway/00-index|M2-01]] · [[sandbox/planning/plan-milestone-2/plan-m2-10-epic-m2-02-account/00-index|M2-02]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-epic-m2-03-i18n/00-index|M2-03]] · [[sandbox/planning/plan-milestone-2/plan-m2-12-epic-m2-04-pms-integration/00-index|M2-04]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-epic-m2-05-catalogue/00-index|M2-05]] · [[sandbox/planning/plan-milestone-2/plan-m2-14-epic-m2-06-search/00-index|M2-06]] · [[sandbox/planning/plan-milestone-2/plan-m2-15-epic-m2-07-booking/00-index|M2-07]] · [[sandbox/planning/plan-milestone-2/plan-m2-16-epic-m2-08-rating/00-index|M2-08]] · [[sandbox/planning/plan-milestone-2/plan-m2-17-epic-m2-09-event-notification/00-index|M2-09]] · [[sandbox/planning/plan-milestone-2/plan-m2-18-epic-m2-10-discovery/00-index|M2-10]] · [[sandbox/planning/plan-milestone-2/plan-m2-19-epic-m2-11-web-app/00-index|M2-11]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/01-overview\|Overview]] | Sprint 3, 4 thực tế, sprint goal, phạm vi vào và ra, rủi ro, việc đồng bộ PLAN-M2-03, -04 |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/00-index\|📁 Epic Breakdown]] | 13 note Epic M2-0X: việc, phụ thuộc, xong khi |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-github-backlog\|GitHub Backlog]] | Chỉ để tạo issue trên board cho giảng viên |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies\|Dependencies]] | Bảng phụ thuộc từng task, sơ đồ, đường găng, phụ thuộc ngoài (CP, contract) |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done\|Definition of Done]] | DoD chung (code BE, FE, infra), DoD riêng 40 task, DoD sprint |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-pending-questions/00-index\|📁 Pending Questions]] | Câu hỏi mở, mã từ PQ-901 |

```mermaid
flowchart LR
    M3["PLAN-M2-03<br/>lịch squad"] -->|"đồng bộ trước"| M4["PLAN-M2-04<br/>sprint allocation"]
    M4 --> O["01 Overview"]
    O --> E["02 Epic Breakdown<br/>giao việc"]
    E --> B["03 GitHub Backlog<br/>issue S5-NN"]
    E --> D["04 Dependencies"]
    E --> DoD["05 DoD"]
    O --> Q["06 Pending Questions"]
    style M3 fill:#1F618D,stroke:#154360,color:#ffffff
    style M4 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style E fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style Q fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style B fill:#f4ecf7,stroke:#8e44ad,color:#1a1a1a
```

## 📊 Trạng thái

⚪ Draft. Chưa tạo issue trên board. Thứ tự làm: chốt PQ-901 → PQ-904 → sửa PLAN-M2-03, PLAN-M2-04 (task S5-03) → tạo issue `[S5-NN]` → Sprint Planning điền assignee.

## 🧭 Design Source
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]] (nguồn chuẩn, AGENTS §3k)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Data Model]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Storage]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/01-backend-container-walkthrough|D08 Backend Container]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Frontend]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Booking]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11 PMS Integration]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Catalogue]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]]

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/00-index|PLAN-M2-03 Squad Milestone Planning]] (thượng nguồn lịch, AGENTS §3j)
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/00-index|PLAN-M2-04 Sprint Task Breakdown]] (Sprint 3 backlog, Sprint Allocation)
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (US, wave, acceptance criteria)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|PLAN-M2-07 Technical Debt]] (TD-07, TD-08)
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|HO-M2-07 Dev Onboarding]] (dùng ở Sprint Planning)
