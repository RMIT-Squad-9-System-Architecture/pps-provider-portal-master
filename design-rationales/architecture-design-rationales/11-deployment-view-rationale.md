---
tags: [design-rationale, architecture, deployment, devops, backup, observability, milestone-1, milestone-2, pps]
aliases: [Deployment View Rationale, Rationale D15, Rationale 11]
status: approved
created: 2026-11-26
updated: 2026-12-25
---
# 🚀 Deployment View (D15) - Design Rationale

> [!abstract] Tóm tắt
> **Bản v2 (2026-12-14): hạ tầng Oracle** (PQ-121); các quyết định đổi so với v1 ở §0. Ghi lý do của D15, sơ đồ deploy chính thức cho Milestone 2. **Đã chốt** (Tran Dinh Hai, 2026-11-26): V1 - backup vào bucket R2 private, `pg_dump` mỗi đêm, bucket lock 8 ngày, snapshot ổ đĩa trước mỗi lần demo (theo đề xuất của Tran Nhat Minh ở D05); V2 - PostgreSQL `UTF8`, `LC_COLLATE=C`, `LC_CTYPE=en_US.UTF-8`; V3 - tên biến kho dữ liệu trong DevOps registry; V5 - TLS cho mọi kết nối đi qua VM trong phần của PP (phần trên Máy 4 dùng chung CP đồng ý 2026-11-28, K78). **Đã chốt** V4 (Tran Dinh Hai, 2026-11-28): giám sát theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09 GCP Observability]] của Tran Nhat Minh (Cloud Monitoring, Cloud Logging, Ops Agent trên Máy 1, 2, 6); Team Meeting 2026-11-28 bỏ Prometheus, Grafana khỏi design (#96). **Team duyệt** V6 → V12 ngày 2026-11-28 (PQ-63): theo đề xuất, V6 thêm circuit breaker cho service một instance, V11 chỉ giữ bản backup ngoài GCP. **CP đồng ý** phần trên Máy 4, 5 dùng chung ngày 2026-11-28 (K76 → K80): Gateway riêng, Eureka chung, Edge Proxy chuyển thẳng `api-cp` theo SNI, CA của PP, Ops Agent do chủ tài khoản C cài, phần chung của Compose ở repo chung của squad. Hai điểm V2, V5 chưa có đề xuất của Minh hay Bách nên chọn phương án an toàn nhất. Phân bổ máy và phương án A giữ nguyên như PLAN-M2-01. Mọi con số chưa đo. D15 không sửa tài liệu của người khác; việc cần họ cập nhật ở HO-M1-11 §7.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · ← Prev [[design-rationales/architecture-design-rationales/08-booking-service-component-rationale|Booking Service Component]]


## 0. Bản v2 (2026-12-14): hạ tầng Oracle

Hạ tầng đổi từ GCP sang Oracle Cloud (PQ-121, [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Rationale 05]] H8 → H11). Container, cổng, TLS và cách đặt dữ liệu giữ nguyên v1. Bảng dưới ghi các quyết định đổi; các mục còn lại của V1 → V12 giữ nguyên, riêng chữ "ngoài GCP" đọc là "ngoài cloud".

| Mục v1 | v2 | Nguồn |
|---|---|---|
| Phương án A, 10 VM GCP | 10 VM VM.Standard.A1.Flex (ARM64), Singapore và Singapore West, một môi trường main | PQ-121, PQ-122 |
| V4 Cloud Monitoring, Cloud Logging, Ops Agent | Chờ PQ-124: đề xuất giám sát có sẵn của Oracle (Oracle Cloud Agent cho số đo VM, custom metrics, Alarms, Logging), không tự dựng thêm ([[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]] §0) | PQ-124 |
| V8 Cloud NAT, SSH qua IAP | Internet Gateway của VCN cho đường ra; Máy 1, 2, 6 chỉ nhận SSH cổng 22 (chỉ nhận khóa) và UDP 41641 của Tailscale; các VM gọi nhau qua Tailscale (chốt 2026-12-14) | PQ-125 |
| V10 build `linux/amd64` | Build `linux/arm64`, tag theo commit SHA; CI xanh mới merge; rolling deploy Máy 1 rồi Máy 2, health check, tự quay về bản trước; migration chỉ thêm; đóng băng 10/01 | HO-M2-01 §4.1 (R2 → R8) |
| Trần 8 vCPU mỗi tài khoản trial | Quota tài khoản PP: chỉ A1, 4 OCPU, 24 GB, 200 GB; không đóng tiền | PQ-123 |

