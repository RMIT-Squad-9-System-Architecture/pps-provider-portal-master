---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, code-review, technical-debt, pps]
aliases: [Đối chiếu spec INF-TD]
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# 🧭 INF-TD - Đối chiếu với requirements và thiết kế PMS

> [!abstract] TL;DR
> Có **5 chỗ lệch**. Một chỗ nằm trong Booking#7 và phải sửa trước khi merge (RC-05). Bốn chỗ còn lại nằm ngoài hai PR; nặng nhất là **chưa task nào làm phần Provider Portal tự thu tiền và tự hoàn tiền cho khách của squad khác**, trong khi contract PMS đã yêu cầu.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/04-pps-booking-service-pr-7|Comment Booking#7]] · [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/02-summary|Tóm tắt review]]

## 1. Đã so với tài liệu nào

| Nguồn | Bản |
|---|---|
| Requirements | Common Requirements v1.1, Provider Portal SRS v1.2, trong `pms-master/assignment-requirements/`. Repo PP vẫn giữ bản v1.0 |
| Thiết kế PMS | `pms-master/technical-documents/pms-contract/` (phần 1 → 5) và `design-rationales/01-pms-plan.md`, commit `0ebe479`. Folder `plan-m1-02-design-walkthrough` không có trong `pms-master` |
| Thiết kế PP | D06, D15, D18, Rationale 03 |
| Code | Booking#7 `647d4db`, deploy#30 `6c799da`, `main` của các service |

## 2. Chỗ lệch

| # | Tài liệu yêu cầu | Hiện tại | Hậu quả | Ai sửa, sửa gì |
|---|---|---|---|---|
| L1 | SRS PP-MONEY-M03, U01: Provider Portal báo đúng kết quả hoàn tiền thật | Server thiếu key PayPal thì Booking#7 vẫn báo "đã hoàn tiền" | Khách không nhận được tiền, và sau này thêm key cũng không ai trả lại. Customer Portal hiện sai cho khách | Tran Dinh Hai sửa trong Booking#7, xem **RC-05** |
| L2 | Contract PMS phần 4: khách của squad khác đặt phòng của Squad 9 thì **Provider Portal của Squad 9** tạo link PayPal, thu tiền, tự kiểm tra đã trả chưa và tự hoàn tiền | `PayPalClient` chỉ có hàm hoàn tiền. S6-14, S6-16 chỉ ghi quote, create, cancel, không ghi phần tiền | Không có link thanh toán thì theo contract không được trả báo giá, nên khách squad khác **không đặt được phòng của Squad 9** | Cần task mới cho I07, xem §3 |
| L3 | Như L2: chế độ `OWNER_COLLECTED`, tức chủ phòng thu tiền | Rationale 03 (R15) và D18 (D18-4) của PP vẫn ghi `PARTNER_COLLECTED`, tức squad của khách thu tiền. Code Booking thì đã dùng tên mới | Người làm I07 đọc thiết kế PP sẽ làm ngược: tưởng Provider Portal không đụng tới tiền | Sửa R15, D18-4 và các chỗ trích PQ-13 theo contract PMS |
| L4 | SRS PP-PMS-S01: provider trả 200 USD mỗi năm **qua cổng thanh toán bên thứ ba**; trả thành công thì gói mới có hiệu lực | S5-54 dùng PayPal giả cho tới khi trả xong INF-TD-01. Hai PR này chỉ đưa key vào Booking, còn phí gói thuộc PMS Integration | Trả xong INF-TD-01 mà không làm thêm gì thì việc mua gói vẫn là giả. Đây là yêu cầu mức Simplex, không phải bonus | Tran Nhat Minh: S5-54 cần tạo và thu một đơn PayPal thật; `pps-deploy` cấp thêm key cho PMS Integration |
| L5 | Contract PMS phần 1, 3: tài khoản Kafka của PMS chỉ dùng topic `pms.*`, chỉ vào được từ Máy 5, giới hạn 5 MiB mỗi giây. PMS Integration được ghi thêm `pms.reservation.payment.outcome` | Bảng quyền ở D06 §8 chưa có topic này, chưa ghi luật Máy 5. Mọi service đang dùng chung user `pp`, broker chưa bật phân quyền | Bật quyền theo đúng bảng D06 thì kết quả hoàn tiền của khách squad khác bị Kafka chặn | Luong Chi Bach, khi làm [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design\|INF-TD-02]] |

