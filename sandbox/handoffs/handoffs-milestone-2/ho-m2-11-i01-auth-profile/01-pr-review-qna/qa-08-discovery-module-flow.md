---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-08 - Luồng dữ liệu bên trong repo Discovery đi qua các file nào?

> [!abstract] TL;DR
> Repo chỉ có 5 file Java. Lúc khởi động, cấu hình được đổi thành danh sách user và luật kiểm; lúc chạy, mỗi request đi qua các luật đó rồi mới tới thư viện Eureka.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-07-discovery-data-flow|QA-07 Luồng giữa các service]]

**PR:** [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow.excalidraw]]

> [!tip] Cách nhớ
> Repo này giống **bảo vệ đứng trước danh bạ**. Danh bạ là thư viện Eureka có sẵn; code của repo chỉ lo ai được vào và được sửa dòng nào.

## 2. File nào làm gì

| File | Vai trò | Chỗ cần đọc |
|---|---|---|
| `DiscoveryServiceApplication` | Bật Eureka server, đặt TTL tra tên máy ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-06-dns-cache-ttl\|QA-06]]) | `main()` dòng 13 |
| `application*.yaml` | Khai user nào được đăng ký service nào; chu kỳ dọn instance | `pps.discovery`, `eureka.server` |
| `config/DiscoveryUsers` | Đọc cấu hình thành object, thiếu mật khẩu thì không cho khởi động | `required()` dòng 48 |
| `config/SecurityConfig` | Nối mọi thứ: tạo user, gắn `RegistryAccess`, gắn interceptor | dòng 33, 45, 71 |
| `config/RegistryAccess` | Quyết định request có được phép không | `allowed()` dòng 60 |
| `config/OwnApplicationInterceptor` | Đọc nội dung đăng ký, kiểm tên bên trong | `aroundReadFrom()` dòng 24 |

Repo không có controller, service hay repository như các service nghiệp vụ, vì REST API và phần lưu danh bạ đều nằm trong thư viện Eureka. Repo cũng không có database.

## 3. Lúc khởi động (phần A)

1. Biến môi trường như `EUREKA_ACCOUNT_PASSWORD` được điền vào `application.yaml`.
2. `DiscoveryUsers` nhận cấu hình và kiểm: thiếu mật khẩu của service, Gateway hay peer thì dừng ngay.
3. `discoveryUserDetails()` đổi mỗi user thành tài khoản kèm quyền, ví dụ `eureka-account` có `READ` và `APPLICATION:account-service`.
4. `RegistryAccess` lấy tên máy của peer từ địa chỉ peer trong cấu hình.
5. `ownApplicationCheck()` gắn `OwnApplicationInterceptor` vào API của Eureka.

## 4. Một lần đăng ký (phần B)

| Bước | Dữ liệu vào | Kiểm | Kết quả |
|---|---|---|---|
| 1 | User, mật khẩu | Khớp danh sách tạo lúc khởi động | Biết user và quyền, hoặc `401` |
| 2 | Quyền, method, đường dẫn | `RegistryAccess.allowed()` | Đi tiếp, hoặc `403` |
| 3 | Nội dung đăng ký | `appName`, `vipAddress`, `secureVipAddress` đều phải là tên của mình | Đi tiếp, hoặc `403` |
| 4 | Thông tin instance | Eureka xử lý | Ghi danh bạ, chép sang peer |

Heartbeat (`PUT`), xóa (`DELETE`) và đọc (`GET`) không mang nội dung đăng ký, nên bước 3 không có gì để kiểm. User `PEER` và `SHARED` cũng được bỏ qua ở bước 3.

## 5. Bên trong `allowed()` (phần C)

| Thứ tự | Điều kiện | Quyết định |
|---|---|---|
| 1 | Có quyền `PEER` | Chỉ cho qua khi địa chỉ gửi là của peer |
| 2 | Có quyền `SHARED` | Cho qua hết |
| 3 | `GET` hoặc `HEAD` | Cần quyền `READ` |
| 4 | Ghi | Chỉ ba đường dẫn đăng ký, heartbeat, xóa, và đúng tên của mình |

## 6. Trace code theo từng luồng của QA-07

Bấm vào `File:dòng` để mở đúng dòng trên GitHub (gắn với commit đang review). **Lib** là code của thư viện Eureka, không nằm trong repo; tìm class bằng `Ctrl+N` trong IDE.

| Luồng ở QA-07 | Request | Trace |
|---|---|---|
| Mọi request | Tất cả | 6.1 |
| 1. Đăng ký | `POST /eureka/apps/<TÊN>` | 6.2 |
| 1b. Heartbeat, 5. Rời đi | `PUT`, `DELETE /eureka/apps/<TÊN>/<id>` | 6.3 |
| 2. Đồng bộ | `POST /eureka/peerreplication/batch/` | 6.4 |
| 3. Đọc | `GET /eureka/apps`, `GET /eureka/apps/delta` | 6.5 |
| 4. Gọi | `lb://account-service` | 6.6 |

