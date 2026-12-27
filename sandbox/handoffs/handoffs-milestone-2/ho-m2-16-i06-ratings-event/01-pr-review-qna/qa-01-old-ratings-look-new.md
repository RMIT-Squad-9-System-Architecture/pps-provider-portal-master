---
id: HO-M2-16
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I06
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-01 - RC-01 của Rating#6: vì sao hỏi CP thất bại mà API vẫn trả như thành công?

> [!abstract] TL;DR
> CP không trả lời thì PP lấy điểm đã lưu ra dùng. Việc đó **đúng**. Cái sai là API trả y hệt lúc CP vừa trả lời, nên web không biết để báo, và lễ tân tưởng số cũ là số mới. Cách sửa: thêm một trường, ví dụ `stale: true`. Mức: nên sửa.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-16-i06-ratings-event/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-16-i06-ratings-event/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-rating-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) · **Comment:** [I06-RC01](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#discussion_r5060432666), [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/04-pps-rating-service-pr-6|RC-01 trong note]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Bức tranh chung

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-16-i06-ratings-event/01-pr-review-qna/qa-01-old-ratings-look-new.excalidraw]]

Giống hỏi đồng nghiệp "hôm nay kho còn bao nhiêu?". Họ gọi kho không được, nên đọc con số ghi hôm qua, nhưng **không nói** đó là số hôm qua.

## 2. Vì sao PP phải hỏi CP?

Điểm đánh giá do **CP tính**, PP không được tự tính lại. Mỗi lần lễ tân mở màn Ratings, PP hỏi CP qua Kafka rồi lưu câu trả lời. Bản lưu này dùng khi CP chậm hoặc không trả lời.

## 3. Ví dụ từ đầu đến cuối

1. Hôm qua 09:15, PP hỏi được CP: **4.5 sao**, lưu lại.
2. Tối qua có vài khách chấm thấp, điểm bên CP còn **3.8**.
3. Sáng nay lễ tân mở màn, đúng lúc CP không trả lời.

```mermaid
sequenceDiagram
    participant W as Web
    participant R as Rating Service
    participant C as CP
    W->>R: Lấy điểm (lần 1)
    R->>C: Hỏi điểm qua Kafka
    R-->>W: 202, đang chờ, kèm số cũ 4.5
    loop Web hỏi lại, mỗi lần chờ tối đa 10 giây
        W->>R: Lấy điểm
        R->>C: Gửi lại sau 2, 4, 8 giây nghỉ
        R-->>W: 202, vẫn đang chờ
    end
    Note over R: Khoảng giây 54: hết 4 lần gửi, yêu cầu thành FAILED
    R-->>W: 200, 4.5 sao
    Note over W: Tưởng là thành công, không báo gì
```

Điểm mấu chốt ở câu trả lời cuối. Khi còn chờ, API trả `202` nên web biết là chưa xong. Khi **thất bại hẳn**, API lại trả `200`, tức là "xong rồi, đây là kết quả".

## 4. Yêu cầu hỏi CP có những trạng thái nào?

```mermaid
stateDiagram-v2
    direction LR
    [*] --> PENDING: mở màn
    PENDING --> RETRYING: 10 giây không trả lời
    RETRYING --> ANSWERED: CP trả lời
    PENDING --> ANSWERED: CP trả lời
    RETRYING --> FAILED: hết 4 lần gửi
    ANSWERED --> [*]
    FAILED --> [*]
```

Lỗi mà CP báo là không thể gửi lại thì cũng thành `FAILED`, ngay lập tức.

Database **có biết** là `FAILED`. Thiết kế SM-12 bước T4 cũng ghi: tới `FAILED` thì màn hình hiện lỗi và nút yêu cầu lại. Thông tin này chỉ bị rơi mất trên đường ra web.

## 5. Rơi mất ở đâu trong code?

