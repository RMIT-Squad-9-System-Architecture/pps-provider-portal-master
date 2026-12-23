---
id: PLAN-M2-18-03-03
tags: [planning, milestone-2, cicd, guide, self-hosted-runner, systemd, pps]
aliases: [Guide R2 Đăng ký runner, Rollout R2]
created: 2026-12-23
updated: 2026-12-23
---
# 🔗 Guide R2 - Đăng ký runner và chạy như service

> [!abstract] TL;DR
> Lấy registration token của org (chỉ owner lấy được, hết hạn sau 1 giờ), đăng ký runner `pp-m3-runner` với label `pp-m3` vào group `pp-runners`, cài service systemd, đặt giới hạn RAM, CPU theo PQ-1804. Xong bước này runner **online nhưng chưa repo nào dùng**, vì chưa repo nào có biến `PP_RUNNER`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/02-guide-r1-m3-install|02 Guide R1]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/04-guide-r3-pps-deploy|04 Guide R3]]

**Cần trước:** R0 xong, R1 xong. Runner group `pp-runners` đã chỉ cho repo PP (PQ-1805).

## Bước 1. Cho `gh` quyền quản lý runner của org

```bash
gh auth refresh -h github.com -s admin:org
```

Trình duyệt mở trang xác nhận, bấm **Authorize**. Quyền `admin:org` chỉ dùng để lấy token đăng ký và gỡ runner.

## Bước 2. Đăng ký runner (từ laptop, token không hiện trên màn hình)

```bash
ORG=RMIT-Squad-9-System-Architecture
T=$(gh api -X POST orgs/$ORG/actions/runners/registration-token --jq .token)
printf '%s\n' "$T" | ssh m3 "read -r T; sudo -u ghrunner env ACTIONS_RUNNER_INPUT_TOKEN=\"\$T\" bash -c \
  'cd /opt/actions-runner && ./config.sh --unattended --url https://github.com/$ORG --name pp-m3-runner \
  --labels pp-m3 --runnergroup pp-runners --work _work --replace'"
unset T
```

**Kiểm:** cuối output có `Runner successfully added` và `Settings Saved`. Nếu runner vẫn hỏi token (bản runner không đọc biến môi trường): chạy lại lệnh, thay `env ACTIONS_RUNNER_INPUT_TOKEN=\"\$T\"` bằng tham số `--token \"\$T\"` ở cuối `config.sh`. Token lỗi `404`/`401`: tài khoản `gh` chưa là owner (R0 Bước 1) hoặc thiếu `admin:org`.

## Bước 3. Biến môi trường cho job

```bash
ssh m3
printf 'JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=20\n' | sudo -u ghrunner tee -a /opt/actions-runner/.env
sudo cat /opt/actions-runner/.env
```

Thư mục `/opt/actions-runner` có quyền 750 của `ghrunner`, nên user của bạn không `cd` vào được; các lệnh dưới đi qua `sudo` với đường dẫn đầy đủ.

**Kiểm:** `.env` có thêm dòng `JAVA_TOOL_OPTIONS=-XX:MaxRAMPercentage=20` (PQ-1804). Runner đọc file này khi khởi động và truyền cho mọi job, nên mọi JVM (Maven, JVM test Surefire tách ra) tối đa khoảng 1,1 GB. Trong log job sẽ thấy dòng `Picked up JAVA_TOOL_OPTIONS`: đó là dấu hiệu đã áp dụng, không phải lỗi.

## Bước 4. Cài service systemd

```bash
sudo bash -c 'cd /opt/actions-runner && ./svc.sh install ghrunner && ./svc.sh start'
sudo bash -c 'cd /opt/actions-runner && ./svc.sh status' | grep -E 'Active:|status='
```

**Kiểm:** dòng `Active: active (running)`. Trên Oracle Linux 9, `svc.sh` tự gắn nhãn SELinux cho file unit (in dòng `Relabeled ... systemd_unit_file_t`), nên thường không cần bước sửa dưới.

**Nếu thấy `status=203/EXEC` hoặc `Permission denied`** (SELinux `Enforcing` chặn systemd chạy script trong `/opt`):

```bash
sudo chcon -t bin_t /opt/actions-runner/runsvc.sh
sudo bash -c 'cd /opt/actions-runner && ./svc.sh stop; ./svc.sh start; ./svc.sh status' | grep -E 'Active:|status='
```

## Bước 5. Giới hạn RAM, CPU, đĩa và nhường frontend (PQ-1804)

```bash
SVC=$(sudo cat /opt/actions-runner/.service); echo "$SVC"
sudo mkdir -p "/etc/systemd/system/$SVC.d"
printf '[Service]\nMemoryMax=3G\nCPUWeight=20\nIOWeight=20\n' | sudo tee "/etc/systemd/system/$SVC.d/limits.conf"
sudo systemctl daemon-reload && sudo systemctl restart "$SVC"
systemctl show "$SVC" -p MemoryMax -p CPUWeight -p IOWeight -p ActiveState
exit
```

**Kiểm:** `MemoryMax=3221225472`, `CPUWeight=20`, `IOWeight=20`, `ActiveState=active`. Khi job và frontend tranh nhau, container frontend (mặc định 100) được khoảng 5 phần CPU và đĩa, job được 1 phần; lúc frontend rảnh thì job vẫn dùng hết lõi.

> [!note] Giới hạn này không bao gồm container
> `MemoryMax`, `CPUWeight`, `IOWeight` gói tiến trình runner và Maven, Node của job. Container mà job tạo qua Docker (Testcontainers PostgreSQL, builder của buildx khi `docker build`) chạy dưới `dockerd`, không nằm trong giới hạn và có trọng số CPU ngang frontend. R6 đo RAM và tải thật của cả máy trong lúc build.

## Bước 6. Runner online trên GitHub

```bash
gh api orgs/$ORG/actions/runners \
  --jq '.runners[]|{name,status,busy,labels:[.labels[].name]}'
```

**Kiểm:** có `pp-m3-runner`, `status: "online"`, labels gồm `self-hosted`, `Linux`, `ARM64`, `pp-m3`. Trên web: org → **Settings** → **Actions** → **Runners** thấy runner màu xanh **Idle**.

## Bước 7. Frontend vẫn bình thường

```bash
curl -sI https://app-pp.roomscanner.me | head -1
ssh m3 'free -m | sed -n 2p'
```

**Kiểm:** `HTTP/2 200`; runner rảnh chỉ tốn khoảng 100 → 150 MB RAM.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/09-runbook-switch-runner|Runbook: gỡ, đăng ký lại runner]]
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/02-pending-questions/01-open-questions|Open Questions]]
