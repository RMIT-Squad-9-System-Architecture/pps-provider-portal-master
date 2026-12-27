---
id: HO-M2-01-06-01
tags: [handoffs, milestone-2, deployment, devops, runbook, context, pps]
aliases: [Context hạ tầng M2, Infra Context M2]
created: 2026-12-15
updated: 2026-12-27
---
# 🧭 Context hạ tầng M2 (chung cho cả team)

> [!abstract] TL;DR
> 10 VM ARM trên Oracle Cloud (3 tài khoản), nối với nhau bằng Tailscale, **một môi trường main** (`roomscanner.me`). CI build image `linux/arm64`, đẩy GHCR, SSH vào Máy 1, 2, 3 PP bằng user `deploy` rồi rolling deploy. Đường ống CI/CD dựng được ngay; service backend chỉ chạy khi Máy 6 (database) và Máy 4 (Kafka, Eureka, Gateway) dựng xong.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/00-index|06 Runbook]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index|bach/]]

## 1. Trạng thái (2026-12-15)

| Phần | Trạng thái | Ghi chú |
|---|---|---|
| 10 VM vào tailnet | ✅ | Tag đúng, nối thẳng 1 đến 3 ms (W1) |
| User `deploy` cho CI trên Máy 1, 2, 3 PP | ✅ | Chỉ nhóm `docker`, không sudo (W3) |
| IP, user, host key cho CI | ✅ | Env pool STT 33, 34 |
| Cổng 80, 443 Máy 3 PP | ✅ | Mở ở security list và `firewalld` |
| Đường ống CI/CD (build, push, SSH, rolling, rollback) | ⏳ | Luong Chi Bach, xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/01-cicd-pipeline\|bach/01]] |
| Máy 6 PP (PostgreSQL, Redis, Elasticsearch) | ⏳ | Luong Chi Bach, [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/02-machine-6-database\|bach/02]] |
| Máy 4 phần chung (Edge Proxy, Kafka, Eureka) | ⏳ | Luong Chi Bach, [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/03-machine-4-shared\|bach/03]] (W6) |
| Máy 5 Shared PMS | ⏳ TBD | Tran Nhat Minh, [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/minh/01-machine-5-pms\|minh/01]] |
| DNS `roomscanner.me` | ⏳ | Luong Chi Bach (W5) |
| Service backend PP chạy healthy | ❌ | Chờ Máy 6 và Máy 4 |

## 2. Mười máy

Tên theo mẫu `<team>-<số máy trong Excel>-<vai trò>`, dùng cho cả tên Tailscale và hostname. IP xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide|05 §2]].

| Máy | Tên | Tài khoản | Chạy gì | Cách cập nhật |
|---|---|---|---|---|
| Máy 1 PP | `pp-m1-services` | Hải | Account, Booking, Search (bản 1), Catalogue, Rating | CI (user `deploy`) |
| Máy 2 PP | `pp-m2-services` | Hải | Account, Booking, Search (bản 2), Event Notification, PMS Integration | CI (user `deploy`) |
| Máy 3 PP | `pp-m3-frontend` | Hải | Frontend PP | CI (user `deploy`) |
| Máy 4 (chung) | `shared-m4-gateway` | Ngọc A | Edge Proxy 443, Gateway PP, Gateway CP, Eureka PP x2, Eureka CP x2, Kafka 9093, Redis rate limit | Tay; Gateway PP: **TBD** CI hay tay (Luong Chi Bach) |
| Máy 6 PP | `pp-m6-db` | Ngọc B | 15 PostgreSQL, 4 Redis, Elasticsearch | Tay một lần; bảng do Flyway của service tạo |
| Máy 5 (chung) | `shared-m5-pms` | Ngọc B | Shared PMS (2 bản), PostgreSQL, Redis | Chỉ khi ra version (R6) |
| Máy DB CP | `cp-db` | Hải | Database, cache của CP | CP (Lam) |
| Máy 1, 2, 3 CP | `cp-m1-services`, `cp-m2-services`, `cp-m3-frontend` | Ngọc A, B | Service và frontend CP | CP |

