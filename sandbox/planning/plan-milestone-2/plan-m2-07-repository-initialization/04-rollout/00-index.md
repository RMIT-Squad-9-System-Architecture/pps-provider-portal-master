---
id: PLAN-M2-07-04
tags: [moc, planning, milestone-2, deployment, cicd, devops, rollout, pps]
aliases: [Rollout infra và CI/CD, PLAN-M2-07 Rollout]
created: 2026-12-15
updated: 2026-12-18
---
# 🚀 Rollout infra và CI/CD lên VM - Mục lục

> [!abstract] Phạm vi
> Đưa hệ thống PP lên 10 VM Oracle sớm để team dev và test trên môi trường thật, theo **một môi trường duy nhất** chạy từ nhánh `main` (PQ-122, người dùng chốt 2026-12-15). Thứ tự: chuẩn bị (S0) → code pipeline (S1) → Máy 6 → Máy 4 → Máy 1, 2, 3 → Máy 5 → kiểm đầu cuối. **Claude** viết code, script, workflow và mở PR; **người dùng** review, merge và làm mọi thao tác trên VM theo guide, mỗi bước có điểm kiểm.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|PLAN-M2-07]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design|01 Thiết kế CI/CD]]

## 1. Ranh giới phạm vi

| Phần | Máy | Làm? |
|---|---|---|
| Service PP (Account, Booking, Search, Catalogue, Rating, Event Notification, PMS Integration) | `pp-m1-services`, `pp-m2-services` | ✅ |
| Frontend PP | `pp-m3-frontend` | ✅ |
| Database PP (15 PostgreSQL, 4 Redis, Elasticsearch) | `pp-m6-db` | ✅ |
| Gateway PP, Eureka PP 2 peer | `shared-m4-gateway` | ✅ |
| **Chung:** Kafka (1 broker, `SASL_SSL` 9093), Edge Proxy 443 | `shared-m4-gateway` | ✅ (đổi gì báo kênh squad trước 30 phút, R6) |
| **Chung:** Shared PMS kèm PostgreSQL, Redis | `shared-m5-pms` | ✅ |
| DNS `roomscanner.me` (cả bản ghi `app-cp`, `api-cp` theo IP CP gửi) | Namecheap | ✅ (chủ domain) |
| User Kafka cho CP | Broker Máy 4 | ✅ khi CP gửi danh sách |
| Gateway CP, Eureka CP, Redis rate limit CP | `shared-m4-gateway` | ❌ CP tự làm; Edge Proxy chỉ chừa đường `api-cp` |
| Service, frontend, database CP | `cp-m1-services`, `cp-m2-services`, `cp-m3-frontend`, `cp-db` | ❌ |

## 2. Các bước

Trạng thái từng bước và từng mục con: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]].

| Bước | Việc | Ai | Note | GĐ PLAN-M2-01 |
|---|---|---|---|---|
| S0 | Chuẩn bị: sửa SSH Máy 4, sudo `hai`/`minh`, token GHCR và dispatch, GitHub Secrets | Người dùng | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/02-guide-s0-prepare\|02]] | Đóng GĐ1 |
| S0b | Domain strategy, DNS `roomscanner.me` (PP làm hết; CP thêm giúp 2 bản ghi rồi bàn giao) | Người dùng | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/08-guide-s0b-domain-dns\|08]] | Đóng GĐ1 (W5) |
| S1 | Code: merge tách profile, Dockerfile build `arm64`, CI đẩy GHCR, `pps-deploy` có Compose từng máy và workflow deploy | Claude viết PR, người dùng merge | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design\|01]] | GĐ2 |
| S2 | Máy 6: Docker, TLS, 15 PostgreSQL, 4 Redis, Elasticsearch, backup | Người dùng trên VM | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database\|03]] | GĐ3 |
| S3 | Máy 4: Kafka `SASL_SSL`, Eureka PP, Gateway PP, Edge Proxy | Người dùng trên VM | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/04-guide-s3-m4-shared\|04]] | GĐ3 |
| S4 | Máy 1, 2, 3: deploy lần đầu bằng workflow, bật deploy tự động từ `main` | Người dùng (chạy workflow, theo dõi) | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/05-guide-s4-app-machines\|05]] | GĐ3 → GĐ4 |
| S5 | Máy 5: hạ tầng PMS, deploy skeleton Shared PMS (`pms-v0.1.0`) cho squad khác gọi; nghiệp vụ khi PQ-804 chốt | Người dùng, Tran Nhat Minh | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/06-guide-s5-m5-pms\|06]] | GĐ4 |
| S6 | Kiểm đầu cuối FE → Gateway → service → Kafka, theo dõi hằng ngày | Người dùng | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/07-monitoring\|07]] | Bằng chứng GĐ3, GĐ4 |
| S7 | Giám sát Datadog: agent từng máy, dashboard, 5 monitor, log | Người dùng | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/09-guide-s7-datadog\|09]] | GĐ4 (một phần) |
| S8 | Xem dữ liệu DB bằng app desktop (pgAdmin 4, Redis Insight) qua đường hầm SSH, user chỉ đọc | Người dùng | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/10-guide-db-viewer\|10]] | - |
| S9 | Kho ảnh R2: 4 bucket, 4 token, URL công khai (PQ-819), sửa biến R2 ở Compose | Người dùng (Cloudflare), Claude PR | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/11-guide-s9-r2-images\|11]] | Thêm 2026-12-18 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/12-infra-gap-review\|rà soát]]) |
| S10 | Topic Kafka: 38 topic PP tạo theo catalog, báo CP danh sách topic CP tạo; ACL theo PQ-821 | Claude script, người dùng chạy | Viết khi bắt đầu | Thêm 2026-12-18 |
| S11 | Secret và cấu hình bảo mật nội bộ: khóa JWE, JWT, user Redis Revocation, chính sách đuổi key, secret partner, user Flyway (PQ-822) | Claude PR, người dùng chạy | Viết khi bắt đầu | Thêm 2026-12-18 |
| S12 | Dịch vụ ngoài: SMTP (PQ-820) và SPF, DKIM, DMARC; PayPal Sandbox; Google OAuth | Người dùng tạo tài khoản, Claude nối biến | Viết khi bắt đầu | Thêm 2026-12-18 |
| S13 | Backup an toàn, trước demo: bucket lock, cảnh báo backup quá 26 giờ, snapshot Máy 6 | Người dùng, Claude | Viết khi bắt đầu | Thêm 2026-12-18 |

