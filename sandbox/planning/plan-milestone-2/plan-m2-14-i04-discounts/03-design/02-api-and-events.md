---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2027-01-02
---
# 🔌 PLAN-M2-14 - I04 API và sự kiện

> [!abstract] TL;DR
> 6 endpoint cho lễ tân, 1 trường `discountPolicy` trong event đã có. Booking và Search đã đọc sẵn trường này.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/03-design/00-index|03-design]]

## Endpoint

Tiền tố `/api/v1/discounts`. Lệnh sửa và hủy gửi `version` qua `If-Match`.

| Method, path | Task | Ghi chú |
|---|---|---|
| `GET /` | S5-39 | Mọi gói của provider, kèm số phòng đang dùng |
| `POST /` | S5-39 | `name` tối đa 100 ký tự; `percentOff` lớn hơn 0, tối đa 100, hai số lẻ. Web chặt hơn: số nguyên từ 1 đến 99 (PQ-1402) |
| `PUT /{id}` | S5-39 | Chỉ sửa gói `ACTIVE` |
| `POST /{id}/cancellation` | S5-39 | Hủy lại gói đã hủy thì trả `200`, không đổi gì |
| `GET /policies` | S5-40 | `branchId`, `discountId` (`none` là không giảm), `q`, `sort=room, policy`, `page`, `size` |
| `PUT /policies/{roomId}` | S5-40 | `discountId` hoặc `null` để gỡ |

## Mã lỗi

| Mã | HTTP | Khi nào |
|---|---|---|
| `VALIDATION_FAILED` | 400 | Thiếu tên, phần trăm sai |
| `DISCOUNT_CANCELLED` | 409 | Sửa hoặc gán gói đã hủy |
| `VERSION_CONFLICT` | 409 | Gói đã đổi từ lúc đọc |
| `ROOM_ARCHIVED` | 409 | Gán cho phòng đã lưu trữ |
| `FORBIDDEN`, `NOT_FOUND` | 403, 404 | Gói hoặc phòng của provider khác, không có |
| `DATA_SHARD_UNAVAILABLE` | 503 | Database không trả lời, kèm `X-Dependency-Failure` |

## Sự kiện Kafka và outbox

`pp.catalogue.listing-changed`, trường `discountPolicy` là `packageId`, `name`, `percent` theo Kafka catalog (D06); `null` khi phòng không có gói. API cho web và contract với CP dùng `policyId`, `percentOff`; Search đổi tên khi trả lời CP. Không thêm topic mới.

## Contract với CP

- Kiểu `DiscountPolicy`: `percentOff` từ 0 đến 100, tối đa hai số lẻ (`01-shared-types.md`).
- Đổi hoặc hủy gói chỉ ảnh hưởng báo giá mới, booking cũ giữ giá (`pp-provided/02-booking-payment.md`).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