Máy tài khoản Hải: 1 OCPU ARM, 6 GB, Oracle Linux 9.8 (SELinux bật), Docker 29, Compose v5. Máy 4, Máy 6: 2 OCPU, 12 GB. Máy 4, 5, 6: Oracle Linux 9.8 (SELinux bật), kiểm 2026-12-15; user SSH của Luong Chi Bach là `bachluong`.

## 3. Mạng

| Mục | Quy định |
|---|---|
| Service gọi nhau | Qua IP Tailscale 100.x. Không dùng IP private 10.0.0.x (chỉ thông trong một tài khoản) |
| Tên máy | Chỉ `tailscale ping` hiểu tên; `ping`, `curl`, JDBC URL dùng IP 100.x |
| SSH, CI | IP public, cổng 22, chỉ nhận khóa; workflow không cần bước Tailscale |
| Cổng mở ra Internet | Mọi máy: 22, UDP 41641. Máy 3 PP: 80, 443. Máy 4: 443, 9093 (khi dựng). Máy 5: cổng PMS giới hạn IP squad đối tác (**TBD**) |
| Tường lửa | 2 lớp: security list (Oracle Console) và tường lửa trong máy |
| Publish cổng container | Máy 1, 2, 4, 6: vào IP Tailscale của máy hoặc `127.0.0.1`, **không** `0.0.0.0` (cổng Docker có thể đi vòng qua `firewalld`) |

## 4. Quy tắc deploy (tóm tắt R1 → R9)

Đầy đủ ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 §4.1]].

```mermaid
flowchart LR
    PR["PR"] --> CI["CI xanh (R2)"] --> MG["merge main"] --> B["build linux/arm64<br/>tag = commit SHA (R3)"] --> G["GHCR"]
    G --> M1["Máy 1: pull, up,<br/>health check"]
    M1 -- "xanh (R4)" --> M2["Máy 2: pull, up,<br/>health check"]
    M1 -- "đỏ" --> RB["quay về SHA cũ, dừng"]
    M2 --> N["báo kênh squad (R7)"]
    style RB fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style N fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

- Không có môi trường dev (R1); phát triển bằng Docker Compose trên máy cá nhân.
- Migration chỉ thêm, không xóa hay đổi cột (R5): rà ERD kỹ trước lần deploy backend đầu.
- PMS chỉ deploy khi ra version; đổi Kafka, Edge Proxy báo trước 30 phút (R6).
- Từ 10/01/2027 chỉ sửa lỗi (R8). Cột board: Staging = đã merge, Deployment = đang chạy (R9).

## 5. Quy ước trên máy (Luong Chi Bach chốt)

| Mục | Đề xuất | Trạng thái |
|---|---|---|
| Thư mục deploy | `/home/deploy/pps/` (`compose.yaml` và `.env` mỗi máy) | Đề xuất |
| Kéo image GHCR | Workflow chạy `docker login ghcr.io` qua SSH bằng token `read:packages` (PQ-108) | Đề xuất |
| File `.env` | Workflow ghi từ GitHub Secrets, `chmod 600` | Đề xuất |
| Health check | `curl -fsS http://localhost:<port>/actuator/health` qua SSH | Đường dẫn **TBD** theo codebase |
| Rollback | Giữ tag SHA trước, `IMAGE_TAG=<SHA cũ> docker compose up -d` | Đề xuất |
| Dọn image | `docker image prune -f` sau khi deploy xanh | Đề xuất |

## 6. Env pool

Excel trên OneDrive, chỉ squad xem. Không ghi giá trị vào repo. Ô Trạng thái chỉ nhận `Chưa điền`, `Đã điền`, `Đã vào GitHub Secrets`.

