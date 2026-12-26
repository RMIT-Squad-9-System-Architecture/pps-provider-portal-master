---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-26
---
# 🧾 PLAN-M2-13 - I03 Technical Debt

> [!abstract] TL;DR
> Những chỗ cố ý làm gọn để kịp hạn. Mã TD-I03-NN.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## Việc trễ sang Sprint 6

- Các dòng "Sprint 6" ở bảng dưới.

## Chỗ làm tắt và rủi ro

| ID        | Nợ                                                                                                                                        | Rủi ro                                                                                                                          | Trả khi                                    |
| --------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| TD-I03-01 | Token giả ở local                                                                                                                         | Không còn                                                                                                                       | ✅ Xong 2026-12-26: dùng `pps-security-lib` |
| TD-I03-02 | Chưa có job dọn dòng thừa trong `branch_directory`, `room_directory` khi tạo lỗi giữa chừng (D05 §5.4)                                    | Dòng thừa vô hại, tra ra thì trả `404`                                                                                          | Sprint 6                                   |
| TD-I03-03 | Lưu trữ phòng kiểm theo bản sao số booking, trễ vài giây; chưa có bước Booking chặn giữ phòng trước (PQ-52)                               | Booking tạo đúng lúc lưu trữ có thể lọt                                                                                         | Sprint 6                                   |
| TD-I03-04 | Relay dùng khóa PostgreSQL thay cho `transactional.id` của Kafka (D05 §6.1)                                                               | Đủ khi mỗi shard một relay; chưa chặn được producer cũ còn treo                                                                 | Sprint 6 nếu cần                           |
| TD-I03-05 | Tin lỗi vào `.dlt` ở dạng thô, chưa theo schema `DeadLetter`                                                                              | Khó tra hơn                                                                                                                     | Sprint 6                                   |
| TD-I03-07 | `matchMode=ANY` trả `INVALID_FILTER`                                                                                                      | CP chưa dùng được tìm toàn văn                                                                                                  | Sprint 6, M2-06.4                          |
| TD-I03-08 | Extension `pg_trgm` phải do superuser tạo trên Máy 6, chưa có trong script `machines/m6/init`                                             | Quên thì Search không khởi động                                                                                                 | Trước khi merge PR Search #5               |
| TD-I03-10 | Chưa có `PUT /rooms/{id}/images/order` (D19) và job dọn file ảnh thừa trên R2                                                             | Muốn đổi ảnh bìa phải xóa rồi tải lại; file thừa tốn ít dung lượng                                                              | Sprint 6                                   |
| TD-I03-09 | Chưa có cache Redis và bộ nhớ đệm shard của Search (D05 §8)                                                                               | Mỗi request đọc database                                                                                                        | Sprint 6                                   |
| TD-I03-11 | Chưa có API xóa chi nhánh (SM-05 T3, D20 §2), Sprint 5 cũng không có task cho việc này                                                    | Chi nhánh tạo nhầm chỉ sửa được, không xóa được                                                                                 | Chờ team xếp task                          |
| TD-I03-12 | Catalogue và Search đếm số lần thử lại của Kafka trong bộ nhớ, D06 §5.3 yêu cầu lưu bền                                                   | Service khởi động lại thì đếm lại từ đầu                                                                                        | Sprint 6                                   |
| TD-I03-13 | Relay gửi đúng tin đã lưu trong outbox. D06 §6.2 yêu cầu đọc lại trạng thái chính chủ, giữ mốc version mỗi key và dùng `transactional.id` | Hai relay cùng chạy lúc chuyển giao có thể ghi bản cũ sau bản mới; consumer vẫn bỏ version cũ, trừ khi Kafka đã nén mất bản mới | Luong Chi Bach đã phản hồi 2026-12-26: sửa ngay, [xem reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304#issuecomment-8095365474) |
| TD-I03-14 | API cho web trả lỗi phẳng `{code, message, retryable, details}`, service của I01 trả `{error, requestId}`                                 | Web đọc được cả hai dạng                                                                                                        | Luong Chi Bach đã phản hồi 2026-12-26: sửa ngay, [xem reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304#issuecomment-8095365474) |
| TD-I03-06 | DevOps registry chưa có các biến mới                                                                                                      | Người khác khó tìm nghĩa của biến                                                                                               | Khi merge PR #26                           |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
