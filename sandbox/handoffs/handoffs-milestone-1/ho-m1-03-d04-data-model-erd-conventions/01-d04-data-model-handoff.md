---
id: HO-M1-03
tags: [handoff, milestone-1, data-model, erd, pps]
aliases: [Handoff D04 Data Model, HO-M1-03 Handoff]
status: Draft
created: 2026-11-24
---
# 🤝 Handoff - D04 Data Model per Service + ERD Conventions

> [!abstract] Tóm tắt
> Bàn giao bản nháp **v0.1** (hình hiện tại **v0.2.1**, 2026-11-29) của data model Provider Portal (D04, task S1-17 → S1-19): ERD crow's foot vẽ bằng Excalidraw cho 7 microservice, bộ quy ước ERD để **team CP vẽ giống** (S1-14, Forum D01), và 18 state machine dạng bảng. Mọi thứ là **đề xuất, chờ team PP review và CP đồng ý ký hiệu**; chưa chuyển sang `technical-documents/sdd/`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]] · [[sandbox/status-tracking|Status Tracking]] · [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale]] · Next → [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Conventions]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#Đã làm]] |
| 2 | [[#Gửi team CP]] |
| 3 | [[#Việc tiếp theo]] |

## Đã làm

| Sản phẩm | File | Ghi chú |
|---|---|---|
| ERD PP theo service | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw\|01-provider-portal-erd-all-services]] + [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index\|ERD per service]] | Mỗi service một file (draft v0.2.1, Tran Dinh Hai vẽ 2026-11-29, Bách approve, merge ở PR #102 ngày 2026-11-29); stub nằm ngoài boundary, mỗi service được tham chiếu có đúng một khung đại diện chứa mọi stub của nó. Bản tổng chỉ đặt 7 service cạnh nhau. Kiểm tra: 0 đường cắt bảng, id text 8 ký tự, không emoji |
| Walkthrough D04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough\|02-data-model-walkthrough]] | Danh mục bảng, trace tới ID `PP-*`, pattern đã dùng, câu hỏi mở |
| Quy ước ERD | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|02-erd-design-conventions]] + [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/03-erd-conventions-sample.excalidraw\|sơ đồ mẫu]] | Để gửi CP |
| State machines | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines\|04-state-machines]] | SM-01 → SM-18, liên kết chéo theo mã bước |
| Rationale | [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|Data Model per Service Rationale]] | Lựa chọn, phương án thay thế, trade-off |
| Rationale shard vật lý + standby | [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Physical Shard and Booking Standby]] | PQ-22, PQ-27 (2026-11-25); sửa cùng ngày ở PQ-44: 15 PostgreSQL ở Máy 6, không standby |
| Rationale lưu trữ D05 | [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Data Storage Strategy Rationale]] + [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05 Walkthrough]] | Giao thức ghi nhiều instance, Elasticsearch, cache theo phiên bản (✅ PQ-48, 2026-11-30); cột và bảng mới vẽ vào ERD (PQ-46 ✅ 2026-12-02, AGENTS §6.3 #13) |

## Gửi team CP

**CP đã trả lời 2026-11-24** (note `06-pp-design-alignment` của CP vault, ghi lại ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment]]): CP nhận toàn bộ mục 1 → 3 (K45), cả squad dùng Excalidraw (K46), luật hủy escrow theo phương án A (C4) thay cho mục 5 cũ.

| # | Nội dung cần CP xác nhận | Vì sao | CP trả lời |
|---|---|---|---|
| 1 | Ký hiệu crow's foot + nét đứt cho reference by ID + **stub** cho bảng của service khác | Forum D01 Q1, Q3; CP K39 đã chọn crow's foot + nét đứt, stub là phần PP thêm: đặt ngoài boundary, trong khung mang tên service sở hữu | ✅ C1 (K45); stub dùng tên bảng thật của team sở hữu (C2) |
| 2 | Cột khóa `PK FK UK SK RF` và cách ghi kiểu `ENUM(...)` đủ giá trị | Hai team cùng một data model (Forum D01 Q1) | ✅ C1 |
| 3 | Tên enum giữ đúng `01-shared-types.md` | Tránh lệch giữa ERD và contract | ✅ C1 |
| 4 | Công cụ vẽ (CP draw.io, PP Excalidraw) | Bản gộp phải đọc như một sơ đồ | ✅ C3 (K46): **cả squad dùng Excalidraw**; Dat (CP T05) ghép bản gộp, Bach review, S2-04 gắn cùng PR (Rationale R14 đã sửa) |
| 5 | ~~Luật hủy escrow phương án B, lỗi `409 CANCELLATION_NOT_ALLOWED`~~ | CP gửi `rs.booking.cancel.request` | ✅ C4: **phương án A** - escrow release vào ngày check-in; không cần lỗi mới (khách hủy từ check-in đã có `CHECK_IN_REACHED`). PP đổi R13 và SM-08/09/11 cùng ngày; luật lễ tân hủy sau release là việc của PP (P3 → PQ-37) |

## Việc tiếp theo

| # | Việc | Owner |
|---|---|---|
| 1 | Team PP review ERD theo cụm: A (Account) - S1-17, B (Catalogue, Search, PMS Integration) - S1-18, C (Booking, Rating, Event) - S1-19 | Theo phân công PLAN-M1-01 (#21, #22, #23) |
| 2 | ✅ CP đã đồng ý [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]] (CP K45, PR #79 của CP vault). Còn: dán link bằng chứng vào issue S1-14 rồi đóng | S1-14 (#18) |
| 3 | Câu hỏi mở trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough#8. Câu hỏi mở\|D04 §8]]: ✅ khóa 15 phút, ✅ hủy sau release escrow (phương án A theo CP C4 - release ngày check-in, thay phương án B; circuit breaker PayPal giữ nguyên), ✅ công cụ vẽ - chốt 2026-11-24; ✅ thanh toán booking PMS (D3 → `PARTNER_COLLECTED`, PQ-13). Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis\|D04 Pending Decisions]] | Người dùng; CP cho mục 5 ở trên |
| 4 | D05: số shard, engine, index, TTL Redis dựa trên ERD này | S1-06 |
| 5 | Cập nhật cột Entity trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|D01 Traceability]] theo tên bảng mới | S1-22 |
| 6 | Sau khi duyệt: chuyển ERD sang `technical-documents/sdd/`, xuất ảnh cho report (S2-17) và gộp với CP (D16, S2-04) | Team PP |

## 🔗 Liên kết kiến thức
- [[design-rationales/integration-design-rationales/05-event-favorite-withdrawal-reschedule-rationale|Rationale tích hợp 05]] - favorite bị rút hoặc đổi ngày, SM-13 T8 → T10 (2026-11-30, PQ-66 chốt: xóa dòng)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index|D04 Index]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]
