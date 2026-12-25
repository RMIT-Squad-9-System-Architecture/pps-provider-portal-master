---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-07 - Luồng dữ liệu trong Discovery Service đi như thế nào?

> [!abstract] TL;DR
> Discovery là danh bạ: service tự đăng ký địa chỉ và báo còn sống mỗi 5 giây, Gateway đọc danh bạ rồi gọi thẳng service. Request của người dùng không đi qua Discovery.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-07-discovery-data-flow.excalidraw]]

> [!tip] Cách nhớ
> Discovery giống **danh bạ điện thoại**: service tự ghi số của mình, Gateway tra số rồi tự gọi. Danh bạ không nghe hộ cuộc gọi nào.

## 2. Từng bước (phần A của sơ đồ)

| Bước | Dữ liệu | Chi tiết | Trace code |
|---|---|---|---|
| 1. Đăng ký | Tên service, IP, port | `POST /eureka/apps/<TÊN>` lúc khởi động. Trên VM, IP là địa chỉ Tailscale của máy | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow#6.2 Đăng ký POST /eureka/apps/ACCOUNT-SERVICE\|QA-08 §6.2]] |
| 1b. Heartbeat | "Còn sống" | `PUT` mỗi 5 giây; hạn lease 15 giây | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow#6.3 Heartbeat và rời đi PUT, DELETE\|QA-08 §6.3]] |
| 2. Đồng bộ | Mọi thay đổi | Hai Eureka chuyển cho nhau, nên một bên chết vẫn còn danh bạ | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow#6.4 Đồng bộ giữa hai Eureka\|QA-08 §6.4]] |
| 3. Đọc | Danh sách instance | Eureka làm mới cache mỗi 5 giây, Gateway lấy lại mỗi 5 giây | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow#6.5 Đọc GET /eureka/apps\|QA-08 §6.5]] |
| 4. Gọi | Request thật | Route `lb://account-service`: Gateway chọn một instance rồi gọi thẳng | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow#6.6 Gateway gọi service\|QA-08 §6.6]] |
| 5. Rời đi | Xóa instance | Tắt đàng hoàng thì service tự gửi `DELETE`; chết đột ngột thì Eureka dọn khi hết lease, quét mỗi 5 giây (xem RC-01) | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow#6.3 Heartbeat và rời đi PUT, DELETE\|QA-08 §6.3]] |

Danh bạ chỉ nằm trong bộ nhớ, không có database. Eureka khởi động lại thì lấy từ peer và từ các service đăng ký lại.

## 3. Ba lớp kiểm (phần B của sơ đồ)

Trace từng filter tới dòng code: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow#6.1 Các filter mà mọi request đi qua|QA-08 §6.1]].

| Thứ tự | Lớp | Kiểm |
|---|---|---|
| 1 | `SecurityConfig` | User và mật khẩu (HTTP Basic); sai thì `401`. Health check không cần đăng nhập |
| 2 | `RegistryAccess` | User này có được làm việc này không; không thì `403` |
| 3 | `OwnApplicationInterceptor` | Chỉ khi đăng ký: tên ghi trong nội dung đăng ký có đúng của user đó không; không thì `403` |
| 4 | Eureka | Ghi vào danh bạ, chuyển cho peer |

### Ai được làm gì

| User | Được làm |
|---|---|
| `eureka-<service>` | Đọc; đăng ký, heartbeat, xóa đúng tên của mình |
| `eureka-pp-gateway` | Chỉ đọc |
| `eureka-peer` | Mọi việc, nhưng chỉ khi đến từ địa chỉ của Eureka kia ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-06-dns-cache-ttl|QA-06]]) |
| User dùng chung cũ | Mọi việc; chỉ để chuyển tiếp, tắt ở bước 8 của runbook |

> [!important] Vì sao cần lớp 3
> Gateway tìm service theo tên trong nội dung đăng ký (VIP address), không theo tên trên đường dẫn. Thiếu lớp này, một service bị chiếm có thể tự nhận là Account và nhận mật khẩu của người dùng.

**Nguồn:** code ở `config/` và `application*.yaml` của PR, cấu hình Eureka của Account và Gateway.

## 4. Ví dụ: người dùng đăng nhập

1. Trước đó, hai Account đã đăng ký và Gateway đã có danh sách hai địa chỉ.
2. Người dùng gửi `POST /api/v1/auth/login` tới Gateway.
3. Route trỏ tới `lb://account-service`, Gateway chọn một trong hai địa chỉ.
4. Gateway gọi thẳng Account đó. Discovery không tham gia bước này.

Vì Gateway giữ sẵn danh sách, Discovery tắt một lúc thì request vẫn chạy được, nhưng Gateway không biết instance mới hay instance vừa chết.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/04-pps-discovery-service-pr-4|Review Discovery#4]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]] §10
