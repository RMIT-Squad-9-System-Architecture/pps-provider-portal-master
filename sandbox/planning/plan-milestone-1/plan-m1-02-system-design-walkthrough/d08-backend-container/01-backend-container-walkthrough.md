---
id: PLAN-M1-02
design: D08
tags: [planning, milestone-1, design-walkthrough, c4, backend, pps]
aliases: [D08 Backend Container Walkthrough]
---
# 🧩 D08 — Backend Container Walkthrough

> [!abstract] Tóm tắt
> D08 hợp nhất topology của D03 với bố trí kho của D05 và các đường tích hợp Kafka của D06 thành một sơ đồ C4 Container backend. Đặc tả, sơ đồ Excalidraw và bảng truy vết nằm tại [[technical-documents/c4/02-container-provider-portal|Provider Portal — Backend Container]]. D07 tiếp tục xử lý chính sách bảo mật và khả năng phục hồi.

**Điều hướng:** [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index|🏠 D08]] · ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]

## 1. Căn cứ và phạm vi

| Nguồn | D08 sử dụng | Trạng thái |
|---|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03 — Service Decomposition]] | Bảy service nghiệp vụ, đường REST từ Web App và CP qua một API Gateway, đăng ký và heartbeat vào Discovery Service x 2. Gateway tra registry để định tuyến. Account, Booking và Search có hai instance mỗi service theo topology D03. | D03 v0.4 chờ review S1-06. Hai hình làm việc ở D03 được hợp nhất vào một sơ đồ backend theo ARCH-D01. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05 — Data Storage Strategy]] | 15 PostgreSQL theo service và shard, 4 Redis, một Elasticsearch nối Search cho FTS 🎁. Mỗi đường dữ liệu thể hiện quyền sở hữu; relay, indexer, applier và bộ phân tích từ khóa thuộc cấp Component. | Bố trí kho đã chốt tại PQ-44/PQ-119. Giao thức ghi, cache và phục hồi chờ PQ-48/PQ-52. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough\|D06 — Messaging & Integration]] | Một broker dùng chung CP. Kafka nối các service PP với nhau, đồng thời mang luồng liên team với CP và luồng PMS qua PMS Integration. PP publish phòng lên PMS theo Forum D02. | Plan D06 đã duyệt. Giao thức nội bộ chờ PQ-52; thay đổi liên team chờ PQ-53, PQ-55 và PMS contract. |

[[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/00-index|D07]] sẽ bổ sung quyết định về kiểm tra và thu hồi JWE, ACL đọc Redis của Gateway, cấu hình credential, rate limit, quota, circuit breaker và xử lý lỗi. Sơ đồ D08 giữ API Gateway và Discovery có credential ở cấp Container. Trạng thái các câu hỏi theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]].

## 2. Bàn giao thiết kế tiếp theo

| Design | Đầu vào từ D08 |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index\|D10 — Reservation & Payment]] | Mở Booking Service thành Component diagram với ba hướng truy vết: Catalogue/PMS Integration nội bộ, CP qua Kafka và PayPal cho escrow 🎁. Kiểm L1 tại cấp Component. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index\|D11 — PMS Integration]] | Mở PMS Integration Service thành Component diagram. Truy vết luồng phòng từ Catalogue đến Shared PMS, chuyển yêu cầu đặt phòng đến Booking và thu phí gói qua PayPal. Kiểm L1 tại cấp Component. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index\|D14 — Feature Flow Traces]] | Dùng các quan hệ trong sơ đồ để truy vết đăng ký, đăng nhập, tạo phòng và publish lên PMS, booking và escrow 🎁, thống kê rating và thông báo sự kiện 🎁. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index\|D15 — Deployment View]] | Ánh xạ container và số instance vào máy theo PLAN-M2-01. D05/PQ-119 đặt PostgreSQL, Redis và Elasticsearch của PP tại Máy 6. Phương án triển khai Search x 2 còn chờ PQ-117. |

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/02-container-provider-portal|Đặc tả C4 Container backend]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 — kết nối PMS và hạ tầng Máy 4]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01 — Bonus Features]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 — Deployment Research]]
