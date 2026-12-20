---
id: HO-M2-01
tags: [handoffs, milestone-2, deployment, devops, oracle, pps]
aliases: [Oracle Infrastructure Handoff]
created: 2026-12-13
updated: 2026-12-14
---
# 🚀 HO-M2-01 - Hạ tầng Oracle và chiến lược deploy

> [!abstract] Tóm tắt
> Squad 9 chuyển hạ tầng M2 từ phương án A (thuần GCP) sang **Oracle Cloud**: 10 VM ARM (A1.Flex) trên 3 tài khoản, **một môi trường main duy nhất**. Ngày 2026-12-13 Tran Dinh Hai dựng xong 4 VM của tài khoản PP: IAM, quota chặn tài nguyên tốn tiền, budget, Docker và Compose, user SSH. Note này là đầu ra hạ tầng cho CI/CD (Luong Chi Bach làm codebase và CI/CD): quy tắc deploy, danh sách biến hạ tầng sinh ra, việc còn chờ, và các tài liệu đã đồng bộ theo Oracle.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]] · [[sandbox/handoffs/handoffs-milestone-2/00-index|Milestone 2 Handoffs]] · [[sandbox/status-tracking|Status Tracking]] · Plan: [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|PLAN-M2-01 §10 Hạ tầng Oracle]]

> [!info] Quyết định đã ghi vào plan
> Đổi sang Oracle (PQ-121), một môi trường main (PQ-122), một tài khoản Pay-As-You-Go không đóng tiền (PQ-123) đã ghi ở [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/05-closed-history|sổ PQ PLAN-M2-01]] và [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Rationale 05]]. Cách giám sát mới (PQ-124) còn mở; cách nối mạng đã chốt Tailscale (PQ-125, 2026-12-14).

## 1. Vì sao đổi sang Oracle

- Phương án A cần 3 tài khoản GCP Free Trial do 3 người khác nhau đăng ký. Các phương án AWS (tài khoản Free 100 USD) không đủ thời gian chạy 24/7 từ giữa tháng 12 tới hết thời gian chấm (khoảng 09/02/2027), và một số tài khoản AWS của nhóm bị khóa.
- Anh Ngọc (CP) có sẵn 2 tài khoản Oracle (2 VM 12 GB và 4 VM 6 GB). Tran Dinh Hai đăng ký thêm 1 tài khoản cho PP (4 VM 6 GB). Tổng 10 VM, đủ 9 máy theo DEP-U01 → DEP-U05 cho 2 team, cộng 1 VM cho database của CP.
- Chi tiết phân bổ và câu hỏi cho CP: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan]].

## 2. Hiện trạng 10 VM

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/04-oracle-infrastructure-overview.excalidraw]]

| # | Tài khoản | VM | Máy | Team | Trạng thái 2026-12-13 |
|---|---|---|---|---|---|
| 1 | Ngọc | 12 GB | Máy 4 (chung) | Chung | Do CP quản lý tài khoản, chưa kiểm |
| 2 | Ngọc | 12 GB | Máy 6 PP | PP | Do CP quản lý tài khoản, chưa kiểm |
| 3 | Ngọc | 6 GB | Máy 1 CP | CP | Do CP quản lý |
| 4 | Ngọc | 6 GB | Máy 2 CP | CP | Do CP quản lý |
| 5 | Ngọc | 6 GB | Máy 3 CP | CP | Do CP quản lý |
| 6 | Ngọc | 6 GB | Máy 5 (chung) | Chung + squad đối tác | Do CP quản lý |
| 7 | Hải | 6 GB | Máy 1 PP | PP | ✅ Chạy, có Docker |
| 8 | Hải | 6 GB | Máy 2 PP | PP | ✅ Chạy, có Docker |
| 9 | Hải | 6 GB | Máy 3 PP | PP | ✅ Chạy, có Docker |
| 10 | Hải | 6 GB | Máy database CP | CP | ✅ Chạy, có Docker; chờ CP chốt người quản lý |

### 2.1. Thông số 4 VM tài khoản PP

