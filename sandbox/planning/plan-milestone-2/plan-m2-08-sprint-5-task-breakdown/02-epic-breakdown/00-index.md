---
id: PLAN-M2-08
tags: [moc, planning, milestone-2, sprint-5, epic, pps]
aliases: [Sprint 5 Epic Breakdown, PLAN-M2-08 Epic Breakdown]
---
# 🧩 Sprint 5 - Breakdown theo Epic (Mục lục)

> [!abstract] Phạm vi
> 11 Epic, mỗi Epic một PIC làm trọn frontend, backend, infra. Mỗi note Epic: việc, phụ thuộc, xong khi.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]]

## 📚 Giao việc

| Epic                                              | Giờ    | PIC              |
| ------------------------------------------------- | ------ | ---------------- |
| M2-01 Gateway                                     | 9.5 h  | Luong Chi Bach   |
| M2-02 Account                                     | 24 h   | Luong Chi Bach   |
| M2-03 i18n                                        | 2 h    | Luong Chi Bach   |
| M2-04 PMS Integration                             | 4.5 h  | Tran Dinh Hai *  |
| M2-05 Catalogue                                   | 22.5 h | Tran Nhat Minh   |
| M2-06 Search                                      | 13.5 h | Tran Nhat Minh   |
| M2-07 Booking                                     | 14 h   | Tran Dinh Hai *  |
| M2-08 Rating                                      | 5.5 h  | Tran Dinh Hai    |
| M2-09 Event Notification                          | 5.5 h  | Tran Dinh Hai    |
| M2-10 Discovery                                   | 2 h    | Tran Dinh Hai    |
| M2-11 Web app nền                                 | 8 h    | Luong Chi Bach   |
| Việc chung (onboarding, lịch, monitor, script DB) | 5.5 h  | Luong Chi Bach   |
| **Tổng**                                          | **116.5 h** |                  |

\* Đổi so với PLAN-M2-02 (đã assign trên GitHub 2026-12-19 theo yêu cầu Luong Chi Bach; Epic và user story con cùng PIC; M2-12, M2-13 giao Bach điều phối, M2-14 báo cáo để chung cả team): M2-07 Booking từ Minh sang Hai để cân tải; M2-04 PMS về một PIC. M2-11 Web app nền đã làm 2026-12-19 ([pps-provider-client#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/5), đã merge, deploy 2026-12-19); M2-03 i18n đã có sẵn trên `main`. Tải: Bach 49 h (đã xong 10 h: M2-11 8 h, M2-03 2 h; còn 39 h), Minh 36 h, Hai 31.5 h.

Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/01-m2-01-gateway|M2-01]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/02-m2-02-account|M2-02]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/03-m2-03-i18n|M2-03]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/04-m2-04-pms-integration|M2-04]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/05-m2-05-catalogue|M2-05]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/06-m2-06-search|M2-06]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/07-m2-07-booking|M2-07]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/08-m2-08-rating|M2-08]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/09-m2-09-event-notification|M2-09]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/10-m2-10-discovery|M2-10]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-epic-breakdown/11-m2-11-web-app|M2-11]]

## 🔗 Phụ thuộc giữa các Epic

```mermaid
flowchart TB
    E10["M2-10 Discovery"]
    E01["M2-01 Gateway"]
    E11["M2-11 Web app nền"]
    E02["M2-02 Account"]
    E03["M2-03 i18n"]
    E05["M2-05 Catalogue"]
    E07["M2-07 Booking"]
    E08["M2-08 Rating"]
    E06["M2-06 Search"]
    E04["M2-04 PMS"]
    E09["M2-09 Event"]
    E10 --> E01 --> E11
    E11 --> E02
    E11 --> E03
    E11 --> E05
    E11 --> E07
    E05 --> E07 --> E06
    E02 --> E06
    E08 --> E06
    E02 --> E04
    E05 --> E04
    E06 --> E09
    style E11 fill:#1F618D,stroke:#154360,color:#ffffff
    style E10 fill:#1F618D,stroke:#154360,color:#ffffff
    style E06 fill:#922B21,stroke:#641E16,color:#ffffff
```

Xanh đậm: Epic nền, nhiều Epic chờ. Đỏ: Epic chờ nhiều nhất.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies|04 Dependencies]] (từng task)
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|05 DoD]]
