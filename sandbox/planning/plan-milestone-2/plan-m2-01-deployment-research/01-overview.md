---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, devops, ultimo, pps]
aliases: [PLAN-M2-01 Overview, Deployment Research Plan]
status: In Progress
created: 2026-11-24
updated: 2026-11-28
---
# 🚢 PLAN-M2-01 - Nghiên cứu deploy RoomScanner

> [!abstract] Tóm tắt
> Plan nghiên cứu cách deploy RoomScanner cấp **Ultimo** cho Milestone 2: 10 VM cho squad (mỗi team 4 máy riêng, 2 máy chung), Docker Compose trước, k3s sau nếu còn thời gian. **Phương án A (thuần GCP, 3 tài khoản Free Trial) đã chốt 2026-11-25**; phương án B (AWS + 2 GCP) không chọn. Còn mở: chủ tài khoản, domain, phần dùng chung với CP và squad đối tác.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|🏠 PLAN-M2-01]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|Roadmap]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> Mục tiêu và trace requirement vẫn đúng; phần cloud, tài khoản và lịch bật/tắt theo GCP giữ làm lịch sử. Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Mục tiêu và căn cứ]] |
| 2 | [[#2. Phạm vi]] |
| 3 | [[#3. Trace requirement]] |
| 4 | [[#4. Trạng thái quyết định]] |
| 5 | [[#5. Đầu ra]] |
| 6 | [[#6. Phụ thuộc]] |

## 1. Mục tiêu và căn cứ

| Hạng mục | Nội dung |
|---|---|
| Mục tiêu | Có phương án hosting, phân bổ máy, mạng, chi phí và lộ trình đủ cụ thể để team deploy đạt dải **Excellent** của rubric Deployment (2 điểm, M2) và demo không lỗi bất ngờ (M2-P04) |
| Cấp độ | Ultimo: ≥ 5 máy/team theo DEP-U01 → U05; Kubernetes (DEP-U06) là điểm cộng (AGENTS §3b) |
| Hạn | Nộp M2 **18:00 13/01/2027**; lịch phỏng vấn chưa công bố |
| Tài liệu nguồn | "RoomScanner - Kế hoạch phân bổ và sử dụng VM (Ultimo)", `@Neko`, 23/11/2026; bản chốt 25/11/2026 thêm dòng "Quyết định: chọn phương án A" và bỏ phương án B. File gốc nằm ở **thư mục cha của repository** (không được Git theo dõi); nội dung đã đưa vào note 03 → 06, 08 của plan này. Sơ đồ nhúng của bản gốc không xuất được ra Markdown nên được vẽ lại bằng Mermaid |
| Forum | [[assignment-requirements/forum-qna/discussion-02/03-interpretation\|Forum D02]] §4: không tài trợ; laptop + ngrok (có thể không chạy trong mạng RMIT) hoặc cloud free-tier; Máy 4 chung Kafka + Gateway + Discovery là đủ, cần dành dung lượng cho Kafka; 5 máy là điều kiện HD |
| Clarifications | [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]] không đổi yêu cầu deploy |
| Task liên quan | S1-03 (phương án hosting), S1-04 (mock service), S1-05 (tìm hiểu Kubernetes) trong [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog\|PLAN-M1-01 Sprint 1 Backlog]] |

## 2. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Nền tảng (đã chốt A), tài khoản, cấu hình VM, chi phí | Viết code service |
| Đặt container PP lên Máy 1, 2, 3, 6; phần PP trên Máy 4, 5 | Chia service của CP lên máy của CP (CP tự quyết, PP chỉ ghi lại) |
| Mạng, firewall, domain, HTTPS, egress, secret | Thiết kế bên trong PMS (D18) |
| Docker Compose, registry image, k3s (điểm cộng) | Sơ đồ C4 Deployment chính thức (D15, Excalidraw theo AGENTS §3a) |
| Kịch bản kiểm thử failover và bằng chứng demo | Chốt shard vật lý, hot standby DB (đã chốt ở PLAN-M1-02 PQ-22, PQ-27, sửa ở PQ-44; DR-24 đã xử lý) |

## 3. Trace requirement

| ID | Yêu cầu (tóm tắt) | Đáp ứng trong plan |
|---|---|---|
| DEP-U01 | ≥ 5 máy riêng biệt mỗi team | Máy 1, 2, 3 riêng + Máy 4, 5 chung = 5; Máy 6 (DB) là phần thêm ([[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/01-option-a-gcp\|Option A]]) |
| DEP-U02 | Máy 1, 2: backend (DB/cache tùy chọn) | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity\|Placement §1]]; DB/cache tách sang Máy 6 |
| DEP-U03 | Máy 3: frontend tách khỏi backend | Máy 3 chạy nginx |
| DEP-U04 | Máy 4: Kafka + Gateway + Discovery, hai team dùng chung được | Máy 4; Forum D02 §4 xác nhận là đủ |
| DEP-U05 | Máy 5: PMS + DB/cache, **bắt buộc** dùng chung với squad đối tác | Máy 5; bên host và đường Kafka còn mở (PQ-113, PQ-114) |
| DEP-U06 | Điểm cộng Kubernetes | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus\|Kubernetes Bonus]] |
| DEP-M02 | Docker hóa mọi service, DB, cache, frontend (còn hiệu lực) | GĐ2, GĐ4 của [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap\|Roadmap]] |
| BE-U06, BE-U07, BE-U08, PP-LOGIN-U06 | Discovery có credential; hết instance trả lỗi có kiểm soát; circuit breaker login | Account x 2 trên hai máy; drill T01 → T03 |
| PP-BOOK-U01 | Booking dự phòng, chuyển tự động | Booking x 2 trên hai máy; drill T04 |
| BE-U03, PP-LOGIN-M04 | DB riêng mỗi service; Redis revocation riêng | Máy 6; DR-02 |
| BE-U09, INT-U01 → U03 | Kafka với PMS và partner | Máy 4, 5; PQ-114 |
| Rubric M2 Deployment | (1) Docker hóa hết (2) Kafka máy riêng (3) Gateway + Discovery tách FE/BE (4) BE ≥ 2 máy (5) Kubernetes cộng điểm | Cả 5 mục phủ; (5) theo điều kiện go/no-go |
| M2-D01, M2-P04 | Demo trong môi trường đã deploy, không lỗi bất ngờ | GĐ5, GĐ7; drill T01 → T12 |

## 4. Trạng thái quyết định

| # | Nội dung | Trạng thái | Nguồn |
|---|---|---|---|
| 1 | Nhắm Ultimo, 5 máy/team | ✅ Đã duyệt | Người dùng 2026-11-21 (AGENTS §3b) |
| 2 | Kafka 1 broker dùng chung CP trên Máy 4 | ✅ Đã chốt | Người dùng 2026-11-24 (D03 R13) |
| 3 | Kho ảnh ở Cloudflare R2, không nằm trên VM | ✅ Đã chốt | Người dùng 2026-11-24 (D03 R9) |
| 4 | **Phương án A**: 10 VM, 3 tài khoản GCP Free Trial, Singapore, loại máy từng VM; không nâng lên tài khoản trả phí | ✅ Đã chốt | Tài liệu nguồn, 25/11/2026 (PQ-104); [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Rationale]] |
| 5 | Máy 6 riêng cho DB/cache mỗi team | ✅ Đã chốt cùng #4 | Tài liệu nguồn; PQ-103 hỏi thầy, không chặn. ✅ **Mọi DB, Redis, Elasticsearch trên Máy 6** (PQ-119 (d), [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]] đã sửa) |
| 6 | VPC custom mode, peering hình sao A-C, B-C, dải IP 10.10 / 10.20 / 10.30, IP nội bộ | ✅ Đã chốt | Tài liệu nguồn, 25/11/2026 |
| 7 | Docker Compose trước; k3s chỉ khi Compose ổn, không kịp thì bỏ | ✅ Đã chốt | Tài liệu nguồn, 25/11/2026; điều kiện go/no-go chi tiết: PQ-109 |
| 8 | Login (Account) và Booking chạy trên cả Máy 1 và 2 | ✅ Đã chốt | Tài liệu nguồn, 25/11/2026 |
| 9 | Search cũng chạy trên cả Máy 1 và 2 | ✅ Đã chốt | Team PP 2026-11-28, V6 của D15 (DR-01, PQ-117) |
| 10 | Chủ tài khoản, domain, CP xác nhận, Gateway/Discovery trên Máy 4 | ❓ Chưa có | PQ-105 (B, C), PQ-111 (A + CP), PQ-106; Máy 4 chốt (PQ-110 ✅) |
| 11 | Bên host Máy 5, Kafka liên squad, cách lùi khi mất tài khoản | ❓ Chưa có | PQ-113, PQ-114, PQ-116 |

Tài liệu nguồn không ghi tên người duyệt; plan ghi nhận quyết định theo yêu cầu người dùng 2026-11-25. Phần CP đồng ý vẫn chờ PQ-111.

Câu hỏi mở nằm ở [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|📋 Pending Questions]]; note này không giữ bảng câu hỏi.

## 5. Đầu ra

| Đầu ra | Nơi lưu | Giai đoạn |
|---|---|---|
| Rationale hosting (phần hosting đã duyệt 2026-11-25) | [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Deployment Hosting Rationale]] | GĐ0 |
| Variable registry đầy đủ | [[technical-documents/devops/00-index\|technical-documents/devops/]] | Trước GĐ3 (AGENTS §4.4) |
| Sơ đồ C4 Deployment (Excalidraw) | `technical-documents/c4/` qua D15 | GĐ3 |
| File Compose, script cài đặt, seed data | Repository ứng dụng trong GitHub Organization (không để trong repo master) | GĐ2 → GĐ4 |
| Runbook deploy, rollback, dựng lại | `technical-documents/devops/` | GĐ4, GĐ5 |
| Bằng chứng drill T01 → T12 | `technical-documents/devops/` + GitHub issue | T01 → T11 ở GĐ5, T12 ở GĐ7 |
| Manifest k3s (nếu go) | Repository ứng dụng | GĐ6 |

