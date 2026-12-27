---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# ✅ PLAN-M2-16 - I06 Kiểm và DoD

> [!abstract] TL;DR
> Rating 24/24, Event Notification 16/16, top 2 nằm trong 27/27 của Search, với PostgreSQL và Kafka thật (Testcontainers). Chưa kiểm trên `main`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Test case theo AC

| AC | Test tự động (đã có) |
|---|---|
| Điểm khớp tính tay từ seed | So điểm tổng, phân bố sao với bình luận mẫu |
| Số lượt, % mỗi lựa chọn đúng số CP gửi | Gửi tin mẫu của contract, so từng số |
| Bình luận lọc theo sao, sắp xếp, 5 dòng mỗi trang | Lọc, 3 kiểu sắp xếp, trang cuối |
| Provider khác không thấy | Hai provider, mỗi bên chỉ thấy của mình |
| Trả lời đúng `correlationId` thì đổi giờ lấy | Reload, giả CP trả lời |
| CP không trả lời | Hiện số cũ; gửi lại đúng 4 lần, cùng `correlationId`; sau khởi động lại vẫn gửi tiếp |
| CP không trả lời mà có số đã lưu | `stale` là `true`, màn hiện dòng báo |
| Trả lời trùng, muộn, sai ID | Không đổi dữ liệu |
| Điểm mới thì có event cho Search; số cũ hơn thì không | So `asOf`, `sourceVersion` |
| `ADDED` tạo lịch, `REMOVED` xóa; gửi trùng không nhân bản | Tin mẫu của contract |
| Tin sự kiện sai vào DLT, consumer chạy tiếp | Tin hỏng rồi tin đúng; tin trong DLT đúng dạng `RejectedEventFavorite` của contract |
| 3 provider cùng thành phố, trả đúng 2 điểm cao nhất | `anEventGetsTheTwoBestProvidersWithAFreeRoom` ở Search |

## Chạy local mock

UI mock: `npm run dev` với `VITE_USE_MOCK=true`. Backend: chạy cùng Catalogue, Booking ở laptop, gửi tin mẫu thay CP.

## Kiểm trên môi trường thật

Chưa làm, chờ merge. Thứ tự merge và deploy ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]; các bước ở [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/03-verify-on-main|Kiểm trên main]].

## Screen Acceptance

Màn 7 trong [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]].

## Definition of Done

Theo [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]. Phần của domain:

- [ ] Ratings hiện dữ liệu thật; reload hỏi CP và cập nhật giờ lấy
- [ ] Tin favorite mẫu tạo lịch; top 2 trả đúng
- [ ] Checklist bảo mật SEC1, SEC4, SEC9, SEC10 chạy trên `main`

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
