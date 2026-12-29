---
id: PLAN-M2-36
tags: [planning, milestone-2, sprint-6, deployment, pps]
status: Done
created: 2026-12-28
updated: 2026-12-29
---
# 🚢 S6-17 - Merge và deploy

> [!abstract] TL;DR
> Merge vào `main` là tự deploy. Ngày 28/12 và 29/12 đã merge và deploy hết; bản đang chạy ghi ở mục Kết quả.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/03-rollout/02-verify-on-main|Kiểm trên main]]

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

Xem trên hai máy lúc 02:28 ngày 29/12. Cột Log: không có dòng `ERROR` từ lúc khởi động.

| Service | PR đã merge | Bản đang chạy | Máy | Deploy | Log | Mở thử màn |
|---|---|---|---|---|---|---|
| Event Notification | #7, #8, #9 | `sha-2a61cb6` | Máy 2 | ✅ | ✅ | Không có màn |
| Rating | #8, #9 | `sha-0b871ed` | Máy 1 | ✅ | ✅ | ⬜ |
| Search | #7, #8, #9 | `sha-1da11d6` | Máy 1, Máy 2 | ✅ | ✅ | ⬜ Gửi thử tin Kafka |
| Catalogue | #7, #8 | `sha-c0cb74f` | Máy 1 | ✅ | ✅ | ⬜ |
| Booking | #8, #7, #9, #10, #11 | `sha-a8f4039` | Máy 1, Máy 2 | ✅ | ✅ | ⬜ |
| PMS Integration | #6, #7, #8 | `sha-7718741` | Máy 2 | ✅ | ✅ | Chưa có màn |
| Account | #7 | `sha-7985948` | Máy 1, Máy 2 | ✅ | ✅ | ⬜ |

> [!warning] Test Booking đỏ từ 0h đến 7h sáng
> Build `71994f0` đỏ vì test `onlyAConfirmedStayThatHasStartedMayBeReviewed` lấy ngày hôm nay theo UTC, còn Booking tính theo giờ khách sạn. Đã sửa test ở [Booking#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/11). Code chạy thật không sai.

> [!tip] CI đỏ ở `OutboxRelayKafkaTests`
> Test `twoSendersWithTheSameIdTakeTurns` của Booking lỗi một lần ngày 28/12 rồi xanh khi chạy lại cùng code. Gặp đúng lỗi này thì chạy lại job; bản mới chưa được deploy cho tới khi CI xanh.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/01-pr-list-and-merge-order|Danh sách PR và thứ tự merge]]
