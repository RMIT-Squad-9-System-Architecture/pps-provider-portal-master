---
id: HO-M2-14
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I04
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-01 - RC-01 của #304: sai tên trường giảm giá thì hỏng cái gì?

> [!abstract] TL;DR
> Note I04 ghi sai **tên hai trường** của gói giảm giá, và Catalogue code giống note. Search đọc theo tên đúng nên không tìm thấy. Lượt tìm nào có phòng đang giảm giá thì CP nhận lỗi, mất cả danh sách. Sửa bằng cách đổi tên ở note và ở Catalogue.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/01-qna-log|QnA Log]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/qa-02-discount-code-flow|QA-02]]

**PR:** [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/03-pps-provider-portal-master-pr-304|RC-01]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/qa-01-discount-field-names.excalidraw]]

> [!tip] Cách nhớ
> Catalogue điền vào ô "Mã chính sách", Search lại tìm ô "Mã gói". Dữ liệu có đủ, nhưng sai nhãn nên coi như không có.

## 2. Hai bộ tên

Cùng một gói giảm giá có hai cách gọi, mỗi cách đúng ở một nơi:

| Nơi dùng | Mã gói | Phần trăm | Quy định ở |
|---|---|---|---|
| Sự kiện nội bộ PP (Catalogue gửi Search, Booking) | `packageId` | `percent` | [[technical-documents/external-systems/01-pp-kafka-message-catalog#ListingChanged\|Kafka catalog, ListingChanged]] |
| Câu trả lời cho CP | `policyId` | `percentOff` | Contract với CP, `01-shared-types.md`, `DiscountPolicy` |

Note I04 lấy tên ở dòng dưới đem dùng cho dòng trên.

## 3. Ví dụ với gói mẫu "Premium Early Bird" 10%

Catalogue đang gửi:

```json
"discountPolicy": { "policyId": "00000000-0000-4000-8000-130000000010", "name": "Premium Early Bird", "percentOff": 10 }
```

Search cần nhận:

```json
"discountPolicy": { "packageId": "00000000-0000-4000-8000-130000000010", "name": "Premium Early Bird", "percent": 10 }
```

## 4. Chuyện gì xảy ra

1. Search nhận sự kiện và lưu nguyên, chưa kiểm tên trường, nên lúc này chưa ai thấy lỗi.
2. CP tìm phòng, kết quả có một phòng đang giảm giá.
3. Search đọc `packageId`, không có, nên cả lượt tìm hỏng.
4. CP nhận `INVALID_REQUEST`, dù yêu cầu của CP đúng.

Kết quả không có phòng giảm giá thì vẫn chạy bình thường.

**Vì sao CI vẫn xanh?** Test của Catalogue dùng `policyId`, test của Search dùng `packageId`. Mỗi bên tự kiểm với tên của mình, không có test nào nối hai bên.

## 5. Trong code

| Chỗ | Đang dùng | Đúng spec? |
|---|---|---|
| Note I04, [02-api-and-events.md:42](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/blob/bd814a8/sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/03-design/02-api-and-events.md?plain=1#L42) | `policyId`, `percentOff` | Sai |
| Catalogue gửi, [CatalogueEvents.java:85](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/CatalogueEvents.java#L85-L87) | `policyId`, `percentOff` | Sai |
| Search đọc, [SearchRepository.java:214](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/repository/SearchRepository.java#L213-L215) | `packageId`, `percent` | Đúng |

## 6. Cách sửa

| Việc | PR | Comment |
|---|---|---|
| Đổi tên ở dòng 42 của note I04. Dòng 23 (API cho web) và 46 (contract CP) giữ nguyên vì đang đúng | #304 | RC-01, Nên sửa |
| Đổi tên trong sự kiện và sửa test | Catalogue#4 | [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/04-pps-catalogue-service-pr-4\|RC-01]], Chặn |
| Một gói lỗi không được làm hỏng cả lượt tìm | Search#5 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/06-pps-search-service-pr-5\|RC-01]], Nên sửa |

Comment ở #304 không chặn merge vì chỉ là tài liệu. Lỗi chạy thật nằm ở Catalogue#4.

> [!note] Vì sao không sửa Search hay Kafka catalog cho giống Catalogue?
> Kafka catalog là spec đã có trước, Search đang làm đúng. Sửa Catalogue là ít việc nhất.

## 7. Kiểm sau khi sửa

Gán gói 10% cho một phòng, gửi yêu cầu tìm phòng qua Kafka. Kết quả phải có phòng đó, kèm `policyId` và `percentOff` bằng 10.

Kết luận ở đây dựa trên đọc code, chưa chạy thử hai service nối với nhau.

## 🔗 Liên kết kiến thức
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
- [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/03-design/02-api-and-events|I04 API và sự kiện]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/02-summary|Tóm tắt review]]
