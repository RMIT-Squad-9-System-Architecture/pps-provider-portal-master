---
id: HO-M2-15
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I05
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-01 - RC-01 của Booking#5: vì sao topic của CP lỗi lại làm Search hiện sai số phòng?

> [!abstract] TL;DR
> Booking gửi hai loại tin từ **một hàng chờ chung**: tin cho CP và tin số phòng cho Search. Mỗi lượt chỉ nhìn 100 tin cũ nhất. Khi topic của CP lỗi và có 100 tin kẹt, chúng chiếm hết chỗ, nên tin cho Search không được gửi nữa. Cách sửa: **lấy tin riêng theo từng topic**. Mức: nên sửa.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-15-i05-bookings/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-15-i05-bookings/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-booking-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-pr-review/03-pps-booking-service-pr-5|RC-01]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Bức tranh chung

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-15-i05-bookings/01-pr-review-qna/qa-01-outbox-relay-stuck.excalidraw]]

Giống một bưu cục có một hàng chờ chung. Nhân viên mỗi lượt chỉ nhìn 100 người đầu hàng. 100 người đó đều gửi tới một địa chỉ đang đóng cửa, nên người thứ 101, gửi tới địa chỉ khác vẫn mở, đứng chờ mãi.

## 2. Hai loại tin trong hàng

| Topic | Gửi cho ai | Nói gì | Khi nào có |
|---|---|---|---|
| `rs.booking.outcome` | CP | Đơn đã duyệt, đã hủy, tiền hoàn đổi trạng thái | Lễ tân quyết định, hoặc hoàn tiền có kết quả |
| `pp.booking.inventory-changed` | Search, Catalogue | Phòng còn bao nhiêu chỗ mỗi đêm | Có đơn mới, duyệt, hủy, và mỗi đêm |

Booking không gửi thẳng, mà ghi tin vào bảng `outbox_message` cùng lúc với đơn. **Relay** là việc chạy ngầm, khoảng mỗi giây lấy tin trong bảng ra gửi. Nhờ vậy Kafka có lỗi thì tin cũng không mất.

## 3. Chuyện gì xảy ra với khách?

```mermaid
sequenceDiagram
    participant K as Khách
    participant B as Booking
    participant O as Hàng chờ outbox
    participant R as Relay
    participant S as Search
    Note over O: Đã có 100 tin gửi CP bị kẹt
    K->>B: Đặt phòng Lotus cuối cùng
    B->>O: Ghi tin "Lotus hết phòng", đứng thứ 101
    loop Mỗi lượt
        R->>O: Lấy 100 tin cũ nhất
        O-->>R: 100 tin gửi CP
        R->>R: Tin đầu lỗi, bỏ qua 99 tin còn lại
    end
    Note over S: Không nhận được tin, vẫn ghi Lotus còn 1 phòng
    K->>S: Khách khác tìm phòng
    S-->>K: Lotus còn phòng
    K->>B: Đặt Lotus
    B-->>K: Không đủ phòng
```

Sơ đồ rút gọn đường đi: thật ra khách thao tác trên web CP, CP mới hỏi Search và Booking.

**Không bị bán trùng phòng**, vì Booking luôn kiểm số phòng trong database của mình trước khi nhận đơn. Cái hại là khách thấy còn phòng, bấm đặt thì bị từ chối. Chiều ngược lại cũng có: phòng vừa được hủy nhưng Search vẫn báo hết, nên mất khách.

## 4. Relay làm sai ở bước nào?

```mermaid
flowchart TB
    A["1. Lấy 100 tin PENDING cũ nhất<br/>của mọi topic"] --> B{"2. Topic của tin này<br/>đã lỗi trong lượt này chưa?"}
    B -->|"Rồi"| C["3. Bỏ qua, xem tin kế"]
    B -->|"Chưa"| E["4. Gửi lên Kafka"]
    E -->|"Được"| P["Đánh dấu PUBLISHED"]
    E -->|"Lỗi"| X["Ghi nhớ topic lỗi<br/>tin vẫn PENDING"]
    C --> N{"Còn tin trong 100 tin?"}
    P --> N
    X --> N
    N -->|"Còn"| B
    N -->|"Hết"| W["Chờ khoảng 1 giây"] --> A
    style A fill:#fdedec,stroke:#922B21,color:#1a1a1a
    style C fill:#e9f7ef,stroke:#1E8449,color:#1a1a1a
    style P fill:#e9f7ef,stroke:#1E8449,color:#1a1a1a
    style X fill:#fdebd0,stroke:#935116,color:#1a1a1a
```

Bước 2 và 3 đúng ý thiết kế: topic nào lỗi thì chỉ topic đó chờ. Nhưng việc bỏ qua xảy ra **sau** khi đã lấy 100 tin ở bước 1. Nếu cả 100 tin đều thuộc topic lỗi thì không còn gì để gửi. Lượt sau lại lấy đúng 100 tin đó.

