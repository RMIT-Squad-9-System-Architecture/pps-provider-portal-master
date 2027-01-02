---
id: HO-M2-48
tags: [handoffs, milestone-2, qna, rationale, search, pps]
domain: I03
status: In Progress
created: 2026-12-31
updated: 2026-12-31
---
# 📐 QA-06 - Vì sao chọn các con số của Search?

> [!abstract] TL;DR
> Các ngưỡng của Search tính ngược từ ba cam kết: 10 giây, 2 giây và 60 giây. Phần lớn là **ước tính** ở bước thiết kế; vài số tài liệu gốc chưa ghi lý do. Đo xong thì cập nhật note này bằng số thật.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-02-two-prs|QA-02 PQ-4802]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** PQ-4803 **đã chốt**. Chưa có số đo.

## 1. Con số nào sinh ra từ cam kết nào?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-06-number-rationale-1-from-promise.excalidraw.png]]

*Hai cam kết trong contract và các ngưỡng đi theo. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-06-number-rationale-1-from-promise.excalidraw|mở bản Excalidraw]]*

## 2. Ba cam kết

| Con số | Vì sao chọn | Căn cứ |
|---|---|---|
| CP chờ **10 giây** mỗi lần hỏi | CP và PP thống nhất cho mọi yêu cầu qua Kafka | ✅ [Contract §8.3](https://github.com/RMIT-Squad-9-System-Architecture/squad-9-room-scanner-api-contract/blob/main/00-conventions.md) |
| Dữ liệu cũ tối đa **60 giây** | Bằng thời gian một trang kết quả được nhớ. Khách có thể thấy phòng còn trống thêm một lúc, nhưng bước báo giá sẽ từ chối nếu phòng đã hết | ✅ [Contract, Quality Attributes](https://github.com/RMIT-Squad-9-System-Architecture/squad-9-room-scanner-api-contract/blob/main/03-quality-attributes.md) |
| **99%** lần tìm trong **2 giây** | Nhỏ hơn nhiều so với 10 giây, nên CP hiếm khi phải hỏi lại. Vẫn đủ cho đường dự phòng: 0.45 giây chờ Elasticsearch cộng 1 giây PostgreSQL là 1.45 giây | 🟡 [[technical-documents/c4/01-context-provider-portal\|C4 Context]] §5.4 đề xuất nhưng không ghi lý do; lý do ở đây do Claude lập luận lại từ ngưỡng của D05 |

Mục tiêu 2 giây là của riêng PP (PQ-4803), không đưa vào contract.

## 3. Các ngưỡng trong Search

| Con số | Vì sao chọn | Căn cứ |
|---|---|---|
| Chờ Elasticsearch **400 ms** | Đủ dài so với lúc khỏe (ước tính 50 ms), đủ ngắn để còn thời gian cho PostgreSQL | 🟡 Ước tính |
| Chậm hơn **200 ms** là chậm | Trên mức máy bận bình thường (ước tính 180 ms) và bằng nửa 400 ms | 🟡 Ước tính |
| PostgreSQL ngắt sau **2 giây** | Chờ và ngắt cộng lại khoảng 3.45 giây, vẫn trong 10 giây của CP | 🟡 Suy ra từ cam kết 10 giây |
| Trễ **45 giây** là dữ liệu cũ | Cộng 10 giây giữa hai lần kiểm là 55 giây, dưới 60 giây | ✅ Suy ra từ contract |
| SLOW giữ ít nhất **15 phút**, cần **20 lần thử dưới 100 ms** | Quay lại khó hơn rời đi, để Search không nhảy qua nhảy lại. 100 ms là nửa ngưỡng chậm | 🟡 Nguyên tắc có, con số chưa đo |
| SLOW lần hai trong **60 phút** thì khóa | Lần thử chạy lúc máy rỗi nên có thể đạt mà vẫn không chịu nổi tải thật | 🟡 Nguyên tắc có, con số chưa đo |
| Cầu dao nghỉ **30 giây**, mở khi **50%** lỗi hoặc chậm, thử **5** lần | Thiết kế không ghi lý do riêng | ⬜ Bổ sung sau khi đo |

Toàn bộ ngưỡng lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05]] §7.8, team PP duyệt 30/11 (PQ-62).

## 4. Đo xong thì sửa gì?

- **Ngưỡng chậm** = 4 lần p95 đo được của Elasticsearch khi khỏe, giữ trong khoảng 100 đến 300 ms (quy tắc có sẵn ở D05).
- **99% trong 2 giây:** so với p99 thật từ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/00-index|PLAN-M2-32]]. Không đạt thì ghi đúng số đo được vào report, không sửa mục tiêu cho khớp.
- **Các dòng ⬜ và 🟡:** thay bằng số đo và lý do thật.

> [!important] Quy tắc cho các handoff sau
> Luong Chi Bach yêu cầu 31/12: handoff nào có con số mục tiêu hay ngưỡng thì phải ghi vì sao chọn con số đó, và số đó đã đo, là ước tính, hay chưa có căn cứ.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]] §3.2, §7.8 · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-01-fallback-levels|QA-01 Ba mức dự phòng]]
- [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/04-pending-questions/02-closed-history|PQ-4803 đã chốt]]
