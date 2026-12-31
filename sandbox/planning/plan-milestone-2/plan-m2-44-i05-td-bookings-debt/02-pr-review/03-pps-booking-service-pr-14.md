---
id: PLAN-M2-44
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📝 I05-TD - Comment pps-booking-service#14

> [!abstract] TL;DR
> 6 comment: tất cả đã sửa. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/02-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-booking-service#14](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/14), commit `5e6b6be` |
| Domain | I05 Bookings |
| Trọng tâm | K1 contract §8.3, K3 đặt phòng cùng lúc đóng phòng, K7 database tắt |
| Điểm ổn | CP gửi hai yêu cầu báo giá giống nhau cùng lúc thì chỉ có một báo giá. Booking không báo `ARCHIVED` khi còn booking. Job dọn không đụng báo giá đã có booking hoặc khoản thu |
| Chưa kiểm | Chưa chạy trên server, chưa thử tắt database thật |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| I05-RC-01 | `config/KafkaConsumerConfig.java:55` | K7 | 🔴 | Khi database của một shard tắt, code mở giao dịch thất bại và Spring báo `CannotCreateTransactionException`. Cấu hình không coi đây là lỗi database, nên service chỉ thử 3 lần rồi bỏ tin vào `.dlt`. Ở PR này Booking lưu bản sao phòng trong giao dịch, nên Booking có thể mất tin đóng phòng và vẫn nhận khách. Trước PR thì không bị | Coi `TransactionException` như lỗi database và thử lại tới khi database chạy lại. Có `KafkaConsumerConfigTests`, test này đỏ khi bỏ phần sửa | Chưa đăng | Đã sửa ở `8083c0f` |
| I05-RC-02 | `QuoteRequestTests.java:253` | K8, K3 | 🟡 | Plan yêu cầu test đặt phòng **cùng lúc** với đóng phòng, nhưng các test có sẵn làm hai việc lần lượt | Thêm test: đơn đặt phòng chờ khóa trong lúc phòng đang đóng, rồi bị từ chối `NOT_ENOUGH_ROOMS`. Test này đỏ khi bỏ khóa | Chưa đăng | Đã sửa ở `8083c0f` |
| I05-RC-03 | `QuoteRequestTests.java:286` | K8 | 🟡 | Chưa có test với SQL thật cho giới hạn số dòng mỗi lô của job dọn | Thêm test: xóa một dòng mỗi lô, rồi dọn hết phần còn lại | Chưa đăng | Đã sửa ở `8083c0f` |
| I05-RC-04 | `messaging/DeadLetters.java:58` | K7 | ⚪ | Log khi một tin vào `.dlt` thiếu `correlationId`, trong khi D06 §5.5 yêu cầu ghi. Người trực khó tìm lại đơn liên quan | Ghi thêm `correlationId`, không ghi nội dung tin | Chưa đăng | Đã sửa ở `8083c0f` |
| I05-RC-05 | `config/KafkaConsumerConfig.java:55` | K7 | ⚪ | Service thử lại **mãi** với mọi `DataAccessException`, kể cả lỗi không tự hết, ví dụ dữ liệu trái ràng buộc của bảng. Một tin như vậy chặn mọi tin sau nó trong cùng partition. D06 §5.1 chỉ cho thử lại mãi với lỗi hạ tầng tạm thời. Hành vi này có từ trước PR | Tách hai loại lỗi bằng `Failures.willPass`: chỉ lỗi tạm thời thử lại mãi, lỗi khác thử 3 lần rồi bỏ ra. Lỗi không có mã được coi là tạm thời, vì khi kết nối đứt giữa giao dịch thì bước rollback làm mất mã gốc | Chưa đăng | Đã sửa ở `5e6b6be`, xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-retry-forever\|QA-01]] |
| I05-RC-06 | `repository/QuoteRepository.java:83` | K9 | ⚪ | Mỗi giờ job đọc lại mọi báo giá cũ đã có booking, vì các dòng này không bao giờ bị xóa. Dữ liệu hiện ít nên chưa chậm | Chạy job mỗi ngày một lần, nên số lần đọc lại giảm 24 lần. Không thu hẹp khoảng quét: nếu job ngừng lâu, báo giá cũ bị sót có thể làm một đơn đã bị từ chối thành booking khi tin được gửi lại. `onlyOldQuotesNobodyUsedAreRemoved` có thêm báo giá 40 ngày để giữ quy tắc này | Chưa đăng | Đã sửa ở `fb77dfc` |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/01-design|Design của PLAN-M2-44]]
