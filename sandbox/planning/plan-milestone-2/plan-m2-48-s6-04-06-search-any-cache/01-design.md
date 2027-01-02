---
id: PLAN-M2-48
tags: [planning, milestone-2, sprint-6, search, pps]
domain: I03
status: Draft
created: 2026-12-31
updated: 2026-12-31
---

# 🧩 PLAN-M2-48 - S6-04, S6-06 - Design

> [!abstract] TL;DR
> S6-04: Search tách câu của khách thành từng ý, phòng khớp càng nhiều ý thì provider đứng càng cao. S6-06: kết quả của mỗi thành phố được nhớ 60 giây, và bị bỏ ngay khi phòng ở thành phố đó thay đổi.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/00-index|PLAN-M2-48]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/04-pending-questions/00-index|Pending Questions]]

## 1. Hai việc nằm ở đâu trong một lần tìm

![[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-1-search-flow.excalidraw.png]]

*Đường đi của một lần tìm, và chỗ S6-04, S6-06 chen vào. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-1-search-flow.excalidraw|mở bản Excalidraw]]*

| Việc | Requirement | Mức |
|---|---|---|
| S6-04 | PP-SEARCH-M01 | 🎁 Điểm cộng, không làm thì không bị trừ ([[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]]) |
| S6-06 | BE-M08 | Bắt buộc, vẫn áp dụng khi làm microservices ([[assignment-requirements/forum-qna/discussion-04/02-answer\|Forum Discussion 04]]). Account đã dùng Redis để nhớ shard; Search mới có cấu hình, chưa có code dùng |

## 2. S6-04: tìm bằng một câu tự do

### 2.1 Tách câu thành từng ý

![[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-2-split-sentence.excalidraw.png]]

*Mỗi cụm từ thành một ý, mỗi ý được 1 điểm. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-2-split-sentence.excalidraw|mở bản Excalidraw]]*

Từ không nằm trong từ điển của contract thì tìm theo tên. Tiếng Việt không cần gõ dấu; tiếng Thái được tách từ riêng (D05 §7.1).

### 2.2 Xếp theo số ý khớp

Provider khớp **ít nhất một** ý là có trong kết quả. Khớp nhiều hơn thì đứng trên. Bằng điểm thì xét rating, rồi tên. Ví dụ minh họa:

```chart
type: bar
labels: ["Homestay, giường đơn, WiFi", "Hotel, giường đơn, WiFi", "Hotel, chỉ có WiFi"]
series:
  - title: Số ý khớp
    data: [3, 2, 1]
width: 70%
beginAtZero: true
```

> [!info] Đề bài và contract nói hơi khác nhau
> Đề ghi ví dụ này trả về các Homestay **có đủ** giường đơn và WiFi. Contract với CP ghi rõ hơn: nối bằng OR, và nhóm đủ ý đứng **đầu** danh sách. Specs này theo contract; kết quả vẫn thỏa ví dụ của đề.

### 2.3 Khi Elasticsearch hỏng

Search phải giữ các cam kết sau, kể cả khi Elasticsearch hỏng:

| Cam kết | Con số | Trạng thái | Phần nào giữ |
|---|---|---|---|
| CP có câu trả lời | Trong 10 giây mỗi lần hỏi | Contract | Quá 400 ms thì sang PostgreSQL; PostgreSQL bị ngắt sau 2 giây |
| Dữ liệu cũ | Tối đa 60 giây | Contract | Tự kiểm 10 giây một lần, trễ quá 45 giây thì sang PostgreSQL (PQ-4801) |
| Tốc độ | 99% lần tìm trong 2 giây | Mục tiêu của PP, chưa đo (PQ-4803) | Cầu dao tạm bỏ Elasticsearch 30 giây |

Vì sao chọn các con số này: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-06-number-rationale|QA-06]]. Làm đủ ba mức chuyển (PQ-4801).

![[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-3-elasticsearch-fallback.excalidraw.png]]

*Search tự chuyển sang PostgreSQL và tự quay lại. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-3-elasticsearch-fallback.excalidraw|mở bản Excalidraw]]*

Một yêu cầu bị lỗi hoặc quá 400 ms thì riêng yêu cầu đó chuyển sang PostgreSQL ngay (mức 1). Hình trên là mức 2. Khách vẫn có kết quả, cùng cách tính điểm.

Mức 3 dùng bốn lá cờ lưu trong bảng `search_engine_flag`. Luật đầy đủ ở D05 §7.8.

![[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-5-level-3-flags.excalidraw.png]]

*Mỗi cờ có điều kiện bật và gỡ riêng. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-5-level-3-flags.excalidraw|mở bản Excalidraw]]*

## 3. S6-06: nhớ kết quả theo thành phố

