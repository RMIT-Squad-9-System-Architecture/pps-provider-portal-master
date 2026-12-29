---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-02 Key PayPal sai]
created: 2026-12-27
updated: 2026-12-27
---
# 💬 QA-02 - RC-01 của Booking#7: key PayPal sai thì chuyện gì xảy ra?

> [!abstract] TL;DR
> Nếu mình đưa nhầm key PayPal lên server, khách bị hủy đơn sẽ **không nhận lại được tiền**, và **không ai trong team được báo**. Số tiền đó vẫn nằm trong tài khoản PayPal của RoomScanner. Khi mình sửa key và deploy lại, hệ thống tự trả tiền cho khách.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|RC-01]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

> [!info] Đã sửa ngày 28/12
> Note này mô tả code **trước khi sửa** (`647d4db`). Bản đã sửa: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-06-rc-01-wrong-key|QA-06 RC-01: key sai]]. Việc 1 và 3 ở mục 14 đã làm; việc 2 (thử key lúc khởi động) chưa làm.

Phần A kể chuyện gì xảy ra, không có code. Phần B chỉ ra chuyện đó nằm ở đâu trong code. Phần C là việc cần làm.

## Phần A. Chuyện gì xảy ra?

### 1. Câu chuyện của chị Lan

1. Chị Lan đặt phòng và trả **243 USD** qua PayPal. Số tiền này vào **tài khoản PayPal của RoomScanner**.
2. Khách sạn không nhận được khách, nên lễ tân hủy đơn. RoomScanner phải trả lại chị Lan 243 USD.
3. Việc trả tiền do **Booking** làm. Booking là phần mềm của team mình, chuyên xử lý đơn đặt phòng.
4. Booking phải đăng nhập vào PayPal thì mới ra lệnh trả tiền được. **Key** chính là tên đăng nhập và mật khẩu của Booking ở PayPal.
5. Hôm deploy, Bách dán key bị thiếu một ký tự. PayPal không cho Booking đăng nhập, nên lệnh trả tiền không được gửi đi.

**Kết quả:** chị Lan chờ mãi không thấy tiền về. Lễ tân mở đơn ra thì thấy "Đang hoàn tiền", nên tưởng hệ thống vẫn đang làm việc bình thường.

Xem kỹ bước đăng nhập: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-paypal-login-flow|QA-03 Booking đăng nhập PayPal như thế nào]].

### 2. 243 USD của chị Lan đang ở đâu?

| Thời điểm | 243 USD nằm ở đâu |
|---|---|
| Chị Lan vừa trả tiền | Tài khoản PayPal của RoomScanner |
| Đơn bị hủy, key **đúng** | Về lại chị Lan |
| Đơn bị hủy, key **sai** | **Vẫn ở tài khoản PayPal của RoomScanner**, chị Lan chưa nhận được |
| Bách sửa key và deploy lại | Về lại chị Lan, lễ tân không phải làm gì thêm |

**Ai chịu thiệt?** Chị Lan, vì chị đã bị hủy phòng mà chưa được trả tiền. RoomScanner không mất đồng nào, nhưng đang giữ tiền đáng lẽ phải trả cho khách.

Hiện dự án dùng **PayPal Sandbox**, tức là môi trường tập với tiền giả, nên chưa có khách thật nào bị ảnh hưởng.

### 3. Vì sao không ai phát hiện sớm?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key-v2.excalidraw.png]]

*Key sai trông giống hệt key đúng. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key-v2.excalidraw|mở bản Excalidraw]]*

| Ngày | Chuyện xảy ra | Bách có biết key sai không? |
|---|---|---|
| Thứ Hai | Bách deploy với key bị thiếu ký tự. Booking khởi động, thấy *có* key nên ghi vào nhật ký là mọi thứ ổn. Booking không thử xem key có đăng nhập được không | Không |
| Thứ Ba, Thứ Tư | Khách vẫn đặt phòng bình thường, vì đặt phòng không cần Booking đăng nhập PayPal | Không |
| Thứ Năm | Đơn của chị Lan bị hủy. Đây là lần đầu Booking đăng nhập PayPal, và bị từ chối | Không, trừ khi Bách tự mở nhật ký ra đọc |
| Các ngày sau | Cứ mỗi phút Booking thử lại bằng chính key sai đó, và lại bị từ chối | Không |

