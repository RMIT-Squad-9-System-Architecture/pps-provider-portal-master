---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# ✅ PLAN-M2-13 - I03 Kiểm và DoD

> [!abstract] TL;DR
> Catalogue 51/51 (gồm test của I04), Search 27/27, với PostgreSQL và Kafka thật (Testcontainers). Chưa kiểm gì trên `main`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## Test case theo AC

| AC | Test tự động |
|---|---|
| Chi nhánh Hà Nội, Bangkok, có event | ✅ Lưu đúng shard, event đủ trường |
| Phòng số lượng 5, event đủ trường catalog | ✅ So cả payload |
| Provider khác sửa bị `403` | ✅ Chi nhánh, phòng, tiện nghi, lưu trữ |
| Trống lớn hơn số lượng bị `400` | ✅ |
| 2 tiện nghi còn sau khi tải lại, có trong event | ✅ |
| Lưu trữ: không booking thì được, còn booking thì `409` | ✅ Bằng tin inventory mẫu |
| Booking làm giảm số trống, hủy thì trả lại | ✅ |
| Danh sách qua hai nước: lọc, tìm, sắp xếp, trang | ✅ |
| PP-API-01 đúng 12 thành phố; sai `X-Gateway-Auth` bị `401` | ✅ |
| Seed chạy lại không nhân bản | ✅ |
| Ảnh: hai cỡ WebP, xoay đúng chiều, sai định dạng bị từ chối, tối đa 10, không xóa được ảnh cuối | ✅ |
| Search: tin trùng, tin cũ, đến sai thứ tự không làm sai bản sao | ✅ |
| Search: phòng ẩn không hiện; phân trang; provider ở hai nước | ✅ |
| Search: mất index thì dựng lại; request sai trả đúng mã của contract | ✅ |
| Search: tin hỏng để riêng, tin sau vẫn được trả lời | ✅ |
| Search: event có gói giảm giá sai mẫu vào `.dlt`; gói đã lưu mà không đọc được thì phòng vẫn hiện, chỉ mất phần giảm giá | ✅ |
| Outbox: gửi trạng thái mới nhất, producer cũ bị chặn, topic lỗi không giữ topic khác | ✅ `OutboxRelayKafkaTests` |
| Lỗi API đúng dạng `{error, requestId}` | ✅ `ApiExceptionHandlerTests` |
| Tin inventory sai vào `.dlt` ở cả hai nước, tin sau vẫn chạy | ✅ |

## Chạy local mock

- UI mock: `npm run dev` với `VITE_USE_MOCK=true`.
- Backend: `mvn clean verify` (cần Docker), hoặc chạy service với PostgreSQL, Kafka của Compose và hai khóa token.
- Đã chạy thật ở laptop: user database tách `app` và `migration` như Máy 6; tắt Kafka giữa chừng rồi bật lại, event được gửi bù.
- Ảnh phòng với bucket R2 dev thật (2026-12-23): tải lên `201`, mở công khai được cả hai cỡ, xóa được.
- Kafka: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test|Kiểm Kafka]].

## Kiểm trên môi trường thật

Chưa làm, chờ merge. Thứ tự merge và deploy ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]; các bước ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/03-verify-on-main|Kiểm trên main]].

## Screen Acceptance

Màn 4, 5 trong [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]: chưa tick cột API. Checklist màn 4 đang ghi nhãn "Giá (VND)", cần đổi sang USD theo PQ-1306.

## Definition of Done

Theo [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]. Phần của domain:

- [ ] Tạo chi nhánh, phòng, ảnh trên app-pp; lưu trữ bị chặn đúng khi còn booking
- [ ] Tin search mẫu của CP nhận đúng kết quả
- [ ] Checklist bảo mật SEC1, SEC4, SEC5, SEC8, SEC10 chạy trên `main`

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
