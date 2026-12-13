---
id: PLAN-M2-07
tags: [planning, milestone-2, repository, docker]
aliases: [Containerize Common Steps]
created: 2026-12-12
updated: 2026-12-12
---
# 🐳 Bước chung containerize (§6.1)

> [!abstract] Tóm tắt
> Tám bước cho mỗi repo: `.dockerignore`, Dockerfile, cấu hình từ biến môi trường, healthcheck, chạy thử, thêm vào Compose, CI, README.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-containerize-ci/00-index|Task 4 Containerize]] · [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|🏠 PLAN-M2-07]] · [[sandbox/status-tracking|Status Tracking]]

## 6. Containerize và chạy local

Mục tiêu: một lệnh `docker compose up` trong `pps-deploy` dựng đủ hạ tầng và các service đã init trên máy cá nhân.

## 6.1. Bước chung

1. Thêm `.dockerignore`. Spring: `target/`, `.git/`, `.idea/`, `*.md`, `.env*`. Frontend: `node_modules/`, `dist/`, `.git/`, `.env*`.
2. Thêm `Dockerfile` theo mẫu §6.2 hoặc §6.3: multi-stage, chạy bằng user không phải root.
3. Mọi cấu hình đọc từ biến môi trường theo ba profile `local`, `dev`, `prod` (§6.8): chỉ `local` có giá trị mặc định (trỏ `localhost`). Không bake secret vào image; file `.env.local` không commit, chỉ commit `.env.example`.
4. Health check: Spring dùng `/actuator/health`, frontend dùng `/`.
5. Chạy thử ở máy local:
   ```bash
   docker build -t <repo>:local .
   docker run --rm -p <port>:<port> --env-file .env.local <repo>:local
   ```
6. Thêm service vào Compose local của `pps-deploy` (§6.6).
7. Thêm workflow CI trên PR (§6.5).
8. README thêm mục "Chạy local" (Maven/npm và Docker); port và biến mới ghi vào DevOps registry.