| STT | Biến | Ai điền | Trạng thái |
|---|---|---|---|
| 33, 34 | `DEPLOY_SSH_HOST_M1..M3`, `DEPLOY_SSH_USER`, `DEPLOY_SSH_KNOWN_HOSTS` | Tran Dinh Hai | ✅ |
| 35 | `DEPLOY_SSH_KEY` | Luong Chi Bach (thẳng vào GitHub Secrets) | ⏳ |
| 8, 26 | `TRUSTED_PROXY_CIDRS`, `PP_KAFKA_BOOTSTRAP_SERVERS` | Tran Dinh Hai | ✅ (STT 8 có thể đổi khi dựng Edge Proxy) |
| 15 | `EUREKA_URLS` / `EUREKA_USERNAME`, `EUREKA_PASSWORD` | Tran Dinh Hai / Luong Chi Bach | Địa chỉ ✅, user và mật khẩu ⏳ |
| 20, 24, 25 | `PP_DB_*_URL`, `PP_REDIS_*`, `PP_SEARCH_ES_*` | Luong Chi Bach (khi dựng Máy 6) | ⏳ |
| 27, 29 | `PP_KAFKA_*_SASL_*`, `PP_TLS_CERT` / `PP_TLS_KEY` | Luong Chi Bach (khi dựng Máy 4, 6) | ⏳ |
| R2, Google | Người giữ tài khoản dịch vụ ngoài | Luong Chi Bach | ⏳ |

## 7. Danh sách TBD

| # | Câu hỏi | Ai chốt | Hạn |
|---|---|---|---|
| T1 | Gateway PP trên Máy 4 deploy bằng CI hay tay? CI thì cần user `deploy` và `DEPLOY_SSH_HOST_M4` | Luong Chi Bach | ✅ CI, user `deploy` trên Máy 4 (PLAN-M2-07 PQ-807, Luong Chi Bach 2026-12-15) |
| T2 | Đường dẫn health check của service | Luong Chi Bach | ✅ Healthcheck Dockerfile `/actuator/health` = `UP`, chờ 240 giây (PQ-808, 2026-12-15) |
| T3 | Cổng 2 peer Eureka CP trên Máy 4 (đề xuất 8763, 8764), Redis rate limit CP | Lam với PP | Họp squad 16/12 |
| T4 | Edge Proxy chuyển nguyên luồng TLS: dùng PROXY protocol để Gateway biết IP người dùng? | Luong Chi Bach | ✅ Có: Edge gửi PROXY protocol cho Caddy PP (PQ-809, 2026-12-15) |
| T5 | Cổng PMS và danh sách IP squad đối tác được vào Máy 5 | Tran Nhat Minh | Trước khi mở cổng |
| T6 | Hệ điều hành Máy 4 (Ubuntu hay Oracle Linux) | Người vào máy đầu tiên | Khi dựng Máy 4 |
| T7 | Người giữ tài khoản Cloudflare R2 (backup Máy 6 theo D15 V1) | Luong Chi Bach | Trước khi bật backup |
| T8 | Quyền sudo của `hai`, `minh` trên máy tài khoản Ngọc: ✅ Máy 4, Máy 6 (2026-12-27); còn Máy 5 | Luong Chi Bach (anh Ngọc giao 2026-12-15) | Sớm, chặn minh/01 |

## 8. Ai làm gì

| Người | Phần | Folder |
|---|---|---|
| Luong Chi Bach | CI/CD, Máy 6, Máy 4 phần chung, DNS, sudo user PP trên máy tài khoản Ngọc | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/00-index\|bach/]] |
| Tran Nhat Minh | Shared PMS trên Máy 5 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/minh/00-index\|minh/]] |
| Tran Dinh Hai | Tailnet, 4 VM tài khoản PP, Console, chi phí | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/hai/00-index\|hai/]] |
| Anh Ngọc (CP) | 6 VM tài khoản Ngọc, admin tailnet phía CP | - |
| Lam (CP) | `cp-db`, phần CP trên Máy 4 | - |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 Oracle Infrastructure Handoff]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan hạ tầng M2]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide|05 Tra cứu máy]]
- [[technical-documents/devops/00-index|DevOps registry]]
