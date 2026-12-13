---
id: HO-M2-01
tags: [handoffs, milestone-2, deployment, devops, oracle, pps]
aliases: [Oracle Infrastructure Handoff]
created: 2026-12-13
updated: 2026-12-13
---
# HO-M2-01 - Hạ tầng Oracle và chiến lược deploy

> [!abstract] Tóm tắt
> Squad 9 chuyển hạ tầng M2 từ phương án A (thuần GCP, PLAN-M2-01) sang **Oracle Cloud**: 10 VM ARM (A1.Flex) trên 3 tài khoản. Ngày 2026-12-13 Tran Dinh Hai dựng xong 4 VM của tài khoản PP: IAM cho Luong Chi Bach và Tran Nhat Minh, quota chặn tạo tài nguyên tốn tiền, budget cảnh báo, Docker và Compose, user SSH. Note này ghi hiện trạng, hướng dẫn cho CI/CD, việc còn chờ và các điểm lệch mà chủ PLAN-M2-01, Rationale 05 và D15 cần sửa.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]] · [[sandbox/handoffs/handoffs-milestone-2/00-index|Milestone 2 Handoffs]] · [[sandbox/status-tracking|Status Tracking]]

> [!warning] Chưa phải quyết định đã ghi vào plan
> PLAN-M2-01 và AGENTS §3f vẫn ghi phương án A (GCP). Việc đổi sang Oracle đã được squad thống nhất qua nhóm chat ngày 2026-12-13 nhưng **chưa sửa plan và rationale**. Mục 6 liệt kê việc cần sửa và người sửa.

## 1. Vì sao đổi sang Oracle

- Phương án A cần 3 tài khoản GCP Free Trial do 3 người khác nhau đăng ký. Các phương án AWS (tài khoản Free 100 USD) không đủ thời gian chạy 24/7 từ giữa tháng 12 tới hết thời gian chấm (khoảng 09/02/2027), và một số tài khoản AWS của nhóm bị khóa.
- Anh Ngọc (CP) có sẵn 2 tài khoản Oracle (2 VM 12 GB và 4 VM 6 GB). Tran Dinh Hai đăng ký thêm 1 tài khoản cho PP (4 VM 6 GB). Tổng 10 VM, đủ 9 máy theo DEP-U01 → DEP-U05 cho 2 team, cộng 1 VM cho database của CP.
- Chi tiết phân bổ và câu hỏi cho CP: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan]].

## 2. Hiện trạng 10 VM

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

## 4. Hướng dẫn cho CI/CD

| # | Việc | Ghi chú |
|---|---|---|
| 1 | User `deploy` riêng cho GitHub Actions trên Máy 1, 2, 3 PP | Nhóm `docker`, **không sudo**. Khóa ed25519 riêng (không passphrase), private key để trong GitHub Secrets; không dùng khóa cá nhân. Chờ Luong Chi Bach gửi `deploy_key.pub` |
| 2 | Image build cho `linux/arm64` | Máy A1 là ARM; image amd64 không chạy. Dùng `docker buildx` |
| 3 | Registry | GHCR private, VM pull bằng token chỉ đọc (theo PQ-108 của PLAN-M2-01) |
| 4 | SSH từ GitHub Actions | Cổng 22 hiện mở ra Internet (chỉ nhận khóa). Nếu squad chọn Tailscale và đóng cổng 22 thì workflow phải thêm bước nối Tailscale |
| 5 | Service gọi sang Máy 4 (Kafka, Eureka) | Chưa chạy được cho tới khi chốt cách nối mạng (mục 5) |
| 6 | Biến và secret | Khai báo ở [[technical-documents/devops/00-index\|DevOps registry]], không commit giá trị secret |

## 5. Việc còn chờ

