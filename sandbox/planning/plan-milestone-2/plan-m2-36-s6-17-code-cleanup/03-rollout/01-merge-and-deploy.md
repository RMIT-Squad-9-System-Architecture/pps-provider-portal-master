---
id: PLAN-M2-36
tags: [planning, milestone-2, sprint-6, deployment, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 🚢 S6-17 - Merge và deploy

> [!abstract] TL;DR
> Merge vào `main` là tự deploy. Làm lần lượt 5 service theo bảng dưới, kiểm xong một service mới sang service kế.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/02-verify-on-main|Kiểm trên main]]

> [!info] Có 11 PR, không chỉ 5
> Bảng dưới lập trước khi có 6 PR đợt 2. Thứ tự đề xuất mới ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/01-pr-list-and-merge-order|Danh sách PR và thứ tự merge]], chờ chốt.

## Mỗi service làm 4 bước

```mermaid
flowchart TB
    A["Approve và merge PR"] --> B["CI: test, build image"] --> C["pps-deploy: đưa lên máy"] --> D{"Kiểm trên main đạt?"}
    D -- "Đạt" --> E["Sang service kế"]
    D -- "Không" --> F["Rollback"]
    style E fill:#1E8449,stroke:#145A32,color:#ffffff
    style F fill:#922B21,stroke:#641E16,color:#ffffff
```

## Kết quả

| # | PR | Deploy ở | Merge | Deploy | Kiểm |
|---|---|---|---|---|---|
| 1 | [pps-event-notification-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/7) | Máy 2 | ⬜ | ⬜ | ⬜ |
| 2 | [pps-rating-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/8) | Máy 1 | ⬜ | ⬜ | ⬜ |
| 3 | [pps-search-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/7) | Máy 1 rồi Máy 2 | ⬜ | ⬜ | ⬜ |
| 4 | [pps-catalogue-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/7) | Máy 1 | ⬜ | ⬜ | ⬜ |
| 5 | [pps-booking-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/8) | Máy 1 rồi Máy 2 | ⬜ | ⬜ | ⬜ |

> [!tip] CI đỏ ở `OutboxRelayKafkaTests`
> Test `twoSendersWithTheSameIdTakeTurns` của Booking lỗi một lần ngày 28/12 rồi xanh khi chạy lại cùng code. Gặp đúng lỗi này thì chạy lại job; bản mới chưa được deploy cho tới khi CI xanh.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/01-pr-list-and-merge-order|Danh sách PR và thứ tự merge]]
