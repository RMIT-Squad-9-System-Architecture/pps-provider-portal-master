---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, devops, oracle, pps]
aliases: [PLAN-M2-01 Oracle Infrastructure, Hạ tầng Oracle M2]
status: Active
created: 2026-12-14
updated: 2026-12-17
---
# 🟧 PLAN-M2-01 - Hạ tầng Oracle (thay phương án A)

> [!abstract] Tóm tắt
> Từ 2026-12-13, squad deploy M2 trên **Oracle Cloud**: 10 VM ARM (A1.Flex) trên 3 tài khoản, **một môi trường main duy nhất**, Docker Compose. Note này nêu mục đích hạ tầng, các quyết định (PQ-121 → PQ-123), phân bổ máy, phần nào của phương án A (GCP) bị thay, các task Sprint 3 liên quan và liên kết tới bàn giao [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]]. Các note 03 → 08 giữ nội dung GCP làm lịch sử.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] · Bàn giao [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01]]

## 1. Mục đích hạ tầng

| # | Mục đích | Cách đáp ứng |
|---|---|---|
| M1 | **Deploy** đúng DEP-U01 → DEP-U05: mỗi team ≥ 5 máy (VM tính là máy), Máy 4 và Máy 5 dùng chung | 10 VM: 9 máy theo đề bài cho 2 team + 1 VM database của CP |
| M2 | **CI/CD**: merge `main` là tự build image `linux/arm64`, đẩy GHCR, deploy lên VM | GitHub Actions SSH vào Máy 1, 2, 3 PP bằng user `deploy` (S3-17, S3-19) |
| M3 | **Test trên hệ thống khi develop**: microservice quá lớn để chạy đủ ở local | Không dựng dev riêng (PQ-122). Mỗi người chạy phần mình làm bằng Docker Compose ở local; tích hợp đầy đủ kiểm trên môi trường main sau khi merge (cột **Staging** của board) |

## 2. Quyết định

| PQ | Quyết định | Nguồn |
|---|---|---|
| PQ-121 | Thay phương án A (3 tài khoản GCP Free Trial) bằng **Oracle Cloud**: 2 tài khoản của anh Ngọc (CP) và 1 tài khoản PP của Tran Dinh Hai | Squad thống nhất qua nhóm chat 2026-12-13; Luong Chi Bach duyệt ở review PR #249 |
| PQ-122 | **Chỉ một môi trường main**, không dựng dev. Lý do: còn khoảng 4 tuần, tài nguyên ít, rubric Deployment chấm bản deploy đúng 5 máy, không chấm số môi trường. Thay đề xuất H2 của PQ-120 | Luong Chi Bach, comment PR #249 2026-12-13 |
| PQ-123 | Phía PP chỉ cần **một người có tài khoản Pay-As-You-Go** (Tran Dinh Hai, để tạo đủ 4 VM) và **không đóng tiền**: mọi VM là A1.Flex Always Free, quota chặn tài nguyên tốn tiền. 2 tài khoản CP (anh Ngọc) cũng là Pay-As-You-Go (CP xác nhận 2026-12-14) | Tran Dinh Hai 2026-12-14 |

Lý do và trade-off: [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Rationale 05]] (H8 → H11).

## 3. Phân bổ 10 VM

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/04-oracle-infrastructure-overview.excalidraw]]

| # | Tài khoản | VM | Máy | Team | Chạy gì |
|---|---|---|---|---|---|
| 1 | Ngọc | 12 GB | Máy 4 (chung) | Chung | Edge Proxy 443, Gateway PP, Gateway CP, Eureka mỗi team, Kafka, Redis rate limit |
| 2 | Ngọc | 12 GB | Máy 6 PP | PP | 15 PostgreSQL, 4 Redis, Elasticsearch của PP |
| 3 | Ngọc | 6 GB | Máy 1 CP | CP | Service CP bản 1 |
| 4 | Ngọc | 6 GB | Máy 2 CP | CP | Service CP bản 2 |
| 5 | Ngọc | 6 GB | Máy 3 CP | CP | Frontend CP |
| 6 | Ngọc | 6 GB | Máy 5 (chung) | Chung + squad đối tác | Shared PMS (2 bản), PostgreSQL, Redis |
| 7 | Hải | 6 GB | Máy 1 PP | PP | Account, Booking, Search (bản 1), Catalogue, Rating |
| 8 | Hải | 6 GB | Máy 2 PP | PP | Account, Booking, Search (bản 2), Event Notification, PMS Integration |
| 9 | Hải | 6 GB | Máy 3 PP | PP | Frontend PP |
| 10 | Hải | 6 GB | Máy database CP | CP | Database, cache của CP |

Thông số, IAM, quota và trạng thái từng máy: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 §2, §3]]. Bảng chia máy gửi CP: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan]].

## 4. Phần nào của phương án A bị thay

