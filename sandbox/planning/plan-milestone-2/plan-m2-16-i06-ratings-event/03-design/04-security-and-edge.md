---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🔒 PLAN-M2-16 - I06 Bảo mật và edge

> [!abstract] TL;DR
> Provider chỉ xem được đánh giá của mình. Bình luận là chữ thuần, UI không chạy HTML trong đó.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/00-index|03-design]]

## Auth và phân quyền

- Đường dẫn dùng `me`, không nhận `providerId` từ request, nên không xem được của người khác.
- Bình luận trả đúng chữ CP gửi; React tự chặn HTML. Không ghi nội dung bình luận, tên khách ra log.
- Trước khi có S5-09, laptop dùng `PPS_DEV_TOKEN_ENABLED=true` và header `Authorization: Bearer dev-<providerId>`. Cờ này mặc định tắt và không bao giờ bật được với profile `prod`. Xóa khi S5-09 merge.

## Rate limit và ACL

Gateway: RL-6 và timeout 12 giây cho `/ratings/**` (SDD 01 §2). Trong Rating: một provider chỉ có một yêu cầu đang chờ; bấm reload liên tục thì dùng chung yêu cầu đó, không gửi thêm cho CP.

## Timeout, retry, fail-closed

| Hỏng | Hành vi |
|---|---|
| CP không trả lời | Hiện số cũ kèm giờ lấy cũ; gửi lại ngầm tối đa 4 lần |
| CP chỉ trả lời thống kê, chưa có bình luận | Lưu phần đã có; phần kia gửi lại |
| Kafka hỏng | Yêu cầu nằm trong database, gửi khi Kafka chạy lại |
| Tin sai định dạng | Vào bảng `message_quarantine` (rating), hoặc vào `.dlt` (sự kiện); consumer chạy tiếp |

## 🔗 Liên kết kiến thức
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, Security]]
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]