### 6.1 Các filter mà mọi request đi qua

| Bước | Code | Xảy ra gì |
|---|---|---|
| 1 | [SecurityConfig.java:36](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L36) | Bỏ kiểm CSRF cho `/eureka/**`, vì bên gọi là service, không phải trình duyệt |
| 2 | [SecurityConfig.java:40](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L40) | Filter HTTP Basic của Spring Security đọc header `Authorization`, so với user tạo ở [SecurityConfig.java:45](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L45). Sai mật khẩu: `401` |
| 3 | [SecurityConfig.java:38](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L38) | Health và info: cho qua, không cần đăng nhập |
| 4 | [SecurityConfig.java:39](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L39) → [RegistryAccess.java:55](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L55) → [RegistryAccess.java:60](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L60) | Mọi đường dẫn khác: hỏi `allowed()`. Có user mà không đủ quyền: `403`. Không gửi user: `401` |

```java
.requestMatchers("/actuator/health/**", "/actuator/info").permitAll()
.anyRequest().access(new RegistryAccess(peerUrls))
```

Interceptor không phải filter của Spring Security. Nó chạy muộn hơn, bên trong API của Eureka, lúc nội dung request được đọc thành object. Nó được gắn vào ở [SecurityConfig.java:77](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L77).

### 6.2 Đăng ký: `POST /eureka/apps/ACCOUNT-SERVICE`