## 3. L2 gồm những việc gì

Ví dụ: khách của Squad 10 đặt một phòng ở Hà Nội giá 243 USD.

| Bước | Provider Portal của Squad 9 phải làm | Đã có chưa |
|---|---|---|
| 1. Báo giá | Tạo đơn PayPal 243 USD, trả link thanh toán, mã phiên và chính sách hủy; báo giá sống 15 phút | Chưa |
| 2. Khách trả tiền | Tự hỏi PayPal xem khách đã trả đúng tiền, đúng hạn chưa, rồi thu tiền về | Chưa |
| 3. Tạo booking | Giữ phòng, chờ lễ tân duyệt. Hết phòng thì hoàn đủ 243 USD | Chưa, thuộc S6-16 |
| 4. Khách trả tiền mà không có booking | Tự tìm ra khoản này và hoàn lại, 5 phút sau khi khách trả hoặc báo giá hết hạn, tính theo mốc muộn hơn | Chưa |
| 5. Hủy hoặc từ chối | Hoàn tiền và gửi kết quả qua topic `pms.reservation.payment.outcome` | Hàm hoàn tiền của Booking#7 dùng lại được; topic chưa có |

> [!question] Cần Bách chốt
> Ai làm phần tiền này trong I07, và làm thật hay dùng mock cho Milestone 2? Task S6-14, S6-16 của Tran Nhat Minh có 10 giờ và chưa tính phần này.

## 4. Chỗ đã khớp

| Mục | Kết quả |
|---|---|
| Hoàn tiền khi hủy đơn của Customer Portal | Khớp PP-MONEY-U01: Provider Portal là bên gọi PayPal hoàn tiền, dùng đúng mã giao dịch mà Customer Portal gửi |
| Dùng API hoàn tiền thay vì chuyển khoản riêng | Đúng. Luật "phải chuyển khoản riêng" (PP-MONEY-M02) chỉ áp dụng cho mức Medium; escrow đã thay luồng đó, giảng viên xác nhận ở [[assignment-requirements/forum-qna/discussion-03/03-interpretation\|Discussion 03]] |
| Không hoàn tiền hai lần | Khớp contract PMS phần 4 (R8): gửi lại luôn dùng cùng một khóa |
| Báo lý do PayPal từ chối | Khớp PP-MONEY-M03 |
| Key PayPal không nằm trong repo | deploy#30 đúng |
| Chuyển tiền cho provider sau khi duyệt | PP-MONEY-U01 (bonus) có yêu cầu, hai PR chưa làm; đã có task S6-10 |

## 5. Các nợ còn lại

| Nợ | Requirements hay contract có đòi không | Kết luận |
|---|---|---|
| INF-TD-02 Quyền Kafka | Common Requirements không đòi; contract với Customer Portal và contract PMS đều đòi | Phải làm trước khi nối Shared PMS vào Kafka. Sửa bảng quyền theo L5 |
| INF-TD-03 Laptop | Không | Việc nội bộ, không lệch |
| INF-TD-04, 05 Datadog | Common Requirements không nhắc tới giám sát | Không lệch. Thiếu giờ thì lùi hai nợ này trước |
| INF-TD-11 HTTPS nội bộ | Common Requirements không đòi; thiết kế PP (D15 V5) đòi | Lệch thiết kế của chính PP, không lệch đề bài. Thiếu giờ thì lùi được, nhưng phải ghi rõ trong report |

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale 03 (R13, R13a, R15)]]
- [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|Rationale D18]]
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]]