| Mục | Giá trị |
|---|---|
| Tenancy | `roomscanner-pp` (Pay-As-You-Go) |
| Vùng | Singapore West (`ap-singapore-2`), AD-1 |
| Shape | VM.Standard.A1.Flex, 1 OCPU, 6 GB RAM, **ARM64 (aarch64)** |
| Hệ điều hành | Oracle Linux 9.8, user mặc định `opc` |
| Ổ đĩa | Boot volume 47 GB mỗi máy (tổng 188 GB, nhãn Always Free); phân vùng `/` 30 GB |
| Tường lửa | 2 lớp: security list của VCN (trên Console) và `firewalld` trong máy |
| Fault domain | Máy 1 PP ở FD-1; Máy 2 PP, Máy 3 PP, Máy database CP ở FD-2 |
| Tên trên Console | `PP-Machine-1-…`, `PP-Machine-2-…`, `PP-Machine-3-…`, `CP-Database-…` |
| Tên Tailscale và hostname (2026-12-14) | `pp-m1-services`, `pp-m2-services`, `pp-m3-frontend`, `cp-db`; bảng 10 máy ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide\|05 Tra cứu máy]] |

IP public và khóa SSH **không ghi trong repo** (repo sẽ public, TW-E02). Hỏi Tran Dinh Hai khi cần.

## 3. Việc đã làm ngày 2026-12-13

### 3.1. IAM trên Oracle Console

| Thành phần | Nội dung |
|---|---|
| Nhóm | `squad9-admins` (Default domain): Luong Chi Bach, Tran Nhat Minh |
| Policy | `squad9-admins-policy` ở root, 6 dòng bên dưới |
| Giữ lại cho chủ tài khoản | Thanh toán, thêm/xóa user, sửa policy, sửa quota |

```
Allow group squad9-admins to manage instance-family in tenancy
Allow group squad9-admins to manage volume-family in tenancy
Allow group squad9-admins to manage virtual-network-family in tenancy
Allow group squad9-admins to read all-resources in tenancy
Allow group squad9-admins to read usage-report in tenancy
Allow group squad9-admins to read usage-budgets in tenancy
```

### 3.2. Quota chặn tài nguyên tốn tiền

Quota `squad9-free-limit` áp cho mọi người, kể cả chủ tài khoản. Muốn tạo thêm máy phải sửa quota trước.

```
zero compute-core quotas in tenancy
set compute-core quota standard-a1-core-count to 4 in tenancy
zero compute-memory quotas in tenancy
set compute-memory quota standard-a1-memory-count to 24 in tenancy
set block-storage quota total-storage-gb to 200 in tenancy
zero load-balancer quotas in tenancy
```

Budget của tài khoản gửi cảnh báo (Actual Spend, 50%) tới email của Tran Dinh Hai, Luong Chi Bach và Tran Nhat Minh.

### 3.3. Trong 4 VM

| Việc | Kết quả |
|---|---|
| `dnf update` và khởi động lại | ✅ Kernel UEK 6.12 |
| Docker Engine | ✅ 29.10.2 (kho `download.docker.com`), tự chạy khi khởi động |
| Docker Compose plugin | ✅ v5.8.1 |
| Chạy thử `hello-world` | ✅ Cả 4 máy |
| User `opc` | ✅ Nhóm `docker` |
| User `bach` | ✅ Máy 1, 2, 3 PP: nhóm `docker`, sudo, khóa ed25519 của Luong Chi Bach; đã đăng nhập thử thành công |
| User `bachluong` | ✅ Máy 4, 5, 6 (tài khoản anh Ngọc): sudo không mật khẩu, khóa ed25519 của Luong Chi Bach, **chưa** nhóm `docker`; đăng nhập thử 2026-12-15. Máy 5, 6 chưa có Docker; Máy 4 có Docker và 8 container CP |

## 4. Đầu ra cho CI/CD

