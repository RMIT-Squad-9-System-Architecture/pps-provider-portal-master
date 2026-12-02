---
tags: [design-rationale, architecture, quality-attributes, milestone-1, pps]
aliases: [Quality Attribute Justification Rationale, Rationale D17]
status: proposed
created: 2026-11-29
---
# ⚖️ Giải trình thuộc tính chất lượng (D17) - Design Rationale

> [!abstract] Tóm tắt
> D17 chọn 24 điểm cho sáu thuộc tính chất lượng (M1-P03): mỗi thuộc tính 2 ưu và 2 hạn chế, có ví dụ, cái giá, cách chứng minh, nguồn, trạng thái và requirement. Tran Nhat Minh chốt phạm vi, dạng một điểm, ràng buộc nguồn, quy tắc chọn và ngoại lệ về Máy 6 ngày 2026-11-29. Nội dung các điểm là đề xuất, chờ review.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · ← Prev [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|Rationale 12]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Khác danh sách đã duyệt trong spec]] |
| 6 | [[#6. Trạng thái phê duyệt]] |

## 1. Bối cảnh

M1-P03 đòi hai ưu và hai hạn chế cho mỗi trong sáu thuộc tính, từ kiến trúc và data model, kèm ví dụ cụ thể. Dependency matrix giao thêm cho D17 việc giải trình các ID bị thay thế (A09, A10). Repo contract squad đã có `03-quality-attributes.md` cho ranh giới CP - PP. Đầu vào còn mở: D16 chưa có, D14 và D11 còn trên PR #92, một số giao thức chờ PQ. Hạn của issue #77 (00:00 ngày 29/11) đã qua.

## 2. Quyết định

| # | Quyết định | Người chốt |
|---|---|---|
| Q0 | D17 gồm walkthrough, rationale, handoff và cập nhật hồ sơ | Tran Nhat Minh, 2026-11-29 |
| Q1 | Mỗi điểm có nhận định, ví dụ, cái giá hoặc cách giảm, cách chứng minh, nguồn và trạng thái, requirement | Tran Nhat Minh, 2026-11-29 |
| Q2 | Dùng nguồn chưa duyệt kèm nhãn 📝, số chưa đo ghi là ước tính; chỉ nguồn trên `main` hoặc PR #92; D16 bổ sung sau | Tran Nhat Minh, 2026-11-29 |
| Q3 | Mỗi thuộc tính có ít nhất một điểm từ data model, ví dụ trải FE, BE, hạ tầng, hạn chế là đánh đổi thật, không lặp ví dụ giữa hai thuộc tính | Tran Nhat Minh, 2026-11-29 |
| Q4 | Máy 6 được xuất hiện ở hai hạn chế: Resilience L1 (mất máy) và Scalability L1 (năng lực dùng chung) | Tran Nhat Minh, 2026-11-29 |
| Q5 | Điểm trùng chủ đề với tài liệu quality của contract được đánh dấu, tối đa một mỗi thuộc tính | Đề xuất qua review plan, duyệt cùng plan 2026-11-29 |

**Cập nhật 2026-11-29 (Q2):** Tran Nhat Minh yêu cầu thêm ví dụ D16 trước khi bản gộp xong. Đoạn D16 dùng thêm nguồn ngoài `main` của PP: SDD trên `main` của CP, [CP issue #6](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/issues/6) và bản gộp draft ở [CP PR #126](https://github.com/RMIT-Squad-9-System-Architecture/cps-customer-portal-master/pull/126); mỗi đoạn ghi nhãn 📝 D16 đang gộp.

**Cập nhật 2026-12-02:** CP PR #126 đã merge (2026-12-01). Ba đoạn D16 được đối chiếu với `17-squad-data-model.md` và `squad-erd.excalidraw.md` đã merge: năm tên bảng trùng (`country_shard_map`, `shard_migration`, `sso_identity`, `account_lock`, `refresh_token`), hai stub `customer_order`, `customer_account`, shard review 3 và tài khoản khách 2 đều khớp. Cùng lượt: PQ-42, PQ-55, Contract 1.0.0 (PR #3), Forum D04 đã cập nhật. Nhãn "đang gộp" bỏ.

## 3. Lựa chọn thay thế đã cân nhắc

| Phương án | Vì sao không chọn |
|---|---|
| Chỉ một bảng so sánh, link sang dòng trade-off của các rationale | Ngắn và ít lệch nguồn nhất, nhưng không chứa được ví dụ, cái giá và cách chứng minh theo Q1, không đủ cho vấn đáp |
| Sáu note, mỗi thuộc tính một note | Chia việc song song được, nhưng quy tắc không lặp cơ chế và giới hạn trùng contract phải kiểm chéo nhiều file |
| Giữ danh sách điểm ban đầu trong spec | Một số điểm sai nguồn hoặc lặp cơ chế (xem §5) |
| Bỏ Máy 6 khỏi một trong hai thuộc tính | Giấu điểm yếu chính của thuộc tính đó; phương án lùi dùng giới hạn 3 partition thì với 2 instance chưa chạm giới hạn |

## 4. Trade-off và rủi ro

| Trade-off / rủi ro | Cách xử lý |
|---|---|
| Nhận định giờ nằm cả ở rationale gốc và D17 nên có thể lệch | Mỗi block có link nguồn; bảng câu trích ở HO-M1-14 §4 để đối chiếu |
| Năm điểm ưu dựa trên thiết kế còn mở (PQ-42, 48, 52, 62) | Gắn nhãn; chuẩn bị câu trả lời vấn đáp ở walkthrough §9 |
| Chưa có số đo | Ghi cách chứng minh và trạng thái chưa chạy ở từng block |
| Đầu vào đổi (PR #92, #100, D16, ERD v03) | Danh sách rà ở walkthrough §10 |
| DoD "kiểm prompt với Bách trước khi làm" chưa thực hiện | Ghi ở HO-M1-14 §5, không coi là đã đạt |

## 5. Khác danh sách đã duyệt trong spec

| Điểm trong spec | Thay bằng | Lý do |
|---|---|---|
| Thêm nước = thêm shard (ưu) | Thêm nước cư trú chỉ thêm một dòng ánh xạ; nước có chỗ ở mới là hạn chế | D05 §11 nói hai trường hợp khác nhau |
| Enum hoặc schema Kafka đổi phải deploy cùng | Bitmask lọc đã dùng hết 64 bit | Trùng contract; điểm mới thuộc data model |
| Outbox/inbox ghép cùng đường lùi Elasticsearch | Chỉ giữ đường lùi Elasticsearch | Một block một cơ chế; outbox nhắc ở cách giảm của Resilience L2 |
| Service stateless trong consumer group | Search tách quy mô khỏi Booking | Gateway giữ bộ đếm trong bộ nhớ; consumer group đã dùng ở Resilience S1 |
| 3 partition mỗi topic | Một Gateway giữ bộ đếm trong bộ nhớ | Trùng contract; với 2 instance chưa chạm giới hạn |
| Mất kho thu hồi thì `503` (hạn chế riêng) | Gộp làm cái giá của Security S1; thêm bucket ảnh công khai | Cùng một cơ chế với S1 |
| Mọi request tới đúng một shard | Chỉ tìm theo city và giữ phòng | Danh sách booking đọc cả hai shard (PQ-24) |
| Projection và cache; CPU Máy 6 (performance) | Cache theo phiên bản city, tải theo route, chi phí xác thực mỗi request | Máy 6 chỉ xuất hiện ở hai block đã duyệt; thêm ví dụ frontend |

## 6. Trạng thái phê duyệt

| Phần | Trạng thái |
|---|---|
| Q0 → Q5 | ✅ Tran Nhat Minh, 2026-11-29 |
| Nội dung 24 điểm | 📝 Đề xuất; chờ Luong Chi Bach review và các người viết S2-13 |
| Nhận định dựa trên PQ còn mở | 📝 Theo sổ PQ |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/01-quality-attributes-walkthrough|D17 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-14-d17-quality-attributes/00-index|HO-M1-14]]
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]]
- [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11]]
