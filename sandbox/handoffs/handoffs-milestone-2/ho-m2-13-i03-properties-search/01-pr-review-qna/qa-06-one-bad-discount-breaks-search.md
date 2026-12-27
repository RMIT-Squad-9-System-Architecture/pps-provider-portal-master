---
id: HO-M2-13
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I03
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-06 - RC-01 của Search#5: vì sao một gói giảm giá hỏng làm mất cả danh sách phòng?

> [!abstract] TL;DR
> Khách tìm được 20 phòng, một phòng có gói giảm giá **ghi sai tên trường**, và khách không thấy phòng nào. Search nên **kiểm dữ liệu lúc nhận**, và khi trả lời thì **chỉ bỏ phần hỏng** chứ không bỏ cả danh sách. Mức: nên sửa.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-05-correlation-id|QA-05]]

**PR:** [pps-search-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/06-pps-search-service-pr-5|RC-01]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-06-one-bad-discount-breaks-search.excalidraw]]

## 2. "Hỏng" ở đây nghĩa là gì?

Là phần giảm giá trong tin **không đúng mẫu** mà Search chờ đọc. Lễ tân tạo gói đúng, database của Catalogue cũng đúng, chỉ tin gửi sang bị ghi sai.

```text
Search chờ:       "discountPolicy": { "packageId": "1000...", "name": "Early Bird", "percent": 10 }
Catalogue gửi:    "discountPolicy": { "policyId":  "1000...", "name": "Early Bird", "percentOff": 10 }
```

Search tìm `packageId` mà không thấy, nên không biết đây là gói nào.

| Kiểu sai | Ví dụ | Đang xảy ra? |
|---|---|---|
| **Sai tên trường** | `policyId` thay cho `packageId` | **Có**, đây là I04-RC01 |
| Thiếu trường | Không có `percent` | Chưa, nhưng có thể gặp khi sửa code sau này |
| Sai kiểu | `percent` là chữ `"mười"` thay vì số | Chưa |

Từ đây, "gói hỏng" trong note này nghĩa là một trong ba kiểu trên.

## 3. Chuyện gì xảy ra với khách?

Thử hình dung một khách mở Customer Portal, tìm phòng ở Sài Gòn cho cuối tuần. Hệ thống có 20 phòng phù hợp. Trong đó tin về phòng Lotus ghi gói giảm giá sai tên trường, 19 phòng kia hoàn toàn bình thường.

Điều ai cũng mong là khách thấy 20 phòng, cùng lắm Lotus không hiện nhãn giảm giá. Thực tế thì khách **không thấy phòng nào**. Bên CP còn nhận câu trả lời "yêu cầu của bạn sai mẫu", trong khi họ gửi đúng. Họ sẽ mất công tìm lỗi trong code của họ, còn lỗi thì nằm bên mình.

Giống như đi siêu thị, một món bị mờ mã vạch mà thu ngân từ chối tính tiền cả giỏ, rồi bảo tại khách.

## 4. Vì sao Search lại yếu ở chỗ này?

Search không tự có dữ liệu phòng. Catalogue nhắn sang qua Kafka, Search chép lại một bản để trả lời cho nhanh. Nên có hai thời điểm quan trọng: **lúc chép vào** và **lúc đọc ra**.

- **Lúc chép vào**, Search kiểm rất kỹ tên phòng, giá, số lượng. Riêng gói giảm giá thì cất nguyên khối, không nhìn bên trong.
- **Lúc đọc ra**, Search mới mở khối đó. Không thấy trường cần đọc thì báo lỗi, và lỗi này làm dừng cả lượt tìm.

Nói cách khác, thứ hỏng được cho qua cửa, rồi vỡ ra đúng lúc khách đang chờ.

## 5. Đi theo code

