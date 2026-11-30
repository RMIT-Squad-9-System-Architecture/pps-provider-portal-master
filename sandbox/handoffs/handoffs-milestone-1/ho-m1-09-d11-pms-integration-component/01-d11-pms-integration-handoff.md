---
id: HO-M1-09
tags: [handoffs, milestone-1, c4, component, pms, pps]
aliases: [D11 Handoff, PMS Integration Component Handoff]
status: in-progress
created: 2026-11-26
---
# 🤝 Bàn giao D11 cho review và cho D14, D17, D18

> [!abstract] Tóm tắt
> D11 có component diagram PMS Integration Service v1, note đặc tả và walkthrough chín mục. Tran Nhat Minh đã chốt 17 component theo L1, sơ đồ gọn và walkthrough chín mục (Q1 → Q4). Sơ đồ hiện dùng mũi tên nét liền với nhãn động từ ngắn. Kênh giao tiếp và các họ topic `pms.*` có trong đặc tả §3 và §4. Giao thức với Shared PMS là PP đề xuất, chờ CP và Squad 10 (PQ-42). D11 mở thêm PQ-64 (nguồn dữ liệu phòng khi gói kích hoạt) và PQ-65 (khóa rating snapshot, đã đóng 2026-11-29 theo D18-2). Lý do: [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale|Rationale 12]]. PQ-64 đóng theo D18-7 ngày 2026-11-29. Ngày 2026-11-30 thêm Listing Source Replica, thành 18 component (D11-10).

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-09-d11-pms-integration-component/00-index|HO-M1-09]]

## 1. Tên component cố định

D14, D17 và D18 dùng **đúng** các tên này; đổi tên thì sửa spec ở [[technical-documents/c4/05-component-pms-integration-service#5. Spec|note đặc tả §5]] rồi sinh lại sơ đồ.

| Tầng | Component |
|---|---|
| Điểm vào (Controller) | Security Filter · PMS Subscription Controller · Listing Event Listener · Partner Event Listener · Partner Request Listener · Booking Reply Listener · PMS Scheduler |
| Service | Subscription Service · Publication Service · Partner Booking Relay Service |
| Domain Model | PMS Subscription · Shared Room Publication · Forwarded Booking · Partner Rating Snapshot · Listing Source Replica (D11-10) |
| Repository | PMS Integration Repository |
| Hạ tầng | Outbox Relay · PayPal Client |

## 2. Việc cần làm tiếp

| Ai | Việc | Đọc |
|---|---|---|
| Team PP (review) | Review D11: 18 component (D11-10), Relay Service gửi thẳng lên Kafka, mũi tên lấy từ state machine, lệch L1 có chủ đích của Outbox Relay | [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale#4. Trade-off và rủi ro\|Rationale 12 §4]] |
| Team PP | ✅ PQ-64 (nguồn dữ liệu phòng khi gói kích hoạt) đóng theo D18-7 ngày 2026-11-29. PQ-65 đã đóng theo D18-2 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Sổ PQ Team PP]] |
| Hải (theo AGENTS §6.3 #6) | Gửi CP đề xuất PMS (PQ-42). Nên thêm vào tin soạn sẵn: thời gian chờ 3 s và gửi lại một lần (PM5), kết quả chưa biết (PQ-55, CP đã trả lời 2026-11-28), cách module Listing Publication của Squad 10 xác nhận publish | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Outgoing Messages §3]] |
| Minh | D14 v1 đã có S5 (Shared PMS tạo booking) và S6 (publish phòng). Mua gói, quote, cancel/outcome, hết hạn và rating đối tác có bảng bước trong walkthrough. | [[technical-documents/c4/09-sequence-feature-flows#6. S5. Shared PMS tạo booking qua PP\|D14 S5]] · [[technical-documents/c4/09-sequence-feature-flows#7. S6. Publish phòng lên Shared PMS\|D14 S6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough#7. Luồng chỉ có trong walkthrough\|D14 §7, WT-05 và WT-07 → WT-10]] |
| Mọi người dùng Obsidian | Giữ tùy chọn "Compress Excalidraw JSON in Markdown" của plugin Excalidraw ở trạng thái **tắt** (đã tắt trong vault ngày 2026-11-26; sáu file C4 01 → 06 đã chuyển sang `json` thường, nội dung không đổi). Khi máy khác mở vault với tùy chọn bật, file sẽ bị nén lại (AGENTS §3a.6) | [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale#3. Lựa chọn thay thế đã cân nhắc\|Rationale 12 §3]] |

## 3. Design nào dùng gì

| Design | Phần của D11 |
|---|---|
| D14 | S5 và S6 dùng tên lifeline ở §1, bước create/publish từ D11 walkthrough §2 và §4, chuyển trạng thái từ đặc tả §3 và tình huống hỏng từ D11 walkthrough §8. Các luồng PMS còn lại liên kết ở D14 §7. |
| D18 / S1-16 | Đặc tả §4 là bản PP đề xuất về topic, group và thời gian chờ cho PMS contract (PQ-42). Đối chiếu S5 về kết quả chưa biết (PQ-55, chờ Squad 10), S6 về xác nhận publication, và D14 §7 về nguồn listing khi kích hoạt gói (✅ D18-7). Khóa rating theo provider (D18-2). |
| D15 | PMS Integration Service x 1 (PLAN-M2-01 đặt ở Máy 1), `pms_integration` ở Máy 6; secret PayPal vào DevOps registry; principal Kafka cho Shared PMS (PQ-53) |
| D17 | Rationale 12 §4, §5; walkthrough §8 |
| ERD | Không thêm bảng nghiệp vụ; trường request chờ, `processed_message`, `parked_event` theo PQ-46, PQ-54; khóa rating theo D18-2 đã vẽ ở v0.2.1; ba bảng bản sao theo D18-7 đã vẽ ở ERD 05 ngày 2026-11-29 |
| D10 | Không đổi; D11 dùng đúng ba cặp `pp.pms.*` và `pp.booking.status-changed` của D10 §5 |

## 4. Câu hỏi còn mở

PQ-41 (CP thu tiền chiều ngược), PQ-42 (gửi đề xuất PMS), PQ-48 (giao thức ghi D05), PQ-52 (giao thức Kafka D06), PQ-53 (quota, ACL), PQ-55 (kết quả chưa biết, chờ Squad 10). PQ-64 đã đóng theo D18-7, PQ-65 theo D18-2. PQ-61 (D07) đã chốt 2026-11-28, quota PP đã chốt (K75). Trạng thái ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]].

## 📦 Output

| Tài liệu | Vị trí |
|---|---|
| Mục lục sơ đồ C4 | [[technical-documents/c4/00-index\|C4 Index]] |
| Đặc tả component PMS Integration Service | [[technical-documents/c4/05-component-pms-integration-service\|C4 L3 - PMS Integration Service]] |
| Sơ đồ có thể chỉnh sửa và bản xem trước | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/05-component-pms-integration-service.excalidraw\|Excalidraw]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/05-component-pms-integration-service.excalidraw.svg\|SVG]] |
| Lý do thiết kế | [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale\|Rationale 12]] |

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-07-d10-booking-component/00-index|HO-M1-07 (D10)]]
