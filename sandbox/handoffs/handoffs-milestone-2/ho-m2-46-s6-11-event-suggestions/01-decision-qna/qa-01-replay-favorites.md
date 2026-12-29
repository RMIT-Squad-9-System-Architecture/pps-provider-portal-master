---
id: HO-M2-46
tags: [handoffs, milestone-2, qna, pps]
aliases: [QA-01 Yêu thích bị dừng]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 💬 QA-01 - Gợi ý sự kiện là gì, và PQ-4502 hỏi gì?

> [!abstract] TL;DR
> Khi Search hỏng vài phút, Event bỏ cuộc và khách mất gợi ý, dù Search đã chạy lại. Có 4 phương án, không phương án nào đổi contract hay ERD. **Đã chốt A2**: một script tìm các yêu thích đã hỏi đủ 3 lần và cho chờ lại từ đầu.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/01-qna-log|QnA Log]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-04-cp-ready|QA-04 PQ-4601]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** PQ-4502 **đã chốt A2** (Luong Chi Bach 30/12). Kết luận dựa trên đọc code và spec, chưa chạy thử.

> [!tip] Đọc phần nào
> Mục 1 đến 4 giải thích bằng hình, không cần biết code. Mục 5 đi từng bước trong code.

## 1. Gợi ý sự kiện là gì?

Đây là tính năng gợi ý chỗ ở cho khách thích một sự kiện.

> [!important] "Event" trong note này là tên một service, không phải buổi concert
> - **Concert:** sự kiện chị Lan thích. CP quản lý, PP không quản lý.
> - **Event** (tên đầy đủ: Event Notification Service): service của PP, nhận tin "chị Lan thích concert này" và gửi gợi ý chỗ ở cho CP.
> - **Search:** service của PP, biết thành phố nào có provider nào còn phòng và điểm bao nhiêu.
>
> Event không có dữ liệu phòng, nên phải hỏi Search. Event **không** hỏi về concert, mà hỏi chỗ ở tại thành phố có concert, đúng những ngày diễn ra.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-1-normal.excalidraw.png]]

*Từ lúc chị Lan bấm tới lúc thấy gợi ý. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-1-normal.excalidraw|mở bản Excalidraw]]*

1. Chị Lan vào web của CP, bấm yêu thích một concert ở Đà Nẵng.
2. CP báo cho PP: "Chị Lan thích concert này". Service Event lưu lại.
3. Event hỏi service Search: "Ở Đà Nẵng, những ngày đó, 2 provider nào tốt nhất còn phòng?"
4. Search trả lời, ví dụ khách sạn A và homestay B.
5. Event gửi gợi ý đó cho CP.
6. CP hiện gợi ý cho chị Lan.

Concert còn hơn 60 ngày nữa thì Event đợi tới mốc 60 ngày mới hỏi.

Code đã viết xong nhưng **đang tắt**. Hiện nay Event mới chỉ lưu lại là chị Lan thích concert, chưa hỏi Search và chưa gửi gì. **S6-11 là việc bật tính năng này lên.**

## 2. PQ-4502 hỏi gì?

Vấn đề nằm ở bước 3. Giả sử đúng lúc Event hỏi thì Search đang hỏng.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-2-search-down.excalidraw.png]]

*Event chỉ hỏi 3 lần rồi thôi. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-2-search-down.excalidraw|mở bản Excalidraw]]*

- Event hỏi 3 lần, mất khoảng 3 đến 7 phút, đều không được.
- Event **bỏ cuộc** và đánh dấu yêu thích của chị Lan là dừng hẳn.
- 10 phút sau Search chạy lại, nhưng **không ai hỏi lại cho chị Lan**. Chị không nhận được gợi ý, và cũng không biết là mình bị sót.

Chị chỉ có gợi ý nếu bỏ yêu thích rồi bấm lại, hoặc concert đổi ngày. Hiện chưa ai bị, vì tính năng đang tắt. Bật lên thì mới có thể xảy ra.

> [!question] PQ-4502 chỉ hỏi một câu
> Những người bị sót như chị Lan thì PP xử lý thế nào?

**Việc nào làm trước?** Cách xử lý người bị sót (nợ TD-I06-08, trong PLAN-M2-45) làm trước, bật tính năng (S6-11, PLAN-M2-46) làm sau. Hai nợ còn lại của PLAN-M2-45 không ảnh hưởng tới S6-11.

## 3. Các cách xử lý

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-3-options.excalidraw.png]]

*Mỗi phương án và kết quả của nó. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-3-options.excalidraw|mở bản Excalidraw]]*

