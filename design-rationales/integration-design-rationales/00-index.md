---
tags: [moc, design-rationales, integration, pps]
aliases: [Integration Design Rationales]
---
# Integration Design Rationales — Mục lục

> [!abstract] Phạm vi
> Các rationale về thiết kế tích hợp giữa Provider Portal và Customer Portal (API contract, REST, WebSocket, Kafka) và với PMS dùng chung.

**Điều hướng:** ⬆ [[design-rationales/00-index|Design Rationales]]

## 📚 Danh sách

| # | Tài liệu | Nội dung |
|---|---|---|
| 01 | [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale\|API Contract PP Side Rationale]] | Lý do các quyết định PP đưa vào API contract v0.2.0 và các thay đổi đề xuất cho CP |
| 02 | [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|PMS Shared Design Rationale]] | PQ-31 → PQ-34, PQ-36: host, module, Kafka, dữ liệu, gói PMS (PP đề xuất 2026-11-25, chờ CP + Squad 10) |
| 03 | [[design-rationales/integration-design-rationales/03-messaging-integration-rationale\|D06 Messaging Integration Rationale]] | Compact, recovery, request/response, phân quyền theo service và trade-off (PQ-52 ✅ 2026-11-30; PQ-53, PQ-54, PQ-55 ✅) |
| 04 | [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale\|PMS Shared Design D18 Rationale]] | D18: PQ-55 (booking qua PMS khi chưa biết kết quả, CP đồng ý 2026-11-28), D18-1 hủy khi create đang chạy, D18-2 rating theo provider, D18-3 gia hạn trước, D18-4 `PARTNER_COLLECTED` (Tran Dinh Hai 2026-11-28); chờ Squad 10 |
| 05 | [[design-rationales/integration-design-rationales/05-event-favorite-withdrawal-reschedule-rationale\|Event Favorite Withdrawal Rationale]] | Favorite bị rút hoặc đổi ngày sự kiện: SM-13 T8 → T10; xóa lịch chưa publish (PQ-66, Tran Nhat Minh 2026-11-30) |

## 🔗 Liên kết kiến thức
- [[technical-documents/00-index|Technical Documents]]
- [[sandbox/handoffs/handoffs-milestone-1/00-index|Milestone 1 Handoffs]]
