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
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05 — Data Storage Strategy]] | 15 PostgreSQL theo service và shard, 4 Redis, một Elasticsearch nối Search cho FTS 🎁. Mỗi đường dữ liệu thể hiện quyền sở hữu; relay, indexer, applier và bộ phân tích từ khóa thuộc cấp Component. | Bố trí kho đã chốt tại PQ-44/PQ-119. Giao thức ghi, cache của D05 đã duyệt (PQ-48, 2026-11-30); phục hồi D06 đã duyệt (PQ-52, 2026-11-30). |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06 — Messaging & Integration]] | Một broker dùng chung CP. Kafka nối các service PP với nhau, đồng thời mang luồng liên team với CP và luồng PMS qua PMS Integration. PP publish phòng lên PMS theo Forum D02. | Plan D06 đã duyệt. Giao thức nội bộ đã duyệt (PQ-52, 2026-11-30); thay đổi liên team đã chốt (PQ-53 ngày 2026-12-03, PQ-55 ngày 2026-12-02) và theo PMS contract. |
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

## 3. Chia view

Ngày 2026-11-30 người dùng yêu cầu chia D08 thành nhiều view, duyệt năm view và chuyển chúng sang `technical-documents/c4/`. Sơ đồ đầy đủ ở `technical-documents/c4/` giữ nguyên và vẫn là sơ đồ nộp. Các view chưa thay thế nó, vì ARCH-D01 yêu cầu đúng một backend container diagram, còn [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]] trả lời với ví dụ ở mức Component. Người dùng bỏ câu hỏi giảng viên về việc này (PQ-67, 2026-12-02), nên giữ sơ đồ đầy đủ làm bản nộp.

| Sơ đồ | Chủ đề | Nội dung chính | Element / quan hệ |
|---|---|---|---|
| [[technical-documents/c4/02-container-view-0-overview.excalidraw\|View 0]] ([SVG](../../../../../technical-documents/c4/02-container-view-0-overview.excalidraw.svg)) | Tổng quan | 7 service, hạ tầng, đối tác và hệ thống ngoài; không vẽ kho dữ liệu | 18 / 33 |
| [[technical-documents/c4/02-container-view-1-identity.excalidraw\|View 1]] ([SVG](../../../../../technical-documents/c4/02-container-view-1-identity.excalidraw.svg)) | Truy cập và danh tính | Account và 5 kho, Google, Email, R2 | 15 / 17 |
| [[technical-documents/c4/02-container-view-2-catalogue-search.excalidraw\|View 2]] ([SVG](../../../../../technical-documents/c4/02-container-view-2-catalogue-search.excalidraw.svg)) | Phòng và tìm kiếm | Catalogue, Search và 8 kho, Cloudflare R2, Customer Portal | 17 / 19 |
| [[technical-documents/c4/02-container-view-3-booking-pms.excalidraw\|View 3]] ([SVG](../../../../../technical-documents/c4/02-container-view-3-booking-pms.excalidraw.svg)) | Booking, thanh toán và PMS | Booking, PMS Integration và 5 kho, PayPal, Shared PMS | 15 / 19 |
| [[technical-documents/c4/02-container-view-4-rating-notification.excalidraw\|View 4]] ([SVG](../../../../../technical-documents/c4/02-container-view-4-rating-notification.excalidraw.svg)) | Đánh giá và thông báo | Rating, Event Notification và 2 kho, Customer Portal | 10 / 11 |

Quy ước giữ giữa các view:

- Tên container, mô tả và nhãn quan hệ lấy từ spec ở [[technical-documents/c4/02-container-provider-portal#3. Đặc tả sơ đồ|đặc tả §3]]. Năm view gộp lại đủ mọi element và 54 quan hệ. Mô tả dài được ngắt dòng cho vừa chỗ ở view 0 và ở nhãn `Indexes and queries`.
- Mỗi service nghiệp vụ và mỗi kho chỉ nằm trong một view chi tiết. Web App, API Gateway, Discovery Service, Kafka và các hệ thống ngoài lặp lại ở view cần đến.
- Mọi view có đủ `Registers / sends heartbeat` và `Resolves service instances` (L2).
- Nhãn mũi tên gồm mô tả, dòng dưới là `[công nghệ]`. Mũi tên chỉ đi ngang, dọc; nét đứt là trao đổi qua Kafka.

Chia theo nhóm nghiệp vụ để mỗi luồng đọc trọn trong một hình (M1-P02). Không chia theo loại kết nối (REST, Kafka, database), vì view nào cũng phải lặp lại cả bảy service. View 0 vẽ khổ dọc để dễ đọc khi in (người dùng yêu cầu 2026-11-30): bảy service xếp thành một cột, API Gateway là thanh dọc bên trái, Kafka Broker là thanh dọc bên phải, Discovery Service nằm dưới. Vị trí vì vậy khác D08 và ba view còn lại. View 1, 2 và 4 dùng chung một bố cục (người dùng duyệt 2026-11-30): service ở giữa, ngang hàng với Discovery Service; PostgreSQL bên trái, Redis và Elasticsearch bên phải; Kafka Broker ở dưới. Rating và Event Notification tách thành view 4 vì giữ chung với Catalogue và Search thì hình quá rộng. View 3 theo cùng cách đặt kho, riêng Discovery Service nằm giữa Booking và PMS Integration, PayPal Sandbox và Shared PMS ở cột bên phải (người dùng duyệt 2026-11-30). View 0 còn nhiều đường cắt nhau, view 2, 3 và 4 mỗi view một chỗ, do mỗi service đều nối tới cả Discovery và Kafka.

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/02-container-provider-portal|Đặc tả C4 Container backend]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]] · [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 — kết nối PMS và hạ tầng Máy 4]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 — Bonus Features]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 — Deployment Research]]