## 6. Phụ thuộc

```mermaid
flowchart LR
    D05["D05 Data storage"] --> P["PLAN-M2-01"]
    D07["D07 Edge & security"] --> P
    D08["D08 BE container"] --> P
    D18["D18 PMS shared design"] --> P
    S5["S1-05 Findings K8s"] --> P
    P --> D15["D15 Deployment view"]
    P --> DV["technical-documents/devops"]
    style P fill:#1F618D,stroke:#154360,color:#ffffff
    style D15 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style DV fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

| Cần từ | Để làm | Nếu chưa có |
|---|---|---|
| D05 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|walkthrough]]; PQ-44 của PLAN-M1-02, **đã chốt 2026-11-25**: 15 PostgreSQL, không standby) | Bố trí Máy 6: 15 PostgreSQL + 4 Redis + 1 Elasticsearch | Đã chốt (PQ-119) |
| D07 | Nơi đặt kho đếm rate limit, TLS ở Gateway | Giả định Redis riêng cạnh Gateway |
| D18 (PQ-31, PQ-32 của PLAN-M1-02) | Bên host PMS, đường Kafka | PP đề xuất Squad 9 host, PMS nối broker của từng squad ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PMS]] PM1, PM4), chờ CP + Squad 10 |
| Service thật | GĐ4 | Dùng 2 mock service của S1-04 làm walking skeleton ở GĐ2, GĐ3 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Index]]
- [[assignment-requirements/vi/01-common-requirements-vi#6. Deployment|Common Requirements §6]]
- [[assignment-requirements/vi/05-milestone-2-overview-vi#6. Rubric chấm điểm|Rubric M2]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]]
- [[AGENTS|Project Rules and State]]