Mỗi thành phố có một **số phiên bản**. Khóa của kết quả đã nhớ gồm mã thành phố, số phiên bản và nội dung tìm. Phòng thay đổi thì tăng số phiên bản, nên kết quả cũ không còn ai đọc và tự hết hạn.

![[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-4-city-cache.excalidraw.png]]

*Tìm lần hai lấy từ Redis; đổi giá thì lần ba đọc lại. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-48-s6-04-06-search-any-cache/01-design-4-city-cache.excalidraw|mở bản Excalidraw]]*

| Thay đổi | Thành phố nào phải tìm mới |
|---|---|
| Sửa phòng, chi nhánh, số phòng trống | Thành phố của chi nhánh. Chuyển thành phố thì cả cũ và mới |
| Provider đổi tên, loại; rating đổi | Mọi thành phố provider có chi nhánh |
| Redis hỏng | Bỏ qua cache, đọc PostgreSQL. Khách không thấy lỗi |

## 4. Việc phải làm

| # | Việc | Đã có gì |
|---|---|---|
| 1 | Bỏ lỗi "matchMode ANY is not available yet", tách câu thành từng ý | Hàm chuẩn hóa chữ đã có |
| 2 | Hỏi Elasticsearch, ghép với bộ lọc và phòng trống ở PostgreSQL | Dữ liệu phòng đã được chép sang Elasticsearch; chưa có câu lệnh đọc |
| 3 | Đường dự phòng bằng PostgreSQL | Chưa có cột tìm chữ, cần một migration |
| 4 | Mức 3: bảng `search_engine_flag` ở hai shard, job kiểm 10 giây một lần, luật bật và gỡ bốn cờ | Bảng chưa có, cần migration; D05 đã duyệt (PQ-46, PQ-62) nhưng ERD của Search chưa ghi bảng này. Hàng chờ `index_outbox` có sẵn giờ tạo để tính `STALE` |
| 5 | Lệnh dựng lại dữ liệu bật cờ `REBUILD` và chờ 60 giây trước khi xóa | Lệnh `--rebuild-index` đã có, chưa có cờ |
| 6 | Phân trang cho `ANY` | Phân trang của `ALL` đã có |
| 7 | Đọc, ghi cache và tăng số phiên bản | Redis Search Cache đã chạy ở Máy 6 |

Hai PR: PR 1 là việc 7, PR 2 là việc 1 đến 6. Xong cả hai mới đóng task (PQ-4802). Phần mức 3 làm S6-04 dài hơn, trong khi ước tính 4 giờ trên board không tách riêng phần này.

## 5. Trường hợp biên

| Trường hợp | Phải thấy |
|---|---|
| Câu chỉ có dấu câu, hoặc rỗng | Coi như không có câu tìm |
| Provider chỉ khớp bộ lọc, không khớp chữ nào | Vẫn có trong kết quả |
| Giường đơn và WiFi ở hai phòng khác nhau của một provider | Provider được tính cả hai ý |
| Phòng khớp nhưng hết chỗ ngày đó | Không có trong kết quả |
| Phòng đổi giá đúng lúc có người đang tìm | Kết quả cũ bị nhớ ở phiên bản cũ, người sau không đọc phải |
| Redis hoặc Elasticsearch dừng hẳn | Search vẫn trả lời |

## 6. Xong khi

- [ ] `Single Bed Free WiFi Homestay` kiểu `ANY` đưa đúng Homestay lên đầu; tắt Elasticsearch vẫn ra kết quả
- [ ] Tìm lần hai lấy từ Redis; đổi giá phòng thì lần sau thấy giá mới; tắt Redis Search vẫn trả lời
- [ ] CP xác nhận web đã gửi `matchMode=ANY`. Chưa có thì thử bằng `pps-smoke.sh`
- [ ] Dừng việc chép sang Elasticsearch trên laptop: trong 60 giây Search tự đi PostgreSQL và trả dữ liệu mới
- [ ] Dừng Elasticsearch trên laptop đủ lâu: cờ `SLOW` bật, cả hai bản Search đi PostgreSQL; chạy lại thì cờ tự gỡ
- [ ] Chạy `--rebuild-index`: khách tìm trong lúc đó không bị sót phòng
- [ ] Có số đo thật cho mục tiêu 99% trong 2 giây; [[sandbox/handoffs/handoffs-milestone-2/ho-m2-48-s6-04-06-search-any-cache/01-decision-qna/qa-06-number-rationale|QA-06]] đã thay số ước tính bằng số đo
- [ ] ERD của Search có bảng `search_engine_flag`
- [ ] Đủ test cho mục 5; merge, deploy; TD-I03-07 và TD-I03-09 đóng trong sổ nợ

## 🔗 Liên kết kiến thức
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS]] PP-SEARCH-M01, PP-SEARCH-U01 · [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements]] BE-M08
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]] §7, §8
- [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/00-index|PLAN-M2-32 Số đo lên Datadog]]: đo Search trước và sau khi có cache