PQ-125 đã chốt Tailscale (2026-12-14); SSH vẫn đi qua IP public (cổng 22, chỉ nhận khóa) cho team và GitHub Actions, nên nhãn đường vào Máy 1, 2, 6 trên sơ đồ ghi "no inbound except SSH, Tailscale".

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định và đề xuất]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái phê duyệt]] |

## 1. Bối cảnh

D15 (S1-30, issue #79) vẽ sơ đồ deploy chính thức bằng Excalidraw (AGENTS §3a, §3f.7) và chuyển các việc mà D05, D06, D07, D09 để lại cho D15 thành cấu hình cụ thể. Deployment chỉ chấm ở Milestone 2 (DEP-U01 → DEP-U06). Ở Milestone 1, D15 là đầu vào cho D17 (ví dụ scalability, resilience) và cho GĐ2, GĐ3 của [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01]].

Những điểm sau đã chốt từ trước và D15 không mở lại:

| Đã chốt | Nguồn |
|---|---|
| Phương án A: 10 VM trên 3 tài khoản GCP Free Trial, region asia-southeast1 | PQ-104, [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Rationale 05]] |
| Mọi kho của PP ở Máy 6: 15 PostgreSQL, 4 Redis, 1 Elasticsearch, không standby | PQ-44, PQ-119 (d), [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]] |
| Account, Booking chạy trên cả Máy 1 và Máy 2 | Tài liệu VM 25/11, PLAN-M2-01 §1 |
| Docker Compose trước, k3s chỉ ở GĐ6 khi Compose đã ổn | PLAN-M2-01, 2026-11-25 |
| Kafka một broker dùng chung CP; Máy 4 chung Kafka + Gateway + Discovery | D03 R13, Forum D02, CP K09, K51 |
| E1, E2 của D07: Token Revocation Store fail-closed; token trong bộ nhớ và cookie HttpOnly | Tran Dinh Hai 2026-11-25 |
| PMS là client của broker Kafka trên Máy 4 của từng squad | PP PM4, CP K62 (2026-11-25); Squad 10 chưa xác nhận (PQ-114) |

