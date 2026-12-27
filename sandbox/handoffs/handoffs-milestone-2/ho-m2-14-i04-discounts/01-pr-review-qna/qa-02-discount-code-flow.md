---
id: HO-M2-14
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I04
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-02 - RC-01 của Catalogue#4: luồng code của lỗi tên giảm giá đi thế nào?

> [!abstract] TL;DR
> Catalogue đặt sai tên hai trường khi **tạo sự kiện**. Search lưu lại mà không báo gì, tới lúc CP tìm phòng mới lỗi, và CP mất cả danh sách. Sửa hai dòng ở Catalogue, trước khi merge.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/qa-01-discount-field-names|QA-01]]

**PR:** [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/04-pps-catalogue-service-pr-4|RC-01, trên PR là I04-RC01]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/qa-02-discount-code-flow.excalidraw]]

Tên trường ở từng nơi: xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-14-i04-discounts/01-pr-review-qna/qa-01-discount-field-names|QA-01]].

## 2. Yêu cầu

- **PP-DISCOUNT-S01:** lễ tân tạo nhiều gói giảm giá, chọn gói cho từng phòng, áp dụng cho khách Premium.
- Catalogue giữ phòng và gói. Search trả lời CP từ **bản sao** của mình.
- Vì vậy mỗi khi phòng đổi, Catalogue báo Search qua Kafka bằng sự kiện `ListingChanged`.

## 3. Vấn đề

| | Mã gói | Phần trăm |
|---|---|---|
| D06 của M1 quy định | `packageId` | `percent` |
| Catalogue đang gửi | `policyId` ❌ | `percentOff` ❌ |
| Search đang đọc | `packageId` ✅ | `percent` ✅ |

## 4. Luồng code

| Bước | Code | Chuyện gì xảy ra |
|---|---|---|
| 1. Gán gói | [`DiscountService:164`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/DiscountService.java#L164) | Lưu gói cho phòng |
| 2. **Tạo sự kiện** | [`CatalogueEvents:85-87`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/CatalogueEvents.java#L85-L87) | **Lỗi gốc:** ghi `policyId`, `percentOff` |
| 3. Gửi | [`OutboxRelay`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/OutboxRelay.java) | Đẩy sự kiện lên Kafka |
| 4. Nhận | [`ProjectionListener:145-151`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/service/ProjectionListener.java#L145-L151) | Lưu nguyên khối JSON, không kiểm tên trường |
| 5. CP tìm phòng | [`SearchRepository:214-215`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/repository/SearchRepository.java#L214-L215) | Tìm `packageId` không thấy, mã gói rỗng nên báo lỗi |
| 6. Trả lời CP | [`CpRequestListener:86`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/service/CpRequestListener.java#L86) | Trả `INVALID_REQUEST` thay vì danh sách phòng |

**Vì sao khó phát hiện?**

- Lỗi sinh ra ở bước 2, tới bước 5 mới lộ.
- CP nhận mã "yêu cầu sai mẫu" dù CP gửi đúng.
- CI vẫn xanh, vì test mỗi repo tự viết JSON theo tên của mình.

## 5. Cách sửa

Trong Catalogue, [`CatalogueEvents:85-87`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/main/java/com/roomscanner/pps/catalogue/service/CatalogueEvents.java#L85-L87):

```java
policy.put("packageId", discount.packageId());            // trước: policyId
policy.put("name", discount.details().name());
policy.put("percent", discount.details().percentOff());   // trước: percentOff
```

- Đổi test theo: [`CatalogueApiTests:534`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/blob/173d75c/src/test/java/com/roomscanner/pps/catalogue/CatalogueApiTests.java#L534).
- Search không phải đổi tên: [`FoundRoom:13`](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/blob/e1a11b5/src/main/java/com/roomscanner/pps/search/domain/FoundRoom.java#L13) đã chuyển sang tên của contract trước khi trả CP.
- Sửa **trước khi merge**. Deploy rồi mới sửa thì sự kiện và bản sao mang tên cũ vẫn còn, phải gửi lại cho từng phòng có gói.

> [!note] Mức độ kiểm chứng
> Luồng này rút ra từ việc đọc code Catalogue `173d75c` và Search `e1a11b5`. Chưa chạy hai service cùng nhau.

## 🔗 Liên kết kiến thức
- [[technical-documents/external-systems/01-pp-kafka-message-catalog#ListingChanged|Kafka catalog (D06), ListingChanged]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/06-pps-search-service-pr-5|Comment Search#5: một gói hỏng làm mất cả danh sách]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|Yêu cầu PP-DISCOUNT]]