Codebase và CI/CD do **Luong Chi Bach** làm (S3-17 #245, S3-19 #248). Phần hạ tầng giao cho CI/CD gồm quy tắc deploy, user SSH và các biến dưới đây.

### 4.1. Quy tắc deploy (Luong Chi Bach chốt 2026-12-13, review PR #249)

| # | Quy tắc |
|---|---|
| R1 | Chỉ **một môi trường main**, không dựng dev (PQ-122). Phát triển và test trên máy cá nhân bằng Docker Compose |
| R2 | PR phải có **CI xanh** mới được merge |
| R3 | Image tag theo **commit SHA**. Deploy xong chạy health check; lỗi thì **tự quay về bản trước** |
| R4 | **Rolling deploy**: Máy 1 trước, health check xanh rồi mới tới Máy 2, để Account, Booking, Search không gián đoạn |
| R5 | Migration database **chỉ thêm**, không xóa hay đổi cột |
| R6 | PMS (Máy 5) chỉ deploy khi ra version (v1.0, v1.1) vì Squad 10 và Squad 4 đang dùng. Kafka, Edge Proxy (Máy 4) đổi bằng tay, **báo trước 30 phút** |
| R7 | Mỗi lần deploy báo trên kênh squad |
| R8 | **Đóng băng code từ 10/01/2027**, sau đó chỉ sửa lỗi |
| R9 | Board: cột **Staging** = đã merge vào `main`, đang kiểm tích hợp; cột **Deployment** = đang chạy trên VM |

Ngoài ra (hạ tầng):

| # | Việc | Ghi chú |
|---|---|---|
| C1 | User `deploy` riêng cho GitHub Actions trên Máy 1, 2, 3 PP | Nhóm `docker`, **không sudo**, khóa ed25519 riêng không passphrase; private key chỉ ở GitHub Secrets |
| C2 | Image build cho `linux/arm64` | Máy A1 là ARM; image x86 (amd64) của laptop thường không chạy. Dùng `docker buildx` |
| C3 | Registry | GHCR private, VM pull bằng token chỉ đọc (PQ-108) |
| C4 | SSH từ GitHub Actions | Cổng 22 mở ra Internet (chỉ nhận khóa). PQ-125 chốt Tailscale cho lưu lượng giữa các VM và giữ cổng 22, nên workflow SSH qua IP public, không cần bước nối Tailscale |
| C5 | Máy 6 PP (database) | Không cần CI: dựng bằng tay một lần; migration chạy từ service (Flyway) |

### 4.2. Biến hạ tầng sinh ra

Mỗi dòng một biến theo [[technical-documents/devops/00-index|DevOps registry]]. **Không ghi giá trị vào repo** (repo public). Cột **Cách giao**: giá trị không bí mật ghi vào env pool (Excel trên OneDrive, chỉ chia sẻ trong squad, link gửi qua nhóm chat), người làm CI/CD chép sang GitHub Secrets của `pps-deploy`; giá trị bí mật cũng ghi vào env pool (theo comment 6 của Luong Chi Bach), không bao giờ ghi vào repo, PR hay issue. Riêng `DEPLOY_SSH_KEY` do Luong Chi Bach tự tạo nên nhập thẳng vào GitHub Secrets.

| Biến | Dùng ở | Ai giữ giá trị | Cách giao | Phụ thuộc | Trạng thái |
|---|---|---|---|---|---|
| `DEPLOY_SSH_HOST_M1`, `DEPLOY_SSH_HOST_M2`, `DEPLOY_SSH_HOST_M3` (đề xuất thêm vào registry) | Workflow deploy | Tran Dinh Hai | Ghi vào env pool | Không | ✅ Đã điền IP public 2026-12-14; giữ IP public vì cổng 22 vẫn mở (PQ-125) |
| `DEPLOY_SSH_USER`, `DEPLOY_SSH_KEY`, `DEPLOY_SSH_KNOWN_HOSTS` (đề xuất thêm) | Workflow deploy | Tran Dinh Hai tạo user; Luong Chi Bach giữ private key | User, known hosts: ghi vào env pool. `DEPLOY_SSH_KEY`: **bí mật**, chỉ Luong Chi Bach giữ, nhập thẳng vào GitHub Secrets của `pps-deploy` | W3 | ✅ Đã điền user `deploy` và host key 2026-12-14; user `deploy` đã tạo cùng ngày (W3) |
| `PP_KAFKA_BOOTSTRAP_SERVERS` | 7 service PP | Tran Dinh Hai | Ghi vào env pool | W1, W6 | ✅ Đã điền 2026-12-14 (IP Tailscale Máy 4, cổng 9093); broker dựng ở W6 |
| `PP_INTERNAL_CA_CERT` | Mọi container PP | Tran Dinh Hai (khóa CA giữ ngoài VM) | Chứng chỉ CA (công khai): ghi vào env pool; khóa CA không giao | W6 | ✅ Đã điền vào env pool 2026-12-14 (CA nội bộ PP, EC P-256, hiệu lực tới 18/01/2028) |
| `PP_KAFKA_<SERVICE>_SASL_USERNAME` / `_SASL_PASSWORD` | Từng service PP | Luong Chi Bach tạo user SCRAM trên broker (W6, đổi owner 2026-12-15) | Username: env pool. Password: **Bí mật**: ghi vào env pool (chỉ squad xem), người làm CI/CD chép vào GitHub Secrets của `pps-deploy`; không ghi vào repo, PR, issue | W6 | ⏳ |
| `PP_TLS_CERT` / `PP_TLS_KEY` | Máy 1, 2, 4, 6 | Luong Chi Bach ký bằng CA nội bộ PP (Tran Dinh Hai giao khóa CA riêng 2026-12-15) | `PP_TLS_CERT`: env pool. `PP_TLS_KEY`: **Bí mật**: ghi vào env pool (chỉ squad xem), người làm CI/CD chép vào GitHub Secrets của `pps-deploy`; không ghi vào repo, PR, issue | W1, W6 | ⏳ |
| `EUREKA_URLS` (phần địa chỉ) | Gateway, service PP | Tran Dinh Hai; credential do owner service | Ghi vào env pool | W1, W6 | ✅ Phần địa chỉ đã điền 2026-12-14 (2 peer PP trên Máy 4, cổng 8761, 8762 đề xuất); user, mật khẩu do Luong Chi Bach |
| `PP_DB_<DATASOURCE>_URL`, `PP_REDIS_<STORE>_URL`, `PP_SEARCH_ES_URL` (phần địa chỉ Máy 6) | Service PP | Luong Chi Bach (dựng Máy 6, đổi owner 2026-12-15); mật khẩu do owner service | Ghi vào env pool | Máy 6 dựng xong (W1 xong) | ⏳ |
| `PP_FE_ORIGIN`, `PP_API_BASE_URL` | Gateway, Account, Web App | Tran Dinh Hai | Ghi vào env pool | W5 (`app-pp`, `api-pp` trên `roomscanner.me`) | ✅ Đã điền vào env pool 2026-12-14 |
| `TRUSTED_PROXY_CIDRS` | Gateway | Tran Dinh Hai | Ghi vào env pool | W1, W6 (Edge Proxy) | ✅ Đã điền 2026-12-14 (IP Tailscale Máy 4 /32); kiểm lại khi dựng Edge Proxy vì Edge Proxy chuyển nguyên luồng TLS (có thể cần PROXY protocol) |
| `CLOUDFLARE_DNS_API_TOKEN` | Máy 3, Edge Proxy | Luong Chi Bach (chủ domain) | **Bí mật**: ghi vào env pool (chỉ squad xem), người làm CI/CD chép vào GitHub Secrets của `pps-deploy`; không ghi vào repo, PR, issue | W5: domain ở Namecheap. Chỉ dùng biến này nếu Luong Chi Bach chuyển DNS sang Cloudflare; nếu thêm TXT DNS-01 bằng tay thì không cần biến | ⏳ |
| Cổng đã mở ra Internet (danh sách, không phải biến; đề xuất thêm vào registry nếu cần) | Workflow deploy, health check, CP | Tran Dinh Hai | Ghi vào env pool | W1, W6 | ⏳ Dự kiến: Máy 3 PP 443 (80 chuyển sang 443); Máy 4 443 (Edge Proxy) và 9093 (Kafka); Máy 3 CP 443; Máy 5 cổng PMS giới hạn IP squad đối tác; mọi máy mở cổng 22 (SSH, chỉ nhận khóa) và UDP 41641 (Tailscale), các cổng khác đóng; dịch vụ gọi nhau qua Tailscale (PQ-125) |

Biến ứng dụng tự tạo (khóa JWE/JWT, mật khẩu DB, Redis, Eureka, R2, Google OAuth, PayPal) do owner từng service hoặc người làm CI/CD lo, ở branch CI/CD.

## 5. Việc còn chờ

| # | Việc | Người làm | Chờ gì | Status |
|---|---|---|---|---|
| W1 | Nối 10 VM: **đã chốt Tailscale** (PQ-125, 2026-12-14). **Riêng PP cũng cần**, không chỉ để nối với CP: service PP ở Máy 1, 2 (tài khoản Hải) gọi PostgreSQL, Redis ở Máy 6 PP và Eureka, Gateway, Kafka ở Máy 4 (tài khoản anh Ngọc). CI/CD (build, push, deploy) không phụ thuộc việc này, nhưng service chỉ chạy đúng khi đã nối. Tailnet gói Free, Tran Dinh Hai làm admin; máy vào bằng auth key gắn tag (`tag:pp`, `tag:cp`, `tag:shared`); UDP 41641 mở ở security list và `firewalld`. **2026-12-14:** 4 VM tài khoản PP đã nối (nối thẳng, 1 đến 3 ms); anh Ngọc làm PIC CP, nối 6 VM tài khoản CP theo hướng dẫn Tran Dinh Hai gửi riêng; cùng ngày đã nối 3 VM tài khoản A (`shared-m4-gateway`, `cp-m1-services`, `cp-m3-frontend`, nối thẳng 2 ms), 3 VM tài khoản B nối khoảng 23:50 cùng ngày: **10/10 máy trong tailnet**, tag đúng, nối thẳng 1 đến 3 ms. Auth key bị ghi vào log sudo khi nối, cần revoke (máy đã nối không bị ảnh hưởng); tên máy theo [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide\|05 Tra cứu máy]] ([S3-20 #250](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/250)) | Tran Dinh Hai + anh Ngọc (PIC CP) | - | - [x] |
| W2 | User SSH `minh` (Máy 1, 2, 3 PP), `lam` (Máy database CP). **2026-12-14:** đã tạo cả hai (sudo, docker, mỗi user một khóa ed25519). Thêm thiết bị khác (PC hoặc laptop): chủ user tự SSH vào rồi thêm một dòng khóa `.pub` mới vào `~/.ssh/authorized_keys` của mình, hoặc gửi `.pub` cho Tran Dinh Hai thêm giúp; không ghi đè dòng cũ | Tran Dinh Hai | - | - [x] |
| W3 | User `deploy` cho CI. **2026-12-14:** đã tạo trên Máy 1, 2, 3 PP (chỉ nhóm `docker`, không sudo), thêm khóa `gha-pps-deploy` của Luong Chi Bach (fingerprint `SHA256:fYnRzJ0M2TXU13XL7thKBNK4EumbM/NkRidoDZ9FCC4`); `docker ps` chạy được. Đã gửi Luong Chi Bach IP public, port 22 và host key fingerprint từng máy | Tran Dinh Hai | - | - [x] |
| W4 | User Oracle Console cho Lam (nhóm `squad9-admins`) | Tran Dinh Hai | Email của Lam | - [ ] |
| W5 | Bản ghi DNS `roomscanner.me` cho môi trường main (`app-pp`, `api-pp`, `api-cp`, `app-cp`, `kafka`, `pms`) và cách cấp chứng chỉ HTTPS (S3-18 #246). Tran Dinh Hai gửi bảng tên kèm IP và báo CP tên cuối cùng; **Luong Chi Bach (chủ domain, Namecheap) thêm bản ghi** và chọn cách cấp chứng chỉ (TXT DNS-01 thêm tay hay chuyển DNS sang Cloudflare để dùng token) | Tran Dinh Hai (bảng IP), Luong Chi Bach (DNS) | IP Máy 4, Máy 3 CP, Máy 5 | - [ ] |
| W6 | Máy 4 phần chung: Edge Proxy 443, Kafka 9093 `SASL_SSL`. **2026-12-15:** đổi owner sang Luong Chi Bach (có SSH và sudo trên Máy 4); Tran Dinh Hai gửi riêng khóa CA nội bộ PP để ký chứng chỉ Kafka; Luong Chi Bach báo CP người giữ phần chung Máy 4 | Luong Chi Bach | Phần CP trên Máy 4 chốt ở họp squad 16/12 | - [ ] |
| W7 | CP trả lời 6 câu ở Final Plan mục 6. **2026-12-14:** câu 4 xong (cả 2 tài khoản CP là Pay-As-You-Go), câu 5 xong (cả 3 thành viên PP SSH được Máy 4, Máy 5, Máy 6 PP; Tran Dinh Hai, Luong Chi Bach, Tran Nhat Minh gửi khóa `.pub` cho anh Ngọc). Câu 1, 3 Lam trả lời 2026-12-14 (RAM Máy 1, 2 CP khoảng 3,5 GB, Máy 3 CP 0,8 GB, máy database CP 3 GB; CP dùng máy database CP, Lam quản lý); câu 2, 6 không hỏi thêm vì CP làm theo bảng chia máy đã chốt. Phần CP trên Máy 4 chốt ở họp squad 16/12 | Tran Dinh Hai theo dõi | - | - [x] |
| W8 | Sao lưu database PP (Máy 6) hằng ngày ra ngoài; đổi owner 2026-12-15 cùng việc dựng Máy 6 | Luong Chi Bach | Database chạy | - [ ] |
| W9 | Kiểm Cost Analysis tài khoản PP (Pay-As-You-Go, mục tiêu 0 USD) | Tran Dinh Hai | Hằng tuần | - [ ] |
| W10 | Env pool (Excel OneDrive, chỉ chia sẻ trong squad) theo bảng §4.2 | Tran Dinh Hai | - | - [ ] |

## 6. Tài liệu đã đồng bộ theo Oracle

Luong Chi Bach yêu cầu sửa trong PR #249 (review 2026-12-13). Phần GCP giữ lại làm lịch sử, đánh dấu "không chọn", không xóa.

| # | Tài liệu | Chủ | Đã sửa | Status |
|---|---|---|---|---|
| L1 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index\|PLAN-M2-01]] | Tran Nhat Minh (Tran Dinh Hai sửa theo yêu cầu) | Note mới §10 Hạ tầng Oracle; index, roadmap, VM options, các note GCP có callout trỏ sang §10 | - [x] |
| L2 | [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Rationale 05 Hosting]] | Tran Nhat Minh (Tran Dinh Hai sửa) | H8 → H11: Oracle, một môi trường main, quy tắc release, cách trả lời khi giảng viên hỏi | - [x] |
| L3 | AGENTS §3f | Cả team PP | Bảng context và quy tắc 5 theo Oracle: một tài khoản Pay-As-You-Go, không đóng tiền | - [x] |
| L4 | [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment]], [[design-rationales/architecture-design-rationales/11-deployment-view-rationale\|Rationale 11]], HO-M1-11 (D15) | Tran Dinh Hai | D15 v2 (2026-12-14): sơ đồ C4 08 giữ bố cục v1, đổi sang Oracle, mạng Tailscale (PQ-125, chốt 2026-12-14); đặc tả, Rationale 11 §0, HO-M1-11 cập nhật. SVG C4 08 xuất lại khi mở trong Obsidian | - [x] |
| L5 | [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]] | Tran Nhat Minh (Tran Dinh Hai sửa) | Phần GCP thành lịch sử; đề xuất cách giám sát mới, chờ duyệt (PQ-124) | - [x] |
| L6 | [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog\|Sprint 3 Backlog]], issue #234 (S3-07) | Luong Chi Bach | Owner S3-07 trên board là Tran Nhat Minh, phần tạo VM do Tran Dinh Hai làm; S3-17 #245 đang giao Tran Dinh Hai nhưng Luong Chi Bach làm CI/CD. Luong Chi Bach đổi assignee | - [ ] |

