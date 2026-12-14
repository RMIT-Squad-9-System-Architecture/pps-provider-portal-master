---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, capacity, microservices, pps]
aliases: [Service Placement, Phân bổ service lên máy, Capacity Budget]
status: Đề xuất
created: 2026-11-24
updated: 2026-11-28
---
# 🧩 Phân bổ service lên máy và ngân sách tài nguyên

> [!abstract] Tóm tắt
> Đặt **7 service PP (10 instance)** của D03 lên Máy 1 và 2, mỗi máy 5 instance; Account, Booking (chốt 2026-11-25) và **Search** (chốt 2026-11-28, PQ-117) chạy trên cả hai máy. Máy 6 chứa 15 PostgreSQL, 4 Redis và 1 Elasticsearch (PQ-119, D05). Máy 4 là điểm nghẽn: thêm k3s server thì 8 GB rất sát, nhất là khi hai team dùng Gateway/Discovery riêng. Mọi số RAM và CPU (Máy 6: 18% ở demo, 50% ở trần contract, mức cao vượt máy) là **ước tính, phải đo ở GĐ2**.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|🏠 PLAN-M2-01]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/00-index|VM Options]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security|Network & Security]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> Chỗ đặt container giữ nguyên; ngân sách RAM theo loại máy GCP thay bằng VM Oracle 6 GB và 12 GB, đo lại khi deploy. Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

## 1. Phân bổ container PP

Danh mục service và số instance lấy từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough#3. Danh mục service|D03 §3]]. Tài liệu nguồn (chốt 25/11) đặt quy tắc: login và booking trên cả hai máy, các service còn lại chia theo bounded context và **mỗi service chỉ nằm trên một máy**. Bảng dưới theo quy tắc đó, trừ Search (chốt 2026-11-28, PQ-117); chia cụ thể từng service là đề xuất của plan này.

| Thành phần | Instance | Máy 1 | Máy 2 | Lý do |
|---|---|---|---|---|
| Account Service | 2 | account-1 | account-2 | Login cần đích khỏe để chuyển sang (PP-LOGIN-U06, BE-U08) |
| Booking Service | 2 | booking-1 | booking-2 | Dự phòng bắt buộc (PP-BOOK-U01) |
| Search Service | 2 | search-1 | search-2 | Contract `02-kafka-topics.md`: mỗi request topic có ít nhất 2 instance đọc; D03 cũng ghi Search x 2. Khác quy tắc của tài liệu nguồn (DR-01, PQ-117) |
| Catalogue Service | 1 | ✅ | - | Cùng nhóm Room với Search |
| Rating Service | 1 | ✅ | - | Cân số instance hai máy |
| Event Notification Service | 1 | - | ✅ | Luồng Kafka, không có REST |
| PMS Integration Service | 1 | - | ✅ | Tách khỏi Catalogue để mất Máy 1 vẫn còn luồng PMS |
| **Tổng** | **10** | **5** | **5** | |

| Máy | Container |
|---|---|
| Máy 3 | `provider_web_app` (nginx, React SPA) |
| Máy 6 | 15 PostgreSQL của 7 service (D05 §2), Elasticsearch 1 node 🎁; Token Revocation Store, Account Routing Cache, Search Cache, Booking Routing Cache (4 Redis - DR-02) |
| Máy 4 (chung) | Kafka KRaft x 1, PP API Gateway x 1, Eureka x 2 (D03 R13); phần của CP theo PQ-110 ✅; Edge Proxy chia 443 (D15 V7) |
| Máy 5 (chung) | PMS + DB/cache (D18) |
| Ngoài VM | Cloudflare R2 (ảnh), Google SSO, PayPal sandbox, Email |

```mermaid
flowchart TB
    subgraph M1["Máy 1"]
        a1["account-1"]
        b1["booking-1"]
        s1["search-1"]
        c1["catalogue"]
        r1["rating"]
    end
    subgraph M2["Máy 2"]
        a2["account-2"]
        b2["booking-2"]
        s2["search-2"]
        e2["event-notification"]
        p2["pms-integration"]
    end
    M6["Máy 6<br/>15 PostgreSQL + 4 Redis + Elasticsearch"]
    M4["Máy 4<br/>Kafka, Gateway, Eureka x 2"]
    M4 --> M1 & M2
    M1 --> M6
    M2 --> M6
    style M1 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style M2 fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style M4 fill:#1F618D,stroke:#154360,color:#ffffff
    style M6 fill:#6C3483,stroke:#4A235A,color:#ffffff
```