**Comment RC-01 nói đúng điều này:** key đã sai từ Thứ Hai, nhưng Booking không báo cho ai.

### 4. Những câu hỏi hay gặp

**Chị Lan có mất luôn 243 USD không?**
Không. Chị Lan nhận tiền trễ. Booking đã ghi lại là "còn nợ chị Lan 243 USD", nên khi key được sửa, Booking tự trả.

**RoomScanner có lỡ trả chị Lan hai lần không?**
Không. Mỗi lần hoàn tiền có một mã riêng. Booking gửi lại nhiều lần nhưng luôn dùng cùng một mã, nên PayPal biết đó là cùng một việc và chỉ trả một lần.

**Khách khác có đặt phòng được không?**
Được. Key sai chỉ ảnh hưởng tới việc trả lại tiền cho khách bị hủy đơn.

**Lễ tân có tự xử lý được không?**
Không. Nút "Gửi lại hoàn tiền" chỉ hiện khi đơn báo "Hoàn tiền thất bại". Ở đây đơn báo "Đang hoàn tiền", nên lễ tân không có nút để bấm.

**Có phải chờ sửa xong mới được merge PR không?**
Không. Bách chỉ cần thử key trước khi đưa lên server. Key đúng thì chuyện của chị Lan không xảy ra.

## Phần B. Chuyện đó nằm ở đâu trong code?

### 5. Bản đồ các file

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-2-code-map.excalidraw.png]]

*File nào gọi file nào. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-2-code-map.excalidraw|mở bản Excalidraw]]*

Mỗi ô là một file, trừ ô bảng `payment_operation` và ô PayPal. Năm bước dưới đây đi theo số trên hình, bước 6 là phần lặp lại.

Trước khi đọc, cần biết bốn từ:

| Từ trong code | Nghĩa |
|---|---|
| `clientId`, `clientSecret` | Tên đăng nhập và mật khẩu của Booking ở PayPal. Hai cái này gộp lại là "key" |
| `token` | Tấm vé PayPal phát cho Booking sau khi đăng nhập thành công. Booking phải đưa vé này mỗi khi ra lệnh trả tiền |
| `401` | Mã PayPal trả về khi không chấp nhận key hoặc vé |
| `throw` (ném lỗi) | Hàm đang chạy dừng lại ngay và báo lỗi cho hàm đã gọi nó |

### 6. Bước 1: Booking khởi động và chỉ kiểm xem có key hay không

