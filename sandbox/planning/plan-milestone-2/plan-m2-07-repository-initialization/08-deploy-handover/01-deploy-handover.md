---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, deploy]
aliases: [Deploy Handover]
created: 2026-12-12
updated: 2026-12-12
---
# 🚀 Chuyển sang task deploy (§10)

> [!abstract] Tóm tắt
> Danh sách việc deploy kèm phần đã có sẵn từ plan này; deploy vẫn theo AGENTS §3f và PLAN-M2-01.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/08-deploy-handover/00-index|Task 6 Deploy]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 10. Chuyển sang task deploy (chưa làm)

Người dùng tách ra task khác, soạn sau khi chốt deployment strategy (2026-12-12). Plan này chỉ ghi lại phần đã chuẩn bị sẵn để task đó dùng tiếp, không quyết định thay:

| Việc | Đã có sẵn từ plan này | Căn cứ hiện có |
|---|---|---|
| Push image GHCR, tag theo môi trường | Dockerfile multi-stage, layered jar | Git Flow §2 Environments & Promotion |
| Compose theo máy, môi trường `dev` / `prod` | Compose local, tên biến; profile Spring `dev`, `prod` đã có file, chỉ cần đặt `SPRING_PROFILES_ACTIVE` và truyền biến (§6.8) | PQ-704, PLAN-M2-01, D15 |
| TLS, Kafka `SASL_SSL`, Eureka 2 peer có TLS | Biến cấu hình tách khỏi code; `application-prod.yaml` đã bật Kafka `SASL_SSL` (cơ chế SCRAM-SHA-512 chờ CP), `dev` chưa cấu hình (§6.8) | D15 V5, D07 |
| Runtime config frontend | `VITE_API_BASE_URL` một chỗ | §6.3 |
| Edge Proxy, domain | - | D15 V7, S3-18 |
| Eureka riêng mỗi team trên Máy 4 (PQ-803): sửa D15 V5, V7, V9, D07 (tiền tố `pp-`/`cp-`, user theo team), SDD, Rationale 11 và AGENTS; repo hạ tầng chung Máy 4 còn Kafka và Edge Proxy | `pps-discovery-service` riêng | PQ-803; CP cập nhật K76 phía họ |
| Workflow build-push-deploy | CI trên PR | S3-17 |

Deploy vẫn theo AGENTS §3f (tuyến tính theo PLAN-M2-01); task mới phải đối chiếu với PLAN-M2-01, không mở plan deploy thứ hai.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]]
