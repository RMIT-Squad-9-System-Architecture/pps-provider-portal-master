---
id: PLAN-M2-45
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I06
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🧩 PLAN-M2-45 - I06-TD - Design

> [!abstract] TL;DR
> Trả TD-I06-08 bằng script chạy lại (A2, PQ-4502). TD-I06-04 và TD-I06-06 để lại vì phải thêm bảng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/00-index|PLAN-M2-45]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/03-rollout/00-index|Rollout]]

## 1. Hai nợ để lại

| Mã | Vì sao phải đổi ERD | Để lại thì sao |
|---|---|---|
| TD-I06-04 | Rating cần bảng mã provider, và phải thêm Rating vào danh sách đọc `pp.account.provider-changed` ở Kafka catalog | Provider mới chưa có điểm ở Search cho tới khi provider đó mở màn Ratings |
| TD-I06-06 | Cần bảng đếm số lần thử lại | Service khởi động lại thì tin lỗi được thử thêm vài lần; không mất tin |

## 2. Phần còn làm trong đợt này

Event chép nguyên văn tin lỗi của `pp.search.top-providers.response` vào `.dlt`. Sửa theo mẫu `DeadLetter` có sẵn trong [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]], giống TD-I03-05. `rs.event.favorite.dlt` giữ đúng mẫu của contract CP. Rating không có code trong đợt này.

## 3. Trả TD-I06-08 bằng script chạy lại (A2)

Chỉ lỗi Search hỏng mới được hỏi lại đủ 3 lần, nên `attempt_count = 3` cho biết yêu thích nào cần chạy lại.

- Script nằm trong `pps-deploy`, chạy trên database `event_notification`. Không sửa code Event cho phần này.
- Chọn lịch `DEAD_LETTERED`, `attempt_count = 3`, sự kiện chưa kết thúc theo giờ của thành phố.
- Đưa về `SCHEDULED`, `attempt_count = 0`, `correlation_id = NULL`, `due_at = now()`, tăng `version`.
- Mặc định chỉ in danh sách; phải xác nhận mới đổi dữ liệu. Chỉ chạy khi Search đã chạy lại.

Câu SQL phác thảo và so sánh với A1, B, C: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-replay-favorites|QA-01]].

**Test phải có**

| Trường hợp | Phải thấy |
|---|---|
| Dừng vì Search hỏng, rồi chạy script | CP nhận đúng một gợi ý |
| Chạy script hai lần | Vẫn chỉ một gợi ý |
| Dừng vì sai thành phố ở lần hỏi đầu | Script không chọn |
| Đã gửi gợi ý, hoặc sự kiện đã kết thúc | Script không chọn |
| Khách đã bỏ yêu thích | Không còn dòng, không có gì để chạy lại |

**Trường hợp biên (unit test phải có)**

| Trường hợp biên | Phải thấy |
|---|---|
| `attempt_count` là 2, hoặc lịch chưa ở `DEAD_LETTERED` | Script không chọn |
| Sự kiện kết thúc đúng hôm nay theo giờ thành phố, trong khi giờ UTC đã sang ngày khác | Script vẫn chọn |
| Không có dòng nào cần chạy lại | In "không có", thoát bình thường |
| Chỉ xem, chưa xác nhận | Dữ liệu không đổi |
| Search vẫn hỏng khi chạy lại | Hỏi tối đa 3 lần rồi dừng, chạy script lần sau vẫn chọn được |
| Câu trả lời cũ của Search đến sau khi chạy lại | Bỏ qua, vì `correlation_id` đã đổi |
| Tin `pp.search.top-providers.response` rỗng hoặc không phải JSON | Vào `.dlt` đúng mẫu, không có nội dung tin gốc |

## 4. Đối chiếu A2 với spec

| Spec | Yêu cầu | A2 |
|---|---|---|
| Contract PP-API-12 | Mỗi yêu thích đúng một gợi ý | ✅ Không chọn yêu thích đã gửi; `event_suggestion.favorite_id` là duy nhất |
| Contract PP-API-12 | Xếp hạng provider tính lúc gửi | ✅ Event hỏi lại Search nên lấy dữ liệu mới |
| Contract PP-API-12 | `REMOVED` hủy gợi ý chưa gửi | ✅ Dòng đã bị xóa nên script không thấy |
| Contract, `rs.event.favorite.dlt` | PP tạo và đọc, CP không đọc | ✅ CP không thấy tin lỗi, chỉ thấy gợi ý đến muộn |
| Contract PP-API-12, PP-EVENT-U02 | Gửi ngay khi tới hạn | ⚠️ Gợi ý đến muộn khi Search hỏng. Không có A2 thì khách không nhận được gì |
| D06 §5.5 | Phát lại có kiểm soát, giữ ID nghiệp vụ, so với kết quả đã xử lý | ✅ Giữ `favorite_id`, có bước xem trước và xác nhận |
| ERD, field guide 08 | Không đổi bảng, cột, giá trị `status` | ✅ Chỉ dùng cột có sẵn |
| SM-13 | Mọi bước chuyển trạng thái phải có trong bảng | ❌ Chưa có `DEAD_LETTERED` về `SCHEDULED` do người vận hành. Thêm T11 ở bước S0 |

**Dòng T11 sẽ thêm vào [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-13 Event favorite schedule|SM-13]]**

| # | Từ | Sự kiện | Guard | Đến | Hành động |
|---|---|---|---|---|---|
| T11 | `DEAD_LETTERED` | Người vận hành chạy script phát lại (D06 §5.5) | `attempt_count = 3` và `end_date >= hôm nay` | `SCHEDULED` | `due_at = now`, `correlation_id = NULL`, `attempt_count = 0` |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Sổ nợ I06]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