File [`PayPalConfig.java`, dòng 19-27](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/main/java/com/roomscanner/pps/booking/client/PayPalConfig.java#L19-L27). Đây là chuyện của **Thứ Hai**.

```java
PayPalClient simulated = new SimulatedPayPalClient();   // PayPal giả, dùng khi không có key
if (clientId.isBlank() || clientSecret.isBlank()) {     // tên hoặc mật khẩu bị bỏ trống?
	log.warn("... refunds are simulated, no money moves");
	return simulated;                                   // bỏ trống thì dùng PayPal giả
}
log.info("Refunds go to {}", baseUrl);                  // không trống thì ghi "mọi thứ ổn"
PayPalClient payPal = new HttpPayPalClient(baseUrl, clientId, clientSecret);
```

- Hàm `isBlank()` chỉ trả lời câu hỏi "ô này có bị bỏ trống không?". Bách gõ bừa `abc` thì ô vẫn không trống, nên Booking vẫn cho là ổn.
- Dòng cuối chỉ **cất key vào bộ nhớ** để dùng sau. Booking chưa liên lạc với PayPal ở bước này.

### 7. Bước 2: Lễ tân hủy đơn, Booking ghi lại khoản cần trả

File [`BookingCancellation.java`, dòng 42](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/main/java/com/roomscanner/pps/booking/service/BookingCancellation.java#L42) gọi hàm `startRefund` trong [`EscrowRepository.java`, dòng 20-42](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/main/java/com/roomscanner/pps/booking/repository/EscrowRepository.java#L20-L42). Đây là chuyện của **Thứ Năm**. Hàm này ghi hai thứ vào database:

1. Đơn của chị Lan chuyển sang `REFUND_PENDING`. Màn hình của lễ tân hiện chữ này là "Đang hoàn tiền".
2. Bảng `payment_operation` có thêm một dòng: cần trả 243 USD cho đơn này, trạng thái `REQUESTED` (mới, chưa làm).

Booking **chưa gọi PayPal** ở bước này. Team làm vậy để lễ tân vẫn hủy được đơn khi PayPal đang hỏng. Đổi lại, lúc lễ tân bấm hủy, màn hình chưa thể biết là việc trả tiền sẽ bị kẹt.

### 8. Bước 3: Booking tự lấy khoản cần trả ra làm

File [`EscrowService.java`, dòng 49-56](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/main/java/com/roomscanner/pps/booking/service/EscrowService.java#L49-L56). Đoạn này tự chạy liên tục, không cần ai bấm.

```java
public void sendNew()   { send(Status.REQUESTED); }   // mỗi giây: làm các khoản mới
public void reconcile() { send(Status.UNKNOWN);   }   // mỗi phút: làm lại các khoản chưa rõ kết quả
```

Khoảng một giây sau khi lễ tân hủy đơn, `sendNew()` thấy khoản 243 USD của chị Lan và bắt đầu trả.

### 9. Bước 4: Booking đăng nhập PayPal và bị từ chối

File [`HttpPayPalClient.java`](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/main/java/com/roomscanner/pps/booking/client/HttpPayPalClient.java#L42-L92). Hàm `refund` làm hai việc: **xin vé** trước, **ra lệnh trả tiền** sau.

```java
public String refund(Refund refund) {
	String bearer = bearer();    // dòng 43: xin vé. Key sai thì hàm dừng ngay tại đây
	try {
		// dòng 46: đưa vé, ra lệnh trả 243 USD. Key sai thì không bao giờ tới được dòng này
	}
	catch (HttpClientErrorException ex) {
		// dòng 56: xử lý khi PayPal từ chối lệnh trả tiền
	}
	...
}
```

Hàm `bearer()` ở dòng 77-92 là chỗ xin vé:

```java
Map<?, ?> answer = http.post()
	.uri("/v1/oauth2/token")                                          // địa chỉ xin vé của PayPal
	.headers(headers -> headers.setBasicAuth(clientId, clientSecret)) // Booking đưa key ra
	...
	.retrieve()
	.body(Map.class);   // key sai: PayPal trả 401, hàm ném lỗi và dừng ở đây
token = ...             // key đúng mới chạy tới đây để cất vé
```

**Vì sao code không xử lý được lỗi này?** Đoạn `catch` ở dòng 56 chỉ bắt lỗi xảy ra **bên trong** `try`. Lệnh xin vé ở dòng 43 nằm **bên ngoài** `try`, nên lỗi "key sai" đi thẳng ra ngoài, không được ghi rõ là do key.

### 10. Bước 5: Booking ghi nhầm nguyên nhân

File [`PayPalGateway.java`, dòng 55-69](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/main/java/com/roomscanner/pps/booking/client/PayPalGateway.java#L55-L69) nhận lỗi từ bước 4, rồi quyết định khoản tiền đang ở tình trạng nào:

| Chuyện xảy ra với PayPal | Bảng `payment_operation` ghi | Lễ tân thấy |
|---|---|---|
| PayPal đã trả tiền cho khách | `SUCCEEDED` | Đã hoàn tiền |
| PayPal nhận lệnh nhưng từ chối trả khoản này | `FAILED` | Hoàn tiền thất bại, có nút để thử lại |
| Booking không biết PayPal đã trả hay chưa, ví dụ mất mạng giữa chừng | `UNKNOWN` | Đang hoàn tiền |
| **Key sai** | `UNKNOWN`, **giống hệt mất mạng** | Đang hoàn tiền |

Có một trường hợp nữa: PayPal vừa lỗi nhiều lần liên tiếp thì Booking tạm ngừng gọi khoảng 30 giây. Trong lúc đó khoản tiền giữ nguyên trạng thái.

Nhật ký lúc này ghi `No answer of PayPal for ...`, nghĩa là "PayPal không trả lời". Câu này **sai sự thật**: PayPal đã trả lời là key sai. Chữ `invalid_client` nằm ở cuối dòng mới cho biết nguyên nhân thật, nên người đọc rất dễ tưởng là lỗi mạng.

### 11. Bước 6: Booking thử lại mãi

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-3-refund-states.excalidraw.png]]

*Khoản hoàn tiền đi qua những trạng thái nào. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-3-refund-states.excalidraw|mở bản Excalidraw]]*

Khoản của chị Lan nằm ở ô `UNKNOWN`. Mỗi phút Booking thử trả lại một lần:

- **Nếu nguyên nhân là mất mạng**, thử lại là đúng. Có mạng lại thì tiền về tới chị Lan.
- **Nếu nguyên nhân là key sai**, thử lại bao nhiêu lần cũng bị từ chối. Phải có người sửa key.

### 12. Cả câu chuyện trong một hình

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-4-full-story.excalidraw.png]]

