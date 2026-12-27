---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🗄️ PLAN-M2-16 - I06 Dữ liệu

> [!abstract] TL;DR
> Mỗi service một database, không chia theo nước. Chỉ giữ kết quả mới nhất của mỗi provider.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/00-index|03-design]]

## Bảng và shard

| Database | Bảng |
|---|---|
| `rating` | `rating_request`, `rating_stats_result`, `rating_subcategory_stat`, `predefined_option_stat`, `review_snapshot`, `provider_rating_summary`, `outbox_message` |
| `event_notification` | `event_favorite_schedule`, `event_suggestion`, `suggested_provider`, `processed_message`, `outbox_message` |

ERD thiếu vài cột mà màn hoặc contract cần, sẽ thêm:

| Chỗ thêm | Vì sao |
|---|---|
| `rating_stats_result`: `provider_id`, số lượng từng mức sao | Màn hiện phân bố 5 sao; ERD chỉ có điểm trung bình |
| `rating_request`: `payload`, `chain_id`, `page_number` | Gửi lại đúng nội dung cũ; nối các trang bình luận |
| `review_snapshot`: `provider_id`, `reviewer_name` | Màn lọc theo provider và hiện tên khách |
| `review_snapshot.comment` thành `TEXT` | CP cho tới 1.000 từ, vượt `VARCHAR(2000)` |
| `provider_rating_summary.source_version` | Event cần số phiên bản tăng dần |

## Migration và index

Flyway chạy khi khởi động.

| File | Nội dung |
|---|---|
| Rating `V1__rating.sql` → `V3__outbox_sent_index.sql` | Bảng chính, `message_quarantine`, index để xóa tin đã gửi |
| Rating `V4__rating_request_indexes.sql` | Index để dọn `rating_request` và để tìm lượt hỏi cuối của provider |
| Event `V1__event_notification.sql`, `V2__outbox_sent_index.sql` | Bảng chính, index để xóa tin đã gửi |
| Event `V3__outbox_topic_index.sql` | Index outbox còn chờ theo topic |

Index khác: bình luận theo provider và ngày, yêu cầu còn chờ theo giờ gửi lại, lịch sự kiện theo `due_at`.

**Dọn dữ liệu.** `rating_request` đã đóng quá 7 ngày thì xóa, trừ dòng mà bản đã lưu còn trỏ tới. Outbox đã gửi và tin cách ly cũng giữ 7 ngày.

## Dữ liệu seed

Giống mock: `owner.vn` 24 bình luận, `owner.th` 8. Seed ghi sẵn thống kê như thể CP đã gửi, sao cho điểm tổng khớp khi tính tay từ bình luận. Tên khách là giả. Có gửi `pp.rating.summary-updated` để Search có điểm. Lần reload đầu tiên nhận được trả lời của CP thì số thật thay số mẫu.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/07-rating-service-field-guide|D04 Rating fields]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/08-event-notification-service-field-guide|D04 Event fields]]
