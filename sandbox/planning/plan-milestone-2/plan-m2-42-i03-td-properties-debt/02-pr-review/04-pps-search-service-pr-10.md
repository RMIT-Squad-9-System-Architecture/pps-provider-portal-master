---
id: PLAN-M2-42
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📝 I03-TD - Comment pps-search-service#10

> [!abstract] TL;DR
> 3 comment: 2 đã sửa, 1 đã chốt giữ nguyên. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/03-pps-catalogue-service-pr-9|pps-catalogue-service-pr-9]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/05-pps-provider-client-pr-11|pps-provider-client-pr-11]]

| Mục | Nội dung |
|---|---|
| PR | [pps-search-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/10), commit `f274d62` |
| Domain | I03 Search |
| Trọng tâm | K1 mẫu `DeadLetter`, K4 không lộ nội dung tin, K7 database tắt |
| Điểm ổn | Tin lỗi đúng mẫu của Kafka catalog, không chứa nội dung tin gốc. Phòng `ARCHIVED` rồi `ACTIVE` lại thì Search hiện lại phòng |
| Chưa kiểm | Chưa chạy lại `SearchFlowTests` ở máy, dựa vào CI. Chưa chạy trên server |

## Comment

| Mã        | File:dòng                            | Khía cạnh | Mức | Vấn đề                                                                                                                                                                                                                                                                                                | Đề xuất sửa                                                                                  | Link PR   | Trạng thái                 |
| --------- | ------------------------------------ | --------- | --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | --------- | -------------------------- |
| I03-RC-07 | `config/KafkaConsumerConfig.java:55` | K7        | 🟡  | Khi database của một shard tắt, code mở giao dịch thất bại và Spring báo `CannotCreateTransactionException`. Cấu hình không coi đây là lỗi database, nên service chỉ thử 3 lần rồi bỏ tin vào `.dlt`. Search có lỗi này từ trước PR; nếu xảy ra thì phòng hiện sai ở Search cho tới lần sửa phòng sau | Sửa giống Catalogue, có `KafkaConsumerConfigTests`                                           | Chưa đăng | Đã sửa ở `59cb5d5`         |
| I03-RC-08 | `messaging/DeadLetters.java:58`      | K7        | ⚪   | Log khi một tin vào `.dlt` thiếu `correlationId`, trong khi D06 §5.5 yêu cầu ghi. Người trực khó tìm lại đơn liên quan                                                                                                                                                                                | Ghi thêm `correlationId`, không ghi nội dung tin                                             | Chưa đăng | Đã sửa ở `59cb5d5`         |
| I03-RC-09 | `messaging/DeadLetters.java`         | K6        | ⚪   | Booking, Catalogue, Search và Event Notification có bốn bản `DeadLetters` gần giống hệt nhau. Sửa mẫu thì phải sửa bốn nơi                                                                                                                                                                            | Giữ bốn bản, vì mỗi service là một repo riêng | Chưa đăng | Đã chốt 30/12: không tách |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design|Design của PLAN-M2-42]]
