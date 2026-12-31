---
id: HO-M2-42
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-01 Thử lại mãi]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 QA-01 - I03-RC-05: vì sao service thử lại mãi một tin hỏng?

> [!abstract] TL;DR
> Khi lưu tin Kafka vào database bị lỗi, service coi **mọi** lỗi database là "chờ rồi sẽ hết". Lỗi do dữ liệu thì chờ mãi cũng không hết, nên một tin hỏng chặn mọi tin sau nó trong cùng partition. Đã chốt: chỉ thử lại mãi với lỗi tạm thời, còn lại thử 3 lần rồi bỏ tin ra. Phần sửa chính là **một hàm trong mỗi service**, ở 5 service.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/00-index|PR Review QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/01-qna-log|QnA Log]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** Luong Chi Bach **chốt phương án B** ngày 30/12. Code **đã sửa** cùng ngày ở 5 PR: Catalogue#9, Booking#14, Search#10, Event Notification#10, Rating#10. Chưa merge. Ghi nợ ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|TD-I03-15]].

> [!tip] Đọc phần nào
> Mục 1 đến 3 giải thích bằng hình, không cần biết code. Mục 4 đi theo code trước khi sửa. Mục 5 chỉ từng chỗ đã sửa.

## 1. Câu chuyện

Giả sử sau này nhóm cho phép tên phòng dài 200 ký tự ở Catalogue, nhưng quên sửa bảng của Booking, nơi cột tên phòng chỉ chứa 120 ký tự.

Anh Nam đặt tên rất dài cho phòng 101. Catalogue lưu được và gửi tin cho Booking. Booking lưu tin đó thì database từ chối vì tên quá dài. Booking chờ một lúc rồi thử lại, và lại bị từ chối, cứ thế mãi.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-1-queue.excalidraw.png]]

*Tin của phòng 101 hỏng, nhưng phòng 205, 318, 402 cũng bị ảnh hưởng. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-1-queue.excalidraw|mở bản Excalidraw]]*

Khách đặt phòng 205 có thể thấy giá cũ, dù anh Nam đã đổi giá và phòng 205 không có lỗi gì.

> [!note] Lỗi này đã xảy ra chưa?
> Chưa. Hiện nay cột tên phòng ở hai service đều là 120 ký tự, và service đã kiểm nhiều trường trước khi lưu. Tôi chưa tìm thấy tin thật nào gây ra lỗi. Đây là rủi ro khi hai service lệch nhau hoặc code có lỗi.

## 2. Service nên quyết định thế nào?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-2-decision.excalidraw.png]]

*Code hiện nay trả lời sai ở câu hỏi thứ hai. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-2-decision.excalidraw|mở bản Excalidraw]]*

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-3-timeline.excalidraw.png]]

*Thử lại mãi là đúng khi database tắt, và sai khi dữ liệu hỏng. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-3-timeline.excalidraw|mở bản Excalidraw]]*

[[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 §5.1]] đã quy định như vậy: chỉ **hạ tầng tạm thời** (database, broker) mới được thử lại vô hạn. Lỗi không rõ thì thử tổng cộng ba lần rồi bỏ ra. Vì vậy sửa là để code khớp spec, không phải đổi spec.

## 3. Service nào đang bị?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-5-services.excalidraw.png]]

*Trước khi sửa: Event và Rating đã xử lý riêng lỗi dữ liệu, ba service kia thì chưa. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-5-services.excalidraw|mở bản Excalidraw]]*

- **Event và Rating khác ba service còn lại.** Hai service này bỏ tin ra ngay khi dữ liệu trái ràng buộc của bảng. Cả hai vẫn thử lại mãi khi câu SQL sai, ví dụ thiếu cột. Rating làm việc này ngay trong `AnswerListener`, không phải trong `KafkaConsumerConfig`.
- **Booking và Search trả lời yêu cầu của CP theo đường khác.** Khi database lỗi, `CpRequestListener` trả lỗi "tạm thời không dùng được" cho CP rồi đọc tin tiếp theo. Các tin này không bị kẹt.
- **Shared PMS đã làm đúng**, nên PP có mẫu để làm theo (mục 5).

