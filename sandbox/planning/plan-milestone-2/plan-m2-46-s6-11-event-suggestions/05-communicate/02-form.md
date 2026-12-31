---
id: PLAN-M2-46
tags: [planning, milestone-2, sprint-6, communication, pps]
aliases: [Form gợi ý sự kiện của CP]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# Phối hợp gợi ý sự kiện qua Kafka

| Từ | Luong Chi Bach, Provider Portal |
|---|---|
| **Đến** | Bach Nguyen, Customer Portal |
| **Về việc** | Chuyển gợi ý sự kiện sang Kafka và thử chung (T144) |
| **Hạn trả lời** | **18:00 ngày 01/01/2027** |

> **Cách điền:** chỉ điền vào cột **CP trả lời**. Đồng ý thì ghi "Đúng".

## Tóm tắt

- **Vấn đề:** CP đang gọi REST, PP chỉ dùng Kafka (mức Ultimo). Khách trên live chưa nhận được gợi ý.
- **Đích đến:** CP gửi `rs.event.favorite`, PP trả lời bằng `rs.event.notification`, đúng contract.
- **CP cần làm:** xác nhận phạm vi [T144](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/277) và lịch thử chung ngày 04/01.

![Hình 1](./fig-1-current-target.png)

## 1. Phạm vi và thời gian

| # | Câu hỏi | Lựa chọn | CP&nbsp;trả&nbsp;lời&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; |
|---|---|---|---|
| 1.1 | Khi nào phần **gửi** `rs.event.favorite` lên live? | Ghi ngày | |
| 1.2 | Ai làm phần **đọc** `rs.event.notification` và hiện cho khách? | **A.** T144 làm luôn<br>**B.** Task khác, ghi mã và người làm | |
| 1.3 | Khi nào phần **đọc** lên live? | Ghi ngày | |
| 1.4 | Group đọc `rs.event.notification` có đúng là `cp-premium-event-notification` như contract không? PP cấp quyền theo tên này, tên khác sẽ bị chặn. | **A.** Đúng<br>**B.** Đổi, ghi tên mới | |
| 1.5 | Các yêu thích khách đã bấm trước đó có được gửi lại qua Kafka không? | **A.** Có, ghi số lượng ước tính<br>**B.** Không | |

## 2. Cách xử lý

![Hình 2](./fig-2-flow.png)

| # | Trường hợp | Cách xử lý | CP&nbsp;trả&nbsp;lời&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; |
|---|---|---|---|
| 2.1 | Sự kiện diễn ra trong 60 ngày tới | PP gửi gợi ý ngay | |
| 2.2 | Sự kiện còn xa hơn 60 ngày | PP chờ tới mốc 60 ngày mới gửi | |
| 2.3 | Không có phòng phù hợp | PP vẫn gửi, danh sách có 0 khách sạn | |
| 2.4 | Khách bỏ yêu thích trước khi PP gửi | CP gửi `REMOVED`, PP hủy lịch | |
| 2.5 | Gợi ý có `favoriteId` không tồn tại, ví dụ tin thử của PP | CP bỏ qua | |

## 3. Thử chung ngày 04/01

| Bước | Bên làm | Việc | Đạt khi |
|---|---|---|---|
| 1 | CP | Yêu thích một sự kiện trong 60 ngày tới | CP gửi `rs.event.favorite` |
| 2 | PP | Kiểm lịch và gợi ý | PP gửi `rs.event.notification` |
| 3 | CP | Xem thông báo của khách | Khách thấy các khách sạn được gợi ý |

| # | Nội dung | CP&nbsp;trả&nbsp;lời&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; |
|---|---|---|
| 3.1 | T144 có kịp lên live để thử ngày 04/01 không? Kịp thì ghi giờ, không kịp thì ghi ngày sớm nhất | |
| 3.2 | Người phía CP cùng thử | |
| 3.3 | Đã có tài khoản khách Premium để thử chưa? (không ghi mật khẩu vào form) | |

## Người xác nhận

| Họ tên | Ngày giờ | Ghi chú |
|---|---|---|
| | | |

---

[Mục lục](00-index.md) · [Thư gửi kèm](01-message.md)
