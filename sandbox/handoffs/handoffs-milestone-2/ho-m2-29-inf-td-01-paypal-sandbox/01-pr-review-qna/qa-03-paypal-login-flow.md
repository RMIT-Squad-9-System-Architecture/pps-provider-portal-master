---
id: HO-M2-29
tags: [handoffs, milestone-2, code-review, qna, pps]
aliases: [QA-03 Luồng đăng nhập PayPal]
created: 2026-12-27
updated: 2026-12-28
---
# 🔑 QA-03 - Booking đăng nhập PayPal như thế nào?

> [!abstract] TL;DR
> Booking không dùng key để hoàn tiền. Nó dùng key để **xin một tấm vé**, rồi dùng vé đó để hoàn tiền. Key thiếu một ký tự thì PayPal không phát vé, nên Booking không gửi được lệnh trả tiền, và khách chưa nhận lại được tiền.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key|QA-02 Key PayPal sai]]

**PR:** [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|RC-01]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Toàn cảnh: hai chặng

Chị Lan đã trả 243 USD vào tài khoản PayPal của RoomScanner. Đơn của chị bị hủy, nên Booking phải ra lệnh cho PayPal chuyển 243 USD từ tài khoản đó về lại chị Lan.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-1-key-and-token.excalidraw.png]]

*Hình 1. Đưa key lấy vé, rồi dùng vé để hoàn tiền. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-1-key-and-token.excalidraw|mở bản Excalidraw]]*

Giống vào rạp phim: đưa giấy tờ ở quầy để lấy vé, sau đó chỉ cần đưa vé cho người soát cửa. Cách này có tên là **OAuth 2.0 Client Credentials**, tức là một phần mềm tự đăng nhập, không có người gõ mật khẩu.

**Vì sao Booking không gửi key trong mọi yêu cầu?** Key không tự hết hạn. Ai lấy được key thì dùng được cho tới khi mình đổi key. Vé thì tự hết hạn sau vài giờ, nên ai lấy được vé cũng chỉ dùng được một lúc. Vì vậy Booking chỉ gửi key khi cần xin vé.

## 2. Key được đóng gói và gửi đi ra sao?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-2-pack-the-key.excalidraw.png]]

*Hình 2. Key được đóng gói thế nào trước khi gửi đi. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-2-pack-the-key.excalidraw|mở bản Excalidraw]]*

Yêu cầu đăng nhập thật sự gửi qua mạng, với key giả `id` và `secret`:

```http
POST /v1/oauth2/token HTTP/1.1
Host: api-m.sandbox.paypal.com
Authorization: Basic aWQ6c2VjcmV0
Content-Type: application/x-www-form-urlencoded

grant_type=client_credentials
```

| Dòng | Nghĩa |
|---|---|
| `POST /v1/oauth2/token` | Tới quầy phát vé |
| `Authorization: Basic ...` | Key đã đóng gói. Code: `setBasicAuth(clientId, clientSecret)` |
| `grant_type=client_credentials` | "Tôi là một phần mềm, tôi xin vé bằng key của mình" |

## 3. Key đúng: đi hết hai chặng

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-3-login-ok.excalidraw.png]]

*Hình 3. Key đúng: xin vé trước, hoàn tiền sau. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-3-login-ok.excalidraw|mở bản Excalidraw]]*

PayPal trả lời ở bước 4 như sau:

```json
{ "access_token": "A21AA...", "token_type": "Bearer", "expires_in": 32400 }
```

Code nằm trong [`bearer()`, dòng 77-92](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/main/java/com/roomscanner/pps/booking/client/HttpPayPalClient.java#L77-L92):

| Bước trong hình | Dòng code |
|---|---|
| 2. Gửi key | Dòng 80-85 |
| 4. Đọc câu trả lời | Dòng 86 |
| 5. Cất vé | Dòng 87-89 |
| 6. Dùng vé để hoàn tiền | Dòng 46-54, `setBearerAuth(bearer)` |

`Basic` và `Bearer` là hai kiểu chứng minh: **Basic** là đưa tên và mật khẩu, **Bearer** là "ai cầm vé này thì được vào".

## 4. Key sai: dừng ở bước 4

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-4-login-rejected.excalidraw.png]]

