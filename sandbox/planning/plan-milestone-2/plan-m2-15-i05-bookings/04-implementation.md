---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🛠️ PLAN-M2-15 - I05 Triển khai

> [!abstract] TL;DR
> Backend xong, PayPal đang giả lập. Cần Catalogue lên trước.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## Việc theo lớp BE / FE / infra

| Lớp | Xong | Còn |
|---|---|---|
| BE Booking | S5-41 → S5-45, seed | PayPal thật (TD-07) |
| BE Catalogue | Nhận inventory: số trống, chặn lưu trữ | |
| FE | Nhãn hoàn tiền, nút gửi lại, tự đọc lại khi đang hoàn | Bỏ mock |
| Infra | Biến database Máy 1, Máy 2; topic chung ở PR #26 | |

## Branch và PR

| Repo | Nhánh | PR |
|---|---|---|
| `pps-deploy` | `feature/hai/s5-38-catalogue-shards-topics` | [#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26), chung với I03 |
| `pps-booking-service` | `feature/hai/s5-41-bookings` | [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5) |
| `pps-catalogue-service` | `feature/hai/s5-28-branches-rooms-seed` | [#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4), chung với I03 |

## Thứ tự làm và phụ thuộc

```mermaid
flowchart LR
    CAT["I03 S5-28, S5-29<br/>chi nhánh, phòng"] --> BK["I05 S5-41 → S5-44"]
    BK --> INV["inventory-changed"]
    INV --> R["I03 số trống,<br/>chặn lưu trữ"]
    INV --> SE["I03 Search S5-34"]
    BK --> F["S5-45 hoàn tiền"]
    style BK fill:#1F618D,stroke:#154360,color:#ffffff
    style INV fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

Từ I01: S5-07, S5-09, S5-22 đã có trên `main`. Cần từ CP: topic `rs.booking.*.response` và `rs.booking.outcome`, CP đã tạo ngày 2026-12-23.

## Bản đồ code

`pps-booking-service`, gói `com.roomscanner.pps.booking`:

| File | Làm gì |
|---|---|
| `controller/BookingController` | REST của màn Bookings, đọc `If-Match` |
| `service/FrontDeskService` | Danh sách, duyệt, từ chối, hủy, lưu trữ |
| `service/CpBookingService` | Báo giá, đặt phòng, khách hủy, quyền đánh giá |
| `service/BookingCancellation` | Việc chung khi hủy: nhả phòng, tạo khoản hoàn, báo CP |
| `service/EscrowService` | Gửi khoản hoàn sang PayPal, hỏi lại khi không có trả lời |
| `service/ReplicaProjectionService` | Kiểm và lưu bản sao provider, chi nhánh, phòng |
| `listener/CpRequestListener` | Nhận tin của CP, gửi trả lời |
| `listener/ReplicaListener` | Nhận event của PP, chọn nước |
| `scheduler/BookingScheduler` | Hẹn giờ gửi và hỏi lại khoản hoàn, kiểm tiền của khách squad khác |
| `messaging/OutboxRelay` | Mỗi giây gửi outbox lên Kafka |
| `scheduler/InventoryCalendar` | Mỗi đêm gửi lại inventory của phòng vừa có kỳ ở kết thúc |
| `seed/BookingSeeder` | Dữ liệu mẫu |
| `messaging/BookingEvents` | Tạo nội dung inventory, outcome, câu trả lời |
| `messaging/FencedSender`, `KafkaSender` | Gửi Kafka: outbox có `transactional.id`, câu trả lời thì không |
| `messaging/MessageQuarantine`; `service/BookingKey`, `BookingCursor` | Cách ly tin sai, khóa chống trùng, phân trang |
| `dto/message/CpRequests`, `CpAnswer` | Mẫu tin của CP, kiểm trường bắt buộc |
| `client/paypal/PayPalGateway`, `HttpPayPalClient` | Ngắt mạch `paypal`; gọi PayPal Sandbox. Bản giả chỉ còn trong test |
| `service/OwnerPaymentService` | Thu và hoàn tiền của khách squad khác |
| `domain/enums`, `model`, `exception` | Dữ liệu và luật, chia theo loại |
| `repository/InventoryRepository` | Khóa phòng, số phòng giữ theo đêm |
| `repository/RequestLogRepository` | Lưu câu trả lời để gửi lại |
| `config/KafkaConsumerConfig` | Lỗi database, Kafka thì thử lại tới khi được; tin sai của CP vào bảng `message_quarantine`, tin sai của PP vào `.dlt` |

Ý nghĩa từng folder, khung shard và outbox giống Catalogue: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/04-implementation#Bản đồ code|I03 Bản đồ code]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
