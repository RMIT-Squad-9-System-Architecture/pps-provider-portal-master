---
id: HO-M2-48
tags: [handoffs, milestone-2, qna, search, pps]
aliases: [QA-01 Ba mức dự phòng]
domain: I03
status: In Progress
created: 2026-12-31
updated: 2026-12-31
---
# 💬 QA-01 - PQ-4801: Elasticsearch hỏng thì chuẩn bị tới mức nào?

> [!abstract] TL;DR
> Search phải giữ ba cam kết: CP có câu trả lời trong 10 giây, 99% lần tìm xong trong 2 giây, và dữ liệu cũ tối đa 60 giây. Ba mức dự phòng sinh ra để giữ các cam kết này khi Elasticsearch hỏng. **Đã chốt C:** làm đủ cả ba mức.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/01-qna-log|QnA Log]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-02-two-prs|QA-02 PQ-4802]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** PQ-4801 **đã chốt C**, PQ-4803 **đã chốt** (Luong Chi Bach 31/12). Dựa trên thiết kế D05, chưa đo trên server.

## 1. Vì sao phải có đường dự phòng?

Hãy nghĩ tới một tòa nhà có thang máy và thang bộ.

- **Elasticsearch là thang máy:** chuyên tìm chữ trong câu khách gõ, nhưng có thể hỏng.
- **PostgreSQL là thang bộ:** luôn có ở đó và cho cùng kết quả, nhưng còn phải phục vụ nhiều việc khác.

Khách chỉ cần lên được tầng. Vì vậy khi thang máy hỏng, Search phải biết đi thang bộ. Tìm kiểu `ALL` luôn đi thang bộ, nên không bị ảnh hưởng.

## 2. Search đang cam kết gì?

| Cam kết | Con số | Đã chốt chưa? | Nguồn |
|---|---|---|---|
| CP có câu trả lời | Trong **10 giây** mỗi lần hỏi. CP hỏi lại tối đa 3 lần | ✅ Contract | [Conventions §8.3](https://github.com/RMIT-Squad-9-System-Architecture/squad-9-room-scanner-api-contract/blob/main/00-conventions.md) |
| Dữ liệu cũ | Tối đa **60 giây** | ✅ Contract | [Quality Attributes](https://github.com/RMIT-Squad-9-System-Architecture/squad-9-room-scanner-api-contract/blob/main/03-quality-attributes.md) |
| Tốc độ | **99%** lần tìm xong trong **2 giây** | ✅ Mục tiêu của PP (PQ-4803), chưa đo | [[technical-documents/c4/01-context-provider-portal\|C4 Context]] §5.4 |
| Tỉ lệ thời gian chạy (uptime) | Không có con số nào | ⬜ Contract và thiết kế đều không ghi | - |

> [!info] SLA và SLO
> SLA là cam kết với bên ngoài, ở đây là contract với CP. SLO là mục tiêu PP tự đặt cho mình. Con số 2 giây là SLO, nên trễ 2 giây không vi phạm contract; trễ quá 10 giây thì có.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-5-sla-budget.excalidraw.png]]

*Ba trường hợp của một lần tìm ANY, so với mục tiêu 2 giây. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-5-sla-budget.excalidraw|mở bản Excalidraw]]*

Trường hợp xấu nhất mất khoảng 3.45 giây: vượt mục tiêu 2 giây nhưng vẫn trong 10 giây của CP. Lúc đó Search trả lỗi cho phép thử lại, và CP tự hỏi lại.

## 3. Ba mức giữ cam kết bằng cách nào?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-1-three-levels.excalidraw.png]]

*Mức càng cao thì chuyển cho càng nhiều lần tìm và càng lâu. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-1-three-levels.excalidraw|mở bản Excalidraw]]*

Theo ví dụ thang máy: mức 1 là một người thấy thang kẹt nên đi bộ. Mức 2 là mọi người đi bộ 30 giây rồi thử lại thang. Mức 3 là treo biển "thang hỏng" cho tới khi sửa xong.

| Mức | Giữ cam kết nào | Nếu không có mức này |
|---|---|---|
| 1 | CP luôn có câu trả lời | Elasticsearch lỗi là khách thấy lỗi |
| 2 | 99% trong 2 giây | Lần tìm nào cũng phải chờ Elasticsearch gần nửa giây rồi mới sang PostgreSQL |
| 3 | Dữ liệu cũ tối đa 60 giây, và bớt lần thử chậm khi hỏng lâu | Search trả dữ liệu cũ mà không ai biết |

