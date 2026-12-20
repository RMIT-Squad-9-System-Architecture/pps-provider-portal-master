---
id: HO-M2-07
tags: [moc, handoffs, milestone-2, deployment, devops, rollout, pps]
aliases: [HO-M2-07, HO-M2-02, Infra Rollout Handoff, Handoff PLAN-M2-07]
created: 2026-12-18
updated: 2026-12-19
---
# 🚀 HO-M2-07 - Rollout infra và CI/CD (PLAN-M2-07) - Mục lục

> [!abstract] Phạm vi
> Handoff đi kèm [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/00-index|PLAN-M2-07]]. Plan giữ guide làm từng bước và trạng thái; folder này ghi lại **ở mức high level** các thay đổi hạ tầng lớn đã làm: vì sao, làm thế nào, rủi ro, cách quay lui. Dùng để làm report và cho người sau tiếp quản.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/00-index|Milestone 2 Handoffs]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Folder | Nội dung |
|---|---|---|
| 01 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/01-dns-cloudflare-migration/00-index\|📁 Chuyển DNS sang Cloudflare]] | 2026-12-18 (S9-2, PQ-819): lý do, khái niệm, nhật ký từng bước, rủi ro, quay lui, ý cho report |
| 02 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/02-r2-image-storage/00-index\|📁 Kho ảnh Cloudflare R2]] | 2026-12-18 (S9-3 → S9-9): 4 bucket, 4 token, `img-pp`, `logo-pp`, PR #17, deploy, kiểm, quay lui |
| 03 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/03-m6-redis-command-fix/00-index\|📁 Sửa cấu hình Redis Máy 6]] | 2026-12-18 (S8-5, S8-6, PR #18): Redis chạy thiếu nửa cấu hình từ lúc dựng, cách sửa, cách áp, bài học |
| 04 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/04-db-user-split/00-index\|📁 Tách user database]] | 2026-12-19 (S11-6, PQ-822, PR #20): service dùng superuser ở 15 database; tách `<db>_app`, `<db>_migration` |
| 05 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/05-redis-revocation-users/00-index\|📁 User Redis thu hồi token]] | 2026-12-19 (S11-3, PR #21): `pp-account`, `pp-gateway` trên Revocation, `noeviction`, cache `volatile-lru` |
| 06 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/06-token-keys/00-index\|📁 Khóa access token]] | 2026-12-19 (S11-2, S11-4, PR #22): định dạng JWK cho dev, ai có khóa nào |
| 07 | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index\|📁 Manual onboarding cho dev]] | 2026-12-19: cho buổi Sprint Planning kế tiếp. Laptop, repo, secret `.local/`; đọc log Datadog; pgAdmin qua tunnel; code → PR → CI → deploy; quy tắc, hỏi đáp |

## 🧭 Quan hệ với plan

```mermaid
flowchart LR
    P["PLAN-M2-07<br/>guide, tracker"] -->|"thay đổi lớn"| H["HO-M2-07<br/>log high level"]
    H --> R["Report M2"]
    I["HO-M2-01<br/>hạ tầng Oracle"] -->|"đầu vào"| P
    style P fill:#1F618D,stroke:#154360,color:#ffffff
    style H fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style R fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|PLAN-M2-07 Rollout]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|PLAN-M2-07 Plan Status Tracking]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01 Hạ tầng Oracle]]
- [[technical-documents/devops/00-index|DevOps]]