| Bước | Code | Xảy ra gì |
|---|---|---|
| 1 | Filter ở 6.1 | Biết đây là `eureka-account`, có quyền `READ` và `APPLICATION:account-service` |
| 2 | [RegistryAccess.java:73-74](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L73-L74) → [RegistryAccess.java:78](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L78) | Đường dẫn khớp mẫu `POST` ở [RegistryAccess.java:42](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L42), lấy `{application}` ra so với tên của user. Khác tên: `403` |
| 3 | [OwnApplicationInterceptor.java:25](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L25) | Đọc nội dung request thành `InstanceInfo` |
| 4 | [OwnApplicationInterceptor.java:28-31](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L28-L31) → [OwnApplicationInterceptor.java:36](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/OwnApplicationInterceptor.java#L36) | So `appName`, `vipAddress`, `secureVipAddress` với tên của user. Có tên lạ: `403` |
| 5 | Lib: `ApplicationResource.addInstance()` | Nhận instance, trả `204` |
| 6 | Lib: `PeerAwareInstanceRegistryImpl.register()` | Ghi vào bộ nhớ rồi chép sang peer (6.4) |

```java
return OWN_WRITES.stream().map(path -> path.matcher(request)).filter(MatchResult::isMatch)
	.anyMatch(match -> owns(user, match.getVariables().get("application")));
```

**Test:** [RegistryAccessTests.java:43](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/RegistryAccessTests.java#L43) (đúng tên), [RegistryAccessTests.java:52](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/RegistryAccessTests.java#L52) (tên khác), [RegistryAccessTests.java:62](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/RegistryAccessTests.java#L62) (giấu tên trong nội dung).

### 6.3 Heartbeat và rời đi: `PUT`, `DELETE`

| Bước | Code | Xảy ra gì |
|---|---|---|
| 1 | [Account application.yaml:104](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/blob/37b555de06ad514de97768708c674492ecc5c1d7/src/main/resources/application.yaml#L104) | Account gửi `PUT` mỗi 5 giây; hạn lease 15 giây ở [Account application.yaml:105](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/blob/37b555de06ad514de97768708c674492ecc5c1d7/src/main/resources/application.yaml#L105) |
| 2 | Filter ở 6.1, rồi [RegistryAccess.java:73-74](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L73-L74) → [RegistryAccess.java:78](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L78) | Khớp mẫu [RegistryAccess.java:43](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L43) hoặc [RegistryAccess.java:44](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L44), và phải đúng tên của mình |
| 3 | Lib: `InstanceResource.renewLease()` hoặc `cancelLease()` | Gia hạn lease hoặc xóa instance. Interceptor không kiểm vì không có `InstanceInfo` |
| 4 | [application.yaml:69](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/resources/application.yaml#L69) | Service chết đột ngột, không gửi `DELETE`: Eureka tự quét lease hết hạn mỗi 5 giây |

Đổi trạng thái (`PUT .../status`) hoặc metadata không khớp ba mẫu trên, nên service bị `403`. Test: [RegistryAccessTests.java:71](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/RegistryAccessTests.java#L71).

### 6.4 Đồng bộ giữa hai Eureka

| Bước | Code | Xảy ra gì |
|---|---|---|
| 1 | [application-prod.yaml:17](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/resources/application-prod.yaml#L17) | Địa chỉ của Eureka kia, kèm user `eureka-peer` |
| 2 | Lib: `PeerAwareInstanceRegistryImpl` | Bên vừa nhận thay đổi gửi `POST /eureka/peerreplication/batch/` sang bên kia |
| 3 | Filter ở 6.1, rồi [RegistryAccess.java:64-65](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L64-L65) | Bên nhận thấy quyền `PEER`, nên chỉ xét địa chỉ gửi |
| 4 | [RegistryAccess.java:95](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L95), so ở [RegistryAccess.java:99](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L99) | Tra tên máy của peer ra IP rồi so với IP gửi. Không khớp: `403` |
| 5 | Lib: `PeerReplicationResource.batchReplication()` | Áp các thay đổi vào danh bạ của mình |

**Test:** [TwoPeersTests.java:59](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/TwoPeersTests.java#L59) (chép được), [RegistryAccessTests.java:95](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/RegistryAccessTests.java#L95) (địa chỉ lạ bị `403`).

### 6.5 Đọc: `GET /eureka/apps`

| Bước | Code | Xảy ra gì |
|---|---|---|
| 1 | [Gateway application.yaml:127](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/a8a3409fa17a2c0a93ee24c6cf5e55adc13149e2/src/main/resources/application.yaml#L127) | Gateway tự gửi `GET` mỗi 5 giây; `register-with-eureka: false` ở [Gateway application.yaml:125](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/a8a3409fa17a2c0a93ee24c6cf5e55adc13149e2/src/main/resources/application.yaml#L125) nên nó không đăng ký |
| 2 | Filter ở 6.1 | Biết đây là `eureka-pp-gateway`, chỉ có quyền `READ` ([SecurityConfig.java:49](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/SecurityConfig.java#L49)) |
| 3 | [RegistryAccess.java:70-71](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/java/com/roomscanner/pps/discovery/config/RegistryAccess.java#L70-L71) | Là `GET` hoặc `HEAD` thì chỉ hỏi có quyền `READ` không |
| 4 | Lib: `ApplicationsResource.getContainers()` hoặc `getContainerDifferential()` | `/eureka/apps` trả cả danh bạ; `/eureka/apps/delta` chỉ trả phần vừa đổi |
| 5 | [application.yaml:71](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/main/resources/application.yaml#L71) | Trả từ cache, cache làm mới mỗi 5 giây |

```java
if (HttpMethod.GET.matches(request.getMethod()) || HttpMethod.HEAD.matches(request.getMethod())) {
	return has(user, READ);
}
```

`GET` không qua `OWN_WRITES`, nên service nào có user cũng đọc được cả danh bạ. **Test:** [RegistryAccessTests.java:85](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/blob/61ad72f4127e000aa3c815ef0c076bc5024a13d9/src/test/java/com/roomscanner/pps/discovery/RegistryAccessTests.java#L85).

### 6.6 Gateway gọi service

Luồng này không vào repo Discovery. Route nằm ở [Gateway application.yaml:29](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/blob/a8a3409fa17a2c0a93ee24c6cf5e55adc13149e2/src/main/resources/application.yaml#L29); thư viện load balancer của Spring Cloud lấy địa chỉ từ danh sách đã đọc ở 6.5 rồi gọi thẳng.

### 6.7 Tự trace trong IDE

1. Đặt breakpoint ở `RegistryAccess` dòng 60 và `OwnApplicationInterceptor` dòng 25.
2. Debug test `RegistryAccessTests`, chọn từng test theo luồng muốn xem.
3. Dừng ở dòng 60 thì xem `user.getAuthorities()`, `request.getMethod()`, `request.getRequestURI()`.

> [!tip] Gặp lỗi thì tìm ở đâu
> `401`: thiếu user, sai user hoặc sai mật khẩu, xem `SecurityConfig`. `403`: xem `allowed()` trước; nếu hàm này trả `true` thì lỗi đến từ interceptor.

## 7. Test tương ứng

| Test | Kiểm phần nào |
|---|---|
| `DiscoveryUsersTests` | Thiếu mật khẩu thì dừng; đủ danh sách service |
| `RegistryAccessTests` | Đúng tên của mình, tên khác, tên giấu trong nội dung, Gateway chỉ đọc, peer từ địa chỉ lạ |
| `TwoPeersTests` | Chạy hai Eureka thật, đăng ký ở bên này thấy ở bên kia |
| `EvictionSettingsTests` | Chỉ kiểm giá trị cấu hình, chưa đo thời gian loại instance (liên quan RC-01) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/04-pps-discovery-service-pr-4|Review Discovery#4]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]] §10
