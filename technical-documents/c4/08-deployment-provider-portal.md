---
id: D15
tags: [c4, deployment, devops, architecture, milestone-2, pps]
aliases: [Provider Portal Deployment Diagram, D15 C4 Deployment, C4 Deployment Provider Portal]
status: Draft
created: 2026-11-26
design: D15
---
# 🚀 C4 Deployment - Provider Portal

> [!abstract] Tóm tắt
> Sơ đồ deploy chính thức của Provider Portal cho Milestone 2 (D15, Draft v1, 2026-11-26), vẽ bằng Excalidraw. Sơ đồ đặt 10 instance service lên Máy 1 và Máy 2, frontend lên Máy 3, 15 PostgreSQL + 4 Redis + Elasticsearch lên Máy 6, Kafka, Gateway, Discovery lên Máy 4 dùng chung và PMS lên Máy 5, trên ba tài khoản GCP. V1 → V3 và V5 đã chốt (Tran Dinh Hai; TLS trên Máy 4 dùng chung CP đồng ý 2026-11-28); V4: giám sát theo Rationale 09 GCP (Cloud Monitoring, Cloud Logging, Ops Agent); V6 → V12 team duyệt 2026-11-28 (PQ-63). Lý do ở [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11]].

**Điều hướng:** [[technical-documents/c4/00-index|🏠 C4 Architecture]] · ← Prev [[technical-documents/c4/06-component-booking-components|C4 L3 Booking Components]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|D15 Walkthrough]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sơ đồ]] |
| 2 | [[#2. Node và instance]] |
| 3 | [[#3. Quan hệ và traceability]] |
| 4 | [[#4. Spec]] |
| 5 | [[#5. Design discussion]] |
| 6 | [[#6. Checklist C4]] |

## 1. Sơ đồ

![[technical-documents/c4/08-deployment-provider-portal.excalidraw]]

[[technical-documents/c4/08-deployment-provider-portal.excalidraw|Mở bản Excalidraw chỉnh sửa được]] · [[technical-documents/c4/08-deployment-provider-portal.excalidraw.svg|Mở bản SVG]]

| Hạng mục | Nội dung |
|---|---|
| File | Excalidraw và SVG sinh bằng script từ spec ở §4; Obsidian xuất lại SVG khi lưu. Đổi sơ đồ thì sửa spec rồi sinh lại |
| Đánh số | `08`; `05` dành cho D11, `07` cho S2-08 |
| Màu chữ và tiêu đề | Theo D08: chữ `#111827` trên box container và hệ thống ngoài, chữ trắng trên Person; tiêu đề dạng `[<Level> Diagram] <tên>` |
| Cách vẽ | Theo D08 (Tran Nhat Minh): box là hình chữ nhật cộng chữ tự do (tên, `[Kind: tech]`, mô tả) nhóm cùng box, **không có chữ gắn vào box hay mũi tên**; nhãn mũi tên đặt cạnh đường kẻ; legend có hình mẫu. Nhờ vậy plugin không tự xuống dòng hay kéo giãn box khi mở |
| Node | Khung nét đứt là vùng GCP và từng tài khoản (project); khung nét liền là VM hoặc trình duyệt. Tên node ghi ở góc dưới trái |
| Instance | Mỗi instance service là một box trong máy chạy nó, ghi "Instance n of 2" hoặc "Only instance". Discovery có 2 peer cùng máy nên vẽ 2 box chồng lệch (MI-1) |
| Mũi tên cấp máy | Mũi tên nối vào **khung máy** áp dụng cho mọi container trên máy đó: Gateway → Máy 1, Máy 2 (định tuyến REST), Máy 1, 2 → khung Máy 4 (đăng ký Discovery, Kafka), Máy 1, 2 → Máy 6, Máy 1, 2, 6 → Cloud NAT. Đường đi của từng service tới đúng kho của nó đã vẽ ở [[technical-documents/c4/02-container-provider-portal\|D08]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/03-machine-6-data-view.excalidraw\|View 2]] |
| Giao cắt | **Không có đường nào cắt nhau.** Bố cục chọn cho việc đó: API Gateway nằm ngay trên khe giữa Máy 1 và Máy 2, nên ba đường xuống (Máy 1, Máy 2, Token Revocation Store) đều thẳng; Kafka sát Máy 5 và nằm dưới CP; Máy 6 xếp cột theo service, cột Account ở giữa để đón đường của Gateway |
| Sinh file | Script kiểm trước khi ghi: không có đường cắt nhau, nhãn không chạm box, đường kẻ hay viền khung, chữ không rộng hơn box, id text đúng 8 ký tự (AGENTS §3a.6). Bản 2026-11-26 thay bản đầu bị chữ dồn sai box và đường đan vào nhau |
| Không vẽ | Container của CP trên Máy 1 → 4, 6 của CP; đường ra internet của Máy 5 (chưa chốt, PQ-107, PQ-113); đường trình duyệt → R2 (ảnh public, xem §3); Ops Agent trên Máy 1, 2, 6 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/03-machine-6-data-view.excalidraw\|View 2]]) |

## 2. Node và instance

| Node | Loại máy | Instance PP | Ghi chú |
|---|---|---|---|
| Máy 1 `pp-be-1` | e2-standard-2 (2 vCPU, 8 GB) | Account 1/2, Booking 1/2, Search 1/2, Catalogue, Rating | Search hai máy chờ PQ-117 |
| Máy 2 `pp-be-2` | e2-standard-2 | Account 2/2, Booking 2/2, Search 2/2, Event Notification, PMS Integration | Mất Máy 1 thì luồng PMS vẫn chạy |
| Máy 3 `pp-fe` | e2-small (2 GB, shared-core) | Web Server x 1 (nginx) | Phục vụ bundle SPA, CSP, `config.json` lúc chạy (D09 F10) |
| Máy 4 `squad-infra` (tài khoản C) | e2-standard-2 | Edge Proxy x 1, API Gateway x 1, Discovery Service x 2, Kafka Broker x 1 | Gateway CP cũng ở đây (CP K76); phần chung ở repo chung của squad (K80) |
| Máy 5 `shared-pms` (tài khoản C) | e2-medium | Không có container PP | Shared PMS, Squad 9 host theo đề xuất (PQ-113) |
| Máy 6 `pp-data` | e2-standard-2 | 15 PostgreSQL, 4 Redis, 1 Elasticsearch | Không standby; port theo D05 §2 |
| Trình duyệt | Máy của provider | Provider Web App (SPA chạy trong trình duyệt) | Token trong bộ nhớ, refresh cookie (D07 E2) |
| Cloud NAT (tài khoản B) | Hạ tầng GCP | - | Đường ra internet của Máy 1, 2, 6 (PQ-107) |

Bên ngoài GCP: GitHub Container Registry, Google Identity, Email Service (SMTP 587), PayPal Sandbox, Cloudflare R2 (hai bucket ảnh public-read và `pp-db-backups` private). Trong GCP nhưng ngoài VM: Cloud Monitoring và Cloud Logging (V4).

## 3. Quan hệ và traceability

| Quan hệ | Kênh | Requirement | Nguồn |
|---|---|---|---|
| Provider → Web App → Máy 3 (tải bundle) | HTTPS 443 | DEP-U03, FE-U01 | D09 §11 |
| Web App → Cloudflare R2 (ảnh public) | HTTPS 443 | PP-ROOM-S05 | D08; không vẽ trên sơ đồ để giữ không có đường cắt nhau; CSP của Web Server cho phép domain ảnh |
| Web App → Edge Proxy → API Gateway | HTTPS 443, hostname `api-pp` | BE-U05, DEP-U03, DEP-U04 | D07 E2, PQ-118 (a), V7 |
| Customer Portal → Edge Proxy (PP-API-01, PP-API-09) | HTTPS 443 + partner key | INT-M03 | Contract, D07 E12 |
| Gateway → Máy 1, Máy 2 | HTTPS qua peering B-C | BE-U05, BE-U07, BE-U08 | D07 §4, §7 |
| Gateway → Discovery; Máy 1, 2 → Discovery | HTTPS 8761, credential theo service | BE-U06 (L2) | D07 E9 |
| Máy 1, 2, CP, PMS → Kafka | `SASL_SSL` 9093 | BE-U02, BE-U09, INT-U01, INT-U02 | D06 §8, CP K62, V5 (CP đồng ý 2026-11-28, K78) |
| Gateway → Token Revocation Store | Redis TLS 6381, user chỉ đọc | PP-LOGIN-M03 | D03 R7, D07 E1 |
| Máy 1, 2 → Máy 6 | JDBC 5411 → 5425, Redis 6381 → 6384, HTTPS 9200; TLS | BE-U03, DEP-U02 | D05 §2, V5 |
| Máy 1, 2, 6 → Cloud NAT → bên ngoài | HTTPS, SMTP 587, S3 API, API Google | PP-LOGIN-U01, PP-REG-S03, PP-MONEY-U01 🎁, PP-ROOM-S05 | PLAN-M2-01 §3, V8 |
| Máy 6 → R2 `pp-db-backups` | S3 API qua HTTPS | DEP-U02 (bền dữ liệu) | D05 §9.2, V1 |
| Mọi VM → GitHub Container Registry | HTTPS, token chỉ đọc | DEP-M02 | V10, PQ-108 |
| Ops Agent trên Máy 1, 2, 6 → Cloud Monitoring, Cloud Logging | API của Google qua HTTPS | Quan sát (D02 §5.4), ngưỡng D05 §9.5 | V4 ([[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09 GCP Observability]]) |

Mọi service, DB, cache, frontend đều chạy trong container Docker (DEP-M02). Mỗi team có Máy 1, 2, 3 riêng và dùng chung Máy 4, 5 (DEP-U01 → DEP-U05). Máy 6 là máy thứ sáu được DEP-U02 cho phép (PQ-103 chờ thầy xác nhận).

## 4. Spec

Sinh cùng sơ đồ; `parent` là node chứa element. Với mũi tên cấp máy, `to` ghi container đích thật (ví dụ `discovery_service`), còn trên hình mũi tên dừng ở khung máy.

```json
{"title": "[Deployment Diagram] Provider Portal",
 "elements": [
  {"id": "browser_node", "kind": "deployment_node", "name": "Provider's computer", "desc": "Web browser"},
  {"id": "gcp", "kind": "deployment_node", "name": "Google Cloud asia-southeast1", "desc": "Phương án A, 10 VM"},
  {"id": "project_a", "kind": "deployment_node", "name": "Project A (CP)", "desc": "8 vCPU, 10.10.0.0/24"},
  {"id": "project_b", "kind": "deployment_node", "name": "Project B (PP)", "desc": "8 vCPU, 10.20.0.0/24"},
  {"id": "project_c", "kind": "deployment_node", "name": "Project C (shared)", "desc": "4 of 8 vCPU used, 10.30.0.0/24"},
  {"id": "machine_1", "kind": "deployment_node", "name": "Machine 1 pp-be-1", "desc": "e2-standard-2"},
  {"id": "machine_2", "kind": "deployment_node", "name": "Machine 2 pp-be-2", "desc": "e2-standard-2"},
  {"id": "machine_3", "kind": "deployment_node", "name": "Machine 3 pp-fe", "desc": "e2-small"},
  {"id": "machine_4", "kind": "deployment_node", "name": "Machine 4 squad-infra", "desc": "e2-standard-2"},
  {"id": "machine_5", "kind": "deployment_node", "name": "Machine 5 shared-pms", "desc": "e2-medium"},
  {"id": "machine_6", "kind": "deployment_node", "name": "Machine 6 pp-data", "desc": "e2-standard-2"},
  {"id": "accommodation_provider", "kind": "person", "name": "Accommodation Provider", "tech": "", "desc": "Provider and receptionist", "parent": null, "covers": ["PP-LOGIN-S01"]},
  {"id": "provider_web_app", "kind": "container", "name": "Provider Web App", "tech": "React SPA", "desc": "Runs in the browser", "parent": "browser_node", "covers": ["FE-U01", "DEP-U03"], "instances": "1 per browser"},
  {"id": "customer_portal", "kind": "system", "name": "Customer Portal", "tech": "RoomScanner partner", "desc": "Partner subsystem", "parent": "project_a", "covers": ["INT-U01", "INT-M03"], "external": true},
  {"id": "shared_pms", "kind": "system", "name": "Shared PMS", "tech": "Shared by both squads", "desc": "PMS of both squads", "parent": "machine_5", "covers": ["BE-U09", "DEP-U05"], "external": true},
  {"id": "kafka_broker", "kind": "container", "name": "Kafka Broker", "tech": "Kafka KRaft", "desc": "One broker shared with CP", "parent": "machine_4", "covers": ["BE-U02", "BE-U09", "INT-U01", "DEP-U04"], "instances": "1"},
  {"id": "edge_proxy", "kind": "container", "name": "Edge Proxy", "tech": "nginx", "desc": "Splits 443 by hostname; TLS end for api-pp", "parent": "machine_4", "covers": ["DEP-U04"], "instances": "1"},
  {"id": "api_gateway", "kind": "container", "name": "API Gateway", "tech": "Spring Cloud Gateway", "desc": "Rate limit, JWE check, breakers", "parent": "machine_4", "covers": ["BE-U04", "BE-U05", "BE-U07", "DEP-U04"], "instances": "1"},
  {"id": "discovery_service", "kind": "container", "name": "Discovery Service", "tech": "Eureka", "desc": "Two peers, one credential per service", "parent": "machine_4", "covers": ["BE-U06", "DEP-U04"], "instances": "2"},
  {"id": "pp_web_server", "kind": "container", "name": "Web Server", "tech": "nginx", "desc": "Serves SPA, CSP, runtime config", "parent": "machine_3", "covers": ["DEP-U03", "DEP-M02"], "instances": "1"},
  {"id": "account_service_1", "kind": "container", "name": "Account Service", "tech": "Spring Boot", "desc": "Instance 1 of 2", "parent": "machine_1", "covers": ["BE-U01", "DEP-U02", "PP-LOGIN-U06", "BE-U08"], "instances": "1 here"},
  {"id": "booking_service_1", "kind": "container", "name": "Booking Service", "tech": "Spring Boot", "desc": "Instance 1 of 2", "parent": "machine_1", "covers": ["BE-U01", "DEP-U02", "PP-BOOK-U01"], "instances": "1 here"},
  {"id": "search_service_1", "kind": "container", "name": "Search Service", "tech": "Spring Boot", "desc": "Instance 1 of 2 (PQ-117)", "parent": "machine_1", "covers": ["BE-U01", "DEP-U02", "PP-SEARCH-U01"], "instances": "1 here"},
  {"id": "catalogue_service_1", "kind": "container", "name": "Catalogue Service", "tech": "Spring Boot", "desc": "Only instance", "parent": "machine_1", "covers": ["BE-U01", "DEP-U02", "PP-ROOM-S02"], "instances": "1 here"},
  {"id": "rating_service_1", "kind": "container", "name": "Rating Service", "tech": "Spring Boot", "desc": "Only instance", "parent": "machine_1", "covers": ["BE-U01", "DEP-U02", "PP-RATING-U01"], "instances": "1 here"},
  {"id": "account_service_2", "kind": "container", "name": "Account Service", "tech": "Spring Boot", "desc": "Instance 2 of 2", "parent": "machine_2", "covers": ["BE-U01", "DEP-U02", "PP-LOGIN-U06", "BE-U08"], "instances": "1 here"},
  {"id": "booking_service_2", "kind": "container", "name": "Booking Service", "tech": "Spring Boot", "desc": "Instance 2 of 2", "parent": "machine_2", "covers": ["BE-U01", "DEP-U02", "PP-BOOK-U01"], "instances": "1 here"},
  {"id": "search_service_2", "kind": "container", "name": "Search Service", "tech": "Spring Boot", "desc": "Instance 2 of 2 (PQ-117)", "parent": "machine_2", "covers": ["BE-U01", "DEP-U02", "PP-SEARCH-U01"], "instances": "1 here"},
  {"id": "event_notification_service_2", "kind": "container", "name": "Event Notification Service", "tech": "Spring Boot", "desc": "Only instance", "parent": "machine_2", "covers": ["BE-U01", "DEP-U02", "PP-EVENT-U01"], "instances": "1 here"},
  {"id": "pms_integration_service_2", "kind": "container", "name": "PMS Integration Service", "tech": "Spring Boot", "desc": "Only instance", "parent": "machine_2", "covers": ["BE-U01", "DEP-U02", "BE-U09"], "instances": "1 here"},
  {"id": "cloud_nat", "kind": "infrastructure_node", "name": "Cloud NAT", "tech": "GCP Cloud NAT", "desc": "Egress only for project B", "parent": "project_b", "covers": ["DEP-U01"]},
  {"id": "catalogue_vn", "kind": "container", "name": "catalogue_vn", "tech": "PostgreSQL", "desc": "Catalogue data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "catalogue_th", "kind": "container", "name": "catalogue_th", "tech": "PostgreSQL", "desc": "Catalogue data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "catalogue_global", "kind": "container", "name": "catalogue_global", "tech": "PostgreSQL", "desc": "Catalogue data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "search_vn", "kind": "container", "name": "search_vn", "tech": "PostgreSQL", "desc": "Search data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "search_th", "kind": "container", "name": "search_th", "tech": "PostgreSQL", "desc": "Search data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "search_global", "kind": "container", "name": "search_global", "tech": "PostgreSQL", "desc": "Search data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "search_cache", "kind": "container", "name": "Search Cache", "tech": "Redis", "desc": "Search data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "elasticsearch", "kind": "container", "name": "Elasticsearch", "tech": "Elasticsearch", "desc": "Search data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "token_revocation_store", "kind": "container", "name": "Token Revocation Store", "tech": "Redis", "desc": "Account data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "account_vn", "kind": "container", "name": "account_vn", "tech": "PostgreSQL", "desc": "Account data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "account_th", "kind": "container", "name": "account_th", "tech": "PostgreSQL", "desc": "Account data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "account_global", "kind": "container", "name": "account_global", "tech": "PostgreSQL", "desc": "Account data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "account_routing_cache", "kind": "container", "name": "Account Routing Cache", "tech": "Redis", "desc": "Account data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "booking_vn", "kind": "container", "name": "booking_vn", "tech": "PostgreSQL", "desc": "Booking data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "booking_th", "kind": "container", "name": "booking_th", "tech": "PostgreSQL", "desc": "Booking data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "booking_global", "kind": "container", "name": "booking_global", "tech": "PostgreSQL", "desc": "Booking data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "booking_routing_cache", "kind": "container", "name": "Booking Routing Cache", "tech": "Redis", "desc": "Booking data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "rating", "kind": "container", "name": "rating", "tech": "PostgreSQL", "desc": "Rating, Event, PMS Integration data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "event_notification", "kind": "container", "name": "event_notification", "tech": "PostgreSQL", "desc": "Rating, Event, PMS Integration data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "pms_integration", "kind": "container", "name": "pms_integration", "tech": "PostgreSQL", "desc": "Rating, Event, PMS Integration data", "parent": "machine_6", "covers": ["BE-U03", "DEP-U02"], "instances": "1"},
  {"id": "github_registry", "kind": "system", "name": "GitHub Container Registry", "tech": "external", "desc": "Images and CI (PQ-108)", "parent": null, "covers": ["DEP-M02"], "external": true},
  {"id": "google_identity", "kind": "system", "name": "Google Identity", "tech": "external", "desc": "OIDC provider", "parent": null, "covers": ["PP-LOGIN-U01"], "external": true},
  {"id": "email_service", "kind": "system", "name": "Email Service", "tech": "external", "desc": "SMTP relay", "parent": null, "covers": ["PP-REG-S03"], "external": true},
  {"id": "payment_gateway", "kind": "system", "name": "PayPal Sandbox", "tech": "external", "desc": "Payment gateway", "parent": null, "covers": ["PP-MONEY-U01", "PP-PMS-S01"], "external": true},
  {"id": "object_storage", "kind": "system", "name": "Cloudflare R2", "tech": "external", "desc": "pp-room-images, pp-provider-logos (public); pp-db-backups (private)", "parent": null, "covers": ["PP-ROOM-S05"], "external": true},
  {"id": "gcp_observability", "kind": "system", "name": "Cloud Monitoring & Logging", "tech": "external", "desc": "Google Cloud, managed: metrics, dashboards, alerts; logs (Rationale 09)", "parent": null, "covers": [], "external": true}
 ],
 "rels": [
  {"id": "r_nat_github_registry", "from": "cloud_nat", "to": "github_registry", "label": "Pulls images", "tech": "HTTPS", "async": false, "covers": ["DEP-M02"]},
  {"id": "r_nat_google_identity", "from": "cloud_nat", "to": "google_identity", "label": "Account: OIDC", "tech": "HTTPS", "async": false, "covers": ["PP-LOGIN-U01"]},
  {"id": "r_nat_email_service", "from": "cloud_nat", "to": "email_service", "label": "Account: mail", "tech": "SMTP 587", "async": false, "covers": ["PP-REG-S03"]},
  {"id": "r_nat_payment_gateway", "from": "cloud_nat", "to": "payment_gateway", "label": "Booking, PMS Int.: payments", "tech": "HTTPS", "async": false, "covers": ["PP-MONEY-U01", "PP-PMS-S01"]},
  {"id": "r_nat_object_storage", "from": "cloud_nat", "to": "object_storage", "label": "Images; nightly backups", "tech": "S3 API", "async": false, "covers": ["PP-ROOM-S05"]},
  {"id": "r_nat_gcp_observability", "from": "cloud_nat", "to": "gcp_observability", "label": "Metrics, logs", "tech": "Ops Agent, HTTPS", "async": false, "covers": []},
  {"id": "r_person_app", "from": "accommodation_provider", "to": "provider_web_app", "label": "Uses", "tech": "HTTPS", "async": false, "covers": ["PP-LOGIN-S01"]},
  {"id": "r_app_web", "from": "provider_web_app", "to": "pp_web_server", "label": "Loads SPA bundle", "tech": "HTTPS 443", "async": false, "covers": ["DEP-U03"]},
  {"id": "r_app_edge", "from": "provider_web_app", "to": "edge_proxy", "label": "Calls API + JWE", "tech": "HTTPS 443", "async": false, "covers": ["BE-U05", "DEP-U03"]},
  {"id": "r_cp_edge", "from": "customer_portal", "to": "edge_proxy", "label": "Partner REST + key", "tech": "HTTPS 443", "async": false, "covers": ["INT-M03"]},
  {"id": "r_cp_kafka", "from": "customer_portal", "to": "kafka_broker", "label": "Exchanges rs.* topics", "tech": "SASL_SSL 9093", "async": true, "covers": ["INT-U01", "INT-U02"]},
  {"id": "r_pms_kafka", "from": "shared_pms", "to": "kafka_broker", "label": "Exchanges pms.* topics", "tech": "SASL_SSL 9093", "async": true, "covers": ["BE-U09"]},
  {"id": "r_edge_gateway", "from": "edge_proxy", "to": "api_gateway", "label": "Forwards api-pp", "tech": "HTTP, same host", "async": false, "covers": ["BE-U05"]},
  {"id": "r_gateway_discovery", "from": "api_gateway", "to": "discovery_service", "label": "Resolves service instances", "tech": "HTTPS 8761", "async": false, "covers": ["BE-U06"]},
  {"id": "r_gateway_m1", "from": "api_gateway", "to": "machine_1", "label": "Routes REST to instances", "tech": "HTTPS, peering B-C", "async": false, "covers": ["BE-U05", "BE-U08"]},
  {"id": "r_gateway_m2", "from": "api_gateway", "to": "machine_2", "label": "Routes REST to instances", "tech": "HTTPS, peering B-C", "async": false, "covers": ["BE-U05", "BE-U08"]},
  {"id": "r_gateway_revocation", "from": "api_gateway", "to": "token_revocation_store", "label": "Reads revoked:* only", "tech": "Redis TLS 6381, peering B-C", "async": false, "covers": ["PP-LOGIN-M03"]},
  {"id": "r_m1_discovery", "from": "machine_1", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTPS 8761", "async": false, "covers": ["BE-U06"]},
  {"id": "r_m1_kafka", "from": "machine_1", "to": "kafka_broker", "label": "Produces / consumes", "tech": "SASL_SSL 9093", "async": true, "covers": ["BE-U02", "INT-U01"]},
  {"id": "r_m2_discovery", "from": "machine_2", "to": "discovery_service", "label": "Registers / sends heartbeat", "tech": "HTTPS 8761", "async": false, "covers": ["BE-U06"]},
  {"id": "r_m2_kafka", "from": "machine_2", "to": "kafka_broker", "label": "Produces / consumes", "tech": "SASL_SSL 9093", "async": true, "covers": ["BE-U02", "INT-U01"]},
  {"id": "r_m1_m6", "from": "machine_1", "to": "machine_6", "label": "Uses own stores", "tech": "JDBC, RESP, HTTPS; TLS", "async": false, "covers": ["BE-U03"]},
  {"id": "r_m2_m6", "from": "machine_2", "to": "machine_6", "label": "Uses own stores", "tech": "JDBC, RESP, HTTPS; TLS", "async": false, "covers": ["BE-U03"]},
  {"id": "r_m1_nat", "from": "machine_1", "to": "cloud_nat", "label": "Outbound calls", "tech": "HTTPS, SMTP", "async": false, "covers": ["DEP-U01"]},
  {"id": "r_m2_nat", "from": "machine_2", "to": "cloud_nat", "label": "Outbound calls", "tech": "HTTPS, SMTP", "async": false, "covers": ["DEP-U01"]},
  {"id": "r_m6_nat", "from": "machine_6", "to": "cloud_nat", "label": "Nightly pg_dump, telemetry", "tech": "HTTPS", "async": false, "covers": ["DEP-U02"]}
 ]}
```

## 5. Design discussion

### 1. Cloud data migration

Everything that the Provider Portal runs moves to Google Cloud in asia-southeast1: the ten service instances, the web server, and all fifteen PostgreSQL databases, four Redis stores and the Elasticsearch node on Machine 6. The browser keeps only the access token in memory and the HttpOnly refresh cookie. Room images and logos stay in Cloudflare R2, and nightly `pg_dump` files go to a separate private R2 bucket, so a locked GCP account does not take the backups with it. Both countries' data sit in the same Singapore region, which is acceptable because the requirement only asks for accommodation in two countries (Forum D02), not for data residency. Egress to R2, PayPal and the Google Cloud Monitoring and Logging APIs goes through Cloud NAT and is small. Lock-in is limited to Compute Engine and Cloud NAT; the workload itself is plain Docker Compose.

### 2. Deployment strategy

There is one environment for the demo and one local Compose run on a single machine for development (GĐ2). Each machine has its own Compose file (`machine-1` to `machine-6`). On Machine 4 the shared part (Kafka, Discovery, Edge Proxy, ACLs and quotas) lives in one squad repository and changes only through a pull request reviewed by both teams; each team keeps its own Compose file for its gateway (CP K80). GitHub Actions builds `linux/amd64` images into GitHub Container Registry, and each VM pulls them with a read-only token (PQ-108). A release replaces one machine at a time: Machine 2 first, then Machine 1, so Account and Booking always keep one running instance. Rollback means starting the previous image tag. During an update both versions share one database and one set of topics, so Flyway migrations and Kafka envelopes must stay backward compatible for one version (add first, remove in the next release). Machines start in the order Machine 6, Machine 4, Machine 5, Machines 1 and 2, the Gateway, then Machine 3, and every service retries its connections because the order is not guaranteed. Kubernetes (k3s) is an optional later stage that keeps the same placement with node labels and taints (PLAN-M2-01 06).

### 3. Resilience

Kafka has one broker on Machine 4, shared with CP; producers write to an outbox first, and consumers are idempotent with retries and a dead-letter topic (D06). The Gateway keeps a circuit breaker per instance and sends a request again only when it surely did not arrive (D07 E7, E8). The Gateway limits the request rate in memory per IP, partner key and provider (D07 E6). Account, Booking and Search run on both backend machines, so losing Machine 1 leaves them working. Catalogue, Rating, Event Notification and PMS Integration have one instance each; the Gateway's per-instance circuit breaker returns a controlled `503` at once instead of waiting for a timeout, and tries again when the machine is back (drill T06). There is no database replica: Machine 6 is a single point of failure on purpose (Rationale 04), covered by Docker restart, volumes and the nightly backup outside Google Cloud (V1). If Machine 6 is lost, the Provider Portal stops and the data is kept in that backup; Milestone 2 has no procedure to rebuild the machine (V11). Machine 4 is the squad's single point of failure, as DEP-U04 requires.

### 4. Observability

Monitoring follows Rationale 09 (GCP Observability, proposed by Tran Nhat Minh on 2026-11-27 and chosen for D15 on 2026-11-28); the team removed Prometheus and Grafana from the design on 2026-11-28. Google Cloud Monitoring shows VM metrics and runs the alert policies, and Cloud Logging stores the logs. Ops Agent runs inside the operating system of Machines 1, 2 and 6: services send selected application metrics to it through OpenTelemetry on the host, and it collects structured Docker logs. Machine 3 uses the built-in VM metrics, and on the shared Machines 4 and 5, the owner of account C installs one Ops Agent per machine, with metrics in the account C project, view access for CP members and the container name on every log line (CP K79). Logs carry `X-Request-Id` and the Kafka `correlationId`, so a CP request can be followed through PP. Cloud Monitoring alerts on the CPU, memory and disk of Machine 6 at the thresholds of D05 §9.5. The memory and CPU of Ops Agent are not measured yet; they are measured in phases 2 and 3 before the thresholds are fixed. Another alert fires when the newest backup is older than 26 hours. The alerts watch the SLOs proposed in D02: 99% of searches answered within 2 s, every booking outcome delivered to CP within 30 s, and no lost `rs.booking.outcome` message (outbox age). Consumer lag, open breakers and failed PayPal calls also raise alerts.

### 5. Multi-tenancy

Not needed: every provider is an account of one platform, and data is separated by ownership checks and country shards, not by tenant.

### 6. Security service

Account Service is the only issuer of tokens, and the Gateway checks every JWE before routing (D07). Only the web server on Machine 3 (port 443, with port 80 redirecting) and the Edge Proxy on Machine 4 (port 443) accept traffic from the internet; their public certificates come from Let's Encrypt with the DNS-01 challenge. Machines 1, 2 and 6 have no public address, reach the internet only through Cloud NAT, and are administered over SSH through Identity-Aware Proxy, so no SSH port is open to the internet. Every connection between Provider Portal VMs uses TLS from one internal certificate authority; on the shared Machine 4, CP accepted Kafka SASL_SSL and TLS for the shared Discovery Service with PP's certificate authority on 2026-11-28 (CP K78). The Edge Proxy ends TLS for `api-pp` and passes `api-cp` through by SNI with the PROXY protocol, so the CP gateway keeps its own certificate (CP K77). Kafka uses one SASL/SCRAM user per service, Redis and Elasticsearch use ACL users, and each PostgreSQL database has its own user. Secrets live in `.env` files on the VMs, never in Git; only their names are in the DevOps registry. A bucket lock stops anyone, including a compromised machine, from deleting or overwriting a backup for eight days.

### 7. Instances and scaling

Account x 2, Booking x 2 and Search x 2 run one instance on each backend machine; Catalogue, Rating, Event Notification and PMS Integration run one instance each. Discovery Service has two peers on Machine 4, and the API Gateway, Edge Proxy, Kafka broker and web server have one instance each. Machine 6 runs one instance of each of the 15 PostgreSQL databases, the 4 Redis stores and the Elasticsearch node. Nothing autoscales: the free trial gives a fixed 8 vCPU per account. If Machine 6 runs out of CPU, Elasticsearch moves to a new VM in account C by changing its address (D05 §3.2), after asking the team.

## 6. Checklist C4

- [x] Vẽ bằng Excalidraw, đúng thư mục, đã cập nhật index
- [x] Mọi container có công nghệ, mọi mũi tên có nhãn và kênh
- [x] Mọi node, container, hệ thống ngoài có quan hệ (container trong máy nhận quan hệ cấp máy, xem §1)
- [x] Không có đường cắt nhau; nhãn không chạm box, đường kẻ hay viền khung (script kiểm)
- [x] L1: không áp dụng (không phải component diagram)
- [x] L2: Gateway → Discovery "Resolves service instances"; Máy 1, 2 → Discovery "Registers / sends heartbeat"
- [x] MI: Discovery x 2 vẽ 2 box chồng lệch; instance service đặt theo máy, số ghi trong box và §5.7
- [x] Id trùng D03, D05, D07, D08, D09 (`api_gateway`, `discovery_service`, `kafka_broker`, `token_revocation_store`, tên datasource)
- [ ] Đo RAM, CPU ở GĐ2 rồi thay số ước tính (PQ-62)
- [x] Review của team (PQ-63, 2026-11-28)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|D15 Walkthrough]]
- [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11]]
- [[technical-documents/c4/02-container-provider-portal|C4 L2 Backend Container]]
- [[technical-documents/c4/03-container-frontend|C4 L2 Frontend Container]]
- [[technical-documents/devops/00-index|DevOps registry]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
- [[c4-rules/00-index|C4 Rules]]