*Cả câu chuyện: từ lúc hủy đơn tới lúc bị kẹt. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-4-full-story.excalidraw|mở bản Excalidraw]]*

Mũi tên xám là lệnh trả tiền đi từ Booking tới PayPal. Mũi tên đỏ là lỗi "key sai" đi ngược về. Lỗi về tới lễ tân thì chỉ còn là chữ "Đang hoàn tiền".

## Phần C. Cần làm gì?

### 13. Việc của Bách, trước khi merge

Chạy lệnh thử key ở bước 3 của [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets|Cấu hình và secret]]. Lệnh này đăng nhập thử vào PayPal bằng key của mình:

- In ra `200`: key đúng, đưa lên server được.
- In ra `401`: key sai, đừng đưa lên. Hỏi Lam để lấy lại key.

### 14. Việc của anh Hải, làm sau khi merge cũng được

**Việc 1: khi PayPal từ chối key, ghi nhật ký nói thẳng là key sai.** Thêm vào hàm `bearer()`:

```java
catch (HttpClientErrorException.Unauthorized ex) {
	log.error("PayPal rejected PAYPAL_CLIENT_ID or PAYPAL_CLIENT_SECRET: refunds wait until the key is fixed");
	throw ex;   // vẫn báo lỗi tiếp, để khoản của chị Lan được giữ lại và trả sau
}
```

**Việc 2: đăng nhập thử ngay khi Booking khởi động.** Như vậy Bách biết key sai từ Thứ Hai, trước khi có khách nào bị ảnh hưởng. Sửa trong `PayPalConfig`:

```java
try {
	payPal.bearer();                             // đăng nhập thử
	log.info("Refunds go to {}", baseUrl);       // đăng nhập được mới ghi "ổn"
}
catch (RuntimeException ex) {
	log.error("PayPal login failed at startup, refunds will wait: {}", ex.toString());
}
```

Đăng nhập thử thất bại thì Booking **vẫn phải khởi động**, vì khách khác vẫn cần đặt phòng. Đoạn `catch` ở trên lo việc đó. Để gọi được `bearer()` từ file này, anh Hải bỏ chữ `private` trước hàm và khai báo biến `payPal` kiểu `HttpPayPalClient`.

**Việc 3: thêm một test cho trường hợp key sai.** [Test hiện có](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/test/java/com/roomscanner/pps/booking/client/HttpPayPalClientTests.java#L55) luôn giả định đăng nhập thành công.

> [!note] Tôi đã kiểm tới đâu
> Tôi chạy các file PayPal của Booking (commit `647d4db`) trên laptop với key giả, gọi tới PayPal Sandbox. PayPal trả `401`, và nhật ký ghi đúng như mục 10. Tôi chưa thử trên server. Code ở mục 14 là gợi ý, tôi chưa chạy thử.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/03-verify-on-main|Kiểm trên main]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a: khi PayPal lỗi]]