| # | Việc | Người làm | Chờ gì |
|---|---|---|---|
| W1 | Cách nối 10 VM: Tailscale (mạng riêng, đóng cổng 22) hay mở cổng public theo danh sách IP. **Riêng PP cũng cần**, không chỉ để nối với CP: service PP ở Máy 1, 2 (tài khoản Hải) gọi PostgreSQL, Redis ở Máy 6 PP và Eureka, Gateway, Kafka ở Máy 4 (tài khoản anh Ngọc). CI/CD (build, push, deploy) không phụ thuộc việc này, nhưng service chỉ chạy đúng khi đã nối. Nên chốt trước khi dựng Máy 4 và Máy 6 | Cả squad quyết | Thảo luận nhóm |
| W2 | User SSH `minh` (Máy 1, 2, 3 PP), `lam` (Máy database CP) | Tran Dinh Hai | Khóa `.pub` của Tran Nhat Minh (PC và laptop), của Lam |
| W3 | User `deploy` cho CI | Tran Dinh Hai | `deploy_key.pub` của Luong Chi Bach |
| W4 | User Oracle Console cho Lam (nhóm `squad9-admins`) | Tran Dinh Hai | Email của Lam |
| W5 | Bản ghi DNS `roomscanner.me` (`app-pp`, `api-pp`, `api-cp`, `app-cp`, `kafka`, `pms`) và HTTPS | Tran Dinh Hai, Luong Chi Bach (chủ domain) | Quyền DNS, IP Máy 4 và Máy 3 CP |
| W6 | Máy 4 phần chung: Edge Proxy 443, Kafka 9093 `SASL_SSL` | Tran Dinh Hai | Quyền SSH Máy 4 (tài khoản anh Ngọc), W1 |
| W7 | CP trả lời 6 câu ở Final Plan mục 6 | Lam, anh Ngọc | CP |
| W8 | Sao lưu database hằng ngày ra ngoài | Mỗi team | Database chạy |
| W9 | Kiểm Cost Analysis tài khoản PP (Pay-As-You-Go) | Tran Dinh Hai | Hằng tuần |

## 6. Điểm lệch cần chủ tài liệu sửa

Theo quy tắc chỉ sửa tài liệu của mình, các mục dưới đây là **yêu cầu**, không sửa trong nhánh này.

| # | Tài liệu | Chủ | Cần sửa |
|---|---|---|---|
| L1 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index\|PLAN-M2-01]] (roadmap, VM options, network, pending questions) | Tran Nhat Minh | Đổi phương án A (GCP) sang Oracle; mở PQ mới cho việc đổi phương án (AGENTS §3f.9); ghi bằng chứng GĐ1 |
| L2 | [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale\|Rationale 05 Hosting]] | Tran Nhat Minh | Ghi lý do chọn Oracle, lý do bỏ GCP và AWS |
| L3 | AGENTS §3f | Cả team PP (file dùng chung) | Bảng context còn ghi GCP; mục 5 cấm nâng trả phí và yêu cầu 3 tài khoản của 3 người. Thực tế: tài khoản PP đã nâng Pay-As-You-Go (để tạo đủ 4 VM), 2 tài khoản CP cùng một người. Cần squad xác nhận và sửa quy tắc |
| L4 | [[technical-documents/c4/08-deployment-provider-portal\|C4 Deployment]], [[design-rationales/architecture-design-rationales/11-deployment-view-rationale\|Rationale 11]], HO-M1-11 (D15) | Tran Dinh Hai | Vẽ lại theo Oracle: bỏ VPC peering, IAP, Cloud NAT; ARM64; mạng theo W1. Làm ở PR sau |
| L5 | [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]] | Tran Nhat Minh | Cloud Monitoring, Ops Agent của GCP không còn dùng được; chọn cách giám sát mới |
| L6 | Issue #234 (S3-07) và [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog\|Sprint 3 Backlog]] | Luong Chi Bach | Owner S3-07 đang ghi Tran Nhat Minh; phần tạo VM thực tế do Tran Dinh Hai làm; nội dung "tài khoản, VPC, VM theo PLAN-M2-01" cần đổi theo Oracle |

## 7. Đính chính Final Plan (bản gửi CP)

Final Plan là bản đã gửi CP ngày 2026-12-13, giữ nguyên nội dung. Những điểm đã đổi sau khi gửi:

| Final Plan ghi | Hiện tại |
|---|---|
| Tên miền `roomscanner-s9.me` | `roomscanner.me` (Luong Chi Bach mua) |
| Nối VM bằng Tailscale | Chưa chốt, cả squad quyết (W1) |
| iptables trong Ubuntu | VM tài khoản PP chạy Oracle Linux 9.8, tường lửa `firewalld` |

## 📦 Output
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan hạ tầng M2 squad 9]]
- [Chia máy cho team PP và CP (xlsx)](03-chia-may-pp-cp.xlsx)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01 Deployment Research]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/00-index|HO-M1-11 D15 Deployment View]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Rationale 05 Hosting]]
- [[technical-documents/devops/00-index|DevOps registry]]
- [Oracle Compute quotas](https://docs.oracle.com/en-us/iaas/Content/Quotas/Concepts/resourcequotas_topic-Compute_Quotas.htm)
- [Oracle Cost Analysis](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/costanalysisoverview.htm)