> [!warning] Tắt cả Máy 1
> Account, Booking, Search vẫn chạy trên Máy 2. Catalogue và Rating (1 instance) dừng; Gateway phải trả `503` có kiểm soát (BE-U07). Đây là trade-off **do plan đề xuất** (D03 chỉ chốt Catalogue và Rating 1 instance, không nói đặt ở máy nào), chờ duyệt; dùng làm drill T06.

## 2. Ngân sách RAM

Giả định khi ước tính: mỗi JVM Spring Boot giới hạn 768 MB, OS + Docker 700 MB, PostgreSQL 300 MB mỗi container, Redis 100 MB, Eureka 512 MB, Kafka 1.5 GB, k3s server 2 GB ([mức tối thiểu của k3s](https://docs.k3s.io/installation/requirements): server 2 core / 2 GB, agent 1 core / 512 MB).

| Máy | Tính | Ước tính | RAM máy | Nhận xét |
|---|---|---|---|---|
| 1, 2 | 5 x 0.75 + 0.7 | ~4.5 GB | 8 GB | Vượt máy 4 GB → e2-standard-2 là cần thiết |
| 3 | nginx + OS | ~0.8 GB | 2 GB | Đủ; thêm k3s agent 0.5 GB → ~1.3 GB |
| 6 (7 PostgreSQL) | 7 x 0.3 + 4 x 0.1 + 0.7 | ~3.2 GB | 8 GB | Đủ |
| 6 (11 PostgreSQL, shard tách instance - PQ-22) | 11 x 0.3 + 0.4 + 0.7 | ~4.4 GB | 8 GB | Không dùng (PQ-44) |
| 6 (13 PostgreSQL, gồm 2 standby - bản cũ của rationale 04) | 13 x 0.3 + 0.4 + 0.7 | ~5.0 GB | 8 GB | Không dùng (PQ-44) |
| **6 (15 PostgreSQL + Elasticsearch 1 GB - đã chốt, PQ-119 (d))** | 15 x 0.3 + 0.4 + 1.0 + 0.7 | **~6.6 GB** | 8 GB | Đủ nhưng còn ~1.4 GB; phải đo ở GĐ2. Thêm k3s agent 0.5 GB → ~7.1 GB, sát |
| 1, 2 nếu DB theo bản cũ của rationale 04 (5 PostgreSQL mỗi máy) | 4.5 + 5 x 0.3 | ~6.0 GB | 8 GB | Không dùng (PQ-44, PQ-119) |
| 4 (Gateway + Eureka dùng chung) | 1.5 + 0.75 + 2 x 0.5 + 0.1 (Redis rate limit) + 0.7 | ~4.05 GB | 8 GB | Đủ; thêm k3s ~6.05 GB |
| 4 (**PQ-110 ✅**: Gateway riêng, Eureka chung) | 1.5 + 2 x 0.75 + 2 x 0.5 + 0.1 + 0.1 (proxy) + 0.7 | ~4.9 GB | 8 GB | Đủ; thêm k3s ~6.9 GB, sát |
| 4 (hai team riêng Gateway + Eureka) | 1.5 + 2 x 0.75 + 4 x 0.5 + 0.1 + 0.1 + 0.7 | ~5.9 GB | 8 GB | Đủ; **thêm k3s ~7.9 GB, quá sát** |
| 5 (không có Kafka riêng) | 2 x 0.75 + 0.3 + 0.1 + 0.7 | ~2.6 GB | 4 GB | Đủ |
| 5 (có Kafka riêng) | 2.6 + 1.5 | ~4.1 GB | 4 GB | **Không đủ** - ảnh hưởng PQ-114 |

Kết luận: giữ e2-standard-2 cho Máy 1, 2, 6. Máy 4 là ràng buộc chính; nếu làm k3s cùng Gateway riêng thì nâng lên e2-standard-4: C tăng từ 4 lên 6 vCPU, dùng 2 trong 4 vCPU dư (DR-19). e2-small (Máy 3) và e2-medium (Máy 5) là loại shared-core, CPU duy trì khoảng 0.5 và 1 vCPU ([GCP E2](https://docs.cloud.google.com/compute/docs/general-purpose-machines), kiểm lại ở GĐ1): đủ cho nginx, còn PMS phải đo ở GĐ2.

> [!note] Nơi đặt PostgreSQL đã chốt (DR-24, PQ-119, 2026-11-25)
> **Mọi** DB, Redis, Elasticsearch trên Máy 6, không standby; [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Rationale 04]] đã sửa theo (PQ-44 của PLAN-M1-02).
>
> Hệ quả: tắt Máy 1 hoặc 2 không mất DB nên drill T06 đạt như đang viết; đổi lại **Máy 6 là điểm lỗi đơn** của toàn PP và hai shard chung một máy (D05 §9).

### 2.1. CPU Máy 6

Công thức, giả định và cách đo: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU|D05 §3.2]] (PQ-62 của PLAN-M1-02). Đề xuất, chưa đo; CPU các máy khác chưa tính.

| Kịch bản (2 vCPU) | Thấp | Cơ sở | Cao |
|---|---|---|---|
| Demo | 12% | 18% | 31% |
| Trần contract (search 50, booking 10, event 5 mỗi giây), ES bình thường | 28% | 50% | 111% |
| Trần contract, `ANY` qua B1 | 28% | 51% | 121% |

Tài khoản B đã dùng hết 8 vCPU nên Máy 6 không nâng tại chỗ được. Đo thấy thiếu CPU thì chuyển Elasticsearch sang máy mới ở tài khoản C, lấy 2 trong 4 vCPU dư (tranh với việc nâng Máy 4 - DR-19) và **phải hỏi người dùng**.

### 2.2. Giám sát trên GCP

Cloud Monitoring và Cloud Logging là dịch vụ quản lý của GCP. Ops Agent chạy trên Máy 1, 2 và 6 của PP. Máy 3 dùng số đo VM mặc định và bổ sung agent nếu cần thu log frontend. Chủ Máy 4 và 5 phối hợp thu thập tín hiệu chung. D05 §3.2 dự trù 0.03 vCPU cho agent trên Máy 6. Bảng RAM chưa tách phần agent. Khi có VM Compute Engine ở GĐ2 hoặc GĐ3, đo riêng agent và tổng máy để thay giả định CPU và bổ sung phần RAM trước khi chốt ngưỡng. Xem [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]].