| Bước | Code |
|---|---|
| Lấy 100 tin, không phân biệt topic | [`OutboxRepository:41-50`](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/3a61b68/src/main/java/com/roomscanner/pps/booking/repository/OutboxRepository.java#L41-L50) |
| Bỏ qua topic lỗi sau khi đã lấy | [`OutboxRelay:56-60`](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/3a61b68/src/main/java/com/roomscanner/pps/booking/service/OutboxRelay.java#L56-L60) |
| Gửi lỗi thì tin vẫn chờ | [`OutboxRelay:65-70`](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/3a61b68/src/main/java/com/roomscanner/pps/booking/service/OutboxRelay.java#L65-L70) |

## 5. Một tin đi qua những trạng thái nào?

```mermaid
stateDiagram-v2
    direction LR
    state "PENDING, trong 100 tin đầu" as InWindow
    state "PENDING, ngoài 100 tin đầu" as Outside
    state "Vẫn PENDING, chờ lượt sau" as Retry
    state "PUBLISHED" as Sent
    [*] --> InWindow: hàng còn ngắn
    [*] --> Outside: đã có 100 tin đứng trước
    InWindow --> Sent: gửi được
    InWindow --> Retry: topic lỗi
    Retry --> InWindow: lượt sau thử lại
    Outside --> InWindow: tin phía trước gửi được
    Sent --> [*]
```

Tin số phòng kẹt ở "ngoài 100 tin đầu". Đường ra duy nhất là tin phía trước gửi được, mà tin phía trước lại đang chờ CP. Khi topic của CP hoạt động lại thì hàng tự trôi, **không mất tin**.

## 6. Khi nào bắt đầu kẹt?

Giả sử topic của CP lỗi liên tục, và mỗi lần lễ tân duyệt hay hủy đơn sinh ra hai tin, một cho Search và một cho CP:

```chart
type: line
labels: [0, 50, 100, 120, 150, 200]
series:
  - title: "Hiện tại"
    data: [0, 0, 0, 20, 50, 100]
  - title: "Lấy riêng theo topic"
    data: [0, 0, 0, 0, 0, 0]
width: 80%
beginAtZero: true
```

Trục ngang là số đơn lễ tân đã xử lý, trục dọc là số tin Search đang bị kẹt. 100 đơn đầu không thấy gì lạ, từ đơn 101 thì **mọi** tin số phòng đều kẹt. Vì vậy lỗi này khó thấy khi test ít dữ liệu.

## 7. Có dễ gặp không?

| Tình huống | Có bị không? |
|---|---|
| Cả Kafka sập | Không phải lỗi này. Mọi tin đều chờ, Kafka chạy lại thì gửi tiếp |
| Riêng topic của CP lỗi, dưới 100 tin chờ | Chưa bị |
| **Riêng topic của CP lỗi, từ 100 tin chờ** | **Bị**. Ví dụ topic chưa được tạo hoặc PP chưa có quyền ghi |

Số 100 tính riêng cho từng nước, vì mỗi nước có hàng chờ riêng. Lúc demo ít đơn thì khó gặp, nhưng để chạy nhiều ngày thì tin dồn lại dần.

## 8. Nên sửa thế nào?

Lấy tin **riêng từng topic**, topic nào lỗi thì dừng topic đó:

```java
for (String topic : outbox.pendingTopics(shard)) {
	for (OutboxRepository.Message message : outbox.pending(shard, topic, BATCH)) {
		try {
			kafka.send(message.topic(), message.messageKey(), message.payload());
			outbox.markPublished(shard, message.messageId());
		}
		catch (KafkaSendException ex) {
			outbox.markAttempt(shard, message.messageId());
			// ghi log như hiện tại
			break;
		}
	}
}
```

- `pendingTopics`: câu truy vấn mới, trả các topic đang có tin chờ.
- `pending`: thêm điều kiện `topic = ?`, giữ `ORDER BY seq`. Thứ tự trong một topic không đổi.
- **Tăng 100 lên 1000 không giải quyết được**, chỉ làm lỗi tới muộn hơn.
- **Thêm test có database thật:** hơn 100 tin của topic lỗi đứng trước, một tin của topic khác đứng sau, tin sau vẫn phải được gửi. Test hiện có chỉ dùng 3 tin và giả lập database, nên không thấy lỗi này.

> [!note] Mức độ kiểm chứng
> Đọc code Booking `3a61b68`. Số liệu ở mục 6 lấy từ một mô phỏng nhỏ viết lại đúng quy tắc của relay, chưa chạy trên service thật. Đoạn code ở mục 8 là gợi ý, chưa biên dịch.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/02-api-and-events|Note API I05: một topic lỗi thì chỉ dừng topic đó]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging Integration]]
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/07-pr-review/03-pps-booking-service-pr-5|Comment Booking#5]]
