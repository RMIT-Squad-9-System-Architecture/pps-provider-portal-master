---
id: HO-M2-30
tags: [handoffs, milestone-2, qna, infrastructure, kafka, pps]
aliases: [QA-03 PQ-3003 Danh sách quyền của CP]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 QA-03 - PQ-3003: CP cần những quyền Kafka nào?

> [!abstract] TL;DR
> CP dùng chung Kafka với PP. Khi PP khóa quyền, tài khoản CP nào thiếu trong danh sách sẽ bị chặn. Claude đã lập bảng nháp từ code CP và Kafka đang chạy; Lam chỉ cần xác nhận và trả lời các câu còn lại ở mục 4.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-service-accounts|QA-02 PQ-3001]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** Lam đã xác nhận, PQ-3003 tạm chốt 30/12. Xem [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/05-communicate/02-form|form CP đã điền]].

## 1. PQ-3003 hỏi gì?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-1-guest-list.excalidraw.png]]

*PP giữ cửa, nên PP phải biết tên khách của CP. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-1-guest-list.excalidraw|mở bản Excalidraw]]*

Kafka trên Máy 4 là của chung, nhưng PP là bên cấu hình khóa. Hôm nay ai đăng nhập được cũng dùng được mọi topic. Sau khi khóa, Kafka chỉ cho qua những gì có trong danh sách.

PP biết rõ 7 service của mình. PP không viết code của CP, nên phải hỏi: **6 tài khoản CP cần đọc gì, ghi gì, dùng tên group nào?**

## 2. Thiếu một dòng thì sao?

Ví dụ: chị Lan đặt phòng trên CP, khách sạn bấm xác nhận trên PP.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-2-sequence.excalidraw.png]]

*Thiếu đúng một tên group là CP không nhận được tin xác nhận. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-2-sequence.excalidraw|mở bản Excalidraw]]*

- **Group** là tên nhóm mà một service dùng khi đọc tin. Muốn đọc, tài khoản phải có quyền trên cả topic **và** group.
- **Khó phát hiện:** service của CP có thể vẫn báo "healthy" trong khi không nhận được tin nào.
- **Cứu được:** tin còn trong Kafka 7 ngày. Cấp quyền rồi khởi động lại service thì CP đọc tiếp từ chỗ dừng.

## 3. Claude đã tự kiểm được tới đâu?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-3-three-sources.excalidraw.png]]

*Mỗi tài khoản được dò ở ba nguồn. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-3-three-sources.excalidraw|mở bản Excalidraw]]*

Tài liệu của CP (`13-backend-infrastructure-container.md` §5.3) ghi mỗi tài khoản chỉ dùng group bắt đầu bằng tên của nó. Code CP có ba group không theo luật này, và cả ba **đang chạy thật** trên Kafka:

| Group thật | Của tài khoản | Thiếu quyền thì hỏng gì |
|---|---|---|
| `cp-notification` | `cp-notification-service` | CP không gửi được email kích hoạt, khóa tài khoản, kết quả đặt phòng |
| `cp-order-booking-outcomes` | `cp-order-service` | CP không biết khách sạn đã xác nhận hay hủy |
| `cp-order-provider-reviews` | `cp-order-service` | CP Order không biết khách đã viết hay gỡ đánh giá |

Bảng quyền đầy đủ nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design §2]].

## 4. Còn hỏi Lam điều gì?

| # | Câu hỏi | Vì sao không tự trả lời được |
|---|---|---|
| 1 | Bảng nháp đã đúng và đủ chưa? | Lam giữ phần Kafka của CP; có thể có thay đổi chưa đẩy lên GitHub |
| 2 | Contract ghi group `cp-order-booking-outcome`, code dùng `cp-order-booking-outcomes`. CP giữ tên nào? | CP phải chọn sửa contract hay sửa code |
| 3 | CP chia 1 MiB mỗi giây cho 6 tài khoản thế nào? | K75 giao cho CP tự chia |

Kafka chỉ đặt được giới hạn cho từng tài khoản, không đặt được một mức chung cho 6 tài khoản. Vì vậy phải chia. Claude đề xuất mức dưới đây để Lam sửa:

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-4-quota.excalidraw.png]]

*CP ước tính lúc cao nhất khoảng 0,6 MB mỗi giây, phần lớn là trả lời điểm đánh giá. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-4-quota.excalidraw|mở bản Excalidraw]]*

## 5. Có những cách nào?

| | A. Cấp đúng theo bảng | B. Cho CP dùng mọi topic `rs.*`, `cp.*` | C. Khóa PP trước, để CP mở |
|---|---|---|---|
| Cần Lam xác nhận | Có | Không | Không |
| Nguy cơ CP bị chặn nhầm | Thấp, vì bảng đã dò với Kafka thật | Rất thấp | Không |
| Service CP tách nhau | Có | Không | Không |
| Đúng contract | **Đúng** | Trái, contract bắt cấp theo từng service | Trái, và không bật được mặc định từ chối |

**Đề xuất A.** Nếu Lam chưa trả lời thì dừng trước bước S6 của [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|rollout]]: vẫn merge được code nghiệp vụ, chỉ phần Kafka phải đợi.

## 6. Gửi Lam

Tin nhắn, hình và form để Lam điền nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/05-communicate/00-index|Communicate của PLAN-M2-30]]. Tên các group sắp có đã tìm được trong contract và PR #74, #111 của CP, nên Lam chỉ cần xác nhận.

## 7. Đi vào code

### Bước 1. Code CP khai tên group

`BookingOutcomeListener.java` của CP Order:

```java
@KafkaListener(topics = Topics.BOOKING_OUTCOME, groupId = "cp-order-booking-outcomes",
        properties = "auto.offset.reset=earliest")
void receive(ConsumerRecord<String, String> record) { ... }
```

Dòng này cho biết hai thứ cần cấp: topic `rs.booking.outcome` và group `cp-order-booking-outcomes`.

### Bước 2. Tài khoản lấy từ tên service

`SharedKafkaEnvironmentPostProcessor.java` lấy `CP_KAFKA_USERNAME`, không có thì dùng `spring.application.name`. Vì vậy service này đăng nhập bằng `cp-order-service`.

### Bước 3. Đổi thành lệnh cấp quyền

Bản phác, chưa chạy; bản thật viết ở bước S4:

```bash
kafka-acls.sh --bootstrap-server localhost:9090 --add \
  --allow-principal User:cp-order-service \
  --consumer --topic rs.booking.outcome --group cp-order-booking-outcomes

kafka-configs.sh --bootstrap-server localhost:9090 --alter \
  --entity-type users --entity-name cp-order-service \
  --add-config producer_byte_rate=98304
```

Lệnh thứ nhất cho đọc topic bằng đúng group đó. Lệnh thứ hai đặt giới hạn 96 KiB mỗi giây.

### Bước 4. Nếu thiếu lệnh thứ nhất

Kafka trả lỗi không có quyền trên group. Theo mặc định của Spring Kafka, listener **dừng hẳn** khi gặp lỗi quyền, và code CP không đổi mặc định này. Vì vậy sau khi sửa quyền phải khởi động lại service. Điều này chưa chạy thử, sẽ kiểm ở [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main|bước kiểm trên main]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/01-open-questions|Câu hỏi mở của PLAN-M2-30]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-kafka-overview|QA-01 Vụ Kafka này là thế nào?]]
- [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/04-pending-questions/01-open-questions|PQ-4601]]