```mermaid
flowchart TB
    A["ask: lễ tân mở màn"] --> B{"Còn yêu cầu đang mở?<br/>hasOpen"}
    B -->|"Còn, đã chờ 10 giây"| W["waiting = true<br/>trả 202"]
    B -->|"Không còn"| N["waiting = false"]
    N --> S{"Có bản đã lưu?"}
    S -->|"Không"| E["Báo RATING_UNAVAILABLE<br/>web hiện lỗi"]
    S -->|"Có"| O["Trả 200"]
    ANS["Đóng vì ANSWERED"] -.-> N
    FAI["Đóng vì FAILED"] -.-> N
    style O fill:#fdedec,stroke:#922B21,color:#1a1a1a
    style FAI fill:#fdedec,stroke:#922B21,color:#1a1a1a
    style ANS fill:#e9f7ef,stroke:#1E8449,color:#1a1a1a
    style W fill:#e9f7ef,stroke:#1E8449,color:#1a1a1a
    style E fill:#e9f7ef,stroke:#1E8449,color:#1a1a1a
```

`hasOpen` chỉ hỏi "còn yêu cầu nào đang mở không?". Đóng vì được trả lời hay đóng vì thất bại đều cho cùng đáp án là "không còn".

| Bước | Code |
|---|---|
| Quyết định trả gì cho web | [`RatingService:65-72`](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/blob/4506ef9/src/main/java/com/roomscanner/pps/rating/service/RatingService.java#L65-L72) |
| Chờ tới khi không còn yêu cầu mở | [`RatingService:86-104`](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/blob/4506ef9/src/main/java/com/roomscanner/pps/rating/service/RatingService.java#L86-L104) |
| Hết 4 lần gửi thì đánh dấu thất bại | [`RequestService:76-81`](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/blob/4506ef9/src/main/java/com/roomscanner/pps/rating/service/RequestService.java#L76-L81) |
| Chỉ kiểm còn mở hay không | [`RequestRepository:56-61`](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/blob/4506ef9/src/main/java/com/roomscanner/pps/rating/repository/RequestRepository.java#L56-L61) |

## 6. Trường hợp nào bị, trường hợp nào không?

| Tình huống | API trả | Lễ tân thấy | Ổn không? |
|---|---|---|---|
| CP trả lời | `200`, số mới | Số mới | ✅ |
| CP chưa trả lời, còn đang chờ | `202`, kèm số cũ | Số cũ trong lúc chờ | ✅ |
| Thất bại, chưa từng có số nào | `503 RATING_UNAVAILABLE` | Báo lỗi, nút Thử lại | ✅ |
| **Thất bại, đã có số cũ** | **`200`, số cũ** | **Số cũ, không báo gì** | ❌ |

## 7. Nên sửa thế nào?

Khi không còn chờ, xem yêu cầu thống kê **mới nhất** kết thúc ra sao. Nếu là `FAILED` thì thêm dấu hiệu vào câu trả lời:

```json
{ "overall": { "...": "..." }, "categories": [], "fetchedAt": "2026-12-25T02:15:00Z", "stale": true }
```

| Bên | Việc cần làm |
|---|---|
| Rating#6 (I06-RC01) | Thêm truy vấn lấy trạng thái yêu cầu mới nhất, trả `stale`, thêm test, cập nhật note API |
| Client#9 ([I03-RC12](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9#discussion_r5060432749)) | Thấy `stale` thì hiện thông báo và nút Thử lại, hiện thêm ngày |

**Sao không trả `503`?** Web tự gọi lại một lần khi gặp `503`, tức là mở thêm một lượt hỏi trong lúc CP đang im lặng.

**Có đụng CP không?** Không. Tin Kafka và contract giữ nguyên, trường mới chỉ đi từ Rating Service tới web PP.

> [!note] Mức độ kiểm chứng
> Đọc code Rating `4506ef9` và Client `8fb4420`, chưa chạy thử. Mốc 54 giây tính từ cấu hình: 4 lần chờ 10 giây, cộng nghỉ 2, 4, 8 giây. Điểm 4.5 và 3.8 là ví dụ.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|SM-12 Rating request, bước T4]]
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/02-pending-questions/02-closed-history|PQ-1603: lúc nào hỏi CP]]
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/03-design/02-api-and-events|Note API I06]]
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/04-pps-rating-service-pr-6|Comment Rating#6]]
