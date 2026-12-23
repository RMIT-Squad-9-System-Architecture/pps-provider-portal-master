---
id: PLAN-M2-18-03-04
tags: [planning, milestone-2, cicd, guide, github-actions, pps-deploy, pps]
aliases: [Guide R3 pps-deploy lên runner, Rollout R3]
created: 2026-12-23
updated: 2026-12-24
---
# 🚚 Guide R3 - `pps-deploy` chạy trên runner Máy 3

> [!abstract] TL;DR
> `pps-deploy` đi trước vì mọi repo service đều gọi `deploy.yml` của nó. Đặt biến `PP_RUNNER` cho `pps-deploy`, Claude mở PR (đổi `runs-on`, đưa khóa SSH vào `$RUNNER_TEMP`, ShellCheck bằng container). CI của chính PR này chạy trên Máy 3 và là phép thử đầu tiên. Merge xong thì deploy lại `provider-client` bằng **tag đang chạy**, để thử đường deploy mà không đổi gì trên máy.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/03-guide-r2-register|03 Guide R2]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/05-guide-r4-service-repos|05 Guide R4]]

**Cần trước:** R2 xong, runner `online`.

## Bước 1. Đặt biến `PP_RUNNER` cho `pps-deploy`

```bash
ORG=RMIT-Squad-9-System-Architecture
gh variable set PP_RUNNER -R $ORG/pps-deploy --body '["self-hosted","Linux","ARM64","pp-m3"]'
gh variable list -R $ORG/pps-deploy
```

**Kiểm:** danh sách có `PP_RUNNER` đúng giá trị trên. Workflow cũ chưa đọc biến này nên chưa có gì đổi.

## Bước 2. Claude mở PR `chore/self-hosted-runner` trong `pps-deploy`

Claude làm ở `codebase/pps-deploy`, nhánh `chore/self-hosted-runner`:

| File | Thay đổi |
|---|---|
| `.github/workflows/ci.yml` | `compose`, `scripts`: `runs-on: ${{ fromJSON(vars.PP_RUNNER \|\| '"ubuntu-latest"') }}`. ShellCheck: `docker run --rm -v "$PWD:/mnt" -w /mnt koalaman/shellcheck:v0.11.0 -x <các file như cũ>` |
| `.github/workflows/deploy.yml` | `plan`, `deploy-first`, `deploy-second`: cùng `runs-on` như trên |
| `.github/actions/deploy-machine/action.yml` | `D="$RUNNER_TEMP/ssh"`; ghi `id_deploy`, `known_hosts`, `config` vào `$D` (quyền 700/600); mọi lệnh dùng `ssh -F "$D/config"`, `scp -F "$D/config"`; `UserKnownHostsFile` trỏ vào `$D/known_hosts`; bước cuối `rm -rf "$D"` |
| `deploy.yml`, bước *Clean up* | `rm -rf "$RUNNER_TEMP/ssh"` thay cho `rm -f ~/.ssh/id_deploy` |

PR theo template của repo, mô tả ghi link PLAN-M2-18.

**Kiểm (CI của PR):**

```bash
RUN=$(gh run list -R $ORG/pps-deploy --branch chore/self-hosted-runner --limit 1 --json databaseId --jq '.[0].databaseId')
gh run watch $RUN -R $ORG/pps-deploy
gh api repos/$ORG/pps-deploy/actions/runs/$RUN/jobs --jq '.jobs[]|"\(.name)\t\(.runner_name)\t\(.conclusion)"'
```

Hai job `compose`, `scripts` đều `success` và `runner_name` là `pp-m3-runner`.

**Nếu job đứng ở *Queued*:** runner offline hoặc label sai. Xem `gh api orgs/$ORG/actions/runners` và Runbook §2.
**Nếu `scripts` lỗi ở *Smoke test*:** thiếu công cụ trên Máy 3 mà `ubuntu-latest` có sẵn. Claude đọc log, thêm cài đặt vào workflow hoặc chạy test trong container; không cài tay lên Máy 3.

## Bước 3. Review và merge

Bạn review diff (chú ý action `deploy-machine`), merge bằng merge commit như mọi PR. CI trên `main` chạy lại trên Máy 3.

**Kiểm:** run `main` mới nhất của `pps-deploy` xanh, `runner_name` là `pp-m3-runner`.

## Bước 4. Deploy thử bằng tag đang chạy

```bash
TAG=$(ssh m3 'sudo grep -h "^TAG_PROVIDER_CLIENT=" /home/deploy/pps/tags.env' | cut -d= -f2); echo "$TAG"
gh workflow run deploy.yml -R $ORG/pps-deploy -f service=provider-client -f tag="$TAG"
sleep 5
RUN=$(gh run list -R $ORG/pps-deploy --workflow deploy.yml --limit 1 --json databaseId --jq '.[0].databaseId')
gh run watch $RUN -R $ORG/pps-deploy
gh api repos/$ORG/pps-deploy/actions/runs/$RUN/jobs --jq '.jobs[]|"\(.name)\t\(.runner_name)\t\(.conclusion)"'
```

Nếu không tìm thấy `tags.env`: lấy tag từ run deploy gần nhất (tóm tắt run ghi `deploy provider-client sha-xxxxxxx`), hoặc `ssh m3 'docker ps --format "{{.Image}}" | grep provider-client'`.

**Kiểm:**
1. `plan`, `deploy first machine` là `success`, chạy trên `pp-m3-runner`; `deploy second machine` là `skipped` (provider-client chỉ có Máy 3).
2. Khóa không còn lại trên Máy 3: `ssh m3 'sudo ls -la /home/ghrunner/.ssh 2>&1; sudo find /opt/actions-runner/_work/_temp -name id_deploy'` không in ra file `id_deploy` nào.
3. `curl -sI https://app-pp.roomscanner.me | head -1` ra `HTTP/2 200`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design#4. Thay đổi code (Claude viết PR ở R3, R4)|Thay đổi code]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/01-cicd-design|PLAN-M2-07 Thiết kế CI/CD]]
