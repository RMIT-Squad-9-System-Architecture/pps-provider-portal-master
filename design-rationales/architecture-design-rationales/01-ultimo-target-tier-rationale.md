---
tags: [design-rationale, architecture, ultimo, milestone-1, milestone-2, pps]
aliases: [Ultimo Target Tier Rationale, Rationale cấp độ Ultimo]
status: approved
---
# 🎯 Cấp độ mục tiêu Ultimo — Design Rationale

> [!abstract] Tóm tắt
> Người dùng quyết định ngày 2026-11-21: mọi thiết kế và triển khai của Provider Portal **luôn nhắm cấp Ultimo**, để rơi vào dải Excellent của rubric (Functional, Architecture). Cái giá phải trả là khối lượng code và deploy ở Milestone 2 lớn hơn nhiều. Trạng thái: **đã duyệt (người dùng)**. Quy tắc áp dụng nằm ở AGENTS.md §3b.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · [[AGENTS|Project Rules §3b]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-offs và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái và việc còn mở]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Nguồn yêu cầu | CommonRequirements v1.0 §1, §5–§7; ProviderPortalSRS v1.0; rubric Milestone 1 và Milestone 2 |
| Cơ chế cấp độ | Mỗi tính năng và mỗi mảng kiến trúc có 3 cấp Simplex / Medium / Ultimo, chọn độc lập cho từng mảng. Cấp cao có lúc **cộng thêm**, có lúc **thay thế** cấp thấp (giải thích: [[assignment-requirements/vi/01-common-requirements-vi#0.1. 💡 Giải thích Simplex / Medium / Ultimo *(ghi chú của người dịch)*\|Common Requirements VI §0.1]]) |
| Liên hệ rubric M1 | Functional (3.5 điểm) và Architecture (4 điểm): đủ Simplex → Sufficient; Simplex + Medium → Good; cả 3 cấp → Excellent |
| Liên hệ rubric M2 | Architecture 7 điểm: Excellent đòi backend Ultimo (microservices + messaging); Backend 6 điểm: Excellent đòi chức năng mọi Level; Deployment 2 điểm: Excellent đòi Kafka máy riêng, backend ≥ 2 máy |
| Hiện trạng | API contract v0.2.0 đã thiết kế theo hướng Ultimo (Kafka request/response, booking redundancy, escrow, PMS) — xem [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale\|API Contract PP Side Rationale]] |

## 2. Quyết định

| # | Quyết định |
|---|---|
| U1 | Mặc định nhắm **Ultimo** cho backend, frontend, deployment, tích hợp, teamwork và mọi nhóm tính năng của PP |
| U2 | Nhóm tính năng không có cấp Ultimo (PP SRS 2.4 Phòng, 2.8 Giảm giá; 2.9 PMS không có Medium) → làm cấp cao nhất có |
| U3 | Vẫn đáp ứng mọi yêu cầu Simplex/Medium **không bị thay thế**; chỉ bỏ cách làm cũ khi bản gốc ghi rõ là thay thế, và demo bản thay thế |
| U4 | Hạ cấp bất kỳ mảng nào phải được người dùng duyệt và ghi rationale mới |

## 3. Lựa chọn thay thế đã cân nhắc

| Lựa chọn | Vì sao không chọn |
|---|---|
| Nhắm Medium cho mọi mảng | Trần điểm ở dải Good của Functional/Architecture (M1) và Architecture/Backend (M2) |
| Trộn: backend Ultimo, frontend/deploy Medium | Hợp lệ theo Common §5 và giảm tải, nhưng mất điểm Excellent ở UX/UI (headless) và Deployment; có thể quay lại phương án này qua U4 nếu M2 quá tải |
| Thiết kế Ultimo ở M1 nhưng code Medium ở M2 | M2 yêu cầu xây dựng "using the proposed architecture and data model from Milestone 1"; lệch thiết kế gây mất điểm Architecture M2 và khó giải trình khi phỏng vấn |

## 4. Trade-offs và rủi ro

| Rủi ro | Ảnh hưởng | Giảm thiểu |
|---|---|---|
| Khối lượng triển khai M2 lớn (microservices, Kafka, gateway, discovery, sharding, escrow, SSO) | Trễ hạn 13/1/2027; bug khi demo vi phạm M2-P04 | Ưu tiên luồng end-to-end chính trước; dùng framework có sẵn (vd Spring Cloud) cho gateway/discovery/circuit breaker |
| Hạ tầng ≥ 5 máy/team, dùng chung Máy 4–5 với CP và squad đối tác | Phụ thuộc team khác, khó dựng môi trường demo | Chốt phân bổ máy sớm với CP; ghi biến môi trường vào `technical-documents/devops/` |
| Mọi thành viên phải giải thích được kiến trúc phức tạp | Không trả lời được thì bị trừ điểm cá nhân (rubric Presentation) | Mỗi rationale/C4 note có phần giải thích; phân công người phụ trách từng service |
| Phụ thuộc CP cũng làm Ultimo ở phần tích hợp (Kafka, escrow, rating request) | PP-RATING-U01, PP-EVENT-U01 không demo được nếu CP không làm | Đã chốt trong API contract; theo dõi qua stand-up (TW-S04 blocks) |

## 5. Tác động tới quality attributes

| Thuộc tính | Tác động |
|---|---|
| Scalability | Tăng: scale từng microservice, sharding theo shard key, nhiều instance booking |
| Resilience | Tăng: circuit breaker, booking redundancy, resend Kafka; nhưng nhiều điểm lỗi phân tán hơn |
| Security | Tăng: JWE, refresh token, credential cho service discovery, rate limit; bề mặt tấn công lớn hơn |
| Performance | Cache Redis, truy vấn đúng shard; nhưng thêm độ trễ do hop qua gateway và Kafka |
| Maintainability | Ranh giới service rõ; nhưng cần nhiều repo/config, khó debug phân tán |
| Extensibility | Thêm service/consumer mới dễ (PMS, event); nhưng thay đổi contract cần phối hợp nhiều bên |

## 6. Trạng thái và việc còn mở

| Hạng mục | Trạng thái |
|---|---|
| Phê duyệt | Người dùng duyệt ngày 2026-11-21 |
| Thông báo cho cả team PP / squad | Chưa có bằng chứng — nên đưa vào stand-up kế tiếp |
| Kiểm tra lại thiết kế hiện có theo mức Ultimo | Chưa làm — xem [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/02-ultimo-target-tier-handoff\|handoff]] |

## 🔗 Liên kết kiến thức
- [[AGENTS|Project Rules — §3b]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|Provider Portal SRS (VI)]]
- [[assignment-requirements/vi/04-milestone-1-overview-vi|Milestone 1 Rubric (VI)]]
- [[assignment-requirements/vi/05-milestone-2-overview-vi|Milestone 2 Rubric (VI)]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
