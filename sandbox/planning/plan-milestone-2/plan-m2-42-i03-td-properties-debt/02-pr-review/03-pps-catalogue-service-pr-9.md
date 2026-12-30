---
id: PLAN-M2-42
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📝 I03-TD - Comment pps-catalogue-service#9

> [!abstract] TL;DR
> Cả 6 comment đã sửa. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/02-summary|Tóm tắt review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/04-pps-search-service-pr-10|pps-search-service-pr-10]]

| Mục | Nội dung |
|---|---|
| PR | [pps-catalogue-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/9), commit `f67db90` |
| Domain | I03 Properties |
| Trọng tâm | K1 lưu trữ phòng cách D, K3 khóa và outbox, K7 database tắt |
| Điểm ổn | Đủ 5 điểm của QA-05: dấu `archiving` không ra Kafka, câu trả lời cũ không đóng nhầm phòng. Chủ sở hữu luôn lấy từ token. Job dọn ảnh giữ file khi còn nghi ngờ |
| Chưa kiểm | `RoomImageTests` chỉ chạy trên CI vì laptop không có `cwebp`. Chưa chạy job dọn ảnh với R2 thật, chưa chạy trên server |

## Comment

| Mã        | File:dòng                                 | Khía cạnh | Mức | Vấn đề                                                                                                                                                                                                                                                                                                                                                     | Đề xuất sửa                                                                                                                                                   | Link PR   | Trạng thái                 |
| --------- | ----------------------------------------- | --------- | --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- | -------------------------- |
| I03-RC-01 | `config/KafkaConsumerConfig.java:43`      | K7        | 🔴  | Khi database của một shard tắt, code mở giao dịch thất bại và Spring báo `CannotCreateTransactionException`. Cấu hình không coi đây là lỗi database, nên service chỉ thử 3 lần rồi bỏ tin vào `.dlt`. Ở PR này câu trả lời lưu trữ của Booking được xử lý trong giao dịch, nên Catalogue có thể mất câu trả lời đó và phòng chờ mãi. Trước PR thì không bị | Coi `TransactionException` như lỗi database và thử lại tới khi database chạy lại. Có `KafkaConsumerConfigTests`, test này đỏ khi bỏ phần sửa                  | Chưa đăng | Đã sửa ở `9453897`         |
| I03-RC-02 | `service/DirectoryCleanupService.java:49` | K8        | 🟡  | Plan yêu cầu test trường hợp shard không trả lời, nhưng PR chưa có test đó. Trường hợp nhiều hơn 500 dòng cũng chưa có test                                                                                                                                                                                                                                | Thêm `DirectoryCleanupServiceTests`: shard lỗi thì giữ dòng, shard kia vẫn được dọn; đọc hết mọi trang                                                        | Chưa đăng | Đã sửa ở `9453897`         |
| I03-RC-03 | `CatalogueApiTests.java:521`              | K8, K3    | 🟡  | PR mới test một chiều: xóa chi nhánh trước, tạo phòng sau. Chiều ngược lại chưa có test                                                                                                                                                                                                                                                                    | Thêm test: phòng đang được tạo thì lệnh xóa chi nhánh phải chờ, rồi nhận `409 BRANCH_HAS_ROOMS`. Test này đỏ khi bỏ khóa                                      | Chưa đăng | Đã sửa ở `9453897`         |
| I03-RC-04 | `messaging/DeadLetters.java:58`           | K7        | ⚪   | Log khi một tin vào `.dlt` thiếu `correlationId`, trong khi D06 §5.5 yêu cầu ghi. Người trực khó tìm lại đơn liên quan                                                                                                                                                                                                                                     | Ghi thêm `correlationId`, không ghi nội dung tin                                                                                                              | Chưa đăng | Đã sửa ở `9453897`         |
| I03-RC-05 | `config/KafkaConsumerConfig.java:43`      | K7        | ⚪   | Service thử lại **mãi** với mọi `DataAccessException`, kể cả lỗi không tự hết, ví dụ dữ liệu trái ràng buộc của bảng. Một tin như vậy chặn mọi tin sau nó trong cùng partition. D06 §5.1 chỉ cho thử lại mãi với lỗi hạ tầng tạm thời. Hành vi này có từ trước PR                                                                                          | Tách hai loại lỗi bằng `Failures.willPass`: chỉ lỗi tạm thời thử lại mãi, lỗi khác thử 3 lần rồi bỏ ra. Lỗi không có mã được coi là tạm thời, vì khi kết nối đứt giữa giao dịch thì bước rollback làm mất mã gốc | Chưa đăng | Đã sửa ở `b7826c2`, xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-retry-forever\|QA-01]] |
| I03-RC-06 | `.env.example:25`                         | K10       | ⚪   | Cả nhóm dùng chung bucket ảnh `local`, còn mỗi laptop có database riêng. Ai bật xóa thật ở laptop thì job sẽ xóa ảnh của người khác. PR để mặc định là tắt, và đã có thêm dòng cảnh báo ở `9453897`                                                                                                                                                        | Job không bao giờ xóa thật trong bucket chung `pp-room-images-local`, kể cả khi bật công tắc. Ai muốn thử xóa thật thì tự tạo bucket R2 của mình. Compose ở local luôn dùng bucket chung, nên chỉ thử được khi chạy service bằng Maven hoặc IDE | Chưa đăng | Đã sửa ở `b7826c2`, `f67db90` |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design|Design của PLAN-M2-42]]
