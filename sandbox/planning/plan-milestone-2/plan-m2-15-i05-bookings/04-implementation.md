---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-24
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

Cần từ I01: S5-07, S5-09 để màn chạy trên server; S5-22 để có tên provider. Cần từ CP: topic `rs.booking.*.response` và `rs.booking.outcome`, CP đã tạo ngày 2026-12-23.

## Bản đồ code

`pps-booking-service`, gói `com.roomscanner.pps.booking`:

| File | Làm gì |
|---|---|
| `controller/BookingController` | REST của màn Bookings, đọc `If-Match` |
| `domain/Booking` | Dữ liệu booking và luật được làm gì ở trạng thái nào |
| `service/FrontDeskService` | Danh sách, duyệt, từ chối, hủy, lưu trữ |
| `service/CpRequestListener` | Nhận tin của CP, gửi trả lời |
| `service/CpRequests` | Kiểm trường bắt buộc trong tin của CP |
| `service/CpBookingService` | Báo giá, đặt phòng, khách hủy, quyền đánh giá |
| `service/BookingCancellation` | Việc chung khi hủy: nhả phòng, tạo khoản hoàn, báo CP |
| `service/EscrowService` | Gửi khoản hoàn sang PayPal, hỏi lại khi không có trả lời |
| `client/PayPalGateway`, `SimulatedPayPalClient` | Ngắt mạch `paypal`; PayPal giả tới TD-07 |
| `service/ReplicaListener` | Giữ bản sao provider, chi nhánh, phòng |
| `service/BookingEvents` | Tạo nội dung inventory, outcome, câu trả lời |
| `service/OutboxRelay`, `KafkaSender` | Gửi outbox lên Kafka |
| `service/InventoryCalendar` | Mỗi đêm gửi lại inventory của phòng vừa có kỳ ở kết thúc |
| `service/BookingSeeder` | Dữ liệu mẫu |
| `repository/InventoryRepository` | Khóa phòng, số phòng giữ theo đêm |
| `repository/RequestLogRepository` | Lưu câu trả lời để gửi lại |
| `config/KafkaConsumerConfig` | Lỗi database, Kafka thì thử lại tới khi được; tin sai của CP vào bảng `message_quarantine`, tin sai của PP vào `.dlt` |

Khung shard, outbox, token giả giống Catalogue (I03).

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
