---
id: PLAN-M2-18-03-02
tags: [planning, milestone-2, cicd, guide, vm, self-hosted-runner, pps]
aliases: [Guide R1 Cài runner Máy 3, Rollout R1]
created: 2026-12-23
updated: 2026-12-23
---
# 🛠️ Guide R1 - Cài runner trên Máy 3

> [!abstract] TL;DR
> Trên Máy 3: cài `git` và các gói runner cần, tạo user hệ thống `ghrunner` có quyền Docker, tải runner Linux ARM64 bản mới nhất vào `/opt/actions-runner` và kiểm SHA-256. Chưa đăng ký với GitHub (R2), nên bước này không ảnh hưởng CI hay frontend.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/01-guide-r0-owner-prepare|01 Guide R0]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/03-guide-r2-register|03 Guide R2]]

## Bước 1. Vào Máy 3 và cài gói

```bash
ssh m3
sudo dnf install -y git tar jq libicu
sudo dnf install -y 'dnf-command(config-manager)'
sudo dnf config-manager --add-repo https://cli.github.com/packages/rpm/gh-cli.repo
sudo dnf install -y gh --repo gh-cli
git --version; gh --version | head -1
```

**Kiểm:** `git version 2.x`, `gh version 2.x`. (`libicu` là thư viện runner .NET cần; thiếu thì runner báo lỗi ICU khi chạy. `gh` cần cho bước `publish` của repo service: bước đó gọi `gh api .../dispatches` để báo `pps-deploy`; `ubuntu-latest` có sẵn `gh`, Máy 3 thì không. Thiếu nhắc từ bản đầu của plan, phát hiện ở R4 ngày 2026-12-23.)

## Bước 2. User `ghrunner`

Runner chạy bằng user riêng, không dùng `bach`, `deploy` hay `opc`, để job không đọc được khóa và file của user khác.

```bash
id ghrunner || sudo useradd --system --create-home --home-dir /home/ghrunner --shell /bin/bash ghrunner
sudo usermod -aG docker ghrunner
sudo install -d -o ghrunner -g ghrunner -m 750 /opt/actions-runner
sudo -u ghrunner docker ps --format '{{.Names}}'
```

**Kiểm:** lệnh cuối in tên 3 container đang chạy của Máy 3 (provider-client, Caddy...). Nếu báo `permission denied ... docker.sock`: chạy lại `usermod`, rồi thử lại.

> [!warning] Nhóm `docker` tương đương quyền root
> Ai điều khiển được job trên runner thì điều khiển được Máy 3. Vì vậy runner chỉ nhận job từ repo private của PP (PQ-1805) và không nhận PR từ fork (R0 Bước 5). Ghi nợ TD-1803.

## Bước 3. Tải runner ARM64 và kiểm SHA-256

Thư mục `/opt/actions-runner` có quyền 750 của `ghrunner`, user của bạn không `cd` vào được, nên chạy cả khối bằng `ghrunner`:

```bash
sudo -u ghrunner bash -c 'set -e
cd /opt/actions-runner
REL=$(curl -fsSL https://api.github.com/repos/actions/runner/releases/latest)
V=$(printf "%s" "$REL" | jq -r .tag_name | sed "s/^v//"); echo "runner $V"
SHA=$(printf "%s" "$REL" | jq -r .body | sed -n "s/.*BEGIN SHA linux-arm64 -->\([0-9a-f]\{64\}\)<!-- END SHA linux-arm64.*/\1/p")
echo "sha ${SHA:-EMPTY}"; [ -n "$SHA" ]
curl -fsSLo runner.tar.gz "https://github.com/actions/runner/releases/download/v$V/actions-runner-linux-arm64-$V.tar.gz"
echo "$SHA  runner.tar.gz" | sha256sum -c -'
```

**Kiểm:** dòng cuối in `runner.tar.gz: OK`. Nếu `sha EMPTY` (GitHub đổi cách ghi release notes): lấy SHA-256 của `linux-arm64` trên trang release của `actions/runner` rồi kiểm tay. **Không** giải nén nếu không ra `OK`.

## Bước 4. Giải nén và cài thư viện phụ

```bash
sudo -u ghrunner bash -c "cd /opt/actions-runner && tar xzf runner.tar.gz && rm runner.tar.gz"
sudo bash -c "cd /opt/actions-runner && ./bin/installdependencies.sh" | tail -3
sudo ls /opt/actions-runner
getenforce
```

**Kiểm:** `installdependencies.sh` in `Finish Install Dependencies`; thư mục có `bin`, `externals`, `config.sh`, `run.sh`. **Chưa có `svc.sh`** là đúng: `config.sh` tạo file này lúc đăng ký (R2). Ghi lại kết quả `getenforce` (`Enforcing` thì R2 có thể cần bước sửa SELinux).

## Bước 5. Máy 3 vẫn phục vụ bình thường

```bash
free -m | sed -n 2p; df -h / | tail -1
exit
curl -sI https://app-pp.roomscanner.me | head -1
```

**Kiểm:** RAM `available` vẫn khoảng 4 GB, ổ còn khoảng 17 GB, trang trả `HTTP/2 200`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design#2. Máy nào chạy được CI (đo lúc 13:11, 2026-12-23, chỉ đọc)|Số đo Máy 3]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet|Cheatsheet lệnh]]