## 4. Đọc code trước khi sửa

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-4-code-flow.excalidraw.png]]

*Số bước trong hình dùng lại ở các mục dưới. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-4-code-flow.excalidraw|mở bản Excalidraw]]*

### Bước 1: listener nhận tin

[`ReplicaListener.vietnam`, dòng 21-25](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/8083c0f/src/main/java/com/roomscanner/pps/booking/listener/ReplicaListener.java#L21-L25)

```java
@KafkaListener(groupId = "pp-booking-vn", topics = { ..., "pp.catalogue.listing-changed" })
void vietnam(String message) {
	projections.apply(ShardId.VN, message);
}
```

Hàm này không có `try/catch`. Lỗi ở bên trong bay thẳng ra ngoài, và Spring Kafka đưa lỗi đó cho `KafkaConsumerConfig`.

### Bước 2 và 3: service lưu, database từ chối

[`ReplicaProjectionService.saveRoom`, dòng 84-100](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/8083c0f/src/main/java/com/roomscanner/pps/booking/service/ReplicaProjectionService.java#L84-L100) kiểm tin có đủ trường, rồi gọi `replicas.saveRoom`. Service không kiểm độ dài tên. Bảng `room_replica` có `room_name VARCHAR(120)`, nên PostgreSQL trả mã lỗi `22001`: chữ dài hơn cột.

### Bước 4: Spring đổi mã lỗi thành exception

| Chuyện xảy ra | Mã của PostgreSQL | Exception của Spring | Chờ có hết không? |
|---|---|---|---|
| Mất kết nối | `08006` | `DataAccessResourceFailureException` | Có |
| Database đang tắt | `57P01` | `DataAccessResourceFailureException` | Có |
| Hai giao dịch khóa nhau | `40P01` | `PessimisticLockingFailureException` | Có |
| Chữ dài hơn cột | `22001` | `DataIntegrityViolationException` | Không |
| Thiếu giá trị bắt buộc | `23502` | `DataIntegrityViolationException` | Không |
| Bảng thiếu cột | `42703` | `BadSqlGrammarException` | Không, phải sửa code hoặc bảng |

Cả sáu đều là con của **`DataAccessException`**. Đây là gốc của vấn đề.

### Bước 5: chỗ quyết định sai

[`KafkaConsumerConfig.backOff`, dòng 53-61](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/8083c0f/src/main/java/com/roomscanner/pps/booking/config/KafkaConsumerConfig.java#L53-L61)

```java
for (Throwable cause = ex; cause != null; cause = cause.getCause()) {
	if (cause instanceof DataAccessException       // <-- quá rộng: gồm cả sáu dòng ở bảng trên
			|| cause instanceof TransactionException
			|| cause instanceof KafkaSendException) {
		return untilItIsBack;                      // thử lại mãi
	}
}
return null;                                       // dùng mặc định: thử 3 lần rồi bỏ ra
```

Vòng `for` đi từ lỗi ngoài cùng vào lỗi gốc, vì Spring Kafka bọc lỗi thật ở bên trong. Phần này đúng, chỉ có điều kiện `if` là quá rộng.

Ba dòng khác trong [`kafkaErrorHandler`, dòng 28-44](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/8083c0f/src/main/java/com/roomscanner/pps/booking/config/KafkaConsumerConfig.java#L28-L44) cần hiểu:

| Dòng code | Nghĩa |
|---|---|
| `new FixedBackOff(1000, 2)` | Mặc định: lần đầu cộng hai lần thử lại, cách nhau 1 giây |
| `new ExponentialBackOff(1000, 2)` | Chờ 1, 2, 4, 8 giây, tăng tới 60 giây, không có điểm dừng |
| `addNotRetryableExceptions(...)` | Tin sai mẫu thì bỏ ra ngay, không thử lại |

### Bước 6 và 7: bỏ tin ra

`putAside` gửi tin của PP cho `DeadLetters` và lưu tin của đối tác vào bảng quarantine. Sau đó service đọc tin kế tiếp. Phần này đã đúng, không phải sửa.

## 5. Đã sửa chỗ nào, như thế nào

> [!note] Cách đọc
> Đây là code đã nằm trên nhánh `feature/bach/s6-debt-batch` của 5 repo. Link ở bảng "Sửa 3" trỏ tới code **trước khi sửa** để bạn so sánh.

### Sửa 1: thêm một class trả lời "lỗi này có tự hết không?"

Shared PMS đã có class này: [`Failures.willPass`](https://github.com/RMIT-Squad-9-System-Architecture/pms-service/blob/7b108cf/src/main/java/com/roomscanner/pms/common/messaging/Failures.java#L15-L42). Mỗi service của PP có thêm một file `config/Failures.java` theo mẫu đó:

```java
private static final Set<String> PASSING = Set.of("08", "40", "53", "55", "57", "58");

static boolean willPass(Throwable failure) {
	for (Throwable cause = failure; cause != null; cause = cause.getCause()) {
		if (cause instanceof TransientDataAccessException || cause instanceof RecoverableDataAccessException
				|| cause instanceof DataAccessResourceFailureException
				|| cause instanceof CannotCreateTransactionException
				|| cause instanceof TransactionTimedOutException) {   // Booking, Search: thêm KafkaSendException
			return true;
		}
		if (cause instanceof SQLException sql && willPass(sql.getSQLState())) {
			return true;
		}
	}
	return false;
}

private static boolean willPass(String sqlState) {
	return sqlState == null || sqlState.length() == 5 && PASSING.contains(sqlState.substring(0, 2));
}
```

> [!warning] Vì sao lỗi không có mã cũng là lỗi tạm thời?
> Khi kết nối đứt **giữa** giao dịch, Spring thử rollback trên kết nối đã đóng. Bước đó báo lỗi mới "Connection is closed", không có mã, và lỗi này che mất lỗi gốc. Bản sửa đầu tiên coi đó là lỗi lạ, nên bỏ tin ra sau 3 lần. Agent phản biện tìm ra chỗ này trước khi push.

Code kiểm cả tên exception lẫn mã của PostgreSQL. Có lỗi tạm thời mà Spring không có exception riêng, ví dụ `55P03` (chưa lấy được khóa), nên chỉ nhìn tên exception thì sẽ sót.

### Sửa 2: dùng class đó trong `KafkaConsumerConfig`

```java
// Trước khi sửa
handler.setBackOffFunction((message, ex) -> backOff(ex, untilItIsBack));
```

```java
// Sau khi sửa; hàm backOff cũ đã xóa
handler.setBackOffFunction((message, ex) -> Failures.willPass(ex) ? untilItIsBack : null);
```

### Sửa 3: khác nhau ở từng service

| Service | Chỗ sửa | Điểm riêng |
|---|---|---|
| Catalogue | [`KafkaConsumerConfig`, dòng 43](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/9453897/src/main/java/com/roomscanner/pps/catalogue/config/KafkaConsumerConfig.java#L43) | Không có |
| Booking | [`KafkaConsumerConfig`, dòng 55](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/8083c0f/src/main/java/com/roomscanner/pps/booking/config/KafkaConsumerConfig.java#L55) | **Phải giữ `KafkaSendException`** là lỗi thử lại mãi. Bỏ nó thì khi Kafka lỗi, tin bị bỏ ra oan |
| Search | [`KafkaConsumerConfig`, dòng 55](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/59cb5d5/src/main/java/com/roomscanner/pps/search/config/KafkaConsumerConfig.java#L55) | Giữ `KafkaSendException` như Booking |
| Rating | [`KafkaConsumerConfig`, dòng 26](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/blob/0b871ed/src/main/java/com/roomscanner/pps/rating/config/KafkaConsumerConfig.java#L26) | Điều kiện viết ngay trong lambda. Tin hỏng vào bảng quarantine. `AnswerListener` vẫn cách ly dữ liệu trái ràng buộc ngay lần đầu |
| Event | [`KafkaConsumerConfig`, dòng 65](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/blob/331607a/src/main/java/com/roomscanner/pps/eventnotification/config/KafkaConsumerConfig.java#L65) | Bỏ `DataIntegrityViolationException` ở dòng 53, để lỗi dữ liệu cũng được thử 3 lần như bốn service kia |

### Sửa 4: thêm test

Mỗi service có `KafkaConsumerConfigTests` với các trường hợp sau; 5 service có tổng cộng 89 test:

| Test | Kết quả mong đợi |
|---|---|
| Dữ liệu trái ràng buộc của bảng | Bỏ ra sau 3 lần. Test này **đỏ với code hiện nay** |
| Câu SQL sai | Bỏ ra sau 3 lần. Test này **đỏ với code hiện nay** |
| Mất kết nối, hai giao dịch khóa nhau, không mở được giao dịch | Thử 5 lần vẫn không bỏ ra |
| Kết nối đứt giữa giao dịch, lỗi không có mã | Thử 5 lần vẫn không bỏ ra |
| Database tắt lâu, sau đó tin vẫn hỏng | Các lần chờ không tính; tin có đủ 3 lần thử của riêng nó |
| Tin sai mẫu | Bỏ ra ngay |
| Booking, Search: không gửi được tin lên Kafka | Thử 5 lần vẫn không bỏ ra |

**Không phải sửa:** listener, service, bảng, ERD, topic, contract với CP và PMS.

## 6. Đã chạy thử chưa?

Rồi, bằng unit test với lỗi giả. Chưa thử làm đứt PostgreSQL hay Kafka thật.

| Lỗi | Catalogue hiện nay | Event hiện nay | Cả hai sau khi sửa |
|---|---|---|---|
| Mất kết nối, database tắt, khóa nhau, không mở được giao dịch | Thử lại mãi | Thử lại mãi | Thử lại mãi |
| Dữ liệu trái ràng buộc | Thử lại mãi | Bỏ ra sau 1 lần | Bỏ ra sau 3 lần |
| Câu SQL sai | Thử lại mãi | Thử lại mãi | Bỏ ra sau 3 lần |
| Tin sai mẫu | Bỏ ra ngay | Bỏ ra ngay | Bỏ ra ngay |

## 7. Đã chốt phương án B

| | A. Giữ như cũ | B. Tách hai loại lỗi |
|---|---|---|
| Một tin hỏng | Chặn các tin sau trong partition | Bị bỏ ra, tin sau chạy tiếp |
| Database tắt | Chờ, không mất tin | Chờ, không mất tin |
| Code của PP lỗi, tin nào cũng hỏng | Dừng lại chờ sửa, không bỏ tin nào | **Nhiều tin bị bỏ ra**, phải phát lại sau khi sửa |
| Người trực phải làm gì | Tìm partition bị kẹt | Theo dõi `.dlt` và bảng quarantine |
| Khớp D06 §5.1 | Không | Có |

**Chốt B** ngày 30/12. Ban đầu dự định làm ở PR riêng nhưng cùng ngày Luong Chi Bach báo làm luôn, nên code đi cùng các PR của đợt nợ này. Rating có thêm PR #10.

**Tên gọi của giải pháp:** phân loại lỗi, thử lại có giới hạn, rồi đưa vào dead letter queue (`.dlt`). Đây không phải circuit breaker: service chỉ bỏ riêng tin hỏng ra và vẫn chạy tiếp, không ngắt cả đường gọi.

> [!warning] Điều phải chấp nhận khi chọn B
> `.dlt` chỉ ghi vị trí của tin, không ghi nội dung. PP mới có script phát lại cho yêu thích sự kiện (ở `pps-deploy#33`), chưa có cho tin khác. Với tin về phòng, sau khi sửa lỗi thì service nguồn phải gửi lại trạng thái mới nhất, ví dụ anh Nam lưu lại phòng.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/03-pps-catalogue-service-pr-9|I03-RC-05 ở Catalogue]]
- [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/03-pps-booking-service-pr-14|I05-RC-05 ở Booking]]
- [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/03-pps-event-notification-service-pr-10|I06-RC-03 ở Event]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging Integration]]
