---
tags: [design-rationale, architecture, c4, microservices, milestone-1, pps]
aliases: [System Context and Service Decomposition Rationale, Rationale D02 D03]
status: proposed
created: 2026-11-24
---
# 🧱 System Context và Service Decomposition - Design Rationale

> [!abstract] Tóm tắt
> Ghi lại các quyết định **đề xuất** của walkthrough D02 (System Context) và D03 (Service Decomposition) ngày 2026-11-24: ranh giới hệ thống và 6 hệ thống ngoài/đối tác; backend gồm 7 microservice nghiệp vụ + API Gateway, Discovery Service, Kafka, 2 Redis; escrow nằm trong Booking Service để đáp ứng ARCH-D02. Trạng thái: **đề xuất - chưa được team PP duyệt**; ba điểm phụ thuộc CP hoặc squad đối tác.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · [[technical-documents/c4/01-context-provider-portal|C4 L1 Context]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Walkthrough]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định đề xuất]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Tác động tới quality attributes]] |
| 5 | [[#5. Trạng thái và việc còn mở]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | ARCH-D01, ARCH-D02, BE-U01 → BE-U09, INT-U01 → U03, PP SRS §1, §3; ma trận ngược D01 §6; lỗ hổng G02 → G05, A11 |
| Requirement từ forum | Forum D02 §1b: cả 4 team nối PMS, PP publish phòng, CP lấy phòng squad kia từ PMS |
| Đối chiếu | Repo CP (`cps-customer-portal-master`: K06, K15, K17, K32, K36, K37) và repo API contract v0.2.0 (`02-kafka-topics.md`, `00-conventions.md` §8, `pp-provided/*`) |
| Chi tiết | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough\|D02 Walkthrough]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|D03 Walkthrough]] |

## 2. Quyết định đề xuất

| # | Quyết định | Lý do | Requirement |
|---|---|---|---|
| SD1 | Context: 1 person Accommodation Provider (lễ tân dùng chung), Guest chỉ nối CP | A13 đã chốt; trace booking end-to-end | PP SRS 2.1, 2.6, M1-P02 |
| SD2 | Hệ thống ngoài: Customer Portal, Shared PMS, Partner Squad, Google Identity, Email Service (SMTP), PayPal Sandbox | Đóng G02; PayPal khớp CP K15 và đề nghị R-03 dùng chung tài khoản platform | PP-REG-S03, PP-REG-U01, PP-LOGIN-U01, PP-MONEY-U01, PP-PMS-S01 |
| SD3 | CP nối PMS trực tiếp; PMS chuyển booking của squad đối tác về PP sở hữu phòng | Forum D02 (requirement); K37 của CP | BE-U09, PP-PMS-S02 |
| SD4 | 7 microservice: Account, Catalogue, Search, Booking, Rating, Event Notification, PMS Integration; mỗi service một PostgreSQL riêng | Một ràng buộc nghiệp vụ = một service, một transaction; mỗi topic `rs.*` có một owner | BE-U01, BE-U03 |
| SD5 | Gộp IAM + Profile thành Account Service; shard theo `countryOfResidence` | Chuyển shard khi đổi hồ sơ là transaction cục bộ (đóng G03) | PP-PROFILE-U02, PP-REG-U03 |
| SD6 | Escrow (release, payout, refund) trong Booking; phí gói PMS trong PMS Integration; không có Payment Service riêng | Booking thỏa ARCH-D02 (nội bộ + CP + PayPal); đóng G05 | ARCH-D02, PP-MONEY-U01, PP-PMS-S01 |
| SD7 | Booking giữ tồn kho đang giữ/đã xác nhận; Catalogue giữ tổng số lượng | Giữ phòng không cần saga | PP-BOOK-S02, PP-ROOM-S04 |
| SD8 | Event Notification hỏi Search top 2 qua Kafka nội bộ | Search đã có rating snapshot và giá trong cùng shard (đóng G04) | PP-EVENT-S02, U01 |
| SD9 | Instance tối thiểu: Account x 2, Booking x 2, Search x 2, còn lại x 1 | PP-LOGIN-U06 cần đích khỏe; PP-BOOK-U01; contract §8.4 (≥ 2 instance cho bên phản hồi request topic) | PP-BOOK-U01, BE-U08 |
| SD10 | Giao tiếp: REST qua Gateway (FE, PP-API-01, PP-API-09); Kafka `rs.*` với CP; Kafka `pp.*` giữa service (tên theo event) | Đúng contract và BE-U02 | BE-U02, BE-U05, INT-U01 |

## 3. Lựa chọn thay thế đã cân nhắc

| Lựa chọn | Vì sao không chọn |
|---|---|
| IAM và Provider Profile là hai service | Đổi quốc gia cư trú thành saga hai DB; login có thể tìm sai shard trong lúc chuyển |
| Payment Service riêng cho mọi lời gọi PayPal | Booking và PMS Integration không còn gọi hệ thống ngoài → khó đáp ứng ARCH-D02; escrow thành saga 3 bước |
| Catalogue giữ tồn kho | Mỗi booking là saga hai service; failover booking phụ thuộc thêm Catalogue |
| Gộp Event, Rating vào Search | Trộn lịch hẹn giờ và request/response với CP vào read model; Search khó scale riêng |
| Stripe test mode | Cần Stripe Connect cho từng provider và từng khách nhận tiền; CP đã chọn PayPal |
| Vẽ Kafka/Gateway ở Context | Sai level C4 (Context không có container) |

## 4. Tác động tới quality attributes

| Thuộc tính | Ưu điểm | Hạn chế |
|---|---|---|
| Maintainability | Mỗi bounded context một service, một owner; topic `rs.*` có một service sở hữu | 7 service + hạ tầng: nhiều repo/pipeline cho 3 người |
| Extensibility | Thêm consumer cho event `pp.*` không sửa producer | Đổi payload event phải deploy nhiều service |
| Resilience | Booking và Search 2 instance cùng consumer group; Account 2 instance cho circuit breaker; outbox cho outcome | Bản sao đọc nhất quán sau một khoảng trễ (eventual consistency) |
| Scalability | Search scale độc lập với Booking; shard theo country | Hot shard nếu một nước chiếm đa số |
| Security | Credential PayPal chỉ ở 2 service; Gateway kiểm JWE + revocation | Gateway đọc Redis của Account (ngoại lệ có chủ đích, chốt ở D07) |
| Performance | Search không gọi CP khi trả kết quả (rating snapshot) | Quote/booking qua Kafka chậm hơn REST |

## 5. Trạng thái và việc còn mở

| Hạng mục | Trạng thái |
|---|---|
| Phê duyệt | **Chưa duyệt**: chờ team PP review (S1-06, issue #10); người dùng chưa xác nhận |
| Phụ thuộc CP | PayPal + tài khoản platform dùng chung (S1-14) |
| Phụ thuộc squad đối tác | PMS lưu bản sao + chuyển booking (Q3, PMS contract S1-16, S2-11) |
| Contract cần sửa | `pp-provided/04-cross-ecosystem-pms.md` ghi "CP never connects to the PMS" - lệch Forum D02 |
| Design bị ảnh hưởng | D01 (cột service), D04 → D08, D10, D11 (đổi trọng tâm D11 sang PMS Integration nếu team đồng ý) |

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/01-context-provider-portal|C4 L1 - System Context]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/01-system-context-walkthrough|D02 Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Walkthrough]]
- [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/02-ultimo-target-tier-handoff|HO-M1-02 Handoff]]
