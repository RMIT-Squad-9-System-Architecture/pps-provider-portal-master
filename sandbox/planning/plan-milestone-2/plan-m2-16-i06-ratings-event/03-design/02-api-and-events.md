---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🔌 PLAN-M2-16 - I06 API và sự kiện

> [!abstract] TL;DR
> Hai endpoint UI đang gọi sẵn. Kafka: hỏi CP về rating, nhận yêu thích sự kiện, gửi điểm cho Search.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/00-index|03-design]]

## Endpoint

Tiền tố `/api/v1`. `me` là provider trong access token.

| Method, path | Task | Ghi chú |
|---|---|---|
| `GET /ratings/me` | S5-47, S5-48 | Điểm tổng, phân bố sao, 3 hạng mục, giờ lấy. Mỗi lần gọi là hỏi CP, chờ tối đa 10 giây; quá thì `202 {waiting, saved}` (PQ-1603). `200` có thêm `stale`: `true` là lượt hỏi vừa rồi thất bại, số đang trả là số cũ (SM-12 T4) |
| `GET /ratings/me/saved` | S5-47 | Bản đã lưu, không hỏi CP, cho trang Tổng quan; chưa có thì `204` |
| `GET /ratings/me/comments` | S5-47 | `minScore`, `maxScore`, `sort=score, guest, date` kèm `asc, desc`, `page`, `size` |

Bình luận phân trang theo số trang, khác các màn khác (cursor), vì UI đã viết như vậy và dữ liệu tối đa 200 dòng.

## Mã lỗi

| Mã | HTTP | Khi nào |
|---|---|---|
| `VALIDATION_FAILED` | 400 | Tham số lọc, sắp xếp, trang sai |
| `UNAUTHENTICATED` | 401 | Không có token |
| `RATING_UNAVAILABLE` | 503 | Chưa có bản lưu nào và CP không trả lời |
| `SERVICE_UNAVAILABLE` | 503 | Database không trả lời trong 1 giây |

Hai mã `503` kèm header `X-Dependency-Failure` (D07 §7.2). Lỗi có dạng `{error, requestId}`, xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/02-api-and-events#Mã lỗi|I03 Mã lỗi]].

## Sự kiện Kafka và outbox

| Topic | Chiều | Group, ghi chú |
|---|---|---|
| `rs.rating.statistics.request`, `rs.rating.reviews.request` | Gửi | Key `providerId` |
| `rs.rating.summaries.request` | Gửi | Mỗi 10 phút, tối đa 100 provider một lần (PQ-1605) |
| `rs.rating.statistics`, `reviews`, `summaries` (`.response`) | Nhận | `pp-rating-responses` |
| `pp.rating.summary-updated` | Gửi | Qua outbox; chỉ gửi khi điểm hoặc số lượng đổi, và `asOf` mới hơn |
| `rs.event.favorite` | Nhận | `pp-event-favorites`; tin sai vào `rs.event.favorite.dlt` |
| `pp.search.top-providers.request`, `.response` | Gửi, nhận | `pp-event-responses` |

Trả lời không khớp `correlationId` nào, hoặc đến khi đã đóng yêu cầu: ghi log rồi bỏ.

Outbox của Rating đọc lại điểm lúc gửi. Outbox của Event gửi đúng tin đã lưu, một topic lỗi thì chỉ topic đó dừng. Thiết kế: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay|Outbox relay]].

### Tin yêu thích bị từ chối

`rs.event.favorite.dlt` theo contract PP-API-12: `type` là `RejectedEventFavorite`, key là `eventId`, `correlationId` là `favoriteId`, `payload` gồm `rejectedAt`, `error`, `original` (tin gốc của CP, `null` khi không đọc được).

| `error.code` | Khi nào |
|---|---|
| `INVALID_EVENT` | Thiếu trường, sai kiểu, tin không đọc được; `details.field` là tên trường |
| `UNKNOWN_CITY` | Thành phố ngoài danh sách |
| `SEARCH_UNAVAILABLE` | Hỏi Search 3 lần không được (SM-13 T6). CP đồng ý ngày 2026-12-27, mã nằm ở [contract PR #17](https://github.com/RMIT-Squad-9-System-Architecture/squad-9-room-scanner-api-contract/pull/17), chờ merge vào contract 2.0.0. PP chưa tự chạy lại các tin này: TD-I06-08 |

`retryable` luôn là `false`. Sự kiện kết thúc trước giờ gợi ý thì lịch về `SKIPPED_EVENT_ENDED` theo SM-13, không gửi vào DLT.

## Contract với CP

| API | Dùng để |
|---|---|
| CP-API-01 thống kê, `scope=FULL` | Điểm tổng, 3 hạng mục |
| CP-API-02 tóm tắt nhiều provider | Điểm cho Search |
| CP-API-03 bình luận | Danh sách bình luận, 50 mỗi lần |
| CP-API-05 yêu thích sự kiện | Lịch gợi ý |

## Ví dụ dữ liệu

`GET /api/v1/ratings/me` sẽ trả (dạng UI đang đọc, rút gọn còn 1 hạng mục):

```json
{ "overall": { "average": 4.0, "count": 24, "distribution": [0, 3, 3, 9, 9] },
  "categories": [
    { "category": "service", "average": 4.2, "count": 24,
      "feedback": [
        { "option": "The food is delicious", "count": 11, "percent": 61.1 },
        { "option": "Service was acceptable", "count": 1, "percent": 33.3 } ] } ],
  "fetchedAt": "2026-12-21T06:00:00Z", "stale": false }
```

`distribution` xếp từ 1 sao tới 5 sao. Số trong ví dụ chỉ để minh họa.

`pp.rating.summary-updated` theo Kafka catalog:

```json
{ "messageId": "10000000-0000-4000-8000-000000000106", "correlationId": "10000000-0000-4000-8000-000000000206",
  "type": "RatingSummaryUpdated", "version": 1, "source": "rating", "sentAt": "2026-12-21T06:00:01Z",
  "aggregateId": "00000000-0000-4000-8000-000000000101", "sourceVersion": 2,
  "payload": { "providerId": "00000000-0000-4000-8000-000000000101", "status": "ACTIVE",
    "overallAverage": 4.0, "reviewCount": 24, "asOf": "2026-12-21T06:00:00Z" } }
```

## 🔗 Liên kết kiến thức
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, Security]]
