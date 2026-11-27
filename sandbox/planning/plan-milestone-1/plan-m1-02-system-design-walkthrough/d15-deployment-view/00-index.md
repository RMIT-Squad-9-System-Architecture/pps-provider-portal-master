---
id: PLAN-M1-02
design: D15
tags: [moc, planning, milestone-1, design-walkthrough, deployment, pps]
aliases: [PLAN-M1-02 D15, Deployment View (M2 Prep)]
---
# D15 - Deployment View (M2 Prep) - Mục lục

> [!abstract] Phạm vi
> Map container lên Máy 1 → 5, Docker hóa và đánh giá Kubernetes; chuẩn bị cho Milestone 2, không chấm ở Milestone 1.
>
> **Requirement:** DEP-U01 → DEP-U06, Forum D02 §4 · **Đầu ra cuối:** `technical-documents/c4/`, `technical-documents/devops/`
>
> **Đầu vào:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]] (phương án A thuần GCP **đã chốt 2026-11-25**, phân bổ máy gồm Máy 6, mạng)

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D15.

| # | Note | Nội dung |
|---|---|---|

## 📥 Đầu vào đã chốt

| PQ | Nội dung | Trạng thái |
|---|---|---|
| PQ-22, PQ-27 (sửa ở PQ-44), PLAN-M2-01 PQ-119 | **15 PostgreSQL + 4 Redis + 1 Elasticsearch ở Máy 6**, không standby, backup ngoài Máy 6 ([[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3. Bố trí vật lý và dung lượng\|D05 §3]], việc của D15 ở D05 §12) | ✅ Chốt 2026-11-25 |
| PQ-51 | PostgreSQL encoding `UTF8`, chọn `lc_ctype` để `pg_trgm` sinh được trigram chữ Thái ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7. Tìm kiếm\|D05 §7.2]]) | ✅ Tên có chữ Thái chốt 2026-11-25 · 📝 `lc_ctype` chốt ở PQ-50, đo ở GĐ2 |
| PQ-31 | Squad 9 host Máy 5 ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM1]]) | 🟡 PP đề xuất, chờ CP + Squad 10 |
| PQ-62 | `cpus`, `cpu_shares`, healthcheck 30 s, cấu hình PostgreSQL ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU\|D05 §3.2]]); ngưỡng cảnh báo Máy 6 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9.5. Ngưỡng vận hành Máy 6\|§9.5]]) | 📝 Đề xuất, chờ PQ-62; số đo ở GĐ2 |
| Giám sát PP | Cloud Monitoring cho số liệu, dashboard và cảnh báo. Cloud Logging cho log có cấu trúc. Ops Agent trên VM thu thập theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]]. | ✅ Người dùng đã chọn công cụ. Phạm vi triển khai kiểm chứng theo GĐ2 → GĐ5. |
| D06 | retention/disk, test broker failover, snapshot generation và RPO ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#6. Phục hồi bản sao và thứ tự publish\|D06]]) | 📝 Đề xuất, xem PQ-52 |
| D07 | TLS nội bộ, domain cho cookie, PQ-118 theo (a), Eureka tắt self-preservation, bỏ Redis rate limit ở Máy 4 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#12. Tác động tới các design sau\|D07]]) | ✅ E1, E2 chốt 2026-11-25 · 📝 phần còn lại chờ PQ-61 |
| D09 | nginx x 1 ở Máy 3, file cấu hình URL lúc chạy, CSP ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#11. Tác động tới các design sau\|D09]]) | 📝 Đề xuất, chờ PQ-58 |

> [!note] Đã thống nhất 2026-11-25
> Nơi đặt DB (PLAN-M2-01 PQ-119) chốt phương án (d) - mọi DB ở Máy 6.

## Giám sát trên GCP

- Cài Ops Agent trên Máy 1, 2 và 6 của PP để thu thập tài nguyên VM, số liệu ứng dụng và log đã cấu hình. Máy 3 dùng số đo VM mặc định, bổ sung agent nếu cần thu log frontend. Máy 4 và 5 do chủ máy phối hợp cấu hình. Agent chạy trong hệ điều hành VM.
- Gửi metric ứng dụng qua OTLP ở mạng nội bộ của host. Dùng Cloud Monitoring API ở chế độ `googlecloudmonitoring` và cấu hình Cloud Logging nhận log container có `X-Request-Id` hoặc `correlationId` theo loại luồng. Tham chiếu [[technical-documents/devops/00-index#Cấu hình giám sát GCP|DevOps registry]].


## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|PLAN-M2-01 Service Placement & Capacity]]