- **A. Làm một lệnh "hỏi lại".** Khi Search chạy lại, người vận hành chạy lệnh này. Lệnh tìm những người bị sót và cho Event hỏi lại từ đầu. Có hai cách tìm:
    - **A1:** đọc lại tin báo lỗi cũ. Tin này bị xóa sau 7 ngày, nên để lâu là không tìm được nữa.
    - **A2:** tìm những người đã được hỏi đủ 3 lần mà vẫn dừng. Con số này có sẵn trong bảng và không bị xóa sau 7 ngày.
- **B. Cứ bật, không xử lý.** Search hỏng lúc nào thì khách lúc đó bị sót.
- **C. Chưa bật.** Không ai bị sót, nhưng cũng chưa ai có gợi ý, và trễ hạn 02/01.

| | A1. Theo mã lỗi | A2. Theo số lần hỏi | B. Bật luôn | C. Lùi S6-11 |
|---|---|---|---|---|
| Cứu được yêu thích bị dừng | Có, trong 7 ngày | Có, tới khi sự kiện kết thúc | Không | Chưa bật nên chưa có ai bị |
| Chọn đúng yêu thích | Chính xác | Gần như chính xác, xem mục 4 | - | - |
| Phải làm thêm | Script đọc JSON của tin lỗi | Script đọc một cột có sẵn | Không | Không |
| Giữ hạn 02/01 | Được, nếu CP sẵn sàng | Được, nếu CP sẵn sàng | Được, nếu CP sẵn sàng | Không |
| Đúng yêu cầu của sổ nợ I06 | Đúng | Đúng | Trái, phải sửa sổ nợ | Đúng |

**Đã chốt A2:** ít việc hơn A1, không bị giới hạn 7 ngày, và nếu chọn nhầm thì cũng không gửi nhầm gợi ý.

## 4. A2 chạy thế nào

**Vì sao biết yêu thích nào dừng do Search hỏng?** Event không lưu mã lỗi vào bảng lịch, nhưng có lưu số lần đã hỏi.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-4-three-times.excalidraw.png]]

*Số lần hỏi cho biết lý do dừng. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-4-three-times.excalidraw|mở bản Excalidraw]]*

**Script chọn thế nào?**

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-5-script-a2.excalidraw.png]]

*Ba câu hỏi, đúng cả ba mới chạy lại. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-5-script-a2.excalidraw|mở bản Excalidraw]]*

**Cái giá của A2**

- Phải có người chạy script. Event ghi log lỗi `No suggestion for favorite` mỗi khi bỏ cuộc, nên log này là dấu hiệu để chạy.
- Khách nhận gợi ý muộn hơn bình thường. CP không thấy gì lạ, vì theo contract chỉ PP đọc `rs.event.favorite.dlt`.
- SM-13 chưa có bước đi từ `DEAD_LETTERED` về `SCHEDULED` do người vận hành chạy. Chọn A1 hay A2 đều phải viết thêm một dòng vào SM-13. Đây là tài liệu, không phải contract hay ERD.

## 5. Đi sâu vào luồng code

> [!note] Cách đọc
> Code Java là code trên `main` ngày 30/12, có rút gọn. Câu SQL là **bản phác thảo**, chưa chạy. Số bước khớp với số trong hình.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-6-code-flow.excalidraw.png]]

*Phần xanh lá là phần duy nhất phải làm thêm. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-46-s6-11-event-suggestions/01-decision-qna/qa-01-6-code-flow.excalidraw|mở bản Excalidraw]]*

### Bước 1 đến 3: tới hạn thì hỏi

[`SuggestionJob.scan`](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/blob/2a61cb6/src/main/java/com/roomscanner/pps/eventnotification/scheduler/SuggestionJob.java) chạy mỗi phút khi công tắc bật, gọi [`SuggestionService.handleDue`](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/blob/2a61cb6/src/main/java/com/roomscanner/pps/eventnotification/service/SuggestionService.java). Mỗi lần hỏi, `waitForAnswer` trong [`ScheduleRepository`](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/blob/2a61cb6/src/main/java/com/roomscanner/pps/eventnotification/repository/ScheduleRepository.java) tăng số đếm:

```sql
SET status = 'AWAITING_TOP_PROVIDERS', correlation_id = ?, attempt_count = attempt_count + 1
```

### Bước 4 và 5: hỏi không được

