---
id: HO-M1-07
tags: [handoffs, milestone-1, c4, component, booking, escrow, pps]
aliases: [D10 Handoff, Booking Component Handoff]
status: in-progress
created: 2026-11-26
---
# 🤝 Bàn giao D10 cho review và cho D11, D14, D17

> [!abstract] Tóm tắt
> D10 có component diagram Booking Service v1, note đặc tả và walkthrough tám mục. Tran Nhat Minh đã chốt cách tổ chức 18 component theo L1, sơ đồ gọn, việc giữ PP-MONEY-M03 và API frontend (PQ-60). Phần lấy từ D07 đã duyệt (PQ-61, 2026-11-28); phần D05, D06 đã duyệt (PQ-48, PQ-52, 2026-11-30); phía CP đã đồng ý (PQ-53: quota K75, phần còn lại 2026-12-03), phía PMS PQ-55 đã đóng. Lý do: [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale 08]].

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/00-index|HO-M1-07]]

## 1. Tên component cố định

D11, D14 và D17 dùng **đúng** các tên này; đổi tên thì sửa spec ở [[technical-documents/c4/04-component-booking-service#5. Spec|note đặc tả §5]] rồi sinh lại sơ đồ.

| Tầng | Component |
|---|---|
| Điểm vào (Controller) | Security Filter · Booking REST Controller · Partner Booking Controller · Booking Request Listener · Replica Event Listener · Booking Scheduler |
| Service | Reservation Service · Escrow Service · Replica Projection Service |
| Domain Model | Reservation · Room Night Inventory · Escrow Transaction · Payment Operation |
| Repository | Shard Booking Repository · Booking Directory Repository · Shard Routing Cache Client |
| Hạ tầng | Outbox Relay & Applier · PayPal Client |

## 2. Việc cần làm tiếp

| Ai | Việc | Đọc |
|---|---|---|
| Team PP (review) | Review D10: cách gộp component, lệch L1 có chủ đích của Outbox Relay & Applier, sơ đồ gọn | [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale#4. Trade-off và rủi ro\|Rationale 08 §4]] |
| [CẦN ĐIỀN] | Hỏi giảng viên PP-MONEY-M03 có bị PP-MONEY-U01 thay thế không (chưa soạn, chờ người dùng đồng ý cách hỏi) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#8. Độ phủ requirement và thay đổi truy vết\|Walkthrough §8]] |
| Minh | D11: phía PMS Integration của ba cặp `pp.pms.*` | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#5. Ba cặp request/response với PMS Integration\|Walkthrough §5]] |
| Minh | D14: sequence tạo booking, duyệt, hủy và hoàn tiền, failover | Walkthrough §1, §3, §4, §6 |

## 3. Design nào dùng gì

| Design | Phần của D10 |
|---|---|
| D11 | Booking Request Listener và ba cặp `pp.pms.*` (walkthrough §5); `pp.booking.status-changed` từ Outbox Relay & Applier |
| D14 | Lifeline theo tên ở §1; luồng walkthrough §1 → §4, §6; bảng hỏng §7 |
| D15 | Booking Service x 2, ba PostgreSQL và Redis ở Máy 6; secret PayPal và secret Gateway vào DevOps registry |
| D17 | Rationale 08 §4, §5; walkthrough §6, §7 |
| D12 | API frontend đã chốt ở [[technical-documents/c4/04-component-booking-service#4. API REST cho frontend (PQ-60)\|note đặc tả §4]] |
| ERD v03 | Không thêm bảng mới; D10 dùng đúng 11 bảng của field guide và `request_response`, outbox của D05 |

## 4. Câu hỏi còn mở

PQ-48 (giao thức ghi D05), PQ-52 (giao thức Kafka D06), PQ-53 (CP: kết quả chưa rõ; ✅ 2026-12-03), PQ-55 (PMS). PQ-61 (D07) đã chốt 2026-11-28, quota CP đồng ý (K75). Trạng thái ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]].

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/04-component-booking-service|C4 L3 - Booking Service]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough|D10 Walkthrough]]
- [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Rationale 08]]
