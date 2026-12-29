---
id: PLAN-M2-46
tags: [planning, milestone-2, sprint-6, communication, pps]
aliases: [Form gợi ý sự kiện của CP]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 📝 Form: gợi ý sự kiện qua Kafka

> [!abstract] TL;DR
> Người điền: **Bach Nguyen** (CP, T144). Người nhận: **Luong Chi Bach** (PP). Nhờ gửi lại trước **18:00 ngày 01/01/2027**. Chọn thì đổi `[ ]` thành `[x]`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/05-communicate/00-index|Communicate]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/05-communicate/01-message|Tin nhắn]]

## 1. Hiện trạng

![CP gọi REST, PP nghe Kafka](01-two-channels.excalidraw.png)

- PP chỉ làm mức Ultimo: nghe `rs.event.favorite`, gửi `rs.event.notification`. PP **không có** `POST /event-suggestions` và `/ws/partner`.
- Code CP trên `main` (`47d436d`, 29/12) chưa gửi hay đọc hai topic này. Hai topic đã có sẵn trên Kafka.

## 2. Luồng khi cả hai bên xong

![Luồng gợi ý sự kiện qua Kafka](02-full-flow.excalidraw.png)

Theo contract `cp-provided/03-regional-event-topics.md` và `pp-provided/03-event-suggestions.md`.

## 3. Phạm vi T144

[T144](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/277) ghi rõ phần gửi yêu thích, chưa ghi rõ phần đọc gợi ý.

**3.1 Gửi `rs.event.favorite`**

- [ ] T144 làm
- Dự kiến lên live ngày:

**3.2 Đọc `rs.event.notification` và hiện cho khách**

- [ ] T144 làm luôn
- [ ] Task khác, mã task và người làm:
- Dự kiến lên live ngày:

**3.3 Tên group đọc `rs.event.notification`.** PP sắp khóa quyền Kafka, tên khác sẽ bị chặn. Contract ghi `cp-premium-event-notification`.

- [ ] Dùng đúng tên này
- [ ] Đổi thành:

**3.4 Các yêu thích khách đã bấm trước khi chuyển sang Kafka**

- [ ] CP sẽ gửi lại qua Kafka, khoảng bao nhiêu yêu thích:
- [ ] Không gửi lại

## 4. Xác nhận cách xử lý

| # | Trường hợp | PP làm | CP xác nhận (đúng / cần sửa) |
|---|---|---|---|
| 1 | Sự kiện còn từ 60 ngày trở xuống | Gửi gợi ý ngay, thường trong vài phút | |
| 2 | Sự kiện còn xa hơn 60 ngày | Chờ tới mốc 60 ngày mới gửi | |
| 3 | Thành phố không có phòng phù hợp | Vẫn gửi, danh sách có 0 khách sạn | |
| 4 | Khách bỏ thích trước khi PP gửi | CP gửi `REMOVED`, PP hủy lịch | |
| 5 | CP nhận gợi ý có `favoriteId` không tồn tại | Có thể xảy ra khi PP gửi tin thử; nhờ CP bỏ qua | |

## 5. Hẹn thử chung

![Bốn bước thử chung](03-joint-test.excalidraw.png)

PP đề xuất thử **ngày 04/01/2027**. T144 đang có hạn báo xong 18:00 ngày 04/01, merge dự kiến 05/01, nên cần lên live sớm hơn thì mới thử được.

- [ ] Kịp: T144 lên live trước giờ thử ngày 04/01. Giờ thử:
- [ ] Không kịp. Ngày giờ sớm nhất CP thử được:
- Người bên CP cùng thử:
- Tài khoản khách Premium dùng để thử đã sẵn sàng chưa (không ghi mật khẩu vào form):

## 6. Người điền

- Tên:
- Ngày giờ:
- Ghi chú thêm:

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/01-design|Design của PLAN-M2-46]]