```mermaid
flowchart LR
    S0["S0 Chuẩn bị"] --> S1["S1 Code<br/>(PR)"]
    S0B["S0b DNS"] --> S3
    S0B --> S4
    S0B --> S5
    S1 --> S2["S2 Máy 6<br/>database"]
    S1 --> S3["S3 Máy 4<br/>Kafka, Eureka, Gateway"]
    S2 --> S4["S4 Máy 1, 2, 3<br/>deploy tự động"]
    S3 --> S4
    S3 --> S5["S5 Máy 5 PMS"]
    S4 --> S6["S6 Kiểm đầu cuối"]
    S5 --> S6
    S1 --> S7["S7 Datadog<br/>(từng máy khi có Docker)"]
    S2 --> S8["S8 Xem DB<br/>(pgAdmin desktop)"]
    S6 --> S9["S9 → S13<br/>infra còn thiếu<br/>(rà 2026-12-18)"]
    style S0 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style S1 fill:#1F618D,stroke:#154360,color:#ffffff
    style S4 fill:#1F618D,stroke:#154360,color:#ffffff
    style S6 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style S9 fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 3. Quy tắc khi làm

- **Mỗi guide làm tuần tự**, sau mỗi bước chạy lệnh **Kiểm** và chỉ đi tiếp khi ra đúng kết quả. Lệch thì dừng, chép output (bỏ IP, mật khẩu) gửi Claude.
- Lệnh dùng alias `m1` → `m6` ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|Setup secret cục bộ]]); mật khẩu sinh ra để ở `pps-deploy/.secrets/` (gitignore) và env pool, không dán vào chat, repo, PR.
- Không tạo hay nâng tài nguyên cloud, không mở cổng mới khi chưa hỏi (AGENTS §3f.5). Cổng đã có: Máy 3 PP 80, 443; Máy 4 cần 443, 9093 (S3 nhờ anh Ngọc mở).
- Đổi Kafka, Edge Proxy: báo kênh squad trước 30 phút (R6). Mỗi lần deploy: CI tự báo hoặc báo tay (R7).
- Xong một mục: đổi trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]], ghi ngày và bằng chứng; xong S0 cập nhật [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#1. Con trỏ hiện tại|Roadmap PLAN-M2-01 §1]].

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design\|Thiết kế CI/CD]] | Pipeline, file trong `pps-deploy`, secret, tag, rolling, rollback, việc code S1 |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/02-guide-s0-prepare\|Guide S0 Chuẩn bị]] | SSH Máy 4, sudo, DNS, token, secret |
| 08 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/08-guide-s0b-domain-dns\|Guide S0b Domain và DNS]] | Domain strategy, bản ghi Namecheap từng bước, bàn giao CP; bản tham chiếu ở [[technical-documents/devops/02-domain-strategy\|Domain strategy (DevOps)]] |
| 09 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/09-guide-s7-datadog\|Guide S7 Datadog]] | Site, API key, agent, dashboard, monitor (bấm từng mục UI) |
| 10 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/10-guide-db-viewer\|Guide S8 xem dữ liệu DB]] | pgAdmin 4 desktop, Redis Insight qua SSH, user chỉ đọc (bấm từng mục) |
| 11 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/11-guide-s9-r2-images\|Guide S9 kho ảnh R2]] | DNS sang Cloudflare (PQ-819), bucket, URL công khai, token, Compose, kiểm (bấm từng mục) |
| 12 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/12-infra-gap-review\|Rà soát infra 2026-12-18]] | So thiết kế với deploy: 5 nhóm thiếu thành S9 → S13, PQ-819 → PQ-822 |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database\|Guide S2 Máy 6]] | Database PP và backup |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/04-guide-s3-m4-shared\|Guide S3 Máy 4]] | Kafka, Eureka PP, Gateway PP, Edge Proxy |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/05-guide-s4-app-machines\|Guide S4 Máy 1, 2, 3]] | Deploy lần đầu, bật tự động |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/06-guide-s5-m5-pms\|Guide S5 Máy 5]] | Hạ tầng PMS |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/07-monitoring\|Theo dõi]] | Kiểm đầu cuối, kiểm hằng ngày, xử lý sự cố |
| ↗ | [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking\|Plan Status Tracking]] | Trạng thái mọi mục |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#4. Đầu ra cho CI/CD|HO-M2-01 §4 (R1 → R9, C1 → C5)]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context|Context hạ tầng chung]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|PLAN-M2-01 Roadmap]]
