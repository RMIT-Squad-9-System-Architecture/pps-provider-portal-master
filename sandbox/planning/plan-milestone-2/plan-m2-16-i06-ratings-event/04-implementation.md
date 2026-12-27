---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🛠️ PLAN-M2-16 - I06 Triển khai

> [!abstract] TL;DR
> Rating, Event và phần top 2 ở Search đều xong, chờ review.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Việc theo lớp BE / FE / infra

| Lớp | Việc |
|---|---|
| BE Rating | Bảng, seed, 2 API, hỏi CP và gửi lại, gửi điểm cho Search |
| BE Event | Nhận yêu thích, hỏi Search |
| BE Search | Trả lời top 2 (thuộc I03, sau S5-34) |
| FE | `refresh`, câu báo lỗi, bỏ mock |
| Infra | Chỉ thêm topic. **Không cần secret mới**: mỗi service một database, đã có sẵn cấu hình |

## Branch và PR

| Repo | Nhánh | PR | Nội dung |
|---|---|---|---|
| `pps-rating-service` | `feature/hai/s5-47-ratings` | [#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) | S5-47 → S5-50, seed |
| `pps-event-notification-service` | `feature/hai/s5-51-event-favorites` | [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) | S5-51, S5-52 |
| `pps-search-service` | `feature/hai/s5-34-search` | [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5) | Trả lời top 2 (S5-52) |
| `pps-provider-client` | `fix/hai/s5-29-price-usd` | [#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9) | Màn Ratings |
| `pps-deploy` | `feature/hai/s5-38-catalogue-shards-topics` | [#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) | Topic của S5-53 |

## Thứ tự làm và phụ thuộc

```mermaid
flowchart LR
    Q["Chốt PQ-1601<br/>→ PQ-1603"] --> S["S5-53 seed"] --> A["S5-47, S5-48<br/>màn Ratings"]
    A --> P["S5-50<br/>điểm cho Search"]
    A --> K["S5-49<br/>hỏi CP"]
    P --> SE["I03 Search<br/>S5-34, S5-35"]
    SE --> T["S5-52 top 2"]
    F["S5-51 favorite"] --> T
    style Q fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style A fill:#1F618D,stroke:#154360,color:#ffffff
```

Từ I01: S5-07, S5-09, S5-22 đã có trên `main`. Cần từ CP: 3 topic `rs.rating.*.request`, `rs.event.favorite`. Chưa có thì dùng tin mẫu.

## Bản đồ code

Ý nghĩa từng folder: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/04-implementation#Bản đồ code|I03 Bản đồ code]].

`pps-rating-service`, gói `com.roomscanner.pps.rating`:

| File | Làm gì |
|---|---|
| `controller/RatingController` | Ba API của màn |
| `service/RatingService` | Hỏi CP, đọc bản đã lưu, báo `stale` |
| `service/RequestService` | Tạo yêu cầu, tính giờ gửi lại 2, 4, 8 giây |
| `service/AnswerService` | Ghép trả lời theo `correlationId`, lưu lại |
| `service/SummaryService` | Hỏi điểm tổng, gửi event cho Search khi điểm đổi |
| `worker/RatingScheduler` | Mỗi 10 phút gọi `SummaryService.askForAll` |
| `worker/RequestSender`, `AnswerListener`, `OutboxRelay` | Gửi yêu cầu, nhận trả lời, gửi outbox |
| `worker/RatingSeeder` | Dữ liệu mẫu |
| `helper/FencedSender`, `KafkaSender`, `Envelope`, `MessageQuarantine` | Gửi Kafka, vỏ tin, cách ly tin sai |
| `dto/RatingView` | Dữ liệu trả cho màn |
| `domain/review`, `summary`, `request`, `validation`, `error` | Dữ liệu và luật, chia theo nhóm |

`pps-event-notification-service`, gói `com.roomscanner.pps.eventnotification`:

| File | Làm gì |
|---|---|
| `service/FavoriteService` | Ghi hoặc xóa lịch |
| `service/SuggestionService` | Tới hạn thì hỏi Search top 2, lưu kết quả |
| `worker/FavoriteListener`, `TopProvidersListener` | Nhận yêu thích của CP, nhận trả lời của Search |
| `worker/SuggestionJob`, `OutboxRelay` | Quét lịch tới hạn, gửi outbox |
| `helper/RejectedFavorites` | Tạo tin `RejectedEventFavorite` cho DLT |
| `helper/Fields`, `Envelope`, `KafkaSender` | Đọc trường, vỏ tin, gửi Kafka |
| `domain/favorite`, `suggestion`, `error` | Dữ liệu và luật, chia theo nhóm |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
