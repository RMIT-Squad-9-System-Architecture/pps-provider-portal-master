---
id: PLAN-M1-02
tags: [moc, planning, milestone-1, design-walkthrough, pps]
aliases: [PLAN-M1-02, System Design Walkthrough Index]
---
# System Design Walkthrough - Mục lục

> [!abstract] Phạm vi
> Folder plan `PLAN-M1-02`: lộ trình walkthrough 18 hạng mục thiết kế (D01 → D18; D18 PMS bổ sung 2026-11-24, đang là placeholder) của Provider Portal ở cấp Ultimo. Mỗi hạng mục có một folder con để ghi thảo luận và quyết định trong lúc walkthrough; bản chính thức chuyển sang `technical-documents/` và `design-rationales/`. Task và phân công nằm ở [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/00-index|Milestone 1 Planning]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| #   | Note / Folder                                                                                                                                                           | Nội dung                                                                                                                                                                                    |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 01  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview\|Overview]]                                                                        | Mục tiêu, thứ tự walkthrough, bảng 17 design, độ phủ deliverable, quy trình, câu hỏi mở                                                                                                     |
| 02  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix\|Dependency Matrix]]                                                      | Mỗi design phụ thuộc gì (design trước, A/G từ D01, câu hỏi chờ, team ngoài), đổi thì xem lại gì, 9 chỗ cần sửa F01 → F09                                                                    |
| 03  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|📁 Pending Questions]]                                          | **Sổ câu hỏi chờ chốt** - nơi duy nhất chứa câu hỏi mở của PLAN-M1-02: mỗi nhóm (giảng viên, CP, PMS, nội bộ, D05, lỗ hổng trace) một note, lịch sử đã đóng, bảng tra mã gốc, phân tích D04 |
| D01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/00-index\|Requirement Baseline & Traceability]]                  | ID `PP-*` cần đáp ứng và ma trận trace                                                                                                                                                      |
| D02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d02-system-context/00-index\|System Context]]                                                  | Actor, ranh giới PP ↔ CP ↔ PMS ↔ hệ thống ngoài                                                                                                                                             |
| D03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/00-index\|Service Decomposition]]                                    | Bounded context, danh sách microservice, ownership dữ liệu                                                                                                                                  |
| D04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index\|Data Model per Service]]                                      | ERD theo boundary service, thống nhất ký hiệu với CP                                                                                                                                        |
| D05 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index\|Data Storage Strategy]]                                    | DB engine, sharding, FTS, Redis cache                                                                                                                                                       |
| D06 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/00-index\|Messaging & Integration]]                                  | Kafka topic, request/response, correlation, resend, CP và PMS                                                                                                                               |
| D07 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/00-index\|Edge, Security & Resilience]]                           | Gateway, discovery, rate limit, circuit breaker, JWE, failover                                                                                                                              |
| D08 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index\|Backend Container Diagram]]                                    | Đúng 1 BE container diagram                                                                                                                                                                 |
| D09 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index\|Frontend Architecture & Container]]                           | Headless, UI / hook / service / state, đúng 1 FE container diagram                                                                                                                          |
| D10 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index\|BE Component 1 - Reservation & Payment-Escrow]] | BE component diagram #1                                                                                                                                                                     |
| D11 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index\|BE Component 2 - PMS Integration]]          | BE component diagram #2                                                                                                                                                                     |
| D12 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/00-index\|FE Component 1 - Business]]                                | FE component diagram #1                                                                                                                                                                     |
| D13 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/00-index\|FE Component 2 - Headless]]                                | FE component diagram #2                                                                                                                                                                     |
| D14 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index\|Feature Flow Traces]]                                        | Luồng tính năng tiêu biểu trace qua sơ đồ                                                                                                                                                   |
| D15 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index\|Deployment View (M2 Prep)]]                                      | Máy 1 → 5, Docker, Kubernetes                                                                                                                                                               |
| D16 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d16-squad-design-data-model/00-index\|Squad System Design & Data Model]]                       | Bản gộp CP + PP                                                                                                                                                                             |
| D17 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/00-index\|Quality Attribute Justification]]                | 2 ưu + 2 nhược × 6 thuộc tính chất lượng                                                                                                                                                    |
| D18 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index\|PMS Shared Design]]                                            | **Placeholder**: PMS dùng chung hai squad, PP ↔ PMS, thanh toán booking qua PMS (D04 D3); đầu vào cho D06, D11, D14, D16                                                                    |
| 📁  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/00-index\|Terms]]                                                                        | Giải thích thuật ngữ dùng trong walkthrough (escrow vs direct payment, ...)                                                                                                                 |

```mermaid
flowchart LR
    O["01 Overview"] --> A["D01 → D02<br/>Yêu cầu & ranh giới"]
    A --> B["D03 → D07<br/>Service, dữ liệu, giao tiếp, edge"]
    B --> C["D08 → D13<br/>Container & component"]
    C --> D["D14 → D17<br/>Trace, deploy, squad, justification"]
    style O fill:#1F618D,stroke:#154360,color:#ffffff
    style D fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 📥 Đầu vào thiết kế từ task khác

| Task | Tài liệu | Dùng cho design |
|---|---|---|
| S1-02 Chọn quốc gia | [[design-rationales/geography-design-rationales/00-index\|Geography Design Rationales]] (đề xuất **Đông Nam Á, VN + TH**, chờ duyệt) | D04 (`Country`, `City`, `BranchAddress`) · D05 (shard `vn`, `th`, `country_shard_map`) · D11, D12 (`CountryAddressPolicy`) · D14 (luồng branch, đổi cư trú) · D16 (danh sách `cityCode`) |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/00-index|Geography Design Rationales]] - S1-02 quốc gia, city, shard
- [[sandbox/status-tracking|Sandbox Status Tracking]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/00-index|PLAN-M1-01 - Sprint 1 & 2 Task Breakdown]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 - API Contract PP Side]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/00-index|HO-M1-02 - Ultimo Target Tier]]
- [[c4-rules/00-index|C4 Rules]]
- [[technical-documents/00-index|Technical Documents]]