## 3. Ổ đĩa

| Máy | Cần | Ghi chú |
|---|---|---|
| 4 | Dành dung lượng cho log Kafka | Forum D02 §4 "decent storage space for Kafka"; tài liệu nguồn chưa ghi dung lượng → đề xuất đặt retention theo giờ và giới hạn byte, chốt số ở GĐ3 (DR-17) |
| 6 | Dữ liệu PostgreSQL + WAL, index Elasticsearch | Docker volume; snapshot ổ đĩa trước ngày demo; `pg_dump` mỗi đêm ra bucket R2 private `pp-db-backups` **ngoài Máy 6** (D15 V1; PQ-50 của PLAN-M1-02 đã đóng). `vm.max_map_count` cho Elasticsearch |
| Còn lại | Image + log container | Giới hạn log driver để không đầy đĩa |

## 4. Thứ tự khởi động

```mermaid
flowchart LR
    S1["1. Máy 6<br/>PostgreSQL, Redis, Elasticsearch"] --> S2["2. Máy 4<br/>Kafka, Eureka"]
    S2 --> S3["3. Máy 5<br/>PMS"]
    S3 --> S4["4. Máy 1, 2<br/>service"]
    S4 --> S5["5. Máy 4<br/>Gateway nhận traffic"]
    S5 --> S6["6. Máy 3<br/>Frontend"]
    style S1 fill:#6C3483,stroke:#4A235A,color:#ffffff
    style S6 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

Mỗi service phải tự thử lại khi Kafka, Eureka hay DB chưa sẵn sàng, vì máy được bật/tắt theo lịch và không có thứ tự đảm bảo giữa các VM. Dùng `restart: always` và healthcheck trong Compose.

## 5. Câu hỏi mở

Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|📋 Pending Questions]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Data Storage Strategy]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/07-source-review|Source Review]]
