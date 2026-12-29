---
id: HO-M2-46
tags: [handoffs, milestone-2, qna, kafka, pps]
aliases: [QA-04 PQ-4601 CP sẵn sàng chưa]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 QA-04 - PQ-4601: CP đã sẵn sàng nhận gợi ý sự kiện chưa?

> [!abstract] TL;DR
> **Chưa.** PP gửi gợi ý qua Kafka, còn CP vẫn đang gọi REST. CP có task T144 để chuyển sang Kafka, hạn 04/01, chưa có PR. Việc còn phải chốt: PP bật công tắc ngày 02/01 hay chờ CP.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-replay-favorites|QA-01 Gợi ý sự kiện]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** PQ-4601 chờ Luong Chi Bach chốt.

## 1. PQ-4601 hỏi gì?

Chị Lan là khách Premium, bấm thích một concert ở Đà Nẵng. PP tìm 2 khách sạn được đánh giá tốt nhất còn phòng ở đó, rồi gửi cho CP để CP hiện cho chị Lan.

Việc này cần hai bên: **PP gửi** và **CP nhận**. Phần PP đã có code, đang tắt bằng một công tắc. PQ-4601 hỏi: nếu PP bật công tắc thì đầu bên kia đã có ai nhận chưa?

## 2. Hôm nay hai bên đang thế nào?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-04-1-two-channels.excalidraw.png]]

*Giống như CP gọi điện thoại, còn PP chỉ ngồi chờ thư. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-04-1-two-channels.excalidraw|mở bản Excalidraw]]*

| | Kênh REST | Kênh Kafka |
|---|---|---|
| **CP** | Có code, đang gọi | Chưa có code |
| **PP** | Chưa có API | Có code nghe; phần gửi gợi ý đang tắt |

Contract cho phép cả hai kênh, mỗi kênh ứng với một mức: Simplex và Medium dùng REST, WebSocket; **Ultimo dùng Kafka**. PP làm thẳng mức Ultimo. CP làm từ thấp lên, nên chưa tới Kafka.

> [!warning] Hệ quả
> Trên live hiện nay không khách nào nhận được gợi ý. Bật công tắc của PP cũng chưa thay đổi được điều đó, vì chưa có yêu thích nào từ CP đi vào Kafka.

## 3. Khi nào CP xong?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-04-2-timeline.excalidraw.png]]

*PP có hạn 02/01, CP dự kiến lên main 05/01. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-04-2-timeline.excalidraw|mở bản Excalidraw]]*

- **[T144](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/277)**: gửi yêu thích sang PP qua Kafka, chỉ cho khách Premium. Người làm: **Bach Nguyen** (CP), không phải Luong Chi Bach. Kiểm 30/12: chưa có nhánh hay PR.
- **[T102](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/235)**: nhắc sự kiện trước hai tháng, người làm Lam. Issue này ghi còn chờ T144 và phần Kafka của PP.

T144 mô tả rõ phần **gửi** yêu thích, nhưng không nói rõ phần **đọc** `rs.event.notification`. Phải hỏi, vì thiếu phần đọc thì chị Lan vẫn không thấy gì.

## 4. Có những cách nào?

| | A. Chờ CP xong rồi mới bật | B. Bật 02/01, không kiểm gì thêm | C. Bật 02/01, PP tự kiểm nửa của mình |
|---|---|---|---|
| Khách thấy gợi ý từ ngày | Khi T144 lên live | Khi T144 lên live | Khi T144 lên live |
| Phát hiện lỗi phía PP | Muộn, sát đợt test 06/01 | Muộn | **Sớm, từ 02/01** |
| Giữ được hạn S6-11 | Không | Có, nhưng không có bằng chứng | Có cho nửa PP |
| Cần cẩn thận | Dồn việc vào 05/01 | Lỗi nằm im tới khi CP bật | Tin thử nằm lại trong Kafka tối đa 7 ngày, phải báo CP bỏ qua |

**Đề xuất C.** Ngày 02/01 PP gửi một yêu thích thử vào Kafka và xem gợi ý đi ra. Hai bên thử chung từ màn hình CP **ngày 04/01** (Luong Chi Bach chọn 30/12). T144 dự kiến merge 05/01, nên phải nhờ Bach Nguyen đưa lên live sớm hơn. S6-11 chỉ đóng hẳn sau lần thử chung đó.

## 5. Gửi Bach Nguyen (CP)

Tin nhắn, hình và form để Bach Nguyen điền nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/05-communicate/00-index|Communicate của PLAN-M2-46]]. Contract đã ghi sẵn CP đọc bằng group `cp-premium-event-notification`, nên chỉ cần xác nhận.

## 6. Đi vào code

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-04-3-sequence.excalidraw.png]]

*Hai mũi tên vàng là phần CP còn phải viết. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-04-3-sequence.excalidraw|mở bản Excalidraw]]*

### Bước 1. CP đang gọi REST

`ProviderPortalRestClient.java` của CP Premium:

```java
private static final String SUGGESTIONS_PATH = "/api/v1/partner/event-suggestions";
```

Tìm trong code các repo PP trên `main` không có đường dẫn này, cũng không có `/ws/partner`. CP coi đó là "chưa lấy được gợi ý" và khách không thấy gì.

### Bước 2. CP cần gửi yêu thích vào Kafka

Tên topic đã khai sẵn trong `Topics.java` của CP (`EVENT_FAVORITE`, `EVENT_NOTIFICATION`), nhưng chưa service nào dùng.

### Bước 3. PP nghe và lưu lịch

PP Event đã nghe `rs.event.favorite` bằng group `pp-event-favorites`, đang chạy trên Máy 4. Nhận được yêu thích thì lưu vào bảng `event_favorite_schedule`, kể cả khi công tắc tắt.

### Bước 4. Công tắc của PP

`SuggestionJob.java` của PP Event chỉ chạy khi công tắc bật:

```java
@ConditionalOnBooleanProperty("pps.event.suggestions-enabled")
```

Job này tìm yêu thích tới hạn, hỏi Search, rồi Event gửi `rs.event.notification`.

### Bước 5. CP đọc gợi ý

CP cần một listener đọc `rs.event.notification`. Group của listener này phải có trong [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|bảng quyền Kafka]], nếu không sẽ bị chặn sau khi khóa ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/01-decision-qna/qa-03-cp-permission-list|PQ-3003]]).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/04-pending-questions/01-open-questions|Câu hỏi mở của PLAN-M2-46]]
- [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/01-design|Design của PLAN-M2-46]]
