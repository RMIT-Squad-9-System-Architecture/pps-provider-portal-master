---
id: PLAN-M1-02
design: D08
tags: [planning, milestone-1, design-walkthrough, c4, backend, pps]
aliases: [D08 Backend Container Walkthrough]
---
# 🧩 D08 — Backend Container Walkthrough

> [!abstract] Tóm tắt
> D08 hợp nhất topology của D03, bố trí kho của D05, các đường tích hợp Kafka của D06 và edge của D07 thành một sơ đồ C4 Container backend. Đặc tả, sơ đồ Excalidraw và bảng truy vết nằm tại [[technical-documents/c4/02-container-provider-portal|Provider Portal — Backend Container]]. Bản v2 (2026-11-26) đã đưa D07 vào; phần D07 khác team duyệt 2026-11-28 (PQ-61), quota E11 CP đồng ý cùng ngày (K75).

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index|🏠 D08]] · ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]

**Sơ đồ:** [[technical-documents/c4/02-container-provider-portal.excalidraw|C4 L2 - Backend Container (Excalidraw)]]

## 1. Căn cứ và phạm vi

| Nguồn | D08 sử dụng | Trạng thái |
|---|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03 — Service Decomposition]] | Bảy service nghiệp vụ, đường REST từ Web App và CP qua một API Gateway, đăng ký và heartbeat vào Discovery Service x 2. Gateway tra registry để định tuyến. Account, Booking và Search có hai instance mỗi service theo topology D03. | D03 v0.4 chờ review S1-06. Hai hình làm việc ở D03 được hợp nhất vào một sơ đồ backend theo ARCH-D01. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05 — Data Storage Strategy]] | 15 PostgreSQL theo service và shard, 4 Redis, một Elasticsearch nối Search cho FTS 🎁. Mỗi đường dữ liệu thể hiện quyền sở hữu; relay, indexer, applier và bộ phân tích từ khóa thuộc cấp Component. | Bố trí kho đã chốt tại PQ-44/PQ-119. Giao thức ghi, cache và phục hồi chờ PQ-48/PQ-52. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06 — Messaging & Integration]] | Một broker dùng chung CP. Kafka nối các service PP với nhau, đồng thời mang luồng liên team với CP và luồng PMS qua PMS Integration. PP publish phòng lên PMS theo Forum D02. | Plan D06 đã duyệt. Giao thức nội bộ chờ PQ-52; thay đổi liên team chờ PQ-53, PQ-55 và PMS contract. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#12. Tác động tới các design sau\|D07 — Edge, Security & Resilience §12]] | Gateway x 1 làm rate limit, kiểm JWE và partner key, breaker theo instance; `Discovery Service` x 2 với credential theo service; Gateway chỉ đọc `revoked:*` ở Token Revocation Store; Search và Event Notification không có route REST; không thêm Redis cho rate limit. | E1, E2 chốt 2026-11-25. E3 → E10, E12, E13 duyệt 2026-11-28 (PQ-61); quota Kafka E11 CP đồng ý (K75). |

### 1.1. Đưa D07 vào D08 (v2, 2026-11-26)

Topology v1 đã khớp mọi điểm D07 §12 yêu cầu cho D08, nên v2 không thêm container hay mũi tên. Các quyết định D07 hiện ra trên sơ đồ qua mô tả box và nhãn: Gateway ghi rate limit, kiểm JWE, partner key và breaker; Discovery ghi credential theo service; Account là nơi duy nhất phát JWE; Token Revocation Store ghi fail closed; Web App ghi nơi giữ token; mũi tên Gateway → Token Revocation Store ghi chỉ đọc; Kafka ghi ACL, quota và SASL cho CP, PMS. Bảng đổi từng nhãn và trạng thái từng điểm nằm ở [[technical-documents/c4/02-container-provider-portal#2. Truy vết qua các container|đặc tả §2]]; lý do breaker, rate limit, readiness nằm ở §4 mục 3 và mục 6 của đặc tả.

Rate limit, kiểm token và breaker là chính sách bên trong Gateway, không phải container, nên không vẽ thành box riêng. Edge Security View của D07 vẫn là bản làm việc trong sandbox và không nộp thành container diagram thứ hai (ARCH-D01). Trạng thái các câu hỏi theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]].

## 2. Bàn giao thiết kế tiếp theo

| Design | Đầu vào từ D08 |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index\|D10 — Reservation & Payment]] | Mở Booking Service thành Component diagram với ba hướng truy vết: Catalogue/PMS Integration nội bộ, CP qua Kafka và PayPal cho escrow 🎁. Kiểm L1 tại cấp Component. Theo D07 §4.3, §7.2, §8: security filter kiểm lại JWE, readiness không gồm DB, timeout SQL 1 s, duyệt và hủy lặp lại an toàn (D07 đã duyệt, PQ-61). |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index\|D11 — PMS Integration]] | Mở PMS Integration Service thành Component diagram. Truy vết luồng phòng từ Catalogue đến Shared PMS, chuyển yêu cầu đặt phòng đến Booking và thu phí gói qua PayPal. Kiểm L1 tại cấp Component. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index\|D14 — Feature Flow Traces]] | Dùng các quan hệ trong sơ đồ để truy vết đăng ký, đăng nhập, tạo phòng và publish lên PMS, booking và escrow 🎁, thống kê rating và thông báo sự kiện 🎁. Login, logout, refresh và hai cơ chế failover dùng lifeline Gateway, Account, Token Revocation Store, Booking, Kafka của sơ đồ này (D07 §6 → §8). |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index\|D15 — Deployment View]] | Ánh xạ container và số instance vào máy theo PLAN-M2-01. D05/PQ-119 đặt PostgreSQL, Redis và Elasticsearch của PP tại Máy 6. Search x 2 đặt trên cả Máy 1 và 2 (PQ-117, chốt 2026-11-28). |

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/02-container-provider-portal|Đặc tả C4 Container backend]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]] · [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 — kết nối PMS và hạ tầng Máy 4]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 — Bonus Features]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 — Deployment Research]]
