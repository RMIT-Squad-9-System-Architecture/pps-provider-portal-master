---
id: HO-M2-07-07
tags: [handoffs, milestone-2, onboarding, developer-guide, cicd, git-flow, pps]
aliases: [Onboarding 04 CI/CD, Code PR CI deploy]
created: 2026-12-19
updated: 2026-12-24
---
# 🔁 Onboarding 04 - Code → PR → CI → merge → deploy

> [!abstract] TL;DR
> Một nhánh dài là `main`. Checkout `feature/<tên>/<s#-nn>-<slug>` từ `main`, mở PR, chờ **1 review + CI xanh**, tác giả merge. **Merge là deploy**: CI build image `sha-<7>`, tự gọi `pps-deploy` đưa lên máy. Merge xong báo kênh squad.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|Onboarding]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/03-database-pgadmin|03 pgAdmin]] · Next → [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/05-rules-and-faq|05 Quy tắc]]

## 1. Một vòng

```mermaid
flowchart LR
    M0["main"] -->|"1. checkout"| F["feature/minh/s4-03-booking-quote"]
    F -->|"2. commit, push"| PR["3. PR vào main"]
    PR -->|"CI: verify, docker"| C{"CI xanh<br/>+ 1 review"}
    C -->|"4. tác giả merge"| M["main"]
    M -->|"CI: publish image<br/>sha-7 lên GHCR"| D["pps-deploy<br/>deploy.yml"]
    D -->|"5. tự deploy"| VM["Máy 1, 2, 3, 4"]
    style C fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style VM fill:#1F618D,stroke:#154360,color:#ffffff
```

```bash
git checkout main && git pull
git checkout -b feature/<tên>/<s#-nn>-<slug>     # lỗi: fix/<tên>/<s#-nn>-<slug>
# code, ./mvnw verify ở local
git push -u origin HEAD
gh pr create --base main
```

| Quy ước | Nội dung |
|---|---|
| Tên nhánh | `feature/<owner>/<s#-nn>-<slug>` hoặc `fix/...`, ví dụ `feature/minh/s4-03-booking-quote`. Không dùng `develop` |
| Merge | Chỉ **merge commit** (giữ commit từng người cho thống kê đóng góp), tác giả tự merge |
| PR | Nhỏ, merge trong ngày. Chưa xong thì để trên nhánh, không merge vào `main` |
| Sau merge | Báo kênh squad: repo, PR, tag `sha-<7>` |

## 2. CI kiểm gì

| Repo | Job trên PR | Khi merge `main` |
|---|---|---|
| 9 repo service | `verify` (`./mvnw verify`, có Testcontainers), `docker` (build thử, chỉ khi đổi `Dockerfile`, `pom.xml`, `.mvn/`) | `publish`: build `arm64`, đẩy GHCR, gọi deploy |
| `pps-provider-client` | `build` (lint, build, test), `docker` | Như trên |
| `pps-deploy` | `compose`, `scripts` | Không tự deploy |

Từ 2026-12-23 mọi job chạy trên **một** runner ở Máy 3 (`pp-m3-runner`, PLAN-M2-18), không phải runner GitHub: job đứng **Queued** vài phút là đang xếp hàng, không phải lỗi. Một PR mất khoảng 1,5 phút, merge đến lúc deploy xong khoảng 4 phút.

CI đỏ: tab **Checks** của PR → job ❌ → mở bước đỏ đọc log. Chạy lại: **Re-run failed jobs**. Xem cả 11 repo một lúc: [[technical-documents/git-flow/04-ci-and-branch-health|CI & Branch Health §2]].

## 3. Biết deploy xong chưa

1. Repo `pps-deploy` → tab **Actions** → workflow **deploy**: lượt mới nhất mang tên service, ✅ là xong.
2. Kiểm API: `curl https://api-pp.roomscanner.me/actuator/health` trả `200`.
3. Xem log service mới lên: Datadog, note 02.

Deploy đỏ, hoặc bản mới làm hỏng: báo Luong Chi Bach. **Rollback** = deploy lại tag `sha-<7>` trước đó (Actions → deploy → **Run workflow**); chỉ infra làm.

## 4. Không làm

- Không SSH vào máy sửa file, `docker restart` tay để "chữa cháy": lần deploy sau sẽ ghi đè, và không ai biết đã đổi gì.
- Không dùng tag `latest`, không push thẳng `main`.
- Không merge khi CI đỏ, kể cả "chỉ sửa README".

## 5. Thêm biến môi trường mới

Service cần biến mới (URL, cờ bật tắt, secret):

1. Đặt tên theo [[technical-documents/devops/00-index|DevOps registry]], đọc bằng `${TEN_BIEN}` trong `application.yml`, có giá trị mặc định cho local nếu không phải secret.
2. Thêm vào `pps-deploy/local/.env.example` nếu local cần.
3. **Báo Luong Chi Bach trước khi merge**: infra thêm vào Compose từng máy, env pool, `ENV_M*`. Merge trước khi infra thêm thì service khởi động thiếu biến và deploy đỏ.

## 6. Thêm topic Kafka

Trên broker Máy 4 (dùng chung với CP) chưa tạo topic nào: S10 đã bỏ khỏi rollout, chờ feature Kafka đầu tiên. Dev làm feature cần topic `pp.*` (tên theo D06): **báo Luong Chi Bach trước khi merge**. Infra thêm `topics.txt` và script tạo topic vào `pps-deploy` theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/13-guide-s10-kafka-topics|Guide S10]], tạo topic, rồi dev mới merge. Ở local, Kafka trong Compose tự tạo topic khi service gửi tin đầu tiên.

## 🔗 Liên kết kiến thức
- [[technical-documents/git-flow/01-branching-model|Branching Model]]
- [[technical-documents/git-flow/02-environments-and-promotion|Environments & Promotion]]
- [[technical-documents/git-flow/04-ci-and-branch-health|CI & Branch Health]]
