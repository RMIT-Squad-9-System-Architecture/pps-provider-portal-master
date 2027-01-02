---
id: HO-M2-48
tags: [handoffs, milestone-2, qna, search, pps]
aliases: [QA-02 Một PR hay hai PR]
domain: I03
status: In Progress
created: 2026-12-31
updated: 2026-12-31
---
# 💬 QA-02 - PQ-4802: một PR hay hai PR?

> [!abstract] TL;DR
> S6-06 (cache) là bắt buộc, S6-04 (`ANY`) là điểm cộng, và cả hai cùng sửa Search. PQ-4802 hỏi: gộp code vào một PR hay tách làm hai? **Đã chốt:** cả hai việc đều phải xong trong đợt này. Cách làm theo A: hai PR, cache lên trước.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels|QA-01 PQ-4801]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-06-number-rationale|QA-06 Vì sao chọn các con số]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** PQ-4802 **đã chốt**: làm đủ cả hai (Luong Chi Bach 31/12).

## 1. Vì sao phải hỏi?

| | S6-06 cache | S6-04 `ANY` |
|---|---|---|
| Khách được gì | Tìm nhanh hơn khi nhiều người tìm giống nhau | Gõ một câu tự do vẫn tìm ra |
| Mức | **Bắt buộc** (BE-M08) | Điểm cộng (PP-SEARCH-M01) |
| Ước tính | 4 giờ | 4 giờ |
| Khó | Vừa | Nhiều phần mới hơn: tách câu, Elasticsearch, đường dự phòng |
| Phải chờ CP | Không | Có, CP phải đổi web sang gửi `ANY` |

Hai việc cùng hạn 04/01. Thứ tự và cách gộp quyết định phần nào được an toàn khi có trục trặc.

## 2. Nếu hết giờ giữa chừng

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-02-two-prs-1-out-of-time.excalidraw.png]]

*Cùng dừng ở một thời điểm, ba cách làm cho ba kết quả. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-02-two-prs-1-out-of-time.excalidraw|mở bản Excalidraw]]*

## 3. Nếu lên server rồi bị lỗi

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-02-two-prs-2-rollback.excalidraw.png]]

*Tách PR thì gỡ được riêng phần bị lỗi. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-02-two-prs-2-rollback.excalidraw|mở bản Excalidraw]]*

## 4. Ba phương án

| | A. Hai PR, cache trước | B. Hai PR, `ANY` trước | C. Một PR chung |
|---|---|---|---|
| Hết giờ giữa chừng | Phần bắt buộc đã lên server | Phần bắt buộc chưa có | Chưa có gì trên server |
| `ANY` bị lỗi | Chỉ gỡ `ANY`, cache còn | Chỉ gỡ `ANY` | Phải gỡ cả cache |
| Số lần review và deploy | 2 | 2 | 1 |
| Đo tốc độ trước và sau cache | Đo riêng được | Đo riêng được | Khó tách cái nào làm nhanh hơn |

**Vì sao đề xuất A?** Phần bắt buộc được lên server sớm nhất và không bị phần điểm cộng kéo theo. Cái giá là thêm một lần review và deploy.

> [!note] Hai PR có vướng nhau không?
> Có một điểm nối nhỏ. Khi có `ANY`, Search phải bỏ kết quả đã nhớ thêm một lần nữa sau khi Elasticsearch chép xong dữ liệu. Phần này nằm trong PR `ANY`; PR cache không phải chờ.

## 5. Đã chốt gì?

- **Phạm vi:** làm đủ S6-06 và S6-04. `ANY` là điểm cộng theo đề, nhưng bắt buộc trong đợt này.
- **Cách làm:** hai PR, cache trước. Thứ tự này chỉ để giảm rủi ro; xong một PR chưa phải là xong việc.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design|Design của PLAN-M2-48]] mục 3 và 4 · [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/04-pending-questions/01-open-questions|Câu hỏi mở]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 Điểm cộng]]
