---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-31
---
# 🧾 PLAN-M2-13 - I03 Technical Debt

> [!abstract] TL;DR
> Những chỗ cố ý làm gọn để kịp hạn. Mã TD-I03-NN.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

**Plan trả nợ Sprint 6:** [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/00-index|PLAN-M2-42 I03-TD Nợ của Properties & Search]]

## Việc trễ sang Sprint 6

- Các dòng "Sprint 6" ở bảng dưới.

## Chỗ làm tắt và rủi ro

| ID | Nợ | Rủi ro | Trả khi |
|---|---|---|---|
| TD-I03-01 | Token giả ở local | Không còn | ✅ Xong 2026-12-26: dùng `pps-security-lib` |
| TD-I03-02 | Chưa có job dọn dòng thừa trong `branch_directory`, `room_directory` khi tạo lỗi giữa chừng (D05 §5.4) | Không còn | ✅ Xong 2026-12-31. [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main\|Bằng chứng]] |
| TD-I03-03 | Lưu trữ phòng kiểm theo bản sao số booking, trễ vài giây; chưa có bước Booking chặn giữ phòng trước (PQ-52) | Không còn | ✅ Xong 2026-12-31: Booking xác nhận hết booking rồi mới lưu trữ. [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main\|Bằng chứng]] |
| TD-I03-04 | Relay chỉ dùng khóa PostgreSQL, chưa có `transactional.id` của Kafka (D05 §6.1) | Không còn | ✅ Xong 2026-12-27: có `transactional.id` cố định, xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay\|Outbox relay]] |
| TD-I03-05 | Tin lỗi vào `.dlt` ở dạng thô, chưa theo schema `DeadLetter` | Không còn | ✅ Xong 2026-12-31. [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main\|Bằng chứng]] |
| TD-I03-07 | `matchMode=ANY` trả `INVALID_FILTER` | CP chưa dùng được tìm toàn văn | Sprint 6, M2-06.4 |
| TD-I03-08 | Extension `pg_trgm` chưa có trong script `machines/m6/init` | Không còn | ✅ Xong 2026-12-27: có trong `20-app-users.sh`, PR #26 |
| TD-I03-10 | Chưa có `PUT /rooms/{id}/images/order` (D19) và job dọn file ảnh thừa trên R2 | Muốn đổi ảnh bìa phải xóa rồi tải lại; file thừa tốn ít dung lượng | 🟡 31/12: đổi thứ tự ảnh đã xong. Job dọn ảnh đã deploy, chỉ liệt kê, chờ xem log lần chạy đầu 3:30 sáng 01/01. [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main\|Bằng chứng]] |
| TD-I03-09 | Chưa có cache Redis và bộ nhớ đệm shard của Search (D05 §8) | Mỗi request đọc database | Sprint 6 |
| TD-I03-11 | Chưa có API xóa chi nhánh (SM-05 T3, D20 §2), Sprint 5 cũng không có task cho việc này | Không còn | ✅ Xong 2026-12-31. [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main\|Bằng chứng]] |
| TD-I03-12 | Catalogue và Search đếm số lần thử lại của Kafka trong bộ nhớ, D06 §5.3 yêu cầu lưu bền | Service khởi động lại thì đếm lại từ đầu | Chưa hẹn; không đổi ERD ở đợt nợ Sprint 6 (PQ-4202, 30/12) |
| TD-I03-13 | Relay gửi đúng tin đã lưu, chưa đọc lại trạng thái chính chủ (D06 §6.2) | Không còn | ✅ Xong 2026-12-27: đọc lại trạng thái, có mốc phiên bản, xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay\|Outbox relay]] |
| TD-I03-14 | API cho web trả lỗi phẳng, khác service của I01 | Không còn | ✅ Xong 2026-12-27: trả `{error, requestId}` như I01 |
| TD-I03-15 | Năm service thử lại mãi cả với lỗi database không tự hết (I03-RC-05, I05-RC-05, I06-RC-03). Cách sửa: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-retry-forever\|QA-01]] | Không còn | ✅ Xong 2026-12-31: cả năm PR đã merge và deploy. [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main\|Bằng chứng]] |
| TD-I03-06 | DevOps registry chưa có các biến mới | Không còn | ✅ Xong 2026-12-31: biến mới có trong DevOps registry. [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main\|Bằng chứng]] |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