| Bước | Code | Chuyện gì xảy ra |
|---|---|---|
| 1. Nhận tin về phòng | [`ProjectionListener:144-153`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/service/ProjectionListener.java#L144-L153) | Các trường khác thiếu là báo lỗi ngay. Riêng dòng 151 chỉ hỏi "có phải một khối không", rồi cất |
| 2. Khách tìm | [`SearchService:139-143`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/service/SearchService.java#L139-L143) | Lấy các phòng phù hợp từ database |
| 3. Đọc từng phòng | [`SearchRepository:191-206`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/repository/SearchRepository.java#L191-L206) | Tới Lotus thì mở gói giảm giá |
| 4. **Vỡ ở đây** | [`SearchRepository:209-215`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/repository/SearchRepository.java#L209-L215) | Không có `packageId`, đổi chuỗi rỗng thành mã nên báo `IllegalArgumentException`. 19 phòng kia bị bỏ theo |
| 5. Hiểu nhầm | [`CpRequestListener:84-88`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/service/CpRequestListener.java#L84-L88) | Thấy `IllegalArgumentException` thì mặc định là CP gửi sai, nên trả `INVALID_REQUEST` |
| 6. Hậu quả phụ | [`KafkaConsumerConfig`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/config/KafkaConsumerConfig.java) | Yêu cầu đúng của CP bị ghi vào bảng `message_quarantine`, như thể là tin hỏng |

Mấu chốt ở bước 5: cùng một loại lỗi mang hai nghĩa, "CP gửi sai" và "dữ liệu của mình hỏng". Code chỉ nghĩ tới nghĩa đầu.

Event Notification cũng hỏi Search theo đường này để lấy hai provider tốt nhất, nên có thể gặp lỗi tương tự.

## 6. Có phải lỗi của Search không?

Phải tách hai chuyện:

| | Ai sửa | Vì sao |
|---|---|---|
| Gói giảm giá bị ghi sai tên | **Catalogue#4** (I04-RC01) | Đây là nguyên nhân ngay lúc này. Search đang đọc đúng tên theo D06 |
| Một gói hỏng làm mất cả danh sách | **Search#5** (mục này) | Sửa Catalogue xong thì hết lỗi trước mắt, nhưng lần sau dữ liệu hỏng vì lý do khác thì khách lại mất cả danh sách |

## 7. Nên sửa thế nào?

**Lớp 1, kiểm ngay lúc nhận** ở `ProjectionListener`. D06 §5.1 cũng yêu cầu tin sai mẫu phải đưa vào `.dlt` ngay:

```java
private static String discount(JsonNode payload) {
	JsonNode discount = payload.path("discountPolicy");
	if (!discount.isObject()) {
		return null;
	}
	id(discount, "packageId");
	text(discount, "name");
	if (!discount.path("percent").isNumber()) {
		throw new IllegalArgumentException("percent is missing");
	}
	return discount.toString();
}
```

Search đã có sẵn đường đưa tin lỗi vào `.dlt`, nên chỉ cần báo lỗi đúng lúc.

**Lớp 2, đọc hỏng thì bỏ qua phần hỏng** ở `SearchRepository.discount`: ghi log kèm mã phòng, trả `null`, tức là coi như phòng không giảm giá.

Có lớp 2 thì dữ liệu hỏng không còn bị báo nhầm thành `INVALID_REQUEST`. Mã đó trở về đúng nghĩa: CP gửi sai.

> [!note] Cái giá của lớp 1
> Tin vào `.dlt` thì **cả** thay đổi của phòng đó chưa được áp dụng, kể cả giá mới. Khách tạm thấy thông tin cũ cho tới khi đội mình xử lý. Vẫn tốt hơn mất cả danh sách, nhưng cần có người để ý `.dlt`.

> [!note] Mức độ kiểm chứng
> Rút ra từ việc đọc code Search `e1a11b5`. Chưa chạy thử. Con số 20 phòng chỉ là ví dụ; lỗi xảy ra khi phòng hỏng nằm trong kết quả của lượt tìm đó. Đoạn code ở mục 7 là gợi ý, chưa biên dịch.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/qa-02-discount-code-flow|QA-02 của I04: vì sao Catalogue ghi sai tên]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 §5.1 Phân loại lỗi]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/06-pps-search-service-pr-5|Comment Search#5]]
