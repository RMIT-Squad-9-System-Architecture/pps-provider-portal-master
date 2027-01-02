---
id: PLAN-M2-42
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I03
status: Draft
created: 2026-12-30
updated: 2027-01-02
---
# 🔎 I03-TD - Kiểm trên main

> [!abstract] TL;DR
> Chín bước, mỗi nợ có một bằng chứng riêng (DoD N1).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/00-index|Rollout]]

| # | Nợ | Làm | Phải thấy |
|---|---|---|---|
| 1 | TD-I03-11 | Tạo chi nhánh thử, thêm một phòng, bấm xóa chi nhánh | Web báo còn phòng nên không xóa được |
| 2 | TD-I03-03 | Lưu trữ phòng thử đó | Web hiện "đang lưu trữ" rồi chuyển sang đã lưu trữ |
| 3 | TD-I03-11 | Xóa lại chi nhánh | Chi nhánh biến mất; phòng đã lưu trữ vẫn mở xem được |
| 4 | TD-I03-03 | Lưu trữ một phòng đang có booking chờ duyệt | Bị từ chối, phòng vẫn hiện trong kết quả tìm |
| 5 | TD-I03-10 | Kéo ảnh thứ hai lên đầu | Ảnh bìa đổi trên web và trong kết quả Search |
| 6 | TD-I03-10, TD-I03-02 | Xem log hai job dọn | Job ảnh chỉ liệt kê, chưa xóa; job bảng tra không báo lỗi |
| 7 | TD-I03-05 | Lấy kết quả test trong CI của Catalogue và Search | Test mẫu `DeadLetter` xanh. Không gửi tin hỏng vào topic thật |
| 8 | TD-I03-03 | Lấy kết quả test trong CI của Catalogue và Booking cho điểm 1 đến 5 | Các test ở Design mục 7 đều xanh. Điểm 2, 3, 4 chỉ kiểm bằng test, vì trên `main` không canh đúng lúc được |
| 9 | TD-I03-03 | Tìm trong log Catalogue cảnh báo phòng đã lưu trữ mà còn booking | Không có dòng nào |

Hình giải thích từng điểm: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05]].

## Bằng chứng

Kiểm ngày 31/12/2026, 17:50 đến 18:10, trên web thật bằng tài khoản mẫu "Sample Resort Phuket". Agent bấm trên trình duyệt của Luong Chi Bach.

| # | Kết quả | Bằng chứng |
|---|---|---|
| 1 | 🟢 Đạt | Xóa "Test Branch 31-12" khi còn một phòng: API trả `409`, web báo chi nhánh còn phòng |
| 2 | 🟢 Đạt | Lưu trữ "Test Room 31-12": API trả `202`, web hiện "Archiving..." rồi tự chuyển sang "Room archived", không cần tải lại |
| 3 | 🟢 Đạt | Xóa lại chi nhánh: API trả `204`, chi nhánh biến mất. Phòng đã lưu trữ vẫn mở xem được, chỉ đọc |
| 4 | 🟡 Chỉ có test trong CI | Phòng duy nhất có booking chờ duyệt là River View King, phòng mẫu thật. Nếu lỗi thì phòng mẫu mất hẳn khỏi web. Test `aRoomIsArchivedOnlyWithoutActiveBookings` (Catalogue) và `aRoomWithABookingIsNeverReportedAsArchived` (Booking) đều xanh trong CI |
| 5 | 🟢 Đạt | Đưa ảnh B lên đầu bằng nút mũi tên (chưa thử thao tác kéo): ảnh bìa đổi ở danh sách phòng và ở trang phòng của web CP |
| 6 | 🟢 Đạt | Job bảng tra chạy mỗi giờ từ 11:30, log không có cảnh báo. Job ảnh chạy lần đầu 03:30 ngày 01/01, log: `Photo cleanup: 0 unused files, deleting is off` |
| 7 | 🟢 Đạt | `DeadLettersTests` 17/17 ở cả hai: [CI Catalogue](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/actions/runs/52882466202), [CI Search](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/actions/runs/52885650579) |
| 8 | 🟢 Đạt | [CI Catalogue](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/actions/runs/52882466202) 118 test, [CI Booking](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/actions/runs/52880546564) 179 test, không lỗi; 6 test bị bỏ qua là test PayPal Sandbox |
| 9 | 🟢 Đạt | Log Catalogue từ 11:30 không có dòng cảnh báo nào về phòng đã lưu trữ còn booking, không có `ERROR` |

Luong Chi Bach đồng ý đóng issue #312 ngày 02/01/2027. Xóa ảnh thật vẫn đang tắt; muốn bật thì xem danh sách trong log trước.

Sau khi lưu trữ, phòng thử cũng biến mất khỏi kết quả tìm ở web CP. Dữ liệu thử còn lại: một phòng đã lưu trữ, không hiện với khách.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Sổ nợ I03]]
