---
id: PLAN-M1-02
design: D15
tags: [planning, milestone-1, design-walkthrough, deployment, devops, pps]
aliases: [D15 Walkthrough, Deployment View Walkthrough]
status: Draft
created: 2026-11-26
---
# 🚀 D15 - Deployment View - Walkthrough

> [!abstract] Tóm tắt
> D15 đặt mọi container của Provider Portal lên 10 VM của phương án A và chốt phần cấu hình mà D05, D06, D07, D09 để lại. **Đã chốt** (Tran Dinh Hai, 2026-11-26): V1 backup R2 private mỗi đêm có bucket lock và snapshot trước demo, V2 `lc_ctype`, V3 tên biến kho, V5 TLS mọi chặng của PP (phần trên Máy 4 dùng chung CP đồng ý 2026-11-28, K78). **Đã chốt** V4 (Tran Dinh Hai, 2026-11-28): giám sát bằng Cloud Monitoring, Cloud Logging và Ops Agent trên Máy 1, 2, 6 theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09 GCP Observability]] của Tran Nhat Minh; Team Meeting 2026-11-28 bỏ Prometheus, Grafana. **Team duyệt** V6 → V12 (2026-11-28, PQ-63). Sơ đồ chính thức: [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment]]. Lý do: [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11]]. Mọi số RAM, CPU, thời gian là ước tính, đo ở GĐ2. Bốn view làm việc (02 → 05) tách sơ đồ chính thức thành từng câu hỏi: mạng, Máy 6, backup, thứ tự bật. D15 không sửa tài liệu của người khác; việc cần họ cập nhật ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/01-d15-deployment-view-handoff#7. Đề nghị cập nhật tài liệu của người khác|HO-M1-11 §7]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index|D15 Index]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]] · [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào và trạng thái quyết định]] |
| 2 | [[#2. Phân bổ máy và instance]] |
| 3 | [[#3. Máy 6 - cấu hình kho dữ liệu]] |
| 4 | [[#4. Mạng, TLS và cửa vào]] |
| 5 | [[#5. Backup và khôi phục]] |
| 6 | [[#6. Quan sát]] |
| 7 | [[#7. Compose, image và thứ tự bật]] |
| 8 | [[#8. Kubernetes]] |
| 9 | [[#9. Drill và bằng chứng]] |
| 10 | [[#10. Độ phủ requirement]] |
| 11 | [[#11. Tác động tới các design sau]] |
| 12 | [[#12. Chuẩn bị vấn đáp]] |
| 13 | [[#13. Câu hỏi mở]] |

## 1. Đầu vào và trạng thái quyết định

| Đầu vào | Dùng ở D15 | Trạng thái |
|---|---|---|
| Phương án A, 10 VM, 3 tài khoản, mạng 10.10 / 10.20 / 10.30 | Khung node của sơ đồ | ✅ PQ-104 |
| D05: 15 PostgreSQL + 4 Redis + ES ở Máy 6, port, RAM, `cpus`, `cpu_shares` | §3 | ✅ bố trí (PQ-44, PQ-119) · ✅ số (PQ-62, ước tính, đo ở GĐ2) |
| D06: Kafka, SASL/SCRAM qua TLS, retention, khôi phục bản sao | §4, §5 | ✅ PQ-52 |
| D07: Gateway, Discovery, Token Revocation Store, E1, E2 | §4 | ✅ E1 → E13 (phần khác PQ-61, 2026-11-28) |
| D08: id container, kho theo service | Id trên sơ đồ | 🟡 v2 chờ review |
| D09: nginx x 1 ở Máy 3, `config.json` lúc chạy, CSP | §2, §4 | ✅ PQ-58 (2026-11-28) |
| PLAN-M2-01: phân bổ service (§1), ma trận luồng N1 → N12, thứ tự bật, drill T01 → T12 | §2, §4, §7, §9 | 📝 đề xuất của plan |
| CP K62: PMS là client của broker Kafka trên Máy 4 của từng squad | Quan hệ PMS → Kafka | CP nhận 2026-11-25; chờ Squad 10 (PQ-114) |

**Luật chốt của D15** (người dùng đặt 2026-11-26): tra repo trước, Minh hoặc Bách có đề xuất thì theo, không có thì chọn phương án an toàn nhất, ghi lý do và phương án đã loại. Áp dụng cho năm điểm V1 → V5:

| Điểm | Có đề xuất? | Chọn |
|---|---|---|
| V1 nơi và chu kỳ backup | Minh, PQ-50 (`33d7677`) | Theo Minh |
| V2 `lc_ctype` | Minh chỉ ghi "kiểm bằng `show_trgm`", không có giá trị | An toàn nhất: `C` cho collate, `en_US.UTF-8` cho ctype |
| V3 tên biến kho | Không | Một mẫu tên cho mọi kho |
| V4 nơi đặt công cụ đo | Không (D05 §9.5 ghi "chưa có chỗ") | An toàn nhất: managed, không lấy tài nguyên của hệ thống |
| V5 TLS nội bộ | Minh (Kafka, D06 §8); D07 (Redis, Eureka, ES) | Nối hai đề xuất: TLS mọi chặng; phần trên Máy 4 dùng chung CP đồng ý 2026-11-28 (K78) |

## 2. Phân bổ máy và instance

![[technical-documents/c4/08-deployment-provider-portal.excalidraw]]

| Máy | Instance | Vì sao ở đây |
|---|---|---|
| Máy 1 | Account 1/2, Booking 1/2, Search 1/2, Catalogue, Rating | Account, Booking hai máy đã chốt; Catalogue cùng nhóm phòng với Search |
| Máy 2 | Account 2/2, Booking 2/2, Search 2/2, Event Notification, PMS Integration | PMS Integration tách khỏi Catalogue để mất Máy 1 vẫn còn luồng PMS |
| Máy 3 | Web Server (nginx) x 1 | DEP-U03; D09 |
| Máy 4 | Edge Proxy x 1, API Gateway x 1, Discovery x 2, Kafka x 1 (+ phần của CP) | DEP-U04 |
| Máy 5 | Shared PMS | DEP-U05; PP đề xuất Squad 9 host (PQ-113) |
| Máy 6 | 15 PostgreSQL, 4 Redis, 1 Elasticsearch | PQ-119 (d) |

Mỗi máy backend chạy 5 instance, khoảng 4.5 / 8 GB RAM (PLAN-M2-01 §2, ước tính). Tắt cả Máy 1 thì Account, Booking, Search còn chạy ở Máy 2, Catalogue và Rating trả `503` có kiểm soát (drill T06). Catalogue, Rating, Event Notification, PMS Integration chỉ có một instance nên Gateway bảo vệ chúng bằng circuit breaker theo instance (D07 E7, SDD §10): máy tắt thì trả `503` ngay, không chờ timeout, và tự thử lại khi máy lên; giữa các service chỉ có Kafka. Đây là V6, team duyệt 2026-11-28 (PQ-63, gồm Search hai máy).

## 3. Máy 6 - cấu hình kho dữ liệu

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/03-machine-6-data-view.excalidraw]]

Phần này đưa D05 §2, §3, §12 vào cấu hình Compose. Số liệu là ước tính của D05, team PP duyệt 2026-11-30 (PQ-62), không phải số D15 tự đặt; đo ở GĐ2.

| Hạng mục | Giá trị | Nguồn |
|---|---|---|
| PostgreSQL `initdb` | `--encoding=UTF8 --lc-collate=C --lc-ctype=en_US.UTF-8`; image `postgres` bản Debian, không dùng `-alpine` | ✅ V2 |
| Kiểm chữ Thái | `SELECT show_trgm('โรงแรม');` ở GĐ2. Có trigram thì giữ; không có thì ghi lại, `LIKE` vẫn đúng | V2, D05 §7.2 |
| PostgreSQL mỗi instance | `shared_buffers` 64 MB, `max_connections` 30, `jit = off`, `max_parallel_workers_per_gather = 0`, `autovacuum_max_workers = 1`, `ssl = on` | D05 §3.1, §3.2; V5 |
| Giới hạn container | RAM 300 MB mỗi PostgreSQL, 100 MB mỗi Redis, 1 GB Elasticsearch (heap 512 MB); `cpus` và `cpu_shares` theo bảng D05 §3.2 | ✅ D05, PQ-62 |
| Healthcheck | 30 s; `pg_isready`, `redis-cli ping`, `_cluster/health` | D05 §3.2 |
| Redis | User `default` tắt, user ACL theo SDD §7; Token Revocation Store bật AOF `appendfsync always` | D07 |
| Elasticsearch | Image đời **9.x**, cùng đời client của Spring Boot 4.2 (ghi 2026-12-12); `node.processors: 1`, tắt monitoring và ML, HTTPS, user chỉ quyền `pp-rooms-*`; máy chủ đặt `vm.max_map_count=262144` | D05 §2.2, §3.2, §12 |
| Flyway | Mỗi datasource một user migration riêng, chạy khi service khởi động | D05 §2.1 |
| Volume | Mỗi kho một Docker volume có tên | D05 §9.2 |

Thứ tự bật trong Máy 6: PostgreSQL → Redis, Elasticsearch. Service ở Máy 1, 2 không chờ Máy 6 mà tự thử kết nối lại (§7).

**Tải thêm lên Máy 6** (AGENTS §6.4, quy tắc 2): V4 thêm Ops Agent trong hệ điều hành Máy 6 (theo Rationale 09). Bảng RAM của D05 §3.1 (~6.6 / 8 GB) chưa gồm agent; RAM, CPU của agent đo ở GĐ2/GĐ3 rồi mới chốt ngưỡng (PLAN-M2-01 §2.2, Rationale 09 §5). CPU của agent tạm tính trong dòng 0.03 vCPU của D05 §3.2 (giả định). Job backup chỉ chạy ban đêm, ngoài giờ demo. V5 thêm TLS cho kết nối DB và Redis: pool giữ kết nối lâu nên handshake hiếm, mã hóa dữ liệu với lưu lượng cỡ demo là không đáng kể (ước tính, đo ở GĐ2). V1 chạy `pg_dump` lần lượt ngoài giờ demo, đúng như D05 §3.2 đã giả định.

## 4. Mạng, TLS và cửa vào

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/02-network-entry-view.excalidraw]]

| Cửa | Mở cho | Ghi chú |
|---|---|---|
| Máy 3: 443 (80 chuyển sang 443) | Internet | `app-pp.<domain>`, chứng chỉ công khai; IP tĩnh |
| Máy 4 Edge Proxy: 443 | Internet | Chia theo hostname: `api-pp` → Gateway PP, `api-cp` → Gateway CP (V7, CP đồng ý K76, K77). `api-pp`: proxy mở TLS, chuyển IP thật qua `X-Forwarded-For`, Gateway chỉ tin `TRUSTED_PROXY_CIDRS`. `api-cp`: chuyển thẳng theo SNI, bật PROXY protocol, Gateway CP tự giữ chứng chỉ |
| Máy 1, 2, 6 | Không mở ra internet | Không có IP công khai; ra ngoài qua Cloud NAT (V8) |
| SSH 22 | Chỉ dải IAP `35.235.240.0/20` | Quản trị qua IAP TCP forwarding (`gcloud compute ssh --tunnel-through-iap`), quyền `roles/iap.tunnelResourceAccessor`. Không mở SSH ra internet vì Máy 1, 2, 6 không có IP công khai |
| Máy 5 | Không mở ra internet | Cần đường ra để kéo image và nối Kafka của Squad 10 (PM4): IP ngoài hoặc Cloud NAT của tài khoản C, chốt cùng PQ-107, PQ-113 |
| Chứng chỉ công khai | - | Let's Encrypt kiểu DNS-01 qua Cloudflare, vì Máy 4 chỉ mở 443 nên HTTP-01 không dùng được; cần token DNS (PQ-106) |
| CSP của Web Server | - | `connect-src` tới `api-pp.<domain>`, `img-src` tới domain ảnh R2 (trình duyệt tải ảnh thẳng từ R2, D08) |

| Chặng | Giao thức | Port |
|---|---|---|
| Edge Proxy → Gateway | HTTP trong cùng máy | Cổng nội bộ |
| Gateway → service | HTTPS, CA nội bộ | Port service, chốt ở GĐ2 |
| Service, Gateway → Discovery | HTTPS + credential | 8761 |
| Service, CP, PMS → Kafka | `SASL_SSL` | 9093 |
| Service → PostgreSQL | JDBC `sslmode=verify-full` | 5411 → 5425 |
| Service, Gateway → Redis | RESP qua TLS | 6381 → 6384 |
| Search → Elasticsearch | HTTPS | 9200 |

**CA nội bộ** (V5): một CA cho squad PP, khóa CA không nằm trên VM nào. Mỗi máy một chứng chỉ ghi IP nội bộ của máy. CP và PMS chỉ cần tin CA này khi nối Kafka Máy 4; Kafka dùng chung với CP nên cách cấp chứng chỉ cho broker cần CP đồng ý. CP đồng ý ngày 2026-11-28 (K78): dùng CA của PP, CP để CA trong truststore riêng chỉ cho Kafka và Eureka; PP gửi file PEM của CA khi tạo xong và báo trước khi đổi CA hoặc chứng chỉ broker.

Firewall theo ma trận N1 → N12 của [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security#2. Ma trận luồng (góc nhìn PP)|PLAN-M2-01 §2]], D15 đề xuất đổi port Kafka từ 9092 sang **9093** vì dùng `SASL_SSL` (CP đồng ý 2026-11-28, K78; ma trận trong PLAN-M2-01 đã cập nhật 2026-11-29). Trình duyệt gọi thẳng `api-pp.<domain>` (PQ-118 (a), theo D07 E2).

## 5. Backup và khôi phục

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/04-backup-restore-view.excalidraw]]

**V1 (✅):**

| Hạng mục | Giá trị |
|---|---|
| Nơi lưu | Bucket R2 private `pp-db-backups`, khác hai bucket ảnh |
| Quyền và chống xóa | Token R2 không có quyền "chỉ ghi": key của Máy 6 là Object Read & Write, chỉ cho bucket `pp-db-backups`. Chống xóa bằng **bucket lock** giữ 8 ngày, nên máy bị chiếm cũng không xóa hay ghi đè được bản còn trong hạn. Key khôi phục giữ ngoài VM. GĐ1 thử thêm credential tạm chỉ cho `PutObject` |
| `pg_dump` | Mỗi đêm, lần lượt 15 instance, định dạng custom (`-Fc`), tên file theo ngày, dùng user migration của từng datasource. **Lifecycle** xóa bản cũ hơn 8 ngày (còn khoảng 7 bản) |
| Cảnh báo | Bản mới nhất cũ hơn 26 giờ thì cảnh báo; nếu không, job chết quá 8 ngày là lifecycle xóa hết bản cũ |
| Snapshot | Snapshot ổ đĩa Máy 6 trước mỗi lần demo, phỏng vấn |
| RPO | Tới 24 giờ khi hỏng đĩa; không mất gì khi chỉ container hoặc VM khởi động lại (volume còn) |
| Kiểm | Mỗi tuần khôi phục thử một `*_global` vào DB phụ trên máy cá nhân, không chạy trên Máy 6 để khỏi tốn RAM (đề xuất drill của D05 §12) |

**V11 - khi mất Máy 6 (✅ PQ-63, 2026-11-28):** M2 không có quy trình dựng lại Máy 6. Thiết kế chỉ bảo đảm luôn có một bản dữ liệu ở ngoài GCP (V1). Máy 6 hỏng thì Provider Portal dừng: API cần dữ liệu trả `503` kèm `Retry-After` (BE-U07, D07 §4.4). Máy 6 là điểm lỗi đơn đã chấp nhận ở Rationale 04.

## 6. Quan sát

**V4 (✅ Tran Dinh Hai chốt 2026-11-28 theo đề xuất của Tran Nhat Minh ở Rationale 09 (2026-11-27); ngưỡng duyệt 2026-11-30, PQ-62):**

| Phần | Cách làm |
|---|---|
| Thu thập | Ops Agent trong hệ điều hành Máy 1, 2, 6 nhận số đo ứng dụng qua OTLP trên host và gom log Docker có cấu trúc. Máy 3 dùng số đo VM có sẵn, thêm agent nếu cần log frontend; Máy 4, 5 dùng chung: chủ tài khoản C cài một Ops Agent mỗi máy, số đo vào project C; thành viên CP có quyền Monitoring Viewer, Logs Viewer; log mang tên container (CP K79) |
| Lưu và xem | Cloud Monitoring (số đo, dashboard, cảnh báo) và Cloud Logging (tra log theo `X-Request-Id`, `correlationId`), dịch vụ quản lý của GCP nên không chiếm VM nào. Số đo ứng dụng và log có thể tính phí theo mức dùng, kiểm ở GĐ1 |
| Cảnh báo máy | CPU (có sẵn, không cần agent), RAM, đĩa Máy 6 (qua Ops Agent) cảnh báo bằng Cloud Monitoring theo ngưỡng D05 §9.5 |
| Cảnh báo backup | Bản backup mới nhất cũ hơn 26 giờ (V1) |
| Cảnh báo đối soát PMS | Cảnh báo từ log trên project C: Booking Relay ở Máy 5 có khóa chờ kết quả quá 30 phút (D18-6). Chủ tài khoản C tạo policy (CP K79) |
| SLO (D02 §5.4) | 99% search trả trong 2 s; outcome booking tới CP trong 30 s; không mất `rs.booking.outcome` (tuổi outbox) |
| Dữ liệu ra ngoài | Log không chứa mật khẩu, token, email, số điện thoại; khóa log bằng `X-Request-Id`, `correlationId` |

Ngưỡng cụ thể (CPU 70% / 85%, p95 search, tuổi outbox) là ngưỡng của D05, team PP duyệt 2026-11-30 (PQ-62); hiệu chỉnh sau khi đo ở GĐ2.

## 7. Compose, image và thứ tự bật

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/05-startup-release-view.excalidraw]]

**V9, V10 (✅ PQ-63):**

| Hạng mục | Cách làm |
|---|---|
| File | Một `compose.yaml` cho mỗi máy: `machine-1` → `machine-6`; chạy được chung trên một máy ở GĐ2. Máy 4 tách phần chung (Kafka, Eureka, Edge Proxy, ACL, quota) ở repo chung của squad, sửa qua PR hai team review, và file Gateway riêng mỗi team (CP K80) |
| Restart Máy 4 | Phần chung do chủ tài khoản C (hoặc người hai team chỉ định) restart, báo nhóm Messenger của squad trước 30 phút, không restart khi team kia demo hay phỏng vấn; đổi cấu hình nginx dùng `nginx -s reload`. Gateway mỗi team tự restart (CP K80) |
| Container | Giới hạn RAM và CPU, healthcheck 30 s, `restart: always`, log driver giới hạn dung lượng |
| Secret | File `.env` trên VM, quyền đọc hạn chế; tên biến ở [[technical-documents/devops/00-index\|DevOps registry]] (V3) |
| Image | GitHub Actions build `linux/amd64`, đẩy lên GitHub Container Registry; VM kéo bằng token chỉ đọc (PQ-108) |
| Thứ tự bật | Máy 6 → Máy 4 (Kafka, Eureka) → Máy 5 → Máy 1, 2 → Gateway nhận traffic → Máy 3. Service tự thử lại khi DB, Kafka, Eureka chưa lên |
| Cập nhật | Máy 2 trước, Máy 1 sau, để Account và Booking luôn còn một instance; lùi bằng tag image cũ |
| Tương thích | Trong lúc cập nhật, hai phiên bản cùng chạy trên một DB và một bộ topic: migration Flyway phải tương thích ngược một phiên bản (thêm cột trước, xóa ở bản sau); envelope Kafka giữ được `version` cũ |

## 8. Kubernetes

**V12 (✅ PQ-63; go/no-go ở PQ-109):** không vẽ sơ đồ riêng. Nếu PQ-109 cho go ở cuối GĐ5, k3s giữ đúng phân bổ của §2: server ở Máy 4, agent ở các máy còn lại, `nodeSelector` theo `machine` và `team`, taint ở Máy 3, 4, 5, 6, Traefik tắt để Gateway là cửa vào duy nhất, Kafka là StatefulSet một broker ghim Máy 4, DB ghim Máy 6. Chi tiết và điều kiện ở [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus|PLAN-M2-01 06]].

## 9. Drill và bằng chứng

D15 không thêm drill mới; các drill sau chứng minh thiết kế này:

| Drill | Chứng minh |
|---|---|
| T01, T02, T04, T06 | Instance đặt trên hai máy (V6) |
| T03 | Discovery credential theo service |
| T05 | Kafka dừng rồi lên, outbox gửi lại |
| T08 | Chỉ thấy 80/443 của Máy 3 và 443 của Máy 4; SSH chỉ qua IAP (V7, V8) |
| T10 | Dựng lại một máy từ GitHub (V9, V10) |
| T11 | Không có secret trong lịch sử Git (V3) |
| Đề xuất D05 §12 | Khôi phục `*_global` từ backup (V1); làm ES chậm |

## 10. Độ phủ requirement

| Requirement | Cách D15 đáp ứng |
|---|---|
| DEP-M01 | 10 VM nối mạng qua peering |
| DEP-M02 | Mọi service, DB, cache, frontend chạy trong Docker |
| DEP-U01 | Máy 1 → 5 cho PP; thêm Máy 6 |
| DEP-U02 | Service ở Máy 1, 2; DB ở Máy 6 (cho phép theo DEP-U02, PQ-103) |
| DEP-U03 | Frontend ở Máy 3, tách backend |
| DEP-U04 | Kafka, Gateway, Discovery ở Máy 4 dùng chung |
| DEP-U05 | PMS ở Máy 5 dùng chung |
| DEP-U06 🎁 | k3s theo V12, chỉ khi go |
| BE-U06, BE-U07, BE-U08, PP-BOOK-U01, PP-LOGIN-U06 | Discovery x 2, instance hai máy, Gateway breaker |
| Rubric M2 Deployment Excellent | Kafka ở máy riêng khỏi FE/BE; Gateway, Discovery tách FE/BE; backend ở ≥ 2 máy |

## 11. Tác động tới các design sau

| Design / việc | Phải làm |
|---|---|
| D17 | Dùng §2 (ví dụ scalability, resilience khi mất Máy 1), §5 (RPO 24 giờ), §6 (SLO) và Rationale 11 §4 |
| D14 | Luồng failover vẽ theo instance đặt ở §2 |
| PLAN-M2-01 | GĐ1 kiểm giá Cloud NAT và phí Cloud Monitoring, Cloud Logging; GĐ2 đo RAM, CPU (gồm Ops Agent), `show_trgm`; GĐ3 khai báo đủ biến V3 |
| DevOps registry | Đã thêm biến V3 (đề xuất); chốt giá trị không bí mật ở GĐ3 |
| CP (✅ K76 → K80, 2026-11-28) | Edge Proxy chia 443 (`api-cp` theo SNI, PROXY protocol), CA của PP cho Kafka 9093 và Eureka chung, Ops Agent và Compose của Máy 4, 5 |

## 12. Chuẩn bị vấn đáp

| Question | Answer |
|---|---|
| Why six machines when the requirement lists five? | *"DEP-U02 lets databases sit on the backend machines, but it does not forbid a separate one. With fifteen PostgreSQL instances, a sixth machine keeps the backend machines small, and losing Machine 1 does not lose any data."* |
| What happens if Machine 6 dies? | *"The Provider Portal stops, and we say so openly: Machine 6 is a single point of failure we accepted. The data is not lost, because every night a backup goes to a private bucket outside Google Cloud that nobody can delete for eight days."* |
| Why are backups outside Google Cloud? | *"Our biggest risk is a free-trial account being locked. If the backups lived in the same account, we would lose both at once."* |
| Why encrypt traffic inside a private network? | *"The Gateway sends tokens and partner keys to the services, and the services send database passwords. One internal certificate authority covers every link, so we never have to argue which link is safe without it."* |
| Why not run Prometheus and Grafana yourselves? | *"No machine has room for them: Machine 4 is near its memory limit, and the spare CPU in the shared account is kept for moving Elasticsearch. We use Google Cloud Monitoring and Cloud Logging, which run outside our VMs. A small Ops Agent on Machines 1, 2 and 6 sends memory, disk, application metrics and logs."* |
| How do you update without downtime? | *"We update Machine 2 first, then Machine 1. Account and Booking always keep one instance, and the gateway's breaker moves traffic to it."* |

## 13. Câu hỏi mở

Không ghi câu hỏi ở note này: xem (PQ-62 về ngưỡng đã đóng 2026-11-30) trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|📋 Pending Questions]] và PQ-107, PQ-108, PQ-109, PQ-110, PQ-113, PQ-117 trong [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|sổ PLAN-M2-01]].

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment - Provider Portal]]
- [[design-rationales/architecture-design-rationales/11-deployment-view-rationale|Rationale 11]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage Strategy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security & Resilience]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|PLAN-M2-01 Service Placement]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/00-index|HO-M1-11]]
