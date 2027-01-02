---
id: PLAN-M2-46
tags: [planning, milestone-2, sprint-6, pps]
domain: I06
status: Draft
created: 2026-12-30
updated: 2026-12-31
---
# 🧩 PLAN-M2-46 - S6-11 - Design

> [!abstract] TL;DR
> Code tính năng, công tắc trong `pps-deploy`, script chạy lại và quyền Kafka đều đã có trên `main`. Tính năng đang tắt. Còn chốt PQ-4601 và giờ thử chung với CP ngày 04/01.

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

### Ai gửi gì cho ai

```mermaid
sequenceDiagram
    autonumber
    participant CP as Customer Portal
    participant E as Event Notification
    participant S as Search
    CP->>E: rs.event.favorite, khách yêu thích sự kiện
    E->>E: Lưu lịch gợi ý
    Note over E: Chờ tới mốc 60 ngày trước sự kiện
    E->>S: Hai provider tốt nhất còn phòng ở thành phố này?
    S-->>E: Danh sách 0 đến 2 provider
    E->>CP: rs.event.notification, gợi ý cho khách
```

### Một lịch gợi ý đi qua những trạng thái nào

```mermaid
stateDiagram-v2
    state "Đang chờ" as W
    state "Đang hỏi Search" as Q
    state "Đã gửi gợi ý" as D
    state "Đã hủy" as C
    state "Dừng, báo vào .dlt" as F
    [*] --> W: Khách yêu thích
    W --> C: Khách bỏ yêu thích
    W --> Q: Còn 60 ngày và công tắc đang bật
    Q --> D: Search trả lời
    Q --> F: 3 lần không trả lời
    F --> W: Chạy script replay-favorites
```

## 2. Còn thiếu gì để bật

| Việc | Hiện trạng | Nằm ở |
|---|---|---|
| Truyền biến vào container | ✅ Xong 31/12. Biến đã có ở service `event-notification`, mặc định tắt | `machines/m2/compose.yaml` của `pps-deploy` |
| Chạy lại yêu thích bị dừng (TD-I06-08) | ✅ Xong 31/12: `scripts/replay-favorites.sh` của `pps-deploy` | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design\|PLAN-M2-45 mục 3]], PQ-4502 chốt A2 ngày 30/12; giải thích ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-replay-favorites\|QA-01]] |
| CP sẵn sàng nhận | 🟡 CP báo phần gửi và đọc đã lên live tối 30/12, sẵn sàng thử ngày 04/01. Còn thiếu giờ thử | Trả lời ở [PR #350](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/350), chưa merge; [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/04-pending-questions/01-open-questions\|PQ-4601]] chưa chốt |
| Quyền Kafka | Tài khoản `pp-event` cần ghi `rs.event.notification` | ✅ Đã bật 31/12, theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design\|bảng quyền PLAN-M2-30]] |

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
