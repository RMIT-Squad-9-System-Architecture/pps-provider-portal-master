---
id: PLAN-M2-46
tags: [planning, milestone-2, sprint-6, pps]
domain: I06
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🧩 PLAN-M2-46 - S6-11 - Design

> [!abstract] TL;DR
> Code tính năng đã có trên `main` và đang tắt. Còn thiếu một dòng trong `pps-deploy`: hiện đặt công tắc trên server cũng không có tác dụng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/00-index|PLAN-M2-46]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/03-rollout/00-index|Rollout]]

## 1. Tính năng chạy thế nào

| Bước | Ai | Làm gì |
|---|---|---|
| 1 | CP | Khách yêu thích một sự kiện, CP gửi `rs.event.favorite` |
| 2 | Event | Lưu lịch. Sự kiện còn từ 60 ngày trở xuống thì tới hạn ngay; xa hơn thì chờ tới mốc 60 ngày |
| 3 | Event | Mỗi phút tìm lịch tới hạn và hỏi Search 2 provider tốt nhất còn phòng ở thành phố đó |
| 4 | Event | Nhận câu trả lời, gửi `rs.event.notification` cho CP. Mỗi yêu thích chỉ một gợi ý |
| 5 | Event | Search không trả lời sau 3 lần hỏi thì dừng hẳn và báo vào `rs.event.favorite.dlt` |

Công tắc đang tắt thì bước 1 và 2 vẫn chạy: yêu thích được lưu và chờ. Bước 3 trở đi chỉ chạy khi bật.

## 2. Còn thiếu gì để bật

| Việc | Vì sao | Nằm ở |
|---|---|---|
| Truyền biến vào container | `machines/m2/compose.yaml` không có `PPS_EVENT_SUGGESTIONS_ENABLED` ở service `event-notification`. Chỉ đặt trong `ENV_M2` thì container không thấy | Thêm `PPS_EVENT_SUGGESTIONS_ENABLED: ${PPS_EVENT_SUGGESTIONS_ENABLED:-false}` vào PR phân quyền Kafka của `pps-deploy` (PR thứ 8, PLAN-M2-30). Merge xong công tắc vẫn tắt |
| Chạy lại yêu thích bị dừng (TD-I06-08) | Sổ nợ I06 yêu cầu trả trước khi bật | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design\|PLAN-M2-45 mục 3]], PQ-4502 chốt A2 ngày 30/12; giải thích ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-replay-favorites\|QA-01]] |
| CP sẵn sàng nhận | CP chưa gửi, chưa đọc qua Kafka; chờ task T144 của CP, hạn 04/01 | [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/04-pending-questions/01-open-questions\|PQ-4601]], chưa chốt |
| Quyền Kafka | Tài khoản `pp-event` cần ghi `rs.event.notification` | Đã có trong [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design\|bảng quyền PLAN-M2-30]] |

## 3. Điều cần để ý khi bật

> [!warning] Các yêu thích đang chờ sẽ được gửi ngay
> Mọi yêu thích đã tới hạn trong lúc công tắc tắt sẽ được xử lý ở lượt quét đầu tiên, kể cả yêu thích thử. Tin đã gửi cho CP thì không rút lại được. Vì vậy phải đếm và xem trước khi bật.

- Sự kiện đã kết thúc thì Event tự bỏ qua, không gửi.
- Thành phố chưa có phòng phù hợp thì gợi ý có 0 provider. Đây là kết quả hợp lệ.

## 4. Test đã có

`EventFlowTests` chạy với công tắc bật: gợi ý đúng 2 provider, hỏi Search tối đa 3 lần, bỏ câu trả lời cho ngày cũ, bỏ qua sự kiện đã qua. Chưa thử lần nào trên server.

**Trường hợp biên (unit test phải có)**

Đối chiếu `EventFlowTests` trước: trường hợp nào đã có test thì ghi tên test, chưa có thì thêm. Test thêm vào nhánh chung của Event.

| Trường hợp biên | Phải thấy |
|---|---|
| Biến `PPS_EVENT_SUGGESTIONS_ENABLED` không có, để rỗng, hoặc `false` | Không gửi gợi ý nào |
| Yêu thích đã tới hạn khi công tắc còn tắt, sau đó bật | Mỗi yêu thích gửi đúng một gợi ý |
| Tắt lại khi còn yêu thích đang chờ | Ngừng gửi, không mất dòng đang chờ |
| Search chỉ trả về 1 provider, hoặc không có provider nào | Không lỗi; kết quả đúng theo contract PP-API-12 |
| `ADDED` gửi trùng; `REMOVED` đến ngay trước lúc gửi | Một gợi ý; không gửi gợi ý đã hủy |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Sổ nợ I06]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