Năm điểm D15 phải chốt (AGENTS §6.3 #8): nơi và chu kỳ backup, `lc_ctype` cho chữ Thái và tên biến DevOps (ba phần của PQ-50), nơi đặt công cụ đo (phần của PQ-62), có bật TLS nội bộ hay không (D07 §12). Ngày 2026-11-26 người dùng đặt luật cho D15: tra repo xem Minh hoặc Bách đã đề xuất chưa, có thì theo, không có thì chọn phương án an toàn nhất. Kết quả tra: Minh đề xuất backup ở PQ-50 (commit `33d7677`) và Kafka SASL/SCRAM qua TLS ở D06 §8; Bách chưa đề xuất điểm nào; nhánh `feature/minh/m2-01-deployment` chưa có commit.

## 2. Quyết định và đề xuất

| # | Nội dung | Vì sao | Trạng thái |
|---|---|---|---|
| V1 | Backup vào bucket **R2 private riêng** `pp-db-backups` (không dùng hai bucket ảnh public-read). `pg_dump` từng instance **mỗi đêm**, chạy lần lượt ngoài giờ demo, tên file theo ngày. **Bucket lock 8 ngày** chặn xóa và ghi đè, lifecycle xóa bản cũ hơn 8 ngày (còn khoảng 7 bản), cảnh báo khi bản mới nhất cũ hơn 26 giờ. Snapshot ổ đĩa Máy 6 **trước mỗi lần demo** | Theo đề xuất của Minh. Backup nằm **ngoài GCP** nên vẫn còn khi tài khoản B bị khóa, rủi ro lớn nhất trong [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills\|08 Risks]]. R2 không có token "chỉ ghi" (Object Read & Write vẫn xóa được), nên chống xóa bằng bucket lock: máy bị chiếm cũng không xóa hay ghi đè được bản còn trong hạn khóa. Lifecycle xóa theo tuổi, nên phải có cảnh báo tuổi backup để job chết không làm mất hết bản cũ | ✅ Tran Dinh Hai 2026-11-26 (PQ-50) |
| V2 | PostgreSQL `initdb` với `--encoding=UTF8 --lc-collate=C --lc-ctype=en_US.UTF-8`. GĐ2 kiểm bằng `SELECT show_trgm('โรงแรม')` | `LC_COLLATE=C` không đổi thứ tự khi glibc lên phiên bản mới, nên không làm hỏng index; D05 đã sắp xếp bằng `COLLATE "C"`. `en_US.UTF-8` có sẵn trong image `postgres` chính thức bản Debian (không dùng bản `-alpine` vì musl khác glibc), và các locale UTF-8 của glibc thường phân loại ký tự giống nhau, nên `th_TH.UTF-8` không thêm được trigram Thái nào (giả định, kiểm ở GĐ2). Không sinh trigram thì `LIKE` vẫn đúng, chỉ chậm hơn (D05 §7.2) | ✅ Tran Dinh Hai 2026-11-26 (PQ-50) |
| V3 | Tên biến kho dữ liệu: `PP_DB_<DATASOURCE>_URL` / `_USERNAME` / `_PASSWORD`, user migration `PP_DB_<DATASOURCE>_MIGRATION_*`; Redis `PP_REDIS_<STORE>_*` (giữ `REVOCATION_REDIS_*` đã có); `PP_SEARCH_ES_*`; backup `PP_BACKUP_R2_*`; TLS `PP_INTERNAL_CA_CERT`; Kafka `PP_KAFKA_*`. Không có biến cho công cụ đo: Ops Agent cấu hình theo DevOps registry mục "Cấu hình giám sát GCP" (Rationale 09) | Một mẫu tên cho 15 datasource, đọc tên là biết kho nào; khai báo trước GĐ3 (AGENTS §4.4) | ✅ Tran Dinh Hai 2026-11-26 (PQ-50); bỏ `GRAFANA_CLOUD_*` ngày 2026-11-28 theo V4 |
| V4 | ⚫ *v1, thay ở §0 (v2: PQ-124).* Giám sát theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09 GCP Observability]] của Tran Nhat Minh: **Cloud Monitoring** cho số đo, dashboard và cảnh báo; **Cloud Logging** cho log Docker có `X-Request-Id` (HTTP) và `correlationId` (Kafka); **Ops Agent** trong hệ điều hành Máy 1, 2, 6, nhận số đo ứng dụng qua OTLP trên host. Máy 3 dùng số đo VM có sẵn; Máy 4, 5 dùng chung: chủ tài khoản C cài một Ops Agent mỗi máy, thành viên CP có quyền Monitoring Viewer, Logs Viewer, log mang tên container (CP K79, 2026-11-28). Không có Prometheus, Grafana trên VM hay dịch vụ ngoài | D15 không chọn công cụ riêng mà dùng đề xuất có sẵn của Minh, theo luật "có đề xuất của Minh, Bách thì theo". Dịch vụ quản lý của GCP không chiếm VM nào; các ngưỡng "Tay" của D05 §9.5 có Cloud Monitoring cảnh báo. Cái giá: RAM, CPU của Ops Agent chưa đo, bảng RAM của PLAN-M2-01 §2 chưa tách phần agent (Máy 6 ~6.6 GB trước khi có agent). Lịch sử: D15 v1 (2026-11-26) đề xuất Grafana Cloud + Alloy; Tran Nhat Minh chọn giám sát có sẵn của GCP ở Rationale 09 (2026-11-27); Team Meeting 2026-11-28 (#98) bỏ Prometheus, Grafana khỏi design; Tran Dinh Hai chọn theo Rationale 09 (2026-11-28) | ✅ Tran Dinh Hai chốt 2026-11-28 theo đề xuất của Tran Nhat Minh ở Rationale 09 (2026-11-27). Ngưỡng team PP duyệt 2026-11-30 (PQ-62) |
| V5 | **TLS cho mọi kết nối đi qua VM**, cấp bằng một CA nội bộ: Kafka `SASL_SSL` (9093), Redis TLS, Eureka HTTPS, Elasticsearch HTTPS, PostgreSQL `sslmode=verify-full`, Gateway → service HTTPS. Edge Proxy và Máy 3 dùng chứng chỉ công khai cho domain (PQ-106), cấp bằng Let's Encrypt kiểu DNS-01 qua Cloudflare vì Máy 4 chỉ mở 443 nên kiểu HTTP-01 không dùng được | Nối hai đề xuất có sẵn: SASL/SCRAM qua TLS của Minh (D06 §8) và TLS cho Redis, Eureka, Elasticsearch (D07, SDD §7). Mọi kết nối của PP đều qua mạng giữa các VM, và Gateway → Token Revocation Store đi qua peering giữa hai tài khoản. Bật cho tất cả thì không phải chứng minh từng kết nối không chở mật khẩu hay JWE | ✅ Tran Dinh Hai 2026-11-26 cho các chặng của PP · ✅ phần trên Máy 4 dùng chung (Kafka `SASL_SSL` 9093, TLS của Eureka chung, CA của PP) CP đồng ý 2026-11-28 (K78): CP để CA trong truststore riêng cho Kafka, Eureka; PP gửi file PEM của CA và báo trước khi đổi CA hoặc chứng chỉ broker |
| V6 | 10 instance: Máy 1 có Account, Booking, Search, Catalogue, Rating; Máy 2 có Account, Booking, Search, Event Notification, PMS Integration. Service chỉ có một instance (Catalogue, Rating, Event Notification, PMS Integration) được bảo vệ bằng **circuit breaker theo instance ở Gateway** (D07 E7, SDD §10): máy tắt thì breaker mở, Gateway trả `503` ngay kèm `Retry-After`, không chờ timeout, và tự thử lại khi máy lên. Giữa các service chỉ có Kafka nên không service nào treo vì máy kia tắt | Theo PLAN-M2-01 §1; Search hai máy theo contract (PQ-117) | ✅ Team PP 2026-11-28 (PQ-63); Search hai máy Minh đồng ý (PQ-117); circuit breaker thêm theo yêu cầu của team |
| V7 | **Edge Proxy** nginx trên Máy 4 nhận 443 và chia theo hostname cho Gateway PP, Gateway CP; trình duyệt gọi thẳng `api-pp.<domain>` (PQ-118 (a)). Proxy mở TLS cho `api-pp`; `api-cp` chuyển thẳng theo SNI và bật PROXY protocol để Gateway CP biết IP thật, Gateway CP tự giữ chứng chỉ (CP K77). Eureka chung: tên app có tiền tố `pp-` / `cp-`, mỗi team một user, đổi cấu hình Eureka server thì báo team kia trước (CP K76) | Hai Gateway chung một IP không cùng nghe 443 được; D07 E2 đã chọn (a) | ✅ Team PP 2026-11-28 (PQ-63) · ✅ CP đồng ý 2026-11-28 (K76, K77) |
| V8 | ⚫ *v1, thay ở §0 (v2).* **Cloud NAT** cho tài khoản B: Máy 1, 2, 6 không có IP công khai, chỉ đi ra ngoài; SSH quản trị qua **IAP TCP forwarding** (firewall chỉ mở cổng 22 cho `35.235.240.0/20`, quyền `roles/iap.tunnelResourceAccessor`) | Không có địa chỉ công khai thì không ai dò được DB, Redis; backup cũng đi đường này. Máy không có IP công khai thì không SSH thẳng từ IP thành viên được; IAP miễn phí và không mở cổng nào ra internet | ✅ Team PP 2026-11-28 (PQ-63); giá kiểm ở GĐ1 (PQ-107) |
| V9 | Một file Compose cho mỗi máy (`machine-1` → `machine-6`). Máy 4 tách hai phần (CP K80): phần chung (Kafka, Eureka, Edge Proxy, ACL, quota) ở một repo chung của squad, chỉ sửa qua PR có người của cả hai team review; chủ tài khoản C restart phần chung, báo nhóm squad trước 30 phút và không restart khi team kia demo; mỗi team một file Compose riêng cho Gateway của mình. Mỗi container có giới hạn RAM, `cpus`, `cpu_shares` (D05 §3.2), healthcheck 30 s, `restart: always`. Thứ tự bật: Máy 6 → Máy 4 → Máy 5 → Máy 1, 2 → Gateway nhận traffic → Máy 3. Service tự thử kết nối lại. Cập nhật Máy 2 trước rồi Máy 1; vì hai phiên bản chạy cùng lúc trên một DB, migration Flyway và envelope Kafka phải tương thích ngược một phiên bản (thêm trước, xóa ở bản sau) | Máy bật tắt theo lịch nên không có thứ tự chắc chắn giữa các VM (PLAN-M2-01 §4) | ✅ Team PP 2026-11-28 (PQ-63) · ✅ phần Máy 4 CP đồng ý (K80); số đo ở GĐ2 (PQ-62) |
| V10 | ⚫ *v1, thay ở §0 (v2: `linux/arm64`).* Image ở GitHub Container Registry, build bằng GitHub Actions `linux/amd64`, VM dùng token chỉ đọc | Dựng lại một máy từ GitHub (drill T10) | ✅ Team PP 2026-11-28 (PQ-63) (PQ-108) |
| V11 | Khi mất Máy 6: M2 **không có quy trình dựng lại Máy 6**. Thiết kế chỉ bảo đảm luôn có một bản dữ liệu ở ngoài GCP (V1: bucket R2 private, bucket lock 8 ngày). Máy 6 hỏng thì Provider Portal dừng: API cần dữ liệu trả `503` kèm `Retry-After` (BE-U07) | Máy 6 là điểm lỗi đơn đã chấp nhận ở Rationale 04 (không standby, PQ-44). Bản backup ở ngoài GCP giữ được dữ liệu cả khi tài khoản B bị khóa, là rủi ro lớn nhất của phương án A | ✅ Team PP 2026-11-28 (PQ-63) |
| V12 | Kubernetes không có sơ đồ riêng: k3s giữ đúng phân bổ này bằng `nodeSelector` (`machine`, `team`) và taint, theo [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus\|PLAN-M2-01 06]] | Một sơ đồ cho cả hai cách chạy; k3s là điểm cộng, có thể bỏ | ✅ Team PP 2026-11-28 (PQ-63); go/no-go ở PQ-109 |
| V13 | **CI chạy trên runner tự host ở Máy 3** (`pp-m3-runner`, từ 2026-12-23) cho 13 repo PP; biến repo `PP_RUNNER` chọn runner, không có biến thì về `ubuntu-latest`. Runner group chỉ cho repo PP; service giới hạn `MemoryMax=3G`, `CPUWeight=20`, `IOWeight=20` để nhường frontend; cache build nằm trên Máy 3; script dọn đĩa mỗi giờ | Gói Free của org hết 2.000 phút Actions ngày 2026-12-23 (CP dùng chung quota); phút runner tự host miễn phí. Máy 3 rảnh nhất và là ARM64 như image nên build không cần QEMU. Đo lại: một lần merge khoảng 4 phút, ngang runner GitHub ([[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index\|PLAN-M2-18]] R6) | ✅ Luong Chi Bach 2026-12-23 (PQ-1801 → PQ-1806) |

