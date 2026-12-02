---
id: HO-M1-05
tags: [handoffs, milestone-1, kafka, pps]
status: in-progress
---
# Bàn giao D06 cho các design kế tiếp

> [!abstract] Tóm tắt
> D06 có walkthrough, rationale và catalog JSON nội bộ. Dùng ba tài liệu làm đầu vào chung. Cấu hình giao thức còn chờ PP, còn hành vi liên team chờ contract.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index|HO-M1-05]] · [[AGENTS|Quy trình tuyến tính]]

## 1. Thứ tự sử dụng

| Việc | Đầu vào và mốc chờ |
|---|---|
| Review D06 | Walkthrough §2–8 và thay đổi truy vết cuối note, catalogue, rationale. Chốt PQ-52 trước khi đóng review. |
| D07 → D08 | D07 dùng principal, group và biên quota. D08 dùng Kafka và bảy service cùng ranh giới CP/PMS sau D07. Giữ RF1, ghi ACL nhiều user là đề xuất. |
| D10/D11 → D14 | D10 dùng idempotency, routing và late response ở Booking. D11 dùng ba cặp request/response và giới hạn PMS Integration. D14 vẽ hai luồng và các nhánh theo PQ-53/55 (đã chốt). |
| D15 → D17 | D15 dựng runbook failover, snapshot generation, RPO, retention và đo GĐ2. D17 dùng trade-off cùng kết luận kiểm thử. |
| D18/S1-16 | Dùng ranh giới quote/create/cancel/outcome và mock, chốt schema ngoài, deadline và đối soát với CP/Squad 10. |
| ERD v03 | Rà PQ-54 cùng PQ-38/46. Ghi bảng/cột đề xuất của D06, không sửa sơ đồ v0.2 theo suy đoán. |

## 2. Nội dung soạn cho PR #3, chờ gửi

- Sau bốn lần gửi không nhận response, CP giữ order ở trạng thái nào? Nếu PP đã commit, thống nhất cách phục hồi bằng lookup theo orderId hoặc outcome có correlation, owner hủy hay nhả hold, và xử lý escrow. PP-API-09 hiện đòi bookingId. Cần quyết định xử lý response đến muộn sau restart và chênh lệch đồng hồ của `sentAt`.
- Có đồng ý SASL/SCRAM user riêng cho service PP? Giữ ngân sách tổng đang tính cho user PP trong draft bằng cách nào? D07 sẽ chốt số phân bổ. Nếu cần một user PP, giữ hợp đồng topic/group.
- `rs.event.favorite.dlt` đang là đề xuất của PP trong bản pin; xác nhận quyền, dữ liệu và retention của dòng này. Chốt quy tắc trả lại kết quả terminal với business key không đổi, khi request có correlation mới hoặc payload khác.

Cập nhật [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] khi có trả lời. Sau review team và partner, cập nhật trạng thái ở AGENTS và Status Tracking cùng đợt.

## 3. Kiểm thiết kế

Người dùng đã duyệt plan để viết D06. Agent độc lập **ACCEPT** nội dung thiết kế sau khi rà các điều kiện phục hồi, idempotency, phản hồi muộn, DLT và quyền Kafka. Đã đối chiếu 22 topic `rs.*` với contract pin `5e71144`, parse 16 ví dụ JSON và kiểm đầu vào downstream cùng sổ PQ. PQ-52, PQ-53, PQ-54, PQ-55 đã chốt (xem sổ PQ).
Kiểm tài liệu ghi nhận 0 wikilink hỏng và 11 block Mermaid parse được. Đo hiệu năng và diễn tập failover/restore theo D07, D15, D18 và M2.

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Walkthrough]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Catalog]]
- [[design-rationales/integration-design-rationales/03-messaging-integration-rationale|D06 Rationale]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|Handoff PR #3]]
