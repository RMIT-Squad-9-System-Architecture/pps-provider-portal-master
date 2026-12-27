---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# ✅ PLAN-M2-15 - I05 Kiểm và DoD

> [!abstract] TL;DR
> `mvn clean verify` xanh 45/45 với PostgreSQL và Kafka thật (Testcontainers). Chưa kiểm gì trên `main`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/00-index|PLAN-M2-15]]

## Test case theo AC

| AC | Test tự động |
|---|---|
| Tin create mẫu hiện ở màn Bookings | ✅ |
| Gửi lại cùng tin, hoặc cùng `orderId`, chỉ có một booking | ✅ |
| Duyệt thì có outcome; tab thứ hai duyệt lại nhận `200`, chọn việc khác nhận `409` (PQ-1504) | ✅ |
| Hủy booking đã duyệt: nhả phòng, có lý do, báo hoàn tiền đang chờ | ✅ |
| Hoàn tiền xong thì CP nhận `FUNDS_UPDATED`; bị từ chối thì gửi lại được, tạo khoản mới | ✅ |
| PayPal không trả lời thì gửi lại cùng khóa, chỉ một khoản hoàn; PayPal lỗi liên tục thì ngắt mạch | ✅ |
| Khách hủy từ CP: sai khách, sai đơn, tới ngày check-in, gửi lại | ✅ |
| Tiền đã chuyển cho provider thì không hủy được | ✅ Đặt trạng thái bằng tay vì chưa có bước chuyển tiền |
| Phòng cuối chỉ bán một lần; từ chối rồi thì gửi lại vẫn từ chối | ✅ Gửi lần lượt, chưa có test hai yêu cầu cùng lúc |
| Các lỗi của contract | ✅ Trừ `PAYOUT_RECEIVER_REQUIRED` |
| Topic của CP lỗi với 150 tin chờ: inventory vẫn gửi được; bản service mất khóa không gửi lại kết quả cũ | ✅ |
| Event sai của PP vào `.dlt`, bản cũ không đè bản mới | ✅ |
| Database một nước lỗi: lượt 00:05 vẫn chạy cho nước kia | ✅ |
| Trả tiền trước khi báo giá hết hạn thì vẫn nhận | ✅ |
| Tin sai của CP vào `message_quarantine` (PQ-1501), consumer chạy tiếp | ✅ |
| Chỉ booking đã duyệt và đã tới ngày ở mới được đánh giá | ✅ |
| Danh sách qua hai nước: tìm, sắp xếp, trang, đếm; provider khác không thấy | ✅ |

## Chạy local mock

- UI mock: `npm run dev` với `VITE_USE_MOCK=true`.
- Đã chạy thật ở laptop cùng Catalogue: gửi tin giả làm CP đặt 2 phòng thì số trống ở Room detail từ 4 còn 2; đặt 5 phòng bị từ chối; duyệt, từ chối trên màn; phòng còn booking không lưu trữ được.

## Kiểm trên môi trường thật

Chưa làm, chờ merge. Thứ tự merge và deploy ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]], script đóng vai CP ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test|Kiểm Kafka]]; các bước ở [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/03-verify-on-main|Kiểm trên main]].

## Screen Acceptance

Màn 6 trong [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]: chưa tick cột API.

## Definition of Done

Theo [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]. Phần của domain:

- [ ] Duyệt, từ chối, hủy, lưu trữ, khôi phục trên app-pp; CP nhận outcome
- [ ] Tin create mẫu tạo được booking; số trống đổi đúng
- [ ] Checklist bảo mật SEC1, SEC4, SEC9, SEC10 chạy trên `main`

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
