---
id: D20
tags: [c4, component, architecture, backend, catalogue, pps]
aliases: [Catalogue Service Component Diagram, D20 C4 Component]
status: approved
created: 2026-12-01
---
# 🗂️ C4 L3 - Catalogue Service

> [!abstract] Tóm tắt
> Component diagram của **Catalogue Service**, vẽ ngày 2026-12-01 theo yêu cầu của Tran Nhat Minh, backend component diagram thứ hai của ARCH-D02, thay cho D11 (người dùng duyệt 2026-12-02). Lý do đổi: [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]] yêu cầu giao tiếp trực tiếp với Customer Portal, PMS Integration không có. Sơ đồ có 22 component theo bốn tầng L1. **Sơ đồ chưa qua team review.** Điều kiện "trực tiếp với CP" đã được giảng viên xác nhận: lời gọi REST qua API Gateway (chỉ forward request) vẫn là giao tiếp trực tiếp ([[assignment-requirements/forum-qna/discussion-10/03-interpretation|Forum D10]], 2026-12-02).

**Điều hướng:** ⬆ [[technical-documents/c4/00-index|C4 Architecture]] · [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]] · [[technical-documents/c4/04-component-booking-service|D10 Booking Service]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough|D20 Walkthrough]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sơ đồ]] |
| 2 | [[#2. ARCH-D02]] |
| 3 | [[#3. Element]] |
| 4 | [[#4. Quan hệ và traceability]] |
| 5 | [[#5. Spec]] |
| 6 | [[#6. Design discussion]] |
| 7 | [[#7. Checklist C4]] |

## 1. Sơ đồ

![[technical-documents/c4/10-catalogue-service-view-0-overview.excalidraw]]

Hình trên là View 0 (tổng quan). Sơ đồ phức tạp được chia theo [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]]; bốn view là hình đưa vào report (người dùng duyệt 2026-12-02), sơ đồ đầy đủ là bản tham chiếu. Tên component và nhãn quan hệ giống hệt nhau ở cả năm hình.

| Hình | Nội dung |
|---|---|
| [[technical-documents/c4/10-catalogue-service-view-0-overview.excalidraw\|View 0]] ([SVG](10-catalogue-service-view-0-overview.excalidraw.svg)) | Tổng quan: ba luồng thành phố, phòng, ảnh; thấy cả CP và R2 |
| [[technical-documents/c4/10-catalogue-service-view-1-places.excalidraw\|View 1]] ([SVG](10-catalogue-service-view-1-places.excalidraw.svg)) | Thành phố và chi nhánh; đường từ Customer Portal |
| [[technical-documents/c4/10-catalogue-service-view-2-rooms.excalidraw\|View 2]] ([SVG](10-catalogue-service-view-2-rooms.excalidraw.svg)) | Phòng, tồn kho, giảm giá và job nền |
| [[technical-documents/c4/10-catalogue-service-view-3-images.excalidraw\|View 3]] ([SVG](10-catalogue-service-view-3-images.excalidraw.svg)) | Ảnh phòng; đường tới Cloudflare R2 |
| [[technical-documents/c4/10-component-catalogue-service.excalidraw\|Sơ đồ đầy đủ]] ([SVG](10-component-catalogue-service.excalidraw.svg)) | Tham chiếu: 22 component |

Trên mọi hình, mỗi tính năng đi từ điểm vào xuống Service, Domain Model rồi Repository. Mũi tên nét liền theo quy ước của D10, D11; mũi tên không ghi `[công nghệ]` là lời gọi trong process. Mũi tên Kafka đi từ bên gửi tới bên nhận.

Những thứ **không vẽ**:

- Provider Web App gọi qua API Gateway giống mọi route khác, nên chỉ vẽ Gateway.
- Customer Portal và trình duyệt tải ảnh thẳng từ R2, không qua Catalogue.
- Hai guard chạy trong giao dịch qua Repository, không có mũi tên riêng: xóa branch cần không còn phòng active, tải ảnh cần phòng đang active (SM-05 T3, T5).
- Job dọn ảnh mồ côi của D19 §10 còn là đề xuất (PQ-68), chưa đưa vào Catalogue Scheduler.

## 2. ARCH-D02

| Điều kiện | Đường đi trên sơ đồ | Mức chắc chắn |
|---|---|---|
| Component giao tiếp với nhau | Controller → Service → Domain Model ← Repository ở cả năm cột | Chắc |
| Giao tiếp với partner | Customer Portal → API Gateway → Security Filter → Location Controller (`GET /partner/locations/cities`, PP-API-01) | Qua Gateway của chính PP vẫn là trực tiếp, giảng viên đã xác nhận (Forum D10 (a); Forum D07 §1). Liên hệ này chỉ gồm một API |
| Giao tiếp với hệ thống ngoài | Room Image Service → Object Storage Client → Cloudflare R2 | Chắc: Forum D07 tính storage ngoài on-premise là hệ thống ngoài |

Giảng viên đã chấp nhận đường qua Gateway (Forum D10 (a)) nên không cần cặp Kafka request/response cho danh sách city. Forum D10 (b) xác nhận Kafka request/response cũng thỏa yêu cầu, nhưng đổi sang Kafka cần CP đồng ý sửa contract nên không làm.

## 3. Element

✅ là đã chốt trước D20 hoặc được người dùng duyệt cùng D20 (2026-12-02). Mã PQ đi kèm là PQ còn mở ở thiết kế gốc (D05, D06, D19); D20 sửa theo khi PQ đó đổi.

| Component | Tầng | Trách nhiệm | `[Kind: Technology]` | Requirement | Trạng thái |
|---|---|---|---|---|---|
| Security Filter (`security_filter`) | Điểm vào (Controller) | Re-checks JWE and the gateway secret | `[Component: Spring Security]` | PP-LOGIN-M01, BE-S03, INT-M03 | ✅ D07 E3 (PQ-61), SDD §3 |
| Inventory Event Listener (`inventory_listener`) | Điểm vào (Controller) | Consumes room inventory from Booking | `[Component: Spring Kafka]` | BE-U02, PP-ROOM-S04 | ✅ D03 R5 · group D06 (PQ-52) |
| Room Controller (`room_controller`) | Điểm vào (Controller) | Manages rooms, amenities and archiving | `[Component: Spring MVC]` | PP-ROOM-S02, PP-ROOM-S03, PP-ROOM-S04, PP-ROOM-M01 | ✅ D03 · SM-05 |
| Catalogue Scheduler (`catalogue_scheduler`) | Điểm vào (Controller) | Sweeps discounts, reconciles the room directory | `[Component: Spring Scheduling]` | PP-DISCOUNT-S01, PP-ROOM-S02 | ✅ D05 §5.4 sweep và reconciler (PQ-48) |
| Discount Controller (`discount_controller`) | Điểm vào (Controller) | Manages discount packages and assignment | `[Component: Spring MVC]` | PP-DISCOUNT-S01 | ✅ D03 · SM-06 |
| Branch Controller (`branch_controller`) | Điểm vào (Controller) | Manages provider branches | `[Component: Spring MVC]` | PP-ROOM-S01 | ✅ D03 |
| Location Controller (`location_controller`) | Điểm vào (Controller) | Serves supported cities to web and CP | `[Component: Spring MVC]` | PP-API-01, INT-M02 | ✅ PP-API-01, SDD §2 |
| Room Image Controller (`image_controller`) | Điểm vào (Controller) | Uploads, orders and deletes room images | `[Component: Spring MVC]` | PP-ROOM-S05 | ✅ SM-05 T4, T5 · endpoint D19 (PQ-68) |
| Room Listing Service (`room_service`) | Service | Creates, updates and archives room listings | `[Component: Spring Boot]` | PP-ROOM-S02, PP-ROOM-S04, PP-ROOM-S06 | ✅ SM-05 · chặn archive PQ-52 |
| Discount Service (`discount_service`) | Service | Runs packages and per-room discount policy | `[Component: Spring Boot]` | PP-DISCOUNT-S01, PP-DISCOUNT-S02 | ✅ SM-06 |
| Branch Service (`branch_service`) | Service | Validates city and owns branches | `[Component: Spring Boot]` | PP-ROOM-S01 | ✅ D03 · `branch_directory` (PQ-48) |
| Location Service (`location_service`) | Service | Caches the city list for 24 hours | `[Component: Spring Boot]` | PP-API-01, PP-ROOM-S01 | ✅ D03 R12 |
| Room Image Service (`image_service`) | Service | Checks limits, resizes and stores images | `[Component: Spring Boot]` | PP-ROOM-S05, PP-SEARCH-S03 | ✅ G07, SM-05 T5 · D19 (PQ-68) |
| Room Listing (`room_model`) | Domain Model | Room, quantity, amenities, archive rules | `[Component: Domain Model]` | PP-ROOM-S02, PP-ROOM-S04, PP-ROOM-S06 | ✅ ERD 03 |
| Discount Package (`discount_model`) | Domain Model | Percent off, active or cancelled | `[Component: Domain Model]` | PP-DISCOUNT-S01 | ✅ ERD 03 |
| Branch (`branch_model`) | Domain Model | Provider site in one city | `[Component: Domain Model]` | PP-ROOM-S01 | ✅ ERD 03 |
| City (`city_model`) | Domain Model | Countries and cities served | `[Component: Domain Model]` | PP-API-01, PP-ROOM-S01 | ✅ ERD 03 |
| Room Image (`image_model`) | Domain Model | 1 to 10 ordered images | `[Component: Domain Model]` | PP-ROOM-S05 | ✅ ERD 03, R16 |
| Catalogue Repository (`catalogue_repository`) | Repository | Maps domain to tables; routes by shard | `[Component: Spring Data JDBC]` | BE-U03, BE-M07 | ✅ ba PostgreSQL (D05) · giao thức ghi (PQ-48) |
| Outbox Relay (`outbox_relay`) | Hạ tầng | Publishes outbox events to Kafka | `[Component: Spring Kafka]` | BE-U02 | ✅ D05, D06 (PQ-48, PQ-52) |
| Image Processor (`image_processor`) | Hạ tầng | Resizes to WebP and thumbnail | `[Component: Spring Boot]` | PP-ROOM-S05 | ✅ tên component D19 I3 (PQ-68) |
| Object Storage Client (`storage_client`) | Hạ tầng | Writes room images to object storage | `[Component: S3 API client]` | PP-ROOM-S05, ARCH-D02 | ✅ D03 SD11 · tên D19 I3 |

Element ngoài ranh giới, mã giữ đúng như D08:

| Element | `[Kind: Technology]` | Vai trò | Requirement |
|---|---|---|---|
| Customer Portal (`customer_portal`) | `[External System: Partner system]` | Books rooms for guests | INT-U01, PP-API-01 |
| API Gateway (`api_gateway`) | `[Container: Spring Cloud Gateway]` | Routes and authenticates REST calls | BE-U05 |
| Discovery Service (`discovery_service`) | `[Container: Eureka]` | Registry of service instances | BE-U06 |
| Kafka Broker (`kafka_broker`) | `[Container: Kafka KRaft]` | Shared with CP | BE-U02 |
| Cloudflare R2 (`object_storage`) | `[External System: S3 object storage]` | Holds room images | PP-ROOM-S05, ARCH-D02 |
| catalogue_vn (`catalogue_vn`) | `[Container: PostgreSQL]` | Vietnam shard | BE-U03 |
| catalogue_th (`catalogue_th`) | `[Container: PostgreSQL]` | Thailand shard | BE-U03 |
| catalogue_global (`catalogue_global`) | `[Container: PostgreSQL]` | Directories and discounts | BE-U03 |

## 4. Quan hệ và traceability

| Quan hệ (`id`) | Từ → Tới | Nhãn | Kênh | Requirement |
|---|---|---|---|---|
| `cp_gateway` | Customer Portal → API Gateway | Gets supported cities | HTTPS | PP-API-01, ARCH-D02 |
| `gateway_filter` | API Gateway → Security Filter | Routes catalogue requests | HTTPS | BE-U05, ARCH-D02 |
| `filter_room` | Security Filter → Room Controller | Delegates room calls | in-process | BE-S03 |
| `filter_discount` | Security Filter → Discount Controller | Delegates discount calls | in-process | BE-S03 |
| `filter_branch` | Security Filter → Branch Controller | Delegates branch calls | in-process | BE-S03 |
| `filter_location` | Security Filter → Location Controller | Delegates city requests | in-process | PP-API-01, ARCH-D02 |
| `filter_image` | Security Filter → Room Image Controller | Delegates image calls | in-process | BE-S03 |
| `kafka_listener` | Kafka Broker → Inventory Event Listener | Delivers inventory changes | Kafka | BE-U02, PP-ROOM-S04 |
| `listener_room` | Inventory Event Listener → Room Listing Service | Applies inventory changes | in-process | PP-ROOM-S04 |
| `controller_room` | Room Controller → Room Listing Service | Manages rooms | in-process | PP-ROOM-S02 |
| `scheduler_room` | Catalogue Scheduler → Room Listing Service | Reconciles room directory | in-process | PP-ROOM-S02 |
| `scheduler_discount` | Catalogue Scheduler → Discount Service | Sweeps cancelled discounts | in-process | PP-DISCOUNT-S01 |
| `controller_discount` | Discount Controller → Discount Service | Manages discounts | in-process | PP-DISCOUNT-S01 |
| `controller_branch` | Branch Controller → Branch Service | Manages branches | in-process | PP-ROOM-S01 |
| `controller_location` | Location Controller → Location Service | Lists cities | in-process | PP-API-01, ARCH-D02 |
| `controller_image` | Room Image Controller → Room Image Service | Manages room images | in-process | PP-ROOM-S05 |
| `room_uses` | Room Listing Service → Room Listing | Uses room rules | in-process | PP-ROOM-S02 |
| `discount_uses` | Discount Service → Discount Package | Uses discount rules | in-process | PP-DISCOUNT-S01 |
| `discount_room` | Discount Service → Room Listing | Assigns discount policy | in-process | PP-DISCOUNT-S01 |
| `branch_uses` | Branch Service → Branch | Uses branch rules | in-process | PP-ROOM-S01 |
| `location_uses` | Location Service → City | Uses city data | in-process | PP-API-01 |
| `image_uses` | Room Image Service → Room Image | Uses image rules | in-process | PP-ROOM-S05 |
| `room_repo` | Room Listing Service → Catalogue Repository | Reads, writes rooms | in-process | BE-U03 |
| `discount_repo` | Discount Service → Catalogue Repository | Reads, writes discounts | in-process | BE-U03 |
| `branch_repo` | Branch Service → Catalogue Repository | Reads, writes branches | in-process | BE-U03 |
| `location_repo` | Location Service → Catalogue Repository | Reads cities | in-process | BE-U03 |
| `image_repo` | Room Image Service → Catalogue Repository | Reads, writes images | in-process | BE-U03 |
| `map_room` | Catalogue Repository → Room Listing | Maps rooms | in-process | BE-U03 |
| `map_discount` | Catalogue Repository → Discount Package | Maps discounts | in-process | BE-U03 |
| `map_branch` | Catalogue Repository → Branch | Maps branches | in-process | BE-U03 |
| `map_city` | Catalogue Repository → City | Maps cities | in-process | BE-U03 |
| `map_image` | Catalogue Repository → Room Image | Maps images | in-process | BE-U03 |
| `relay_repo` | Outbox Relay → Catalogue Repository | Reads outbox rows | in-process | BE-U02 |
| `relay_kafka` | Outbox Relay → Kafka Broker | Publishes catalogue changes | Kafka | BE-U02 |
| `image_processor_call` | Room Image Service → Image Processor | Resizes images | in-process | PP-ROOM-S05 |
| `image_storage_call` | Room Image Service → Object Storage Client | Stores image files | in-process | PP-ROOM-S05 |
| `storage_r2` | Object Storage Client → Cloudflare R2 | Puts room images | S3 API/HTTPS | PP-ROOM-S05, ARCH-D02 |
| `repo_vn` | Catalogue Repository → catalogue_vn | Reads, writes catalogue data | JDBC | BE-U03 |
| `repo_th` | Catalogue Repository → catalogue_th | Reads, writes catalogue data | JDBC | BE-U03 |
| `repo_global` | Catalogue Repository → catalogue_global | Reads, writes catalogue data | JDBC | BE-U03 |
| `boundary_discovery` | Catalogue Service → Discovery Service | Registers / sends heartbeat | HTTPS | BE-U06 |
| `gateway_discovery` | API Gateway → Discovery Service | Resolves service instances | HTTPS | BE-U06 |

**Topic.** Outbox Relay phát `pp.catalogue.listing-changed` và `pp.catalogue.branch-changed` (compact, đọc bởi Search, Booking, PMS Integration). Inventory Event Listener đọc `pp.booking.inventory-changed` bằng group `pp-catalogue-{vn,th}` (D06 §3, [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]).

## 5. Spec

Script sinh sơ đồ giữ cùng spec này. Đổi thiết kế thì sửa spec rồi sinh lại.

```json
{
 "title": "[Component Diagram] Provider Portal - Catalogue Service",
 "elements": [
  {
   "id": "catalogue_service",
   "kind": "boundary",
   "name": "Catalogue Service",
   "tech": "Spring Boot",
   "desc": "Container boundary, 1 instance (D08)",
   "covers": [
    "ARCH-D02",
    "PP-ROOM-S02"
   ]
  },
  {
   "id": "security_filter",
   "kind": "component",
   "name": "Security Filter",
   "tech": "Spring Security",
   "desc": "Re-checks JWE and the gateway secret",
   "covers": [
    "PP-LOGIN-M01",
    "BE-S03",
    "INT-M03"
   ],
   "layer": "entry",
   "parent": "catalogue_service"
  },
  {
   "id": "inventory_listener",
   "kind": "component",
   "name": "Inventory Event Listener",
   "tech": "Spring Kafka",
   "desc": "Consumes room inventory from Booking",
   "covers": [
    "BE-U02",
    "PP-ROOM-S04"
   ],
   "layer": "entry",
   "parent": "catalogue_service"
  },
  {
   "id": "room_controller",
   "kind": "component",
   "name": "Room Controller",
   "tech": "Spring MVC",
   "desc": "Manages rooms, amenities and archiving",
   "covers": [
    "PP-ROOM-S02",
    "PP-ROOM-S03",
    "PP-ROOM-S04",
    "PP-ROOM-M01"
   ],
   "layer": "entry",
   "parent": "catalogue_service"
  },
  {
   "id": "catalogue_scheduler",
   "kind": "component",
   "name": "Catalogue Scheduler",
   "tech": "Spring Scheduling",
   "desc": "Sweeps discounts, reconciles the room directory",
   "covers": [
    "PP-DISCOUNT-S01",
    "PP-ROOM-S02"
   ],
   "layer": "entry",
   "parent": "catalogue_service"
  },
  {
   "id": "discount_controller",
   "kind": "component",
   "name": "Discount Controller",
   "tech": "Spring MVC",
   "desc": "Manages discount packages and assignment",
   "covers": [
    "PP-DISCOUNT-S01"
   ],
   "layer": "entry",
   "parent": "catalogue_service"
  },
  {
   "id": "branch_controller",
   "kind": "component",
   "name": "Branch Controller",
   "tech": "Spring MVC",
   "desc": "Manages provider branches",
   "covers": [
    "PP-ROOM-S01"
   ],
   "layer": "entry",
   "parent": "catalogue_service"
  },
  {
   "id": "location_controller",
   "kind": "component",
   "name": "Location Controller",
   "tech": "Spring MVC",
   "desc": "Serves supported cities to web and CP",
   "covers": [
    "PP-API-01",
    "INT-M02"
   ],
   "layer": "entry",
   "parent": "catalogue_service"
  },
  {
   "id": "image_controller",
   "kind": "component",
   "name": "Room Image Controller",
   "tech": "Spring MVC",
   "desc": "Uploads, orders and deletes room images",
   "covers": [
    "PP-ROOM-S05"
   ],
   "layer": "entry",
   "parent": "catalogue_service"
  },
  {
   "id": "room_service",
   "kind": "component",
   "name": "Room Listing Service",
   "tech": "Spring Boot",
   "desc": "Creates, updates and archives room listings",
   "covers": [
    "PP-ROOM-S02",
    "PP-ROOM-S04",
    "PP-ROOM-S06"
   ],
   "layer": "service",
   "parent": "catalogue_service"
  },
  {
   "id": "discount_service",
   "kind": "component",
   "name": "Discount Service",
   "tech": "Spring Boot",
   "desc": "Runs packages and per-room discount policy",
   "covers": [
    "PP-DISCOUNT-S01",
    "PP-DISCOUNT-S02"
   ],
   "layer": "service",
   "parent": "catalogue_service"
  },
  {
   "id": "branch_service",
   "kind": "component",
   "name": "Branch Service",
   "tech": "Spring Boot",
   "desc": "Validates city and owns branches",
   "covers": [
    "PP-ROOM-S01"
   ],
   "layer": "service",
   "parent": "catalogue_service"
  },
  {
   "id": "location_service",
   "kind": "component",
   "name": "Location Service",
   "tech": "Spring Boot",
   "desc": "Caches the city list for 24 hours",
   "covers": [
    "PP-API-01",
    "PP-ROOM-S01"
   ],
   "layer": "service",
   "parent": "catalogue_service"
  },
  {
   "id": "image_service",
   "kind": "component",
   "name": "Room Image Service",
   "tech": "Spring Boot",
   "desc": "Checks limits, resizes and stores images",
   "covers": [
    "PP-ROOM-S05",
    "PP-SEARCH-S03"
   ],
   "layer": "service",
   "parent": "catalogue_service"
  },
  {
   "id": "room_model",
   "kind": "component",
   "name": "Room Listing",
   "tech": "Domain Model",
   "desc": "Room, quantity, amenities, archive rules",
   "covers": [
    "PP-ROOM-S02",
    "PP-ROOM-S04",
    "PP-ROOM-S06"
   ],
   "layer": "domain",
   "parent": "catalogue_service"
  },
  {
   "id": "discount_model",
   "kind": "component",
   "name": "Discount Package",
   "tech": "Domain Model",
   "desc": "Percent off, active or cancelled",
   "covers": [
    "PP-DISCOUNT-S01"
   ],
   "layer": "domain",
   "parent": "catalogue_service"
  },
  {
   "id": "branch_model",
   "kind": "component",
   "name": "Branch",
   "tech": "Domain Model",
   "desc": "Provider site in one city",
   "covers": [
    "PP-ROOM-S01"
   ],
   "layer": "domain",
   "parent": "catalogue_service"
  },
  {
   "id": "city_model",
   "kind": "component",
   "name": "City",
   "tech": "Domain Model",
   "desc": "Countries and cities served",
   "covers": [
    "PP-API-01",
    "PP-ROOM-S01"
   ],
   "layer": "domain",
   "parent": "catalogue_service"
  },
  {
   "id": "image_model",
   "kind": "component",
   "name": "Room Image",
   "tech": "Domain Model",
   "desc": "1 to 10 ordered images",
   "covers": [
    "PP-ROOM-S05"
   ],
   "layer": "domain",
   "parent": "catalogue_service"
  },
  {
   "id": "catalogue_repository",
   "kind": "component",
   "name": "Catalogue Repository",
   "tech": "Spring Data JDBC",
   "desc": "Maps domain to tables; routes by shard",
   "covers": [
    "BE-U03",
    "BE-M07"
   ],
   "layer": "repository",
   "parent": "catalogue_service"
  },
  {
   "id": "outbox_relay",
   "kind": "component",
   "name": "Outbox Relay",
   "tech": "Spring Kafka",
   "desc": "Publishes outbox events to Kafka",
   "covers": [
    "BE-U02"
   ],
   "layer": "infra",
   "parent": "catalogue_service"
  },
  {
   "id": "image_processor",
   "kind": "component",
   "name": "Image Processor",
   "tech": "Spring Boot",
   "desc": "Resizes to WebP and thumbnail",
   "covers": [
    "PP-ROOM-S05"
   ],
   "layer": "infra",
   "parent": "catalogue_service"
  },
  {
   "id": "storage_client",
   "kind": "component",
   "name": "Object Storage Client",
   "tech": "S3 API client",
   "desc": "Writes room images to object storage",
   "covers": [
    "PP-ROOM-S05",
    "ARCH-D02"
   ],
   "layer": "infra",
   "parent": "catalogue_service"
  },
  {
   "id": "customer_portal",
   "kind": "system",
   "name": "Customer Portal",
   "tech": "Partner system",
   "desc": "Books rooms for guests",
   "covers": [
    "INT-U01",
    "PP-API-01"
   ]
  },
  {
   "id": "api_gateway",
   "kind": "container",
   "name": "API Gateway",
   "tech": "Spring Cloud Gateway",
   "desc": "Routes and authenticates REST calls",
   "covers": [
    "BE-U05"
   ]
  },
  {
   "id": "discovery_service",
   "kind": "container",
   "name": "Discovery Service",
   "tech": "Eureka",
   "desc": "Registry of service instances",
   "covers": [
    "BE-U06"
   ],
   "instances": "2"
  },
  {
   "id": "kafka_broker",
   "kind": "container",
   "name": "Kafka Broker",
   "tech": "Kafka KRaft",
   "desc": "Shared with CP",
   "covers": [
    "BE-U02"
   ],
   "variant": "queue"
  },
  {
   "id": "object_storage",
   "kind": "system",
   "name": "Cloudflare R2",
   "tech": "S3 object storage",
   "desc": "Holds room images",
   "covers": [
    "PP-ROOM-S05",
    "ARCH-D02"
   ]
  },
  {
   "id": "catalogue_vn",
   "kind": "container",
   "name": "catalogue_vn",
   "tech": "PostgreSQL",
   "desc": "Vietnam shard",
   "covers": [
    "BE-U03"
   ],
   "variant": "db"
  },
  {
   "id": "catalogue_th",
   "kind": "container",
   "name": "catalogue_th",
   "tech": "PostgreSQL",
   "desc": "Thailand shard",
   "covers": [
    "BE-U03"
   ],
   "variant": "db"
  },
  {
   "id": "catalogue_global",
   "kind": "container",
   "name": "catalogue_global",
   "tech": "PostgreSQL",
   "desc": "Directories and discounts",
   "covers": [
    "BE-U03"
   ],
   "variant": "db"
  }
 ],
 "rels": [
  {
   "id": "cp_gateway",
   "from": "customer_portal",
   "to": "api_gateway",
   "label": "Gets supported cities",
   "tech": "HTTPS",
   "covers": [
    "PP-API-01",
    "ARCH-D02"
   ]
  },
  {
   "id": "gateway_filter",
   "from": "api_gateway",
   "to": "security_filter",
   "label": "Routes catalogue requests",
   "tech": "HTTPS",
   "covers": [
    "BE-U05",
    "ARCH-D02"
   ]
  },
  {
   "id": "filter_room",
   "from": "security_filter",
   "to": "room_controller",
   "label": "Delegates room calls",
   "tech": "",
   "covers": [
    "BE-S03"
   ]
  },
  {
   "id": "filter_discount",
   "from": "security_filter",
   "to": "discount_controller",
   "label": "Delegates discount calls",
   "tech": "",
   "covers": [
    "BE-S03"
   ]
  },
  {
   "id": "filter_branch",
   "from": "security_filter",
   "to": "branch_controller",
   "label": "Delegates branch calls",
   "tech": "",
   "covers": [
    "BE-S03"
   ]
  },
  {
   "id": "filter_location",
   "from": "security_filter",
   "to": "location_controller",
   "label": "Delegates city requests",
   "tech": "",
   "covers": [
    "PP-API-01",
    "ARCH-D02"
   ]
  },
  {
   "id": "filter_image",
   "from": "security_filter",
   "to": "image_controller",
   "label": "Delegates image calls",
   "tech": "",
   "covers": [
    "BE-S03"
   ]
  },
  {
   "id": "kafka_listener",
   "from": "kafka_broker",
   "to": "inventory_listener",
   "label": "Delivers inventory changes",
   "tech": "Kafka",
   "covers": [
    "BE-U02",
    "PP-ROOM-S04"
   ]
  },
  {
   "id": "listener_room",
   "from": "inventory_listener",
   "to": "room_service",
   "label": "Applies inventory changes",
   "tech": "",
   "covers": [
    "PP-ROOM-S04"
   ]
  },
  {
   "id": "controller_room",
   "from": "room_controller",
   "to": "room_service",
   "label": "Manages rooms",
   "tech": "",
   "covers": [
    "PP-ROOM-S02"
   ]
  },
  {
   "id": "scheduler_room",
   "from": "catalogue_scheduler",
   "to": "room_service",
   "label": "Reconciles room directory",
   "tech": "",
   "covers": [
    "PP-ROOM-S02"
   ]
  },
  {
   "id": "scheduler_discount",
   "from": "catalogue_scheduler",
   "to": "discount_service",
   "label": "Sweeps cancelled discounts",
   "tech": "",
   "covers": [
    "PP-DISCOUNT-S01"
   ]
  },
  {
   "id": "controller_discount",
   "from": "discount_controller",
   "to": "discount_service",
   "label": "Manages discounts",
   "tech": "",
   "covers": [
    "PP-DISCOUNT-S01"
   ]
  },
  {
   "id": "controller_branch",
   "from": "branch_controller",
   "to": "branch_service",
   "label": "Manages branches",
   "tech": "",
   "covers": [
    "PP-ROOM-S01"
   ]
  },
  {
   "id": "controller_location",
   "from": "location_controller",
   "to": "location_service",
   "label": "Lists cities",
   "tech": "",
   "covers": [
    "PP-API-01",
    "ARCH-D02"
   ]
  },
  {
   "id": "controller_image",
   "from": "image_controller",
   "to": "image_service",
   "label": "Manages room images",
   "tech": "",
   "covers": [
    "PP-ROOM-S05"
   ]
  },
  {
   "id": "room_uses",
   "from": "room_service",
   "to": "room_model",
   "label": "Uses room rules",
   "tech": "",
   "covers": [
    "PP-ROOM-S02"
   ]
  },
  {
   "id": "discount_uses",
   "from": "discount_service",
   "to": "discount_model",
   "label": "Uses discount rules",
   "tech": "",
   "covers": [
    "PP-DISCOUNT-S01"
   ]
  },
  {
   "id": "discount_room",
   "from": "discount_service",
   "to": "room_model",
   "label": "Assigns discount policy",
   "tech": "",
   "covers": [
    "PP-DISCOUNT-S01"
   ]
  },
  {
   "id": "branch_uses",
   "from": "branch_service",
   "to": "branch_model",
   "label": "Uses branch rules",
   "tech": "",
   "covers": [
    "PP-ROOM-S01"
   ]
  },
  {
   "id": "location_uses",
   "from": "location_service",
   "to": "city_model",
   "label": "Uses city data",
   "tech": "",
   "covers": [
    "PP-API-01"
   ]
  },
  {
   "id": "image_uses",
   "from": "image_service",
   "to": "image_model",
   "label": "Uses image rules",
   "tech": "",
   "covers": [
    "PP-ROOM-S05"
   ]
  },
  {
   "id": "room_repo",
   "from": "room_service",
   "to": "catalogue_repository",
   "label": "Reads, writes rooms",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "discount_repo",
   "from": "discount_service",
   "to": "catalogue_repository",
   "label": "Reads, writes discounts",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "branch_repo",
   "from": "branch_service",
   "to": "catalogue_repository",
   "label": "Reads, writes branches",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "location_repo",
   "from": "location_service",
   "to": "catalogue_repository",
   "label": "Reads cities",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "image_repo",
   "from": "image_service",
   "to": "catalogue_repository",
   "label": "Reads, writes images",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "map_room",
   "from": "catalogue_repository",
   "to": "room_model",
   "label": "Maps rooms",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "map_discount",
   "from": "catalogue_repository",
   "to": "discount_model",
   "label": "Maps discounts",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "map_branch",
   "from": "catalogue_repository",
   "to": "branch_model",
   "label": "Maps branches",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "map_city",
   "from": "catalogue_repository",
   "to": "city_model",
   "label": "Maps cities",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "map_image",
   "from": "catalogue_repository",
   "to": "image_model",
   "label": "Maps images",
   "tech": "",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "relay_repo",
   "from": "outbox_relay",
   "to": "catalogue_repository",
   "label": "Reads outbox rows",
   "tech": "",
   "covers": [
    "BE-U02"
   ]
  },
  {
   "id": "relay_kafka",
   "from": "outbox_relay",
   "to": "kafka_broker",
   "label": "Publishes catalogue changes",
   "tech": "Kafka",
   "covers": [
    "BE-U02"
   ]
  },
  {
   "id": "image_processor_call",
   "from": "image_service",
   "to": "image_processor",
   "label": "Resizes images",
   "tech": "",
   "covers": [
    "PP-ROOM-S05"
   ]
  },
  {
   "id": "image_storage_call",
   "from": "image_service",
   "to": "storage_client",
   "label": "Stores image files",
   "tech": "",
   "covers": [
    "PP-ROOM-S05"
   ]
  },
  {
   "id": "storage_r2",
   "from": "storage_client",
   "to": "object_storage",
   "label": "Puts room images",
   "tech": "S3 API/HTTPS",
   "covers": [
    "PP-ROOM-S05",
    "ARCH-D02"
   ]
  },
  {
   "id": "repo_vn",
   "from": "catalogue_repository",
   "to": "catalogue_vn",
   "label": "Reads, writes catalogue data",
   "tech": "JDBC",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "repo_th",
   "from": "catalogue_repository",
   "to": "catalogue_th",
   "label": "Reads, writes catalogue data",
   "tech": "JDBC",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "repo_global",
   "from": "catalogue_repository",
   "to": "catalogue_global",
   "label": "Reads, writes catalogue data",
   "tech": "JDBC",
   "covers": [
    "BE-U03"
   ]
  },
  {
   "id": "boundary_discovery",
   "from": "catalogue_service",
   "to": "discovery_service",
   "label": "Registers / sends heartbeat",
   "tech": "HTTPS",
   "covers": [
    "BE-U06"
   ]
  },
  {
   "id": "gateway_discovery",
   "from": "api_gateway",
   "to": "discovery_service",
   "label": "Resolves service instances",
   "tech": "HTTPS",
   "covers": [
    "BE-U06"
   ]
  }
 ]
}
```

## 6. Design discussion

### 1. Cloud data migration

Dữ liệu chi nhánh, phòng, ảnh (metadata) và giảm giá nằm trong ba PostgreSQL của Catalogue ở Máy 6. File ảnh nằm trên Cloudflare R2, ngoài hạ tầng của nhóm, nên phát sinh phụ thuộc nhà cung cấp và độ trễ ra ngoài; ảnh là dữ liệu công khai nên không chứa thông tin riêng. Shard `vn`, `th` giữ dữ liệu theo quốc gia của chi nhánh.

### 2. Deployment strategy

Catalogue chạy bằng Docker Compose trên VM theo [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]] và PLAN-M2-01. Sơ đồ này không đổi cách triển khai đã thiết kế.

### 3. Resilience

Catalogue phát event qua outbox nên thay đổi đã commit không mất khi Kafka tạm hỏng; consumer của inventory phải xử lý lặp an toàn và bỏ event cũ hơn theo `source_version` (D05, D06; PQ-48, PQ-52 team PP duyệt 2026-11-30). Truy vấn SQL có timeout và readiness không phụ thuộc database (D07). API Gateway giới hạn tốc độ theo partner key và theo provider, có hạn mức riêng cho tải ảnh, và đặt circuit breaker cho service một instance (D07, D15 V6). Khi R2 không ghi được, upload trả `503` và database không đổi (D19 §9; PQ-68 còn mở). D07 chưa đặt timeout hay breaker riêng cho lời gọi R2; đây là điểm cần bổ sung khi team duyệt D19.

### 4. Observability

Ops Agent trên VM gửi số liệu vào Cloud Monitoring và log vào Cloud Logging theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]]. Với Catalogue cần theo dõi số lỗi upload, độ trễ lời gọi R2 và độ trễ outbox. Ngưỡng chưa chốt và chưa đo.

### 5. Multi-tenancy

Not needed: Provider Portal là một sản phẩm phục vụ nhiều provider, mỗi provider chỉ thấy dữ liệu của mình nhờ kiểm quyền sở hữu, không phải nhiều tổ chức khách hàng cần cô lập riêng.

### 6. Security service

Account phát JWE, API Gateway kiểm token, Security Filter của Catalogue kiểm lại token và quyền sở hữu. Với route của partner, Gateway kiểm partner key và gửi kèm `X-Gateway-Auth`; Catalogue từ chối request partner thiếu header này. Khóa R2 của Catalogue chỉ có quyền trên bucket `pp-room-images`.

### 7. Instances and scaling

Catalogue chạy một instance theo D03, nên đây là điểm lỗi đơn cho tạo phòng và tải ảnh; đặt phòng và tìm kiếm vẫn chạy nhờ bản sao ở Booking và Search. Discovery Service chạy hai instance. Kafka Broker và các database mỗi thứ một instance.

## 7. Checklist C4

- [x] L1: đủ Controller → Service → Domain Model ← Repository → database ở năm cột
- [x] L2: Catalogue đăng ký với Discovery Service, Gateway tra instance qua Discovery Service
- [x] Mọi component có `[Component: công nghệ]`, không có box rời
- [x] Dữ liệu vẽ `json` thường, không `compressed-json`; text id 8 ký tự
- [x] Không có đường cắt nhau hay nhãn đè box (script kiểm)
- [ ] Mở trong Obsidian để kiểm chữ và bố cục
- [x] View chia theo CL-03: tổng quan và ba view, cùng tên và nhãn với sơ đồ đầy đủ (chưa qua team review)
- [ ] Review của một thành viên khác

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/15-catalogue-component-rationale|Rationale 15]]
- [[technical-documents/c4/02-container-provider-portal|C4 L2 Backend Container]]
- [[assignment-requirements/forum-qna/discussion-07/03-interpretation|Forum D07]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d19-image-flow/02-image-flow-walkthrough|D19 Image Flow]]
- [[c4-rules/00-index|C4 Rules]]
