---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps, kafka]
domain: I03
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# 📮 PLAN-M2-13 - I03 Outbox Relay

> [!abstract] TL;DR
> Dòng outbox chỉ báo "phòng này vừa đổi". Lúc gửi, relay đọc lại trạng thái mới nhất, nên Kafka không bao giờ nhận bản cũ sau bản mới. Dùng chung cho Catalogue, Booking, Rating; Event chỉ dùng phần tách theo topic.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/00-index|03-design]]

Trả các nợ TD-I03-04, TD-I03-13, TD-I05-13, TD-I06-07. Thiết kế gốc là D06 §6.2, §6.6 và D05 §6.1, note này chỉ ghi cách làm.

## Một lần gửi

```mermaid
sequenceDiagram
    participant D as Database của service
    participant R as Relay
    participant K as Kafka
    R->>D: lấy khóa relay, đọc tín hiệu của một topic
    R->>D: mốc phiên bản đã bằng hoặc lớn hơn tín hiệu?
    Note over R,D: Rồi thì đánh dấu đã gửi, không gửi nữa
    R->>K: mở producer có transactional.id, chặn producer cũ
    R->>D: đọc lại trạng thái và phiên bản
    R->>K: gửi, commit transaction của Kafka
    R->>D: nâng mốc phiên bản, đánh dấu PUBLISHED
```

Chạy mỗi giây. Lỗi ở bước nào thì tín hiệu vẫn còn, lần sau gửi lại với cùng `messageId`, `correlationId` và trạng thái của lúc đó.

## Bốn quyết định

| Quyết định | Vì sao |
|---|---|
| Tín hiệu không chứa nội dung, đọc lại lúc gửi | Topic compact chỉ giữ bản cuối của mỗi key; gửi nội dung đã cũ thì bản cũ có thể đè bản mới |
| `transactional.id` cố định | Bản service bị treo rồi tỉnh lại không ghi được nữa, Kafka từ chối nó |
| Mốc phiên bản mỗi key | Phòng đổi 5 lần trước khi relay chạy thì chỉ gửi một bản mới nhất |
| Mỗi topic một lượt riêng | Topic của CP lỗi với hàng trăm tin chờ không giữ lại tin của topic khác |

## Từng topic

| Service | Topic | Đọc lại trạng thái | `transactional.id` | Mốc phiên bản |
|---|---|---|---|---|
| Catalogue | `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed` | Có | Có | Bảng `publish_mark` |
| Booking | `pp.booking.inventory-changed` | Có | Có | Bảng `publish_mark` |
| Booking | `rs.booking.outcome` | Không: kết quả là việc đã xảy ra, gửi đúng nội dung đã lưu, đúng thứ tự | Có | Không cần |
| Rating | `pp.rating.summary-updated` | Có | Có | `provider_rating_summary.published_at` và `source_version` |
| Event | 3 topic | Không: mỗi tin độc lập, D06 không đặt thứ tự | Không | Không cần |

## Tên `transactional.id`

`<service>.<topic>.g1.<nước>`, ví dụ `catalogue.pp.catalogue.listing-changed.g1.vn`. Rating không chia shard nên không có phần nước. `g1` là thế hệ của topic (D06 §6.5).

> [!important] Có thêm phần nước so với D06
> Mỗi shard có outbox và relay riêng (D05 §6.1), và một phòng chỉ nằm ở một nước. Nếu hai nước dùng chung một tên, bản service đang gửi cho VN sẽ bị bản đang gửi cho TH chặn, dù không đụng nhau. Thứ tự của mỗi key vẫn giữ nguyên.

## Khi vận hành

- **Đổi bản hoặc quay lại bản cũ:** tắt hết bản cũ trước. Relay kiểu cũ sẽ gửi tín hiệu thiếu nội dung.
- **Bật ACL cho Kafka (TD-06 của PLAN-M2-07):** cấp thêm quyền trên các `transactional.id` ở trên, không thì relay không gửi được.
- **Hai bản cùng chạy:** thay nhau giữ khóa. Bản mới nhận khóa có thể thấy producer của mình đã bị chặn, nó tự mở lại và gửi tiếp.
- **Consumer:** đặt `isolation.level=read_committed` để không đọc tin của transaction bị hủy.

## Đã thử

Test với PostgreSQL và Kafka thật (Testcontainers): đổi phòng hai lần chỉ ra một bản mới nhất; producer cũ không ghi được nữa; Kafka lỗi rồi chạy lại thì gửi bù, cùng ID; topic lỗi với 150 tin chờ không giữ lại topic khác. Chưa thử hai bản service chạy cùng lúc và chưa thử trên server.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
