---
id: PLAN-M1-02
design: D03
tags: [moc, planning, milestone-1, design-walkthrough, microservices, pps]
aliases: [PLAN-M1-02 D03, Service Decomposition]
---
# D03 - Service Decomposition - Mục lục

> [!abstract] Phạm vi
> Chia bounded context thành microservice, xác định quyền sở hữu dữ liệu và kiểu giao tiếp sync (gateway) / async (Kafka) giữa các service.
>
> **Requirement:** BE-U01, BE-U02, BE-U03 · **Đầu ra cuối:** `design-rationales/architecture-design-rationales/`, `technical-documents/sdd/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough\|Service Decomposition Walkthrough]] | 7 service, quyền sở hữu dữ liệu, đường ranh R1 → R8 (G03, G04, G05, A11), sync/async, topic `pp.*`, luồng chính |
| 02 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/02-service-decomposition-sync-view.excalidraw\|Sync View (1/2)]] | Sơ đồ Excalidraw view đồng bộ: API Gateway (trên), Discovery Service (dưới), định tuyến REST, đăng ký service, gọi Google/Email/PayPal |
| 03 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/03-service-decomposition-async-data-view.excalidraw\|Async + Data View (2/2)]] | Sơ đồ Excalidraw view bất đồng bộ + dữ liệu: Kafka là trục giữa, mỗi service một database, CP và Shared PMS nối Kafka |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|System Context and Service Decomposition Rationale]]
- [[c4-rules/00-index|C4 Rules]]
