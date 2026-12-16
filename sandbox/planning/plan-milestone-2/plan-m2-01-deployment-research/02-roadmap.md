---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, roadmap, pps]
aliases: [PLAN-M2-01 Roadmap, Deployment Roadmap, Lộ trình deploy]
status: In Progress
created: 2026-11-24
updated: 2026-12-17
---
# 🗺️ PLAN-M2-01 - Lộ trình tuyến tính GĐ0 → GĐ7

> [!abstract] Tóm tắt
> Deploy chia thành **8 giai đoạn nối tiếp**, mỗi giai đoạn có điều kiện vào, việc làm và bằng chứng ra. Chỉ làm giai đoạn đầu tiên chưa 🟢; giai đoạn sau không bắt đầu khi giai đoạn trước chưa đủ bằng chứng. Riêng GĐ6 (Kubernetes) được phép bỏ qua theo điều kiện go/no-go. **Hiện tại (2026-12-17, theo Oracle): GĐ0 → GĐ2 🟢, GĐ3 🟡 (phần PP đạt), GĐ4 🟡 làm song song qua PLAN-M2-07**; chi tiết §1.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|🏠 PLAN-M2-01]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/01-overview|Overview]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/00-index|VM Options]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Con trỏ hiện tại]] |
| 2 | [[#2. Bảng giai đoạn]] |
| 3 | [[#3. Chi tiết từng giai đoạn]] |
| 4 | [[#4. Quy tắc làm việc tuyến tính]] |
| 5 | [[#5. Nhật ký giai đoạn]] |

## 1. Con trỏ hiện tại

| Hạng mục | Giá trị |
|---|---|
| Giai đoạn đang làm | **GĐ3 - Walking skeleton trên các VM** (🟡, phần PP đạt: S6 [#251](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/251)) và **GĐ4 - Service thật + CI/CD** (🟡, làm song song qua PLAN-M2-07) |
| Đã xong | GĐ0: phương án đổi sang Oracle (PQ-121), một môi trường main (PQ-122), một tài khoản Pay-As-You-Go không đóng tiền (PQ-123), domain `roomscanner.me` (PQ-106). GĐ1 🟢 2026-12-16: tài khoản PP, 4 VM, IAM, quota, budget, Docker, user SSH (2026-12-13, [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index\|HO-M2-01]]), DNS `roomscanner.me`, SSH Máy 4, Máy 6. GĐ2 🟢 2026-12-17: Compose local một lệnh (`pps-deploy/local`), bảng RAM, CPU đo trên VM (§3 GĐ2) |
| Việc tiếp theo | 1) Một luồng service → Kafka → service (feature đầu tiên dùng Kafka) để đóng GĐ3 · 2) CP deploy lại lên Máy 4 mới (Lam, gói bàn giao 2026-12-16) · 3) Seed data (GĐ4) · 4) Giám sát: S7 Datadog (PQ-124) |
| Đang chặn | Phần PP: không. Phần CP của GĐ3 (VM CP trong tailnet, Gateway CP trên Máy 4) do Lam làm |
| Thực thi | Chi tiết code CI/CD và guide từng bước trên VM: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index\|PLAN-M2-07 Rollout]] (S0 đóng GĐ1; S1 → S3 ứng GĐ2, GĐ3; S4 → S6 ứng GĐ3, GĐ4) |
| Cập nhật | 2026-12-17 |

Phần GCP của các giai đoạn bên dưới giữ làm lịch sử; tương ứng Oracle ở [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|note 10]].

## 2. Bảng giai đoạn

Ngày là **đề xuất**, suy từ mốc của tài liệu nguồn (đăng ký tài khoản khoảng 05/12, chạy 24/7 từ 06/01) và hạn nộp 13/01/2027; chưa được team xác nhận. Owner: `[CẦN ĐIỀN]` cho mọi giai đoạn.

| GĐ | Tên | Thời gian đề xuất | Điều kiện vào | Bằng chứng ra (rút gọn) | Trạng thái |
|---|---|---|---|---|---|
| GĐ0 | Chốt đầu vào | 24/11 → 04/12 | - | Rationale hosting được duyệt (✅ 2026-11-25); PQ nhóm chặn GĐ1 đã đóng | 🟢 Done (2026-12-13, theo Oracle: PQ-121, PQ-122, PQ-106) |
| GĐ1 | Tài khoản, quota, domain | 05/12 → 08/12 | GĐ0 🟢 | Ảnh trang Quotas; cảnh báo ngân sách; domain phân giải được | 🟢 Done (2026-12-16: quota, budget 2026-12-13; DNS 2026-12-16; [#234](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/234)) |
| GĐ2 | Walking skeleton trên 1 máy | 09/12 → 13/12 | GĐ1 🟢 | Compose chạy Gateway, Eureka, Kafka, 2 mock service, DB, Redis, FE | 🟢 Done (2026-12-17, theo Oracle: Compose local `pps-deploy/local`; RAM, CPU đo trên VM, §3) |
| GĐ3 | Walking skeleton trên 10 VM | 14/12 → 19/12 | GĐ2 🟢, registry biến xong | Luồng FE → Gateway → BE → Kafka chạy qua IP nội bộ | 🟡 In Progress (PP đạt S6 [#251](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/251) 2026-12-17; còn luồng qua Kafka giữa 2 service, phần CP) |
| GĐ4 | Deploy service thật + CI/CD | 20/12 → 02/01 | GĐ3 🟢 | Mọi service PP chạy đúng máy; image từ registry; seed data | 🟡 In Progress (song song: 10 instance đúng D03, image GHCR private, CI/CD tự quay về [#245](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/245); còn seed data, nghiệp vụ, giám sát) |
| GĐ5 | Drill failover và bảo mật | 03/01 → 06/01 | GĐ4 🟢 | T01 → T11 đạt, có log/ảnh/clip | ⚪ Draft |
| GĐ6 | Kubernetes (điểm cộng) | 07/01 → 09/01 | GĐ5 🟢 **và** go ở PQ-109 | Cluster k3s chạy đúng phân bổ máy, hoặc ghi no-go | ⚪ Draft |
| GĐ7 | Đóng băng và demo | 10/01 → 13/01 18:00, tới hết phỏng vấn | GĐ5 🟢, GĐ6 🟢 hoặc ⚫ | Snapshot, runbook, diễn tập demo, ZIP nộp | ⚪ Draft |

```mermaid
flowchart TB
    G0["GĐ0 Chốt đầu vào"] --> G1["GĐ1 Tài khoản, quota, domain"]
    G1 --> G2["GĐ2 Skeleton 1 máy"]
    G2 --> G3["GĐ3 Skeleton 10 VM"]
    G3 --> G4["GĐ4 Service thật + CI/CD"]
    G4 --> G5["GĐ5 Drill failover"]
    G5 --> Q{"Go Kubernetes?"}
    Q -- "Có" --> G6["GĐ6 k3s"]
    Q -- "Không" --> G7["GĐ7 Đóng băng và demo"]
    G6 --> G7
    style G0 fill:#1F618D,stroke:#154360,color:#ffffff
    style G1 fill:#1F618D,stroke:#154360,color:#ffffff
    style G2 fill:#1F618D,stroke:#154360,color:#ffffff
    style Q fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style G6 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style G7 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 3. Chi tiết từng giai đoạn

### GĐ0 - Chốt đầu vào

Chạy song song M1 nên chỉ đọc, hỏi và quyết; không tạo tài nguyên cloud. Không chiếm effort của deliverable M1 (hạn 04/12).

- [x] Chọn phương án hosting: **A** (PQ-104, 2026-11-25)
- [x] Cập nhật trạng thái rationale (phần hosting đã duyệt, 2026-11-25)
- [ ] Team PP review plan này
- [x] Xác nhận Search chạy trên cả Máy 1 và 2 (PQ-117, 2026-11-28)
- [x] Hải và Minh chốt nơi đặt DB (PQ-119, DR-24): 15 PostgreSQL ở Máy 6, rationale 04 và 05 sửa cùng đợt (2026-11-25, Hải xác nhận qua Minh)
- [ ] Ba chủ tài khoản là ba người khác nhau, đủ điều kiện Free Trial: chưa từng trả tiền Google Cloud / Maps / Firebase, chưa từng đăng ký trial (PQ-105, PQ-111, DR-23)
- [ ] Chốt domain (PQ-106)
- [ ] CP xác nhận phương án A, dải IP, số service của CP (PQ-111, PQ-112); Gateway/Discovery đã chốt (PQ-110, 2026-11-29)
- [ ] Chốt bên host Máy 5 và đường Kafka cho PMS (PQ-113 → PQ-115); chưa chốt được thì dùng giả định ở note câu hỏi và ghi lại
- [ ] Xử lý các điểm DR mức 🔴 trong [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/07-source-review|Source Review]]

**Ra:** PQ-104 (✅), PQ-105, PQ-106, PQ-110 (✅), PQ-111 đã đóng.

### GĐ1 - Tài khoản, quota, domain

- [ ] Không đăng ký trước khoảng 05/12: credit tính 90 ngày từ lúc đăng ký
- [ ] Mỗi tài khoản do một người thật tự đăng ký bằng danh tính và thẻ của mình; không chia sẻ mật khẩu, cấp quyền qua IAM
- [ ] Chụp trang Quotas: vCPU toàn cục, vCPU asia-southeast1, số IP ngoài; kiểm tra e2-small, e2-medium tính bao nhiêu vCPU (DR-11). Trial **không** xin tăng quota được: thiếu thì chuyển máy sang C theo [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/01-option-a-gcp#Ngân sách 4 vCPU dư ở C (DR-19)|ngân sách 4 vCPU dư]]
- [ ] Đặt cảnh báo ngân sách $150, $240, $300 ngay khi tạo từng tài khoản
- [ ] Lịch bật/tắt áp dụng từ đây tới hết 05/01: **chỉ bật VM khi làm việc** (GĐ1 → đầu GĐ5)
- [ ] Có domain và các subdomain (PQ-106); thử tạo kết nối VPC peering giữa hai tài khoản trial (không được thì chuyển Tailscale)
- [ ] Đối chiếu đơn giá VM, ổ đĩa, IP ngoài, Cloud NAT với bảng giá chính thức

**Ra:** ảnh quota, cảnh báo và kết quả thử peering đính kèm GitHub issue.

**Theo Oracle (🟢 2026-12-16):** tài khoản, VM, IAM, quota, budget theo [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index\|HO-M2-01]] (2026-12-13); Tailscale thay peering (PQ-125); DNS `roomscanner.me` phân giải `app-pp`, `api-pp`, `api-cp`, `pms`; SSH Máy 4, Máy 6 PP. Task [#234](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/234).

### GĐ2 - Walking skeleton trên 1 máy

- [ ] Dockerfile mẫu cho service Spring Boot và cho FE (nginx), build `linux/amd64`
- [ ] Compose theo từng máy (`machine-1` → `machine-6`), chạy được chung trên một máy
- [ ] 2 mock service (S1-04) đăng ký Eureka **có credential**, gọi nhau qua Kafka
- [ ] Đặt giới hạn RAM từng container và đo thật so với [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity#2. Ngân sách RAM|ngân sách RAM]]
- [ ] Đặt `cpus`, `cpu_shares` và đo CPU Máy 6 so với [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU|D05 §3.2]]; hiệu chỉnh ngưỡng ES → B1 theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1|D05 §7.8]] (PLAN-M1-02 PQ-62)
- [ ] Kiểm thử cách lấy p95 Search và tuổi outbox bằng workload có sẵn hoặc dữ liệu mẫu của walking skeleton. Kiểm thử trường log `X-Request-Id` / `correlationId` và chuẩn bị số đo ứng dụng cần xuất theo [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09]].

**Ra:** lệnh khởi động một dòng, README, bảng RAM và CPU đo được.

**Theo Oracle (🟢 2026-12-17):** không dựng riêng trên một máy mà đi thẳng lên VM (PLAN-M2-07 S1 → S3). Lệnh một dòng: `cd local && docker compose up -d --build` (README `pps-deploy`, CI kiểm Compose). Arm64 thay `linux/amd64` (Oracle A1). RAM, CPU đo bằng `docker stats` trên VM 2026-12-17, **chưa có tải**:

| Máy | RAM máy (MB) | Đang dùng (MB) | Container: dùng / giới hạn |
|---|---|---|---|
| Máy 1 | 5642 | 3039 | 5 service Spring 318 → 389 MiB / 768 MiB |
| Máy 2 | 5642 | 2965 | 5 service Spring 322 → 391 MiB / 768 MiB |
| Máy 3 | 5642 | 1280 | Frontend 2 MiB / 128 MiB; Caddy 28 MiB / 128 MiB |
| Máy 4 | 10897 | 2470 | Kafka 683 MiB / 1 GiB; Eureka 281, 287 MiB / 384 MiB; Gateway 305 MiB / 640 MiB; Caddy 17 MiB; Edge 2 MiB |
| Máy 5 | 5642 | 1624 | PMS 152, 159 MiB / 512 MiB; PostgreSQL 24 MiB / 384 MiB; Redis 10 MiB / 128 MiB; Caddy 14 MiB |
| Máy 6 | 10898 | 3524 | 15 PostgreSQL 22 → 53 MiB / 256 MiB; 4 Redis 10 → 11 MiB / 192 MiB; Elasticsearch 1.2 GiB / 1.5 GiB (81%, theo dõi) |

CPU mọi container dưới 3% khi chưa có tải; đo lại dưới tải ở GĐ5. Mock service qua Kafka, `cpus`, p95 Search, outbox, `correlationId`: chuyển sang GĐ3, GĐ4 khi service có code.

### GĐ3 - Walking skeleton trên 10 VM

- [ ] Khai báo biến vào [[technical-documents/devops/00-index|DevOps registry]] trước khi cấu hình (AGENTS §4.4)
- [ ] Tạo VPC custom mode, 3 subnet, peering A-C và B-C (chủ cả hai phía cùng tạo), firewall từng project theo [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security|Network & Security]]
- [ ] IP tĩnh cho Máy 3, Máy 4; HTTPS cho frontend và Gateway; chốt đường FE → Gateway (PQ-118)
- [ ] Kafka `advertised.listeners` và Eureka đăng ký bằng IP nội bộ của máy
- [ ] Cài Ops Agent trên các VM PP đã chọn và kiểm tra RAM/dung lượng đĩa Máy 6 trong Cloud Monitoring, cùng log mock trong Cloud Logging. Đo CPU/RAM của agent và so với ngân sách máy. Cấu hình trên VM dùng chung theo xác nhận của chủ máy.
- [ ] Cập nhật D15 và vẽ C4 Deployment (Excalidraw)

**Ra:** request từ trình duyệt đi hết FE → Gateway → mock service → Kafka → mock service.

**Theo Oracle (🟡 2026-12-17):** Tailscale thay VPC, peering; Kafka `advertised.listeners` và Eureka đăng ký bằng IP Tailscale; HTTPS Let's Encrypt cho `app-pp`, `api-pp`, `pms`. S6 8/8 [#251](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/251): FE → Gateway → 7 service, Eureka 2 peer, Kafka produce, consume từ Máy 1, 2, 20 kho Máy 6 qua TLS, deploy lại không lỗi request (1492/1492), Shared PMS. **Còn:** luồng service → Kafka → service (chưa service nào có code Kafka); VM CP; giám sát (PQ-124, S7); D15, C4 Deployment theo Oracle.

### GĐ4 - Deploy service thật + CI/CD

- [ ] 7 service PP (10 instance theo D03; hai instance Search ở Máy 1 và 2, PQ-117) đúng máy theo [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity|Placement]]
- [ ] Image đẩy lên registry **private** (TW-E02, DR-16), VM pull bằng token chỉ đọc
- [ ] Script seed data cho mọi tính năng cốt lõi (hướng dẫn nộp M2 mục 2)
- [ ] Xác minh Cloud Monitoring nhận phân bố độ trễ Search để tính p95, Kafka consumer lag từ nguồn Kafka và tuổi outbox từ service. Xác minh tra log Booking/PMS qua `correlationId` trong Cloud Logging.
- [ ] Runbook deploy và rollback

**Ra:** luồng FE, CP và PMS chạy trên môi trường đã deploy.

**Theo Oracle (🟡, song song qua PLAN-M2-07):** 7 service PP, 10 instance đúng D03 (Account, Booking, Search ở Máy 1 và 2); image GHCR private, VM pull bằng token chỉ đọc; merge `main` tự deploy, health check, tự quay về, Máy 1 trước Máy 2 ([#245](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/245)); runbook deploy và rollback (runbook CI/CD trong HO-M2-01). Giám sát dùng Datadog thay Cloud Monitoring, Cloud Logging (PQ-124): agent 6 máy, dashboard, 5 monitor xong 2026-12-17 (PLAN-M2-07 S7). **Còn:** seed data, code nghiệp vụ; số đo nghiệp vụ p95 Search, Kafka lag, tuổi outbox là future works, chờ service có code (PLAN-M2-07 TD-04).

### GĐ5 - Drill failover và bảo mật

- [ ] Từ 06/01: chuyển VM sang **chạy 24/7** tới hết phỏng vấn
- [ ] Chạy T01 → T11 trong [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills#2. Drill làm bằng chứng|Drills]]
- [ ] Dùng môi trường demo kiểm chứng cảnh báo khi Booking/PMS có sự kiện DLT hoặc outbox vượt ngưỡng đã duyệt. Ghi bằng chứng nhận cảnh báo và truy vấn đối chiếu trong Cloud Logging.
- [ ] Ghi bằng chứng và lỗi phát hiện thành issue

**Ra:** mọi drill bắt buộc đạt; nếu trượt thì quay lại GĐ4.

### GĐ6 - Kubernetes (điểm cộng)

- [ ] Quyết go/no-go theo [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus#1. Điều kiện go / no-go|điều kiện]]; no-go thì đổi trạng thái ⚫ Cancelled và ghi lý do
- [ ] Nếu go: thêm peering A-B, nâng Máy 4 nếu cần, dựng k3s, chạy lại T01 → T06

**Ra:** cluster đạt drill, hoặc quyết định no-go được ghi.

### GĐ7 - Đóng băng và demo

- [ ] Snapshot ổ đĩa; không đổi cấu hình sau khi đóng băng trừ sửa lỗi chặn demo
- [ ] Diễn tập demo đủ các luồng trên mạng sẽ dùng (T12)
- [ ] Giữ VM chạy 24/7 (đã bật từ 06/01) tới khi xong phỏng vấn, theo dõi credit
- [ ] Đổi repository sang public chỉ trong 24 giờ trước hạn (TW-E02)

**Ra:** bằng chứng deployment cho M2-D01 và ZIP cho M2-D02.

## 4. Quy tắc làm việc tuyến tính

1. Mỗi phiên làm việc về deploy: đọc §1 → mở giai đoạn đang làm ở §3 → đọc PQ liên quan. Không nhảy giai đoạn.
2. Việc thuộc giai đoạn sau phát hiện sớm thì ghi vào checklist của giai đoạn đó, không làm ngay.
3. Xong một giai đoạn: cập nhật **cùng đợt** §1, §2, §5, [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] và [[sandbox/status-tracking|Status Tracking]] (AGENTS §3c.8, §3f).
4. Muốn bỏ hoặc hạ một yêu cầu Ultimo: hỏi người dùng và ghi rationale (AGENTS §3b.3).
5. Tạo, xóa hay trả tiền cho tài nguyên cloud luôn cần người dùng đồng ý trước.

## 5. Nhật ký giai đoạn

| Ngày | Giai đoạn | Sự kiện | Nguồn |
|---|---|---|---|
| 2026-11-24 | GĐ0 | Tạo PLAN-M2-01 từ tài liệu nguồn 23/11; rà đối chiếu ra DR-01 → DR-18 | Yêu cầu người dùng 2026-11-24 |
| 2026-11-25 | GĐ0 | Tài liệu nguồn chốt phương án A, bỏ phương án B: đóng PQ-104, PQ-101; rationale hosting duyệt; thêm DR-19 → DR-23, PQ-116 → PQ-118; GĐ0 ⚪ → 🟡 | Tài liệu nguồn (bản 25/11/2026), yêu cầu người dùng 2026-11-25 |
| 2026-11-25 | GĐ0 | Pull `main` (f5382c1): PQ-22, PQ-27 chốt đặt DB ở Máy 1, 2 lệch với Máy 6 của phương án A → thêm DR-24, PQ-119; PQ-31, PQ-32 có đề xuất của PP → cập nhật PQ-113, PQ-114; rationale hosting đổi số 04 → 05 | `main` f5382c1 |
| 2026-11-25 | GĐ0 | D05 sửa PS1, PS2: 15 PostgreSQL, không standby; **PQ-119 chốt (d)**, DR-24 xử lý; thêm Elasticsearch vào Máy 6, luồng N6 thêm 9200. Chưa tạo tài nguyên cloud nào | Tran Nhat Minh đề xuất, Tran Dinh Hai xác nhận 2026-11-25 (Minh báo lại) |
| 2026-11-28 | GĐ0 | **PQ-117 chốt**: Search chạy trên cả Máy 1 và 2; DR-01 đã xử lý. Chưa tạo tài nguyên cloud nào | Tran Nhat Minh đồng ý 2026-11-27, team PP chốt V6 của D15 ngày 2026-11-28 |
| 2026-11-29 | GĐ0 | **PQ-110 đóng**: Gateway riêng, Eureka chung 2 peer, Edge Proxy chia theo hostname; ma trận mạng N3 → N11 cập nhật theo D15. Chưa tạo tài nguyên cloud nào | CP K76, K77 (2026-11-28), HO-M1-11 §4; D15 vào `main` (PR #89) |
| 2026-12-13 | GĐ0 → GĐ1 | Đổi hạ tầng sang Oracle (PQ-121), một môi trường main (PQ-122), domain `roomscanner.me` (PQ-106); Tran Dinh Hai dựng tài khoản PP và 4 VM, IAM, quota, budget, Docker, user SSH. GĐ0 🟢, GĐ1 🟡 | HO-M2-01; review PR #249 của Luong Chi Bach |
| 2026-12-14 | GĐ1 | Chốt một tài khoản Pay-As-You-Go không đóng tiền (PQ-123); thêm PQ-124 (giám sát), PQ-125 (mạng); PQ-105, PQ-107, PQ-111 không còn áp dụng; thêm note 10 | Tran Dinh Hai |
| 2026-12-14 | GĐ1 | Chốt Tailscale (PQ-125): tailnet gói Free, 4 VM tài khoản PP đã nối, nối thẳng qua UDP 41641; anh Ngọc làm PIC CP | Tran Dinh Hai |
| 2026-12-16 | GĐ1 | DNS `roomscanner.me` trỏ đúng máy, Caddy lấy chứng chỉ `api-pp`, `app-pp`; Máy 4 cũ chết, dựng lại trên máy mới; **GĐ1 🟢** | PLAN-M2-07 S3, S4; [#234](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/234); Luong Chi Bach |
| 2026-12-17 | GĐ2 | Không dựng riêng một máy: PLAN-M2-07 đi thẳng lên VM; Compose local một lệnh, bảng RAM, CPU đo trên 6 máy (§3 GĐ2); **GĐ2 🟢**; GĐ4 chạy song song (🟡) | Luong Chi Bach |
| 2026-12-17 | GĐ3 | Bằng chứng GĐ3 (PLAN-M2-07 S6, 8/8 đạt): FE → Gateway → 7 service, Eureka 2 peer, Kafka produce/consume từ Máy 1, 2, 20 kho Máy 6 qua TLS, deploy lại không lỗi request (1492/1492), Shared PMS `UP`. GĐ3 🟡: phần PP đạt; còn luồng qua Kafka giữa 2 service, phần CP | [#251](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/251); Luong Chi Bach |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/01-overview|Overview]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills|Risks & Drills]]
- [[sandbox/status-tracking|Sandbox Status Tracking]]
- [[AGENTS|Project Rules §3f]]
