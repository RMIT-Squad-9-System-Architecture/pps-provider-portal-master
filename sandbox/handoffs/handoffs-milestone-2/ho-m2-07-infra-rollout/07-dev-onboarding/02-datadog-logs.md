---
id: HO-M2-07-07
tags: [handoffs, milestone-2, onboarding, developer-guide, datadog, logging, pps]
aliases: [Onboarding 02 Datadog, Đọc log Datadog]
created: 2026-12-19
updated: 2026-12-19
---
# 🐶 Onboarding 02 - Đọc log service trên Datadog

> [!abstract] TL;DR
> Mọi thứ service in ra (`log.info`, `System.out.println`, stack trace) đều lên Datadog sau vài giây. Vào `https://<DD_SITE>` → **Logs** → **Explorer**, gõ `service:pps-<tên>-service`, bấm **Live Tail** khi đang thử API.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|Onboarding]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/01-setup-laptop-and-secrets|01 Laptop]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/03-database-pgadmin|03 pgAdmin]]

## 1. Đăng nhập

| Cách | Làm gì | Ghi chú |
|---|---|---|
| **Khuyến nghị:** được mời | Luong Chi Bach bấm **Invite** (dưới cùng menu trái Datadog) → email của bạn → role **Datadog Read Only Role**. Bạn mở email, đặt mật khẩu riêng | Mỗi người một tài khoản, rút quyền từng người được |
| Tạm thời: tài khoản chung | Email, mật khẩu ở **account pool** squad, dòng Datadog | Đừng đổi mật khẩu, đừng bật 2FA bằng điện thoại của mình: cả team sẽ mất truy cập |

Địa chỉ đăng nhập luôn là **`https://<DD_SITE>`** (thay `<DD_SITE>` bằng giá trị `DD_SITE` trong env pool). Đăng nhập ở `app.datadoghq.com` sẽ báo không có tài khoản.

## 2. Đọc log một service

1. Menu trái **Logs** → **Explorer**.
2. Ô tìm kiếm gõ bộ lọc ở bảng §3, ví dụ `service:pps-booking-service`. Góc trên phải chọn khung giờ (**Past 15 Minutes**).
3. Không muốn gõ: cột trái mục **Service** tick tên service, mục **Host** tick máy.
4. Bấm một dòng: bảng bên phải có máy, container, giờ; tab **Context** xem các dòng trước, sau.
5. Đang thử API: bấm **Live Tail**, giữ bộ lọc; gọi API là dòng log hiện sau vài giây.

| Muốn tìm | Gõ thêm |
|---|---|
| Một chữ, tên biến | `"ten-bien"` (ngoặc kép) |
| Lỗi của service Java | `("ERROR" OR "Exception")`. `status:error` **chưa** bắt được lỗi Spring vì log đang là chữ thường |
| Một request đi qua nhiều service | Bỏ bộ lọc service, gõ giá trị `X-Request-Id` / `correlationId` trong ngoặc kép (service phải in giá trị này ra log) |
| Chỉ một máy | `host:pp-m1-services` hoặc `host:pp-m2-services` |

Lưu bộ lọc hay dùng: nút lưu **Saved View** cạnh ô tìm kiếm, đặt tên `PPS <service>`.

## 3. Bộ lọc từng service

| Service | Máy | Bộ lọc |
|---|---|---|
| Account, Booking, Search | 1, 2 (hai bản) | `service:pps-account-service`, `pps-booking-service`, `pps-search-service`; thêm `host:` để tách bản |
| Catalogue, Rating | 1 | `service:pps-catalogue-service`, `service:pps-rating-service` |
| Event Notification, PMS Integration | 2 | `service:pps-event-notification-service`, `service:pps-pms-integration-service` |
| Gateway, Eureka | 4 | `service:pps-gateway-service`, `service:pps-discovery-service` |
| Frontend | 3 | `service:pps-provider-client` |
| Shared PMS | 5 | `service:pms-service` |

Không có log của PostgreSQL, Redis, Elasticsearch: cố ý. Bảng đầy đủ (Kafka, Caddy, backup): [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog#8.1. Xem log từng service|Guide S7 §8.1]].

## 4. Viết log thế nào cho dễ đọc

- Dùng `log.info`, `log.warn`, `log.error` của SLF4J (`@Slf4j` của Lombok) thay `System.out.println`: có tên class, sau này lọc theo mức được.
- In `correlationId` / `X-Request-Id` ở mỗi dòng log liên quan request.
- **Không in** mật khẩu, token, khóa, số thẻ, email hay số điện thoại người dùng. Ai có quyền Datadog đều đọc được log.
- Log ở local: `docker compose logs -f <service>` trong `pps-deploy/local`.

## 5. Ngoài log

| Muốn xem | Ở đâu |
|---|---|
| CPU, RAM từng máy, container | **Dashboards** → `PPS Main - Overview` |
| Máy, container còn sống không | **Infrastructure** → **Hosts**, **Containers** |
| Cảnh báo đang bật | **Monitors** → **Manage Monitors** (5 monitor: máy mất kết nối, RAM, đĩa, tên miền, container khởi động lại) |

Không có tài khoản Datadog: nhờ người có SSH xem `docker logs -f --since 10m <container>` trên máy.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog|Guide S7 Datadog]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|Technical Debt]] (TD-05: kiểm gói Datadog trước khi hết trial)
