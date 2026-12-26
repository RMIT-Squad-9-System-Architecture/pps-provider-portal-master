---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-13 - OwnApplicationInterceptor chặn service mạo danh như thế nào?

> [!abstract] TL;DR
> Khi một service đăng ký vào Eureka, class này mở **nội dung** đơn đăng ký và kiểm mọi cái tên bên trong. Có một tên không phải của service đó thì trả `403`. Nhờ vậy Rating không thể tự nhận là Account để hứng mật khẩu người dùng.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-12-token-states|QA-12]]

**PR:** [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-13-own-application-interceptor.excalidraw]]

> [!tip] Cách nhớ
> Đơn đăng ký giống một **lá thư**. `RegistryAccess` là bảo vệ ở cổng, chỉ đọc tên trên **phong bì** (đường dẫn). `OwnApplicationInterceptor` là người **mở thư ra đọc**. Phong bì ghi "Rating" mà trong thư tự nhận là "Account" thì bị trả lại.

## 2. Hai khái niệm cần biết trước

### 2.1. "User" ở đây là ai

> [!important] Không phải người dùng web
> Đây là tài khoản mà mỗi **service** dùng để đăng nhập vào Eureka, vì Eureka không cho người lạ ghi vào danh bạ.

| | User của web | User của Eureka |
|---|---|---|
| Ai dùng | Chủ khách sạn | Các service (chương trình) |
| Ví dụ | `owner@example.com` | `eureka-rating`, `eureka-account` |
| Đăng nhập vào đâu | Trang web PPS | Eureka |
| Mật khẩu nằm ở đâu | Database, dạng hash | Biến môi trường trên máy chủ |

Vì vậy `getAuthentication()` trong code nghĩa là "service nào đang gửi request này?".

### 2.2. "Mạo danh" là gì

Eureka giống danh bạ điện thoại, mỗi service tự ghi địa chỉ của mình vào. Mạo danh là ghi **tên của service khác** nhưng để **địa chỉ của mình**:

| Tên trong danh bạ | Địa chỉ | |
|---|---|---|
| Account | Máy A | Thật |
| **Account** | **Máy B** | **Giả, thật ra là Rating** |
| Rating | Máy B | Thật |

Gateway tìm "Account", không biết dòng nào giả, nên có thể gửi email và mật khẩu của người dùng sang Máy B. Giống kẻ lừa đảo lưu số của mình dưới tên "Ngân hàng": gọi đúng tên mà gặp sai người.

Bản thân Rating không xấu. Tình huống đáng lo là **hacker chiếm được Rating** và có mật khẩu `eureka-rating`. Nhờ lớp kiểm này, hacker chỉ đăng ký được dưới tên Rating, không giả làm Account được.

## 3. Vì sao phải kiểm bên trong

- Gateway tìm service theo **VIP address** nằm trong nội dung đơn, không theo tên trên đường dẫn.
- Nếu chỉ kiểm đường dẫn, Rating gửi đơn tới đường dẫn của mình nhưng ghi VIP là `account-service` thì vẫn lọt.
- Khi đó Gateway có thể gửi request đăng nhập, kèm mật khẩu, sang Rating.

## 4. Đọc code từng bước

| Bước | Code | Nghĩa |
|---|---|---|
| 1 | [dòng 25](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L25) `context.proceed()` | Để thư viện đọc nội dung request thành object |
| 2 | [dòng 26](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L26) `instanceof InstanceInfo` | Có phải đơn đăng ký không? Không phải thì cho qua |
| 3 | [dòng 27](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L27) `getAuthentication()` | Ai đang gửi? Lấy user đã đăng nhập |
| 4 | [dòng 28](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L28) `has(PEER)`, `has(SHARED)` | Có quyền ghi thay mọi service không? Có thì cho qua |
| 5 | [dòng 29](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L29) `allMatch(owns)` | **Mọi** tên trong đơn đều là của user này không? |
| 6 | [dòng 30](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L30) `ForbiddenException` | Có một tên sai là trả `403`, đơn không vào danh bạ |
| 7 | [dòng 33](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L33) `return body` | Hợp lệ thì chuyển cho Eureka ghi |

