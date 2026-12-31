---
id: HO-M2-30
tags: [handoffs, milestone-2, qna, infrastructure, pps]
aliases: [QA-01 Vụ Kafka]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 QA-01 - Vụ Kafka này là thế nào?

> [!abstract] TL;DR
> PP, CP và Shared PMS dùng chung một Kafka. Kafka mới kiểm **mật khẩu**, chưa kiểm **quyền**, nên một service lỗi hoặc lộ mật khẩu có thể làm hỏng dữ liệu của cả ba bên. INF-TD-02 cho mỗi service một tài khoản và một danh sách quyền.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/01-qna-log|QnA Log]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-02-service-accounts|QA-02 PQ-3001]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** Đã trả lời. Dựa trên cấu hình trong `pps-deploy` (`b68dad1`, 29/12), chưa xem trực tiếp trên Máy 4.

> [!tip] Đọc phần nào
> Mục 1 đến 5 giải thích bằng hình. Mục 6 đi vào file cấu hình.

## 1. Kafka để làm gì?

Các service không gọi thẳng nhau. Service này bỏ thư vào một hòm, service nào cần thì tới đọc.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-1-mail-room.excalidraw.png]]

*Provider đổi tên phòng, Search và Booking tự biết. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-1-mail-room.excalidraw|mở bản Excalidraw]]*

Lợi ích: Search đang tắt thì thư vẫn nằm trong hòm, lúc chạy lại sẽ đọc tiếp.

| Từ kỹ thuật | Hiểu đơn giản |
|---|---|
| Broker | Phòng thư, chạy trên Máy 4 |
| Topic | Một hòm thư |
| Producer, consumer | Người bỏ thư, người đọc thư |
| Tài khoản (principal) | Chìa khóa của một service |
| ACL | Danh sách ai được mở hòm nào |

## 2. Ai đang dùng?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-2-shared-broker-v2.excalidraw.png]]

*Bảy service của PP dùng chung một tài khoản. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-2-shared-broker-v2.excalidraw|mở bản Excalidraw]]*

Đáng chú ý: CP đã có 6 tài khoản riêng cho 6 service. PP thì 7 service dùng chung một tài khoản `pp`.

### PMS dùng Kafka ở đâu?

Có hai service tên gần giống nhau:

| Service | Của ai | Tài khoản Kafka |
|---|---|---|
| Shared PMS (`pms-service`) | Nhiều squad dùng chung, chạy ở Máy 5 | `pms` |
| PMS Integration (`pps-pms-integration-service`) | PP | Hôm nay `pp`, sau này `pp-pms` |

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-9-pms-path.excalidraw.png]]

*Hai service nói chuyện với nhau qua Kafka. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-9-pms-path.excalidraw|mở bản Excalidraw]]*

- Trên `main` ngày 30/12, Shared PMS **đã có** code Kafka. REST duy nhất của nó là `/api/v1/status`, để xem tình trạng.
- PMS Integration **chưa có** code Kafka; phần này thuộc I07.
- CP cũng dùng topic `pms.*`, nên danh sách quyền của CP (PQ-3003) phải có cả các topic này.

## 3. Rủi ro hôm nay

Có **hai rủi ro riêng, không cái nào gây ra cái nào**. Chúng chỉ giống nhau ở chỗ Kafka đều cho qua.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-3-two-risks.excalidraw.png]]

*Hai nguyên nhân khác nhau, cùng một hậu quả. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-3-two-risks.excalidraw|mở bản Excalidraw]]*

**Rủi ro 1: service của mình làm sai.** Không có ai tấn công. Ví dụ Rating bị cấu hình nhầm tên topic, nên gửi tin vào hòm của Catalogue. Kafka thấy tài khoản `pp` hợp lệ nên nhận. Log của Kafka chỉ thấy `pp`, nên khó biết là service nào trong 7 service.

**Rủi ro 2: người khác có được mật khẩu của `pp`.** "Lộ" nghĩa là mật khẩu tới tay người không nên có. Mật khẩu này đang nằm ở env pool, máy của người deploy, `.env` trên server và biến môi trường của cả 7 service. Nó có thể lộ khi:

- lỡ commit file `.env` lên GitHub;
- chụp màn hình hoặc dán vào chat;
- service in biến môi trường ra log;
- một service bị chiếm quyền, kẻ tấn công đọc biến môi trường của service đó.

Chỉ có mật khẩu thì chưa đủ: cổng Kafka mở trên mạng Tailscale, nên người đó còn phải vào được mạng này, hoặc đang ở trong một server của mình.

| | Dùng chung `pp`, chưa kiểm quyền | Tài khoản riêng, có kiểm quyền |
|---|---|---|
| Rating gửi nhầm hòm | Tin sai lọt vào | Kafka từ chối, log ghi rõ `pp-rating` |
| Lộ một mật khẩu | Dùng được mọi topic, kể cả của CP | Chỉ dùng được topic của service đó |
| Phải đổi mật khẩu | Đổi cho cả 7 service | Đổi cho một service |

## 4. Muốn đạt tới đâu?

**Nhìn theo thiệt hại**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-4-floor-plan.excalidraw.png]]

*Cùng một sự cố, trước và sau. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-4-floor-plan.excalidraw|mở bản Excalidraw]]*

