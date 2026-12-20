---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, devops, ci-cd, oracle, pps]
aliases: [PLAN-M2-01 Oracle Infrastructure, Hạ tầng Oracle cho deploy và CI/CD]
status: In Progress
created: 2026-12-14
updated: 2026-12-14
---
# 🧭 PLAN-M2-01 - Hạ tầng Oracle cho deploy, CI/CD và test khi phát triển

> [!abstract] Tóm tắt
> Note này ghi **mục đích** của việc dựng hạ tầng Oracle (10 VM ARM) và trỏ sang handoff đã làm. Hạ tầng phục vụ 3 việc: deploy hệ thống cho demo Ultimo, chạy CI/CD, và **làm môi trường test trong lúc phát triển**, vì hệ thống microservice quá lớn để chạy đủ trên máy cá nhân. Chi tiết VM, việc đã làm và việc còn chờ nằm ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]].

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|🏠 PLAN-M2-01]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] · [[sandbox/status-tracking|Status Tracking]]

> [!warning] Roadmap và Rationale 05 chưa đổi sang Oracle
> Roadmap, VM Options và Rationale 05 vẫn ghi phương án A (GCP). Việc viết lại các note đó là [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#6. Điểm lệch cần chủ tài liệu sửa|HO-M2-01 §6]] (L1, L2) của chủ PLAN-M2-01. Note này chỉ ghi mục đích và link, không thay roadmap. Đặt trong PLAN-M2-01 vì AGENTS §3f không cho mở plan deploy thứ hai.

## 1. Mục đích

| # | Dùng hạ tầng để | Vì sao |
|---|---|---|
| 1 | **Deploy hệ thống** cho demo, phỏng vấn và chấm | Ultimo cần mỗi máy là một VM riêng (DEP-U01 → DEP-U05) |
| 2 | **Chạy CI/CD** | GitHub Actions build image `arm64`, đẩy lên GHCR, SSH vào VM để deploy (S3-17) |
| 3 | **Test trên hệ thống thật khi phát triển** | PP có 7 service, 10 instance, cộng Gateway, Eureka, Kafka, PostgreSQL, Redis, Elasticsearch, và phải gọi sang CP, PMS. Một máy cá nhân không chạy nổi toàn bộ, nên chỉ test được từng service. Cần một bản chạy đủ trên VM để kiểm tra luồng end-to-end |

```mermaid
flowchart LR
    DEV["👩‍💻 Code trên máy cá nhân<br/>chạy 1 vài service"] --> PR["Pull request"]
    PR --> CI["CI/CD<br/>GitHub Actions, build arm64"]
    CI --> REG["GHCR"]
    REG --> VM["☁️ 10 VM Oracle<br/>chạy đủ hệ thống"]
    VM --> TEST["Test end-to-end<br/>khi phát triển"]
    VM --> DEMO["Demo, chấm Ultimo"]
    style DEV fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style CI fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style VM fill:#1F618D,stroke:#154360,color:#ffffff
    style TEST fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style DEMO fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 2. Task liên quan

Lấy từ board ngày 2026-12-14; cả 4 task còn mở. Phân công theo [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|Sprint 3 Backlog]].

| Task | Issue | Owner trên issue | Phần việc |
|---|---|---|---|
| M2-12.1 | [#220](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/220) | - | Task cha: đi theo PLAN-M2-01 GĐ0 → GĐ7 |
| S3-07 | [#234](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/234) | Tran Nhat Minh | GĐ1: tài khoản, mạng, VM. Phần tạo VM thực tế do Tran Dinh Hai làm (HO-M2-01 L6) |
| S3-17 | [#245](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/245) | Tran Dinh Hai | CI/CD GitHub Actions theo git flow `develop` → `main` |
| S3-18 | [#246](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/246) | Tran Dinh Hai | Tên miền cho môi trường dev và main |
| S3-19 | [#248](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/248) | Luong Chi Bach | DoD cho CI/CD |

## 3. Việc làm và nơi ghi chi tiết

| Việc | Giai đoạn ở Roadmap | Trạng thái 2026-12-13 | Chi tiết |
|---|---|---|---|
| Tài khoản, IAM, quota, budget | GĐ1 | ✅ Tài khoản PP xong; 2 tài khoản của CP chưa kiểm | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#3. Việc đã làm ngày 2026-12-13\|HO-M2-01 §3]] |
| Phân bổ 10 VM cho PP và CP | GĐ1 | ✅ Đã gửi CP, chờ CP trả lời 6 câu | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9\|Final Plan]] |
| Docker, Compose, user SSH trên 4 VM PP | GĐ2 | ✅ Xong; còn user `minh`, `lam`, `deploy` | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#5. Việc còn chờ\|HO-M2-01 §5]] (W2, W3) |
| Nối mạng 10 VM | GĐ3 | ⚪ Chờ squad chọn Tailscale hay mở cổng | HO-M2-01 §5 (W1) |
| Tên miền và HTTPS | GĐ1 | ⚪ Chờ quyền DNS | HO-M2-01 §5 (W5) |
| CI/CD | GĐ4 | ⚪ Có hướng dẫn, chờ khóa `deploy` | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff#4. Hướng dẫn cho CI/CD\|HO-M2-01 §4]] |
| Môi trường test khi phát triển | GĐ4 | 🔴 Chưa chốt, xem mục 4 | PQ-120 |

## 4. Điểm cần chốt

Final Plan gửi CP ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9#5. Không có môi trường dev|§5]]) ghi **không có môi trường dev**, mỗi người test trên máy cá nhân. Mục đích 3 ở trên cần test trên VM khi phát triển, nên hai chỗ đang lệch nhau. Câu hỏi ghi ở **PQ-120** trong [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/02-pp-team|sổ câu hỏi Team PP]].

## 📦 Output
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01 Hạ tầng Oracle và chiến lược deploy]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|Oracle Infrastructure Handoff]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan hạ tầng M2 squad 9]]

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap|Roadmap GĐ0 → GĐ7]]
- [[sandbox/planning/plan-milestone-2/plan-m2-04-sprint-task-breakdown/03-sprint-3-backlog|Sprint 3 Backlog]]
- [[technical-documents/devops/00-index|DevOps registry]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Rationale 05 Hosting]]