> [!question] Đọc điều kiện `if` có ba dấu `!` thế nào cho dễ?
> Dịch thành một câu: "**không** phải PEER, **và không** phải SHARED, **và không** phải mọi tên đều của mình" thì từ chối.

## 5. Hàm `names()` làm gì

Hàm này ([dòng 36-41](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L36-L41)) gom mọi cái tên trong đơn thành một danh sách.

| Bước | Code | Ví dụ |
|---|---|---|
| Lấy 3 ô | `Stream.of(appName, vip, secureVip)` | `rating-service` · `rating-service,account-service` · trống |
| Bỏ ô trống | `filter(names != null)` | Còn 2 ô |
| Tách dấu phẩy | `flatMap(split(","))` | `rating-service` · `rating-service` · `account-service` |
| Bỏ tên rỗng | `filter(!isBlank)` | Vẫn 3 tên |

Phải tách dấu phẩy vì một ô VIP được ghi nhiều tên. Không tách thì có thể giấu `account-service` sau tên thật.

## 6. Bốn loại quyền: READ, APPLICATION, PEER, SHARED

Bốn hằng số trong `RegistryAccess` là **tên các loại thẻ ra vào**. Bản thân chúng chỉ là chữ; `SecurityConfig` gắn thẻ cho từng user lúc khởi động, sau đó code dùng `has()` và `owns()` để xem user cầm thẻ nào.

| Thẻ | Được làm gì | Ai cầm | Kiểm bằng |
|---|---|---|---|
| `READ` | Chỉ xem danh bạ | 7 service, Gateway, CP (nếu bật) | `has()` |
| `APPLICATION:<tên>` | Đăng ký, điểm danh, rời danh bạ, **chỉ với tên của mình** | Từng service, ví dụ `APPLICATION:rating-service` | `owns()` |
| `PEER` | Mọi việc, nhưng phải gọi **từ địa chỉ của bản Eureka còn lại** | User `eureka-peer` | `has()` và địa chỉ gọi tới |
| `SHARED` | Mọi việc, từ mọi nơi | User dùng chung cũ | `has()` |

- **Vì sao `APPLICATION:` có dấu hai chấm ở cuối:** đây là phần đầu, code nối thêm tên phía sau ([SecurityConfig:48](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L48)). Có dấu `*` thì khớp mọi tên bắt đầu như vậy: CP cầm `APPLICATION:CP-*`, nên đăng ký được `cp-search` nhưng không được `account-service`.
- **Vì sao PEER được ghi tên của mọi service:** hai bản Eureka chép danh bạ cho nhau, nên bản này phải ghi hộ service đã đăng ký ở bản kia.
- **Vì sao SHARED nguy hiểm:** ai có mật khẩu này thì mạo danh được mọi service. Nó chỉ để dùng tạm khi các service chuyển sang user riêng. Xong thì xóa `EUREKA_USERNAME` và `EUREKA_PASSWORD`; còn bật thì Discovery ghi cảnh báo vào log lúc khởi động.

Khai báo ở [RegistryAccess:29](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L29); gắn thẻ ở [SecurityConfig:45](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L45).

## 7. Ví dụ kết quả

| Ai gửi | Tên trong đơn | Kết quả |
|---|---|---|
| `eureka-rating` | `rating-service` | Cho qua |
| `eureka-rating` | `rating-service`, VIP `account-service` | `403` |
| `eureka-rating` | VIP `rating-service,account-service` | `403` |
| `eureka-cp` | `cp-search` | Cho qua |
| `eureka-cp` | `cp-search`, VIP `account-service` | `403` |

Các ca này đều có test: [RegistryAccessTests:62](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/RegistryAccessTests.java#L62) và [RegistryAccessTests:104](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/RegistryAccessTests.java#L104).

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow|QA-08 Luồng bên trong repo Discovery]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security & Resilience]]