### V5: chuyển Eureka sang HTTPS bằng hai cổng (2026-12-25)

Tran Nhat Minh chốt bật TLS cho Eureka bằng PR riêng ngày 2026-12-25. Cách chuyển bằng hai cổng dưới đây là 📝 đề xuất khi cài đặt, chờ team review. Code ở nhánh `feature/minh/eureka-tls`, **chưa merge**, mặc định tắt. Hai peer mở HTTPS ở 28771, 28772 **cạnh** HTTP 8771, 8772; Gateway và 7 service chuyển sang HTTPS sau, theo từng lần deploy; khi mọi client đã chuyển mới đóng HTTP. Công tắc ở [[technical-documents/devops/00-index|DevOps registry]].

**Vì sao:** đổi giao thức ngay trên 8771, 8772 sẽ cắt mọi client chưa chuyển khỏi Eureka, mà client nằm ở ba máy và không deploy cùng một lúc được. **Đánh đổi:** trong lúc chuyển, HTTP vẫn mở nên mật khẩu Eureka của client chưa chuyển chỉ được mã hóa bởi Tailscale, và Máy 4 có thêm hai cổng.

## 3. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án đã loại | Vì sao loại |
|---|---|---|
| V1 | Cloud Storage ở tài khoản B | Tài khoản B bị khóa là mất cả DB lẫn backup |
| V1 | Cloud Storage ở tài khoản C | Phải cấp quyền chéo tài khoản; C đang giữ Kafka, Gateway của cả squad nên chủ C phải đồng ý |
| V1 | Chỉ snapshot ổ đĩa | Snapshot ở cùng tài khoản B; không khôi phục riêng một DB được (trường hợp xóa nhầm ở D05 §9.2) |
| V2 | `LC_CTYPE=C` | Không phân loại ký tự ngoài ASCII, nên chắc chắn không có trigram chữ Thái |
| V2 | `th_TH.UTF-8` | Phải build image riêng để sinh locale, mà không thêm trigram nào so với `en_US.UTF-8` (giả định, kiểm ở GĐ2) |
| V2 | `LC_COLLATE=en_US.UTF-8` | Thứ tự phụ thuộc phiên bản glibc; đổi image có thể làm index sai thứ tự |
| V2 | Locale `C.UTF-8` dựng sẵn (builtin) của PostgreSQL 17 | Không phụ thuộc glibc, phân loại ký tự theo Unicode. Chưa chọn vì D05 chưa chốt phiên bản PostgreSQL; xem lại nếu dùng PostgreSQL 17 |
| V4 | Prometheus, Loki, Tempo, Grafana tự chạy trên một VM | Không VM nào còn chỗ: Máy 4 ~4.9 GB, thêm k3s ~6.9 GB (PLAN-M2-01 §2); Máy 3 chỉ 2 GB shared-core; VM mới ở tài khoản C lấy mất vCPU dư dành cho ES hoặc Máy 4 (DR-19). Team bỏ ngày 2026-11-28 (#96) |
| V4 | Grafana Cloud + agent Grafana Alloy trên mọi VM, Máy 6 thêm Ops Agent (bản D15 v1, 2026-11-26) | Thêm một bên thứ ba và hai agent trên Máy 6, RAM ước ~6.9–7.1 GB, vượt ngưỡng vàng 6.8 GB của D05 §9.5. Họp 28/11 bỏ Grafana; Rationale 09 chọn dịch vụ GCP |
| V4 | Không triển khai công cụ giám sát (đề bài và rubric không chấm) | Cân nhắc ngày 2026-11-28, không chọn: các ngưỡng "Tay" của D05 §9.5 không còn gì báo động, và khó trả lời "làm sao biết Máy 6 sắp đầy" khi vấn đáp |
| V5 | Chỉ TLS cho kết nối chở mật khẩu | Gateway → service chở JWE và partner key, nên vẫn phải bật; khó chứng minh khi vấn đáp |
| V5 | Dựa vào mã hóa mạng của GCP | Là cam kết của nhà cung cấp, không nằm trong thiết kế của nhóm và không demo được |
| V5 | Bật TLS ngay trên cổng 8771, 8772 của Eureka | Peer, Gateway và 7 service phải đổi cùng một lúc; client chưa chuyển biến khỏi Eureka |
| V7 | Hai Gateway dùng hai port khác 443 | Mạng RMIT có thể chặn port lạ (drill T12) |
| V8 | IP ngoài + firewall chặn chiều vào | Máy có địa chỉ công khai, an toàn phụ thuộc hoàn toàn vào firewall đúng |
| V11 | Dựng Máy 6 mới, chặn writer cũ bằng ACL Kafka, khôi phục, đối soát rồi cắt chuyển (bản D15 v1, 2026-11-26) | Team chốt 2026-11-28: M2 không dựng lại Máy 6, chỉ giữ bản backup ngoài GCP |
| V13 | Trả tiền phút Actions (khoảng 30 → 62 USD tới 2027-02) | Tốn tiền mỗi tháng; quota chung với CP nên vẫn có thể hết giữa tháng |
| V13 | Runner trên Máy 4 hoặc Máy 5 | Máy 4 bận và dùng chung CP; Máy 5 dùng chung, giữ làm chỗ cho runner thứ hai (TD-1801) |
| V13 | Quay về runner GitHub sau khi quota reset | Chọn không (PQ-1806): tháng 12 hết quota ngày 23; vẫn giữ làm dự phòng bằng xóa biến `PP_RUNNER` |

## 4. Trade-off và rủi ro

| Trade-off / rủi ro | Cách xử lý |
|---|---|
| Backup mỗi đêm thì RPO tới **24 giờ** khi hỏng đĩa Máy 6 | Snapshot trước demo; đối soát Booking với PayPal, CP, PMS theo D05 §9.2; số lần backup tăng được nếu đo thấy `pg_dump` rẻ |
| Ops Agent tốn RAM, CPU trên Máy 1, 2, 6; chưa đo | Đo riêng agent và tổng máy ở GĐ2/GĐ3 (Rationale 09 §5); D05 §3.2 đã dự trù 0.03 vCPU. Máy 6 vượt ngưỡng vàng 6.8 GB thì báo Minh (owner D05, PQ-62), D15 không tự bỏ thành phần |
| Số đo ứng dụng và log có thể phát sinh phí theo mức dùng | Chỉ gửi số đo cần cho SLO và ngưỡng D05 §9.5, giữ mức log vừa đủ (Rationale 09 §4); kiểm giá ở GĐ1 |
| Dashboard và cảnh báo nằm trong tài khoản GCP; tài khoản B bị khóa là mất số đo và log | Số đo, log chỉ để điều tra, không phải dữ liệu nghiệp vụ; backup đã ở ngoài GCP (V1). Log không chứa token, thông tin thanh toán, payload nhạy cảm |
| TLS thêm việc quản lý chứng chỉ và một chút CPU | Một CA nội bộ, chứng chỉ theo máy; pool giữ kết nối nên handshake hiếm. Chi phí mã hóa dữ liệu nhỏ so với 0.03 vCPU đã dành cho agent ở D05 §3.2 (ước tính, đo ở GĐ2) |
| Khóa CA nội bộ lộ thì giả được mọi máy | Khóa CA không nằm trên VM nào; chỉ dùng khi cấp chứng chỉ |
| Cloud NAT tốn thêm tiền | Kiểm giá ở GĐ1 (PQ-107); nếu quá đắt lùi về IP ngoài + chặn chiều vào |
| Job backup chết mà không ai biết thì lifecycle xóa dần bản cũ | Cảnh báo khi bản mới nhất cũ hơn 26 giờ (V1) |
| Hai phiên bản chạy cùng lúc khi cập nhật | Migration và envelope tương thích ngược một phiên bản (V9) |
| Máy 4, Máy 6 vẫn là điểm lỗi đơn | Không đổi so với Rationale 04, 05. Mất Máy 1 thì breaker ở Gateway trả `503` cho service một instance (V6, drill T06); mất Máy 6 thì PP dừng, dữ liệu còn ở bucket R2 ngoài GCP (V1, V11) |
| Máy 3 gánh thêm CI; một runner nên job xếp hàng, Máy 3 hỏng là mất CI | Giới hạn CPU, RAM, I/O của runner; frontend vẫn `200` suốt lúc build 13 repo (R4 → R6). Máy 3 hỏng thì xóa `PP_RUNNER` để chạy trên GitHub (Runbook PLAN-M2-18). Runner thứ hai trên Máy 5 nếu cần (TD-1801) |
| `ghrunner` ở nhóm `docker`, tương đương root trên Máy 3; job có khóa deploy | Chỉ repo private của PP, không chạy PR từ fork; khóa SSH chỉ ở thư mục tạm của job (TD-1803) |
| `en_US.UTF-8` có thể không sinh trigram cho dấu thanh tiếng Thái | Kết quả vẫn đúng vì `LIKE` không phụ thuộc trigram; chỉ chậm hơn trong phạm vi một city (D05 §7.2) |

## 5. Tác động tới quality attributes

| Quality attribute | Tác động |
|---|---|
| Resilience | Backup ngoài GCP; Cloud Monitoring cảnh báo CPU, RAM, đĩa Máy 6 theo ngưỡng D05 §9.5; Cloud Logging lần theo `X-Request-Id`, `correlationId`; job backup báo khi bản mới nhất quá 26 giờ; thứ tự bật và tự kết nối lại |
| Security | TLS mọi chặng, CA nội bộ, Cloud NAT không mở cửa vào; SSH chỉ qua IAP; backup không xóa được trong 8 ngày (bucket lock) |
| Scalability | Không đổi số instance; ES chuyển sang C bằng đổi biến môi trường khi cần |
| Performance | Thêm TLS và Ops Agent, ước tính không đáng kể, đo ở GĐ2/GĐ3 |
| Maintainability | Một mẫu tên biến, một file Compose mỗi máy, một sơ đồ cho cả Compose và k3s |
| Extensibility | Đổi nơi backup chỉ đổi biến (`PP_BACKUP_R2_*`); số đo ứng dụng đi qua OpenTelemetry nên đổi công cụ giám sát sau này không phải sửa service |

## 6. Trạng thái phê duyệt

| Phần | Trạng thái |
|---|---|
| V1, V2, V3 | ✅ Tran Dinh Hai 2026-11-26; đóng PQ-50. Đo và kiểm ở GĐ2 |
| V4 | ✅ Tran Dinh Hai chốt 2026-11-28 theo đề xuất của Tran Nhat Minh ở Rationale 09 (2026-11-27); Team Meeting 2026-11-28 (#98) bỏ Prometheus, Grafana |
| V5 | ✅ Tran Dinh Hai 2026-11-26 cho các chặng của PP · ✅ phần trên Máy 4 dùng chung CP đồng ý 2026-11-28 (K78) · Bật TLS cho Eureka: Tran Nhat Minh 2026-12-25 · cách chuyển hai cổng: 📝 đề xuất, chưa merge |
| V6 → V12 | ✅ Team PP 2026-11-28 (PQ-63) theo đề xuất; V6 thêm circuit breaker, V11 chỉ giữ backup ngoài GCP. Phần trên Máy 4, 5 dùng chung CP đồng ý 2026-11-28 (K76 → K80); phần cần Squad 10 vẫn chờ PQ-113, PQ-114 |
| V13 | ✅ Luong Chi Bach 2026-12-23 (PQ-1801 → PQ-1806, [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index\|PLAN-M2-18]]); chạy từ 2026-12-23, kiểm đầu cuối 2026-12-24 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/01-deployment-view-walkthrough|D15 Walkthrough]]
- [[technical-documents/c4/08-deployment-provider-portal|C4 Deployment - Provider Portal]]
- [[technical-documents/devops/00-index|DevOps registry]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]]
- [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Data Storage Strategy Rationale]]
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Edge, Security & Resilience Rationale]]
- [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09 GCP Observability]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