## 7. Final Plan: điểm đã đổi so với bản gửi CP

Final Plan gửi CP ngày 2026-12-13; bản trong repo đã cập nhật ngày 2026-12-14 theo các điểm dưới đây:

| Final Plan ghi | Hiện tại |
|---|---|
| Tên miền `roomscanner-s9.me` | `roomscanner.me` (Luong Chi Bach mua) |
| Nối VM bằng Tailscale | Đã chốt (PQ-125, 2026-12-14); đang nối 6 VM tài khoản CP (W1, S3-20) |
| Tên `roomscanner-s9.tech` để dành cho dev | Bỏ: chỉ một môi trường main (PQ-122) |
| iptables trong Ubuntu | VM tài khoản PP chạy Oracle Linux 9.8, tường lửa `firewalld` |
| RAM Máy 1, 2 CP khoảng 5 GB (giả định), máy database CP chờ CP | Lam ước tính 2026-12-14: Máy 1, 2 CP khoảng 3,5 GB, máy database CP khoảng 3 GB |
| 6 câu CP cần xác nhận (mục 6) | CP trả lời đủ 2026-12-14 (W7); Final Plan trên Desktop gửi CP cũng cập nhật cùng ngày |

## 📦 Output
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan hạ tầng M2 squad 9]]
- [Chia máy cho team PP và CP (xlsx)](03-chia-may-pp-cp.xlsx)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|PLAN-M2-01 §10 Hạ tầng Oracle]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/00-index|HO-M1-11 D15 Deployment View]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Rationale 05 Hosting]]
- [[technical-documents/devops/00-index|DevOps registry]]
- [Oracle Compute quotas](https://docs.oracle.com/en-us/iaas/Content/Quotas/Concepts/resourcequotas_topic-Compute_Quotas.htm)
- [Oracle Cost Analysis](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costanalysisoverview.htm)
