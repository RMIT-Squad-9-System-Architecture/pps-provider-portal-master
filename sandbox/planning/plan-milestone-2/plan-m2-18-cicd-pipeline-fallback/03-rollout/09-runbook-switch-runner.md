---
id: PLAN-M2-18-03-09
tags: [planning, milestone-2, cicd, runbook, self-hosted-runner, pps]
aliases: [Runbook đổi runner, Runbook runner Máy 3]
created: 2026-12-23
updated: 2026-12-23
---
# 🔁 Runbook - Đổi runner, Máy 3 hỏng, chạy lại run bị chặn

> [!abstract] TL;DR
> Các tình huống sau khi rollout xong: chuyển 13 repo giữa Máy 3 và runner GitHub bằng một vòng lặp `gh variable`; Máy 3 hỏng thì job **chờ** chứ không lỗi; chạy lại các run bị chặn do hết quota; gỡ hoặc đăng ký lại runner.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/08-guide-r7-docs-handoff|08 Guide R7]]

Biến `ORG`, `REPOS` như [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/00-index#Biến dùng chung trong mọi guide|biến dùng chung]].

## 1. Đổi runner cho cả 13 repo

Về runner của GitHub (chỉ khi quota còn phút):

```bash
for r in $REPOS; do gh variable delete PP_RUNNER -R $ORG/$r && echo "hosted $r"; done
```

Về Máy 3:

```bash
for r in $REPOS; do gh variable set PP_RUNNER -R $ORG/$r --body '["self-hosted","Linux","ARM64","pp-m3"]' && echo "m3 $r"; done
```

**Kiểm:** `for r in $REPOS; do echo "$r $(gh variable get PP_RUNNER -R $ORG/$r 2>/dev/null || echo hosted)"; done`. Biến chỉ có tác dụng với run **mới**; run đang chờ thì hủy rồi chạy lại (§3).

## 2. Máy 3 hỏng hoặc runner offline

| Dấu hiệu | Làm gì |
|---|---|
| Run đứng ở *Queued* lâu | `gh api orgs/$ORG/actions/runners --jq '.runners[]\|{name,status,busy}'`. `offline` → bước dưới |
| Máy 3 còn SSH được | `ssh m3 'S=$(sudo cat /opt/actions-runner/.service); systemctl status "$S" \| head -5; sudo journalctl -u "$S" -n 50 --no-pager'`; khởi động lại: `sudo ./svc.sh stop; sudo ./svc.sh start` |
| Lỗi `203/EXEC` sau khi runner tự cập nhật | `sudo chcon -t bin_t /opt/actions-runner/runsvc.sh` rồi start lại (SELinux) |
| Máy 3 không SSH được | Khởi động lại VM trên Oracle Console. Sau khi lên, runner tự chạy (service `enabled`), run đang chờ tự chạy tiếp |
| Máy 3 hỏng lâu và quota GitHub còn | §1 về runner GitHub; mở issue ghi lại |
| Máy 3 hỏng lâu và hết quota | Tạm ngưng merge vào `main`; xem TD-1801 (runner thứ hai trên Máy 5) |

Job chờ runner tối đa 24 giờ rồi bị hủy. Sau đó chạy lại theo §3.

## 3. Chạy lại run bị chặn hoặc bị hủy

Mỗi repo chỉ cần chạy lại **run `main` mới nhất**: image build từ commit đó đã chứa mọi thay đổi trước nó.

```bash
for r in $REPOS; do
  id=$(gh run list -R $ORG/$r --branch main --limit 1 --json databaseId,conclusion \
       --jq '.[0]|select(.conclusion=="failure" or .conclusion=="cancelled" or .conclusion=="startup_failure")|.databaseId')
  [ -n "$id" ] && gh run rerun $id -R $ORG/$r && echo "rerun $r $id"
done
```

**Kiểm:** các run vừa chạy lại xanh; deploy tương ứng ở `pps-deploy` xanh.

## 4. Gỡ runner hoặc đăng ký lại

Gỡ:

```bash
T=$(gh api -X POST orgs/$ORG/actions/runners/remove-token --jq .token)
printf '%s\n' "$T" | ssh m3 'read -r T; sudo bash -c "cd /opt/actions-runner && ./svc.sh stop && ./svc.sh uninstall" && sudo -u ghrunner env T="$T" bash -c "cd /opt/actions-runner && ./config.sh remove --token \"\$T\""'
unset T
```

Trước khi gỡ, làm §1 để các repo về runner GitHub. Đăng ký lại: làm lại [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/03-rollout/03-guide-r2-register|Guide R2]] từ Bước 2.

**Kiểm:** `gh api orgs/$ORG/actions/runners --jq '.total_count'` giảm 1 (gỡ) hoặc runner lại `online` (đăng ký lại).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/01-problem-and-design#5. Rủi ro và cách giảm|Rủi ro]]
- [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/05-technical-debt|Technical Debt]]