[`SuggestionService.failed`, dòng 147-157](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/blob/2a61cb6/src/main/java/com/roomscanner/pps/eventnotification/service/SuggestionService.java#L147-L157)

```java
if (retryable && schedule.canAskAgain()) {      // canAskAgain: attempts < 3
	schedules.askAgain(schedule.favoriteId(), properties.retryDelay());
	return;
}
schedules.finish(schedule.favoriteId(), Status.DEAD_LETTERED);
deadLetter(schedule, Map.of("code", code, "message", message, "retryable", false));
```

Biến `retryable` quyết định có hỏi lại không. Phía Search chỉ có **một** mã lỗi được hỏi lại, trong [`ErrorCode`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/1da11d6/src/main/java/com/roomscanner/pps/search/domain/enums/ErrorCode.java):

```java
return this == SEARCH_UNAVAILABLE;
```

Quá 10 giây không trả lời thì Event cũng tự coi là `SEARCH_UNAVAILABLE`. Ghép lại: dừng vì Search hỏng thì `attempt_count` **luôn** bằng 3. Lỗi khác thì dừng ngay ở lần hỏi đó, thường là lần 1.

### Bước 6: script của A2

```sql
UPDATE event_favorite_schedule
SET status = 'SCHEDULED', attempt_count = 0, correlation_id = NULL, due_at = now(), version = version + 1
WHERE status = 'DEAD_LETTERED'
  AND attempt_count = 3
  AND end_date >= (now() AT TIME ZONE (event_snapshot #>> '{city,timeZone}'))::date;
```

- Phải đặt `attempt_count = 0`. Nếu giữ 3 thì Event chỉ hỏi được một lần rồi lại dừng.
- Bảng `event_suggestion` chỉ cho mỗi `favorite_id` một dòng. Đây là lớp chặn thứ hai để khách không nhận hai gợi ý.
- Chỉ chạy script khi Search đã chạy lại, nếu không yêu thích sẽ dừng thêm lần nữa.

### A1 khác ở chỗ nào

A1 thay điều kiện `attempt_count = 3` bằng việc tìm tin lỗi mới nhất của yêu thích đó:

```sql
SELECT o.payload #>> '{payload,error,code}'
FROM outbox_message o
WHERE o.topic = 'rs.event.favorite.dlt' AND o.aggregate_id = :favorite_id
ORDER BY o.seq DESC LIMIT 1;
```

Khác với Catalogue ở PQ-4201, Event lưu **nguyên nội dung** tin vào `outbox_message` và gửi đúng nội dung đó, nên đọc được mã lỗi. Nhưng `deleteSent` trong [`OutboxRepository`](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/blob/2a61cb6/src/main/java/com/roomscanner/pps/eventnotification/repository/OutboxRepository.java) xóa tin đã gửi quá 7 ngày, nên A1 chỉ cứu được trong 7 ngày.

## 6. A2 có khớp spec không?

**Khớp contract và ERD. Chỉ SM-13 phải thêm một dòng.**

| Spec | A2 |
|---|---|
| Contract: mỗi yêu thích đúng một gợi ý | ✅ Yêu thích đã gửi không được chọn |
| Contract: xếp hạng tính lúc gửi | ✅ Event hỏi lại Search nên lấy dữ liệu mới |
| Contract: khách bỏ yêu thích thì hủy gợi ý | ✅ Dòng đã bị xóa |
| Contract: CP không đọc tin lỗi của PP | ✅ CP chỉ thấy gợi ý đến muộn |
| Contract, đề bài: gửi ngay khi tới hạn | ⚠️ Search hỏng thì muộn; không có A2 thì khách mất hẳn |
| D06 §5.5: phát lại có kiểm soát | ✅ Xem trước, xác nhận, giữ mã yêu thích |
| ERD | ✅ Dùng cột có sẵn |
| SM-13 | ❌ Chưa có bước chạy lại, sẽ thêm T11 |

Bảng đầy đủ và nội dung T11: [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design|Design của PLAN-M2-45, mục 4]].

## 7. Việc phải làm

1. Viết script trong `pps-deploy`, đi cùng PR của đợt nợ. Không sửa code Event.
2. Thử trên laptop: yêu thích dừng vì Search hỏng được chạy lại; yêu thích sai thành phố, đã gửi, hoặc sự kiện đã qua thì không bị đụng; chạy hai lần chỉ có một gợi ý.
3. Thêm T11 vào SM-13 ở bước S0; đóng TD-I06-08 sau khi kiểm trên `main`.
4. Bật S6-11 theo [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/03-rollout/01-switch-on|rollout của PLAN-M2-46]], khi CP cũng đã sẵn sàng ([[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/04-pending-questions/01-open-questions|PQ-4601]]).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/00-index|PLAN-M2-46]]
- [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/04-pending-questions/02-closed-history|PQ-4502]]
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Sổ nợ I06]]