| Note | Nội dung GCP | Thay bằng |
|---|---|---|
| [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/00-index\|03 VM Options]] | 3 tài khoản GCP, e2-standard-2 / e2-small / e2-medium, Singapore | Oracle A1.Flex ARM 6 GB và 12 GB, Singapore và Singapore West (§3) |
| [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/04-service-placement-and-capacity\|04 Placement]] | Ngân sách RAM theo loại máy GCP | Container giữ nguyên chỗ; ngân sách RAM theo VM 6 GB (khoảng 4,5 GB trống sau hệ điều hành) và 12 GB, đo lại khi deploy |
| [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security\|05 Network]] | VPC peering A-C, B-C; SSH qua IAP; Cloud NAT | Tailscale (PQ-125, chốt 2026-12-14); cổng 22 giữ mở, chỉ nhận khóa. Tường lửa 2 lớp: security list và `firewalld` |
| [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus\|06 Kubernetes]] | k3s trên 10 VM GCP | Vẫn là điểm cộng sau Compose; node ARM, nối qua Tailscale (PQ-125) |
| [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills\|08 Risks]] | Rủi ro credit, quota trial GCP | Rủi ro mới ở §7 |
| [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]] | Cloud Monitoring, Cloud Logging, Ops Agent | Chờ PQ-124 (đề xuất trong Rationale 09) |

[[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/07-source-review|07 Source Review]] giữ nguyên: đối chiếu tài liệu nguồn không phụ thuộc cloud.

## 5. Task Sprint 3

| Task | Issue | Nội dung | Owner trên board |
|---|---|---|---|
| S3-07 | [#234](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/234) | Tài khoản, mạng, VM (GĐ1). Tài khoản PP và 4 VM đã xong 2026-12-13 | Tran Nhat Minh (phần VM do Tran Dinh Hai làm); GĐ1 🟢 2026-12-16 |
| S3-17 | [#245](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/245) | CI/CD với GitHub Actions | Luong Chi Bach (đổi 2026-12-16); Done, DoD 10/10 |
| S3-18 | [#246](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/246) | Tên miền: chỉ còn môi trường main trên `roomscanner.me` (PQ-122) | Tran Dinh Hai |
| S3-19 | [#248](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/248) | Definition of Done cho CI/CD | Luong Chi Bach |
| S3-20 | [#250](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/250) | Quyết định, thiết kế và dựng mạng giữa 10 VM (PQ-125) | Tran Dinh Hai + PIC CP |

## 6. Giai đoạn

| Giai đoạn | Trạng thái theo Oracle |
|---|---|
| GĐ0 Chốt đầu vào | 🟢 Phương án (PQ-121), domain (PQ-106), môi trường (PQ-122) đã chốt |
| GĐ1 Tài khoản, quota, domain | 🟢 2026-12-16: tài khoản PP, 4 VM, IAM, quota, budget (2026-12-13); DNS, SSH Máy 4 và Máy 6 PP |
| GĐ2 Skeleton một máy | 🟢 2026-12-17: Compose local một lệnh; RAM, CPU đo trên VM ([[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#GĐ2 - Walking skeleton trên 1 máy\|Roadmap §3]]) |
| GĐ3 Skeleton trên các VM | 🟡 Phần PP đạt (S6 8/8, [#251](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/251)); còn luồng qua Kafka giữa 2 service, phần CP |
| GĐ4 Service thật + CI/CD | 🟡 Song song qua PLAN-M2-07: 10 instance đúng D03, CI/CD tự quay về; còn seed data, nghiệp vụ, giám sát |
| GĐ5 → GĐ7 | Giữ thứ tự ở [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap\|Roadmap]]; PQ-125 (cần cho GĐ3) đã chốt Tailscale 2026-12-14 |

Quy tắc release (CI xanh, tag SHA, rolling deploy, health check và tự quay về, migration chỉ thêm, đóng băng 10/01): [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#4.1. Quy tắc deploy (Luong Chi Bach chốt 2026-12-13, review PR #249)|HO-M2-01 §4.1]].

## 7. Rủi ro mới

| Rủi ro | Mức | Cách xử lý |
|---|---|---|
| Hai tài khoản CP cùng một người; Oracle có thể khóa | Trung bình | Mọi cấu hình, script trên GitHub (H7); dựng lại trên tài khoản khác |
| Oracle hết chỗ A1 khi phải tạo lại máy | Trung bình | Không Stop máy; không xóa máy khi chưa có máy thay |
| Tài khoản PP Pay-As-You-Go có gắn thẻ | Thấp | Quota chỉ cho A1 4 OCPU / 24 GB / 200 GB, không Load Balancer; budget báo cho 3 người; kiểm Cost Analysis hằng tuần |
| Image amd64 không chạy trên ARM | Cao nếu quên | CI build `linux/arm64` (HO-M2-01 C2) |
| Một môi trường: lỗi release ảnh hưởng thẳng bản demo | Trung bình | CI bắt buộc xanh, rolling deploy, health check, tự quay về bản trước, đóng băng từ 10/01 |
| Máy 4, Máy 6 PP ở tài khoản CP | Trung bình | User SSH riêng cho PP trên 2 máy đó; quyền restart phần chung theo K80 |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01 Hạ tầng Oracle]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Rationale 05 Hosting]]
- [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09 Observability]]
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|Sprint 3 Backlog]]
- [[technical-documents/devops/00-index|DevOps registry]]
