---
id: PLAN-M2-36
tags: [planning, milestone-2, sprint-6, backend, refactor, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-29
---
# 🧾 PLAN-M2-36 - S6-17 - Nợ còn lại

> [!abstract] TL;DR
> Còn **1 nợ**, TD-3601, giữ nguyên theo PQ-3601 và không làm sai chức năng. TD-3602, TD-3603, TD-3604 đã trả ngày 29/12. Mã TD-36NN.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/00-index|PLAN-M2-36]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]]

| Mã | Nợ | Rủi ro | Trả khi |
|---|---|---|---|
| TD-3601 | Code gửi Kafka (`FencedSender`, `KafkaSender`, `MessageQuarantine`, `Envelope`) chép giống nhau ở 2 tới 4 repo (C-02) | Sửa một lỗi phải sửa nhiều nơi | Khi phải sửa chung lần nữa ([[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/02-pending-questions/02-closed-history\|PQ-3601]]) |
| TD-3602 | Account Service chưa có thư mục `dto`: record còn nằm trong controller và service | Khác với các service còn lại, người mới dễ chép sai mẫu | ✅ Đã trả, chạy trên server từ 29/12: [Account#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/7) |
| TD-3603 | PMS Integration chưa có test kiểm luật tầng `LayerRulesTests` | Viết lệch tầng thì CI không báo | ✅ Đã trả, chạy trên server từ 29/12: [PMS Integration#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/8) |
| TD-3604 | Ba góp ý nhỏ khi review: topic trả lời của Event Notification còn nằm trong `SuggestionService`; mô tả thư mục `messaging` của Search nói có outbox; phần đầu tin Kafka của Booking nằm trong `BookingEvents` | Khó tra hơn một chút | ✅ Đã trả, chạy trên server từ 29/12: [Event Notification#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/9), [Search#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/9), [Booking#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/11) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/14-common-findings|Comment chung và phương án]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