**Nhìn theo quyền**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-5-permission-matrix.excalidraw.png]]

*Mỗi hàng là một tài khoản, mỗi cột là một nhóm topic. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-5-permission-matrix.excalidraw|mở bản Excalidraw]]*

**Nhìn theo thời gian**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-6-sequence.excalidraw.png]]

*Kafka hỏi danh sách quyền trước mỗi lần ghi. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-6-sequence.excalidraw|mở bản Excalidraw]]*

Bảng đầy đủ tài khoản nào đọc, ghi topic nào: [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design của PLAN-M2-30]] mục 2.

## 5. Khóa thế nào để không làm sập hệ thống?

Nếu khóa hết ngay mà danh sách thiếu một dòng, service dùng topic đó sẽ dừng, có thể là service của CP. Vì vậy khóa theo hai nấc.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-7-timeline.excalidraw.png]]

*Nấc 1 để tìm chỗ thiếu, nấc 2 mới khóa hẳn. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-7-timeline.excalidraw|mở bản Excalidraw]]*

> [!note] Hình vẽ trước khi viết script (30/12)
> Hai chỗ nay đã khác: tài khoản mới được tạo sau khi bật nấc 1; và "topic bị quên" được tìm ra bằng cách đọc log của Kafka trước khi đóng từng tài khoản, không đợi tới nấc 2.

**Thứ tự làm**

1. Bật nấc 1. Chưa có quyền nào nên không ai bị chặn.
2. Cho 8 tài khoản cũ dùng mọi thứ như trước, rồi mới tạo 8 tài khoản mới và cấp quyền theo danh sách.
3. Đóng dần từng tài khoản CP và `pms`, sau đó chuyển từng service PP sang tài khoản mới. Mỗi lần đều xem log và tin dồn.
4. Không còn ai dùng `pp` thì đóng `pp`, rồi bật nấc 2 ngay.

Kafka khởi động lại hai lần. Lúc đó tin PP gửi đi qua outbox nằm chờ trong database rồi gửi sau. CP cũng mất kết nối, nên phải hẹn giờ với Lam.

## 6. Đi sâu vào cấu hình

> [!note] Cách đọc
> Khối "Hiện nay" là file thật. Khối "Sẽ sửa" là bản phác thảo lúc giải thích. Bản thật nằm ở nhánh `feature/bach/s6-kafka-acl` của `pps-deploy`, chưa merge.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-8-code-flow.excalidraw.png]]

*Phần vàng là phần phải làm. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-01-8-code-flow.excalidraw|mở bản Excalidraw]]*

### Bước 1 và 2: service đăng nhập

**Hiện nay**, `machines/m1/compose.yaml`:

```yaml
PP_KAFKA_CATALOGUE_SASL_USERNAME: pp
PP_KAFKA_CATALOGUE_SASL_PASSWORD: ${PP_KAFKA_PP_PASSWORD}
```

**Sẽ sửa:**

```yaml
PP_KAFKA_CATALOGUE_SASL_USERNAME: pp-catalogue
PP_KAFKA_CATALOGUE_SASL_PASSWORD: ${PP_KAFKA_CATALOGUE_PASSWORD:?}
```

Code của service **không phải sửa**, vì `application-prod.yaml` đã đọc tên và mật khẩu từ hai biến này. Dấu `:?` làm deploy dừng ngay nếu thiếu mật khẩu.

### Bước 3 và 4: Kafka kiểm

**Hiện nay**, `machines/m4-shared/kafka/server.properties` có phần đăng nhập, không có dòng nào về quyền:

```properties
sasl.enabled.mechanisms=SCRAM-SHA-512
```

**Sẽ thêm** (nấc 1; nấc 2 đổi dòng thứ hai thành `false`):

```properties
authorizer.class.name=org.apache.kafka.metadata.authorizer.StandardAuthorizer
allow.everyone.if.no.acl.found=true
super.users=User:ANONYMOUS
```

`User:ANONYMOUS` là các lệnh quản trị chạy **bên trong** container, qua cổng không cần đăng nhập. Thiếu dòng này thì Kafka khóa luôn người quản trị. Cổng đó không mở ra ngoài container.

### Bước 5: danh sách quyền

**Sẽ viết** script cấp quyền, mỗi dòng của bảng thiết kế thành một lệnh như sau:

```sh
kafka-acls.sh --bootstrap-server localhost:9090 --add \
  --allow-principal User:pp-rating --operation Write --operation Describe \
  --topic pp.rating.summary-updated
```

### Kiểm sau khi khóa

Kiểm hai chiều: việc được phép vẫn chạy, việc không được phép bị từ chối. Service có thể vẫn báo "healthy" khi Kafka từ chối, nên phải xem log và tin dồn: [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main|Kiểm trên main]].

## 7. Còn chờ gì?

| Câu | Hỏi gì | Ai trả lời |
|---|---|---|
| **PQ-3003** | Bảng quyền nháp của 6 tài khoản CP đã đúng và đủ chưa? ✅ Lam xác nhận đúng, tạm chốt 30/12. Xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-cp-permission-list\|QA-03]] | Lam |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design của PLAN-M2-30]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/01-open-questions|Câu hỏi mở của PLAN-M2-30]]