*Hình 4. Key sai: dừng ngay ở bước xin vé. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-4-login-rejected.excalidraw|mở bản Excalidraw]]*

Tôi gọi thử PayPal Sandbox bằng key giả thiếu một ký tự, nhận được đúng như sau:

```http
HTTP/1.1 401 Unauthorized
{"error":"invalid_client","error_description":"Client Authentication failed"}
```

Khi gặp `401`, `.retrieve()` ở dòng 85-86 **ném lỗi**. Các dòng 87-89 không chạy nên không có vé. Quay về `refund()`, dòng 43 cũng dừng, nên dòng 46 không được gọi. PayPal chưa hề nhận được lệnh trả tiền cho chị Lan. **243 USD vẫn nằm trong tài khoản PayPal của RoomScanner, còn chị Lan thì chưa nhận được tiền.**

## 5. Vé được dùng lại thế nào?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-5-token-lifecycle.excalidraw.png]]

*Hình 5. Một vé dùng cho nhiều lần hoàn tiền. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-5-token-lifecycle.excalidraw|mở bản Excalidraw]]*

- **Nếu buổi sáng có 10 khách cần trả tiền, Booking chỉ đăng nhập PayPal một lần.** Khách đầu tiên dùng vé mới xin, 9 khách sau dùng lại vé đó.
- Thời hạn do PayPal quyết định trong `expires_in`. Số 32.400 giây (9 giờ) là số trong test của anh Hải.
- **Cái bẫy:** nếu ai đó đổi key trên PayPal mà quên báo Bách, Booking có thể vẫn trả tiền được nhờ vé cũ. Vài giờ sau vé hết hạn, Booking dùng key cũ để xin vé mới và bị từ chối. Lúc đó rất khó đoán ra là do việc đổi key từ mấy tiếng trước.

## 6. Hai loại 401

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-6-two-kinds-of-401.excalidraw.png]]

*Hình 6. Cùng là 401 nhưng hai chuyện khác nhau. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-6-two-kinds-of-401.excalidraw|mở bản Excalidraw]]*

Anh Hải đã xử lý đúng loại bên trái: [dòng 59](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/blob/647d4db/src/main/java/com/roomscanner/pps/booking/client/HttpPayPalClient.java#L59) bỏ vé cũ. Loại bên phải chưa được xử lý, và đó là RC-01.

## 7. Vì sao không ai biết là key sai?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-7-lost-message.excalidraw.png]]

*Hình 7. Câu "key sai" bị mất dần trên đường về. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-03-7-lost-message.excalidraw|mở bản Excalidraw]]*

Dòng log duy nhất còn dấu vết, lấy từ lần chạy thử:

```text
WARN PayPalGateway -- No answer of PayPal for DEMO-ESCROW_REFUND-1: ...HttpClientErrorException$Unauthorized:
401 Unauthorized: "{"error":"invalid_client","error_description":"Client Authentication failed"}"
```

Đầu dòng ghi "PayPal không trả lời", nhưng thật ra PayPal đã trả lời là key sai. Chữ `invalid_client` ở cuối dòng cho biết điều đó. **Mẹo:** nghi key sai thì tìm chữ `invalid_client` trong log của Booking.

## 8. Tóm lại

| Câu hỏi | Trả lời |
|---|---|
| Key dùng để làm gì? | Xin vé |
| Vé dùng để làm gì? | Hoàn tiền |
| Key được dùng lần đầu khi nào? | Khi có khoản hoàn đầu tiên, không phải lúc khởi động |
| Key sai thì dừng ở đâu? | Ở bước xin vé, trước khi gửi yêu cầu hoàn tiền |
| Biết key sai bằng cách nào? | Thử key trước khi deploy, theo [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets\|Cấu hình và secret]] |

> [!note] Mức độ kiểm chứng
> **Key sai:** đã chạy code thật của Booking `647d4db` trên laptop, gọi PayPal Sandbox bằng key giả. **Key đúng:** dựa vào code và 5 test của anh Hải đã qua trên CI, dùng PayPal giả; key thật đã thử ngày 28/12 và đăng nhập được. Cách PayPal kiểm key bên trong là mô tả đơn giản, không phải tài liệu nội bộ của họ.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-02-wrong-paypal-key|QA-02: key PayPal sai thì chuyện gì xảy ra?]]
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a: khi PayPal lỗi]]
