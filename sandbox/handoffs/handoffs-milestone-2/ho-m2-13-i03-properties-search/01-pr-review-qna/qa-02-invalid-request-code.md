---
id: HO-M2-13
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I05
created: 2026-12-26
updated: 2026-12-26
---
# 💬 QA-02 - RC-03 của #304: mã INVALID_REQUEST ngoài contract là sao?

> [!abstract] TL;DR
> CP gửi tin sai mẫu thì Booking và Search trả mã `INVALID_REQUEST`. Cách làm **đúng thiết kế M1**, nhưng contract với CP không có mã này. Chỉ cần báo CP, không phải sửa code.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-01-outdated-notes|QA-01]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-03-pg-trgm-machine-6|QA-03]]

**PR:** [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) · **Comment:** [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/03-pps-provider-portal-master-pr-304|RC-03]] · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/qa-02-invalid-request-code.excalidraw]]

## 2. Vì sao PP trả lời, không im lặng?

Nếu PP im lặng, CP tưởng mất tin nên gửi lại tới 4 lần. Trả lời ngay kèm "không cần gửi lại" (`retryable: false`) thì CP dừng luôn. D06 §5.4 cho phép làm vậy.

## 3. Vậy thiếu gì?

Contract ghi mỗi API kèm danh sách mã lỗi của nó, và không API nào có `INVALID_REQUEST`. Note I05 tự ghi đây là mã "ngoài contract". Tôi không thấy chỗ nào trong repo ghi là đã báo CP.

**Ảnh hưởng nhỏ:** chỉ xảy ra khi CP gửi sai mẫu, và CP vẫn đọc được `retryable`. CP chỉ có thể thiếu câu thông báo riêng cho mã này.

## 4. Cách xử lý

| Cách | Việc phải làm |
|---|---|
| **Thêm mã vào contract (đề xuất)** | Mở PR ở repo contract, CP duyệt |
| Chỉ nhắn CP | Nhanh hơn, nhưng contract vẫn thiếu |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging, §5.4]]
- [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/03-design/02-api-and-events|I05 API và sự kiện]]