**Các con số từ đâu ra?**

| Con số | Vì sao |
|---|---|
| Chờ Elasticsearch tối đa 400 ms | Chỉ tiêu một phần nhỏ của 2 giây, phần còn lại để PostgreSQL trả lời |
| Chậm hơn 200 ms là "chậm" | Lúc máy bận bình thường, Elasticsearch được ước tính khoảng 180 ms |
| Trễ 45 giây là "dữ liệu cũ" | Cộng 10 giây giữa hai lần kiểm là 55 giây, vẫn dưới 60 giây của contract |
| Nghỉ 30 giây rồi thử lại | Thiết kế không ghi lý do riêng; chỉnh lại sau khi đo |

Đủ mọi con số và căn cứ: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-06-number-rationale|QA-06]].

Mọi con số là ước tính ở bước thiết kế. Khi có số đo thật từ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/00-index|PLAN-M2-32]] thì chỉnh lại bằng cấu hình.

## 4. Vì sao cần mức 3?

### Elasticsearch hỏng lâu: mất ít

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-2-ten-minutes-down.excalidraw.png]]

*Hai cách đều cho khách kết quả; khác ở vài lần tìm chậm. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-2-ten-minutes-down.excalidraw|mở bản Excalidraw]]*

Chỉ có mức 1 và 2 thì khoảng 30 giây một lượt, 5 lần tìm phải chờ thêm tối đa gần nửa giây ở mỗi bản Search. Các lần đó vẫn xong trong 2 giây nếu PostgreSQL trả lời dưới 1.5 giây.

### Dữ liệu bị cũ: vỡ cam kết 60 giây

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-6-freshness.excalidraw.png]]

*Có tự kiểm thì Search chuyển đường trước mốc 60 giây. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-6-freshness.excalidraw|mở bản Excalidraw]]*

Ví dụ provider vừa thêm WiFi cho phòng, nhưng việc chép sang Elasticsearch bị kẹt. Khách gõ "WiFi" sẽ không thấy phòng đó, và Search không báo lỗi gì. Phòng hết chỗ hoặc đã lưu trữ vẫn **không** hiện nhầm, vì bước cuối luôn lọc lại bằng PostgreSQL.

Phần tự kiểm này **không cần bảng mới**: Search đã có bảng `index_outbox` ghi giờ của từng phòng đang chờ chép. Search chỉ cần xem dòng cũ nhất đã chờ bao lâu.

## 5. Ba phương án

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-8-options-decided.excalidraw.png]]

*So ba phương án theo từng cam kết. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels-8-options-decided.excalidraw|mở bản Excalidraw]]*

- **A. Chỉ mức 1 và 2.** Ít việc nhất, nhưng không giữ được giới hạn 60 giây khi việc chép bị kẹt.
- **B. A, thêm tự kiểm dữ liệu cũ và một công tắc tắt tay.** Mỗi bản Search tự kiểm 10 giây một lần; trễ quá 45 giây thì đi PostgreSQL và bỏ các trang đã nhớ. Công tắc là một dòng cấu hình, dùng khi dựng lại dữ liệu.
- **C. Đủ ba mức (đã chốt).** Thêm bảng `search_engine_flag`, tự chuyển hẳn khi hỏng lâu, và luật gỡ cờ.

**Vì sao C?** Luong Chi Bach chọn làm đủ thiết kế. So với B (đề xuất của Claude), C thêm được hai điều: Search tự chuyển hẳn khi Elasticsearch hỏng lâu, và tự bảo vệ khi dựng lại dữ liệu mà không cần người bật công tắc.

> [!warning] Cái giá của C
> Thêm một bảng `search_engine_flag` ở hai shard, một job kiểm tra và luật bật, gỡ cho bốn cờ. Ước tính 4 giờ trên board của S6-04 không tách riêng phần này, nên dễ thiếu giờ trước hạn 04/01.

Cách bốn cờ hoạt động: [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design|Design]] mục 2.3.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]] §3.2, §7.6, §7.8 (ngưỡng đầy đủ)
- [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design|Design của PLAN-M2-48]] mục 2.3 · [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/04-pending-questions/01-open-questions|Câu hỏi mở]]
