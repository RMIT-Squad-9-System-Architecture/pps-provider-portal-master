---
id: PLAN-M2-07-04-02
tags: [planning, milestone-2, deployment, guide, ssh, dns, github, pps]
aliases: [Guide S0 Chuẩn bị, Rollout S0]
created: 2026-12-15
updated: 2026-12-15
---
# 🧰 Guide S0 - Chuẩn bị: SSH, sudo, DNS, token, secret

> [!abstract] TL;DR
> Sáu việc, làm từ laptop (Git Bash, đứng ở gốc repo master), chỉ bước 2 cần vào VM. Xong S0 là đóng được GĐ1 của PLAN-M2-01 (còn thiếu DNS). Mỗi bước có lệnh **Kiểm**: đúng kết quả mới đi tiếp.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/01-cicd-design|01 CI/CD]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database|03 Máy 6]]

## Bước 1. SSH được vào Máy 4, 5, 6

Ngày 2026-12-15 `ssh m4` bị `Permission denied (publickey)`: Máy 4 chưa nhận khóa `~/.ssh/id_ed25519`.

1. ✅ 2026-12-15: Máy 4, 5, 6 dùng user **`bachluong`** với khóa `id_ed25519` (không phải `bach`). Đặt `User bachluong` trong từng khối `Host m4`, `Host m5`, `Host m6` của `.local/ssh_config` (SSH lấy giá trị gặp đầu tiên, nên khối riêng phải đứng trước khối chung).
2. Thành viên khác: hỏi anh Ngọc tên user của mình trên 3 máy này.
3. Lần đầu vào Máy 5, 6 sẽ hỏi `yes/no`. Lấy fingerprint đúng qua tailnet (đường đã xác thực) rồi so:
   ```bash
   ssh m1 'ssh-keyscan -t ed25519 $(tailscale ip -4 pp-m6-db) 2>/dev/null | ssh-keygen -lf -'
   ssh m1 'ssh-keyscan -t ed25519 $(tailscale ip -4 shared-m5-pms) 2>/dev/null | ssh-keygen -lf -'
   ```

**Kiểm:** `for h in m4 m5 m6; do ssh $h hostname; done` in ra `shared-m4-gateway`, `shared-m5-pms`, `pp-m6-db`.

## Bước 2. User và sudo cho `minh`, `hai` (T8)

Đề xuất quyền tối thiểu:

| User | Máy | Quyền |
|---|---|---|
| `minh` | `m5` | sudo, docker (làm PMS) |
| `hai` | `m6`, `m4` | không sudo (chỉ xem khi cần); cấp sau nếu bạn muốn |

Trên từng máy (ví dụ `ssh m5`), thay `<pub của Minh>` bằng dòng `.pub` Minh gửi:

```bash
id minh || sudo useradd -m -s /bin/bash minh
sudo install -d -m 700 -o minh -g minh /home/minh/.ssh
echo '<pub của Minh>' | sudo tee -a /home/minh/.ssh/authorized_keys >/dev/null
sudo chown minh:minh /home/minh/.ssh/authorized_keys && sudo chmod 600 /home/minh/.ssh/authorized_keys
command -v restorecon && sudo restorecon -R /home/minh/.ssh     # chỉ Oracle Linux
echo 'minh ALL=(ALL) NOPASSWD:ALL' | sudo tee /etc/sudoers.d/93-minh >/dev/null
sudo chmod 440 /etc/sudoers.d/93-minh && sudo visudo -cf /etc/sudoers.d/93-minh
```

**Kiểm:** `sudo visudo -cf ...` in `parsed OK`; Minh tự chạy `ssh minh@<máy> sudo -n true && echo ok` ra `ok`. Ghi T8 ✅ ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/01-common-context#7. Danh sách TBD|Context chung §7]].

## Bước 3. DNS `roomscanner.me` (W5)

Tách thành bước riêng: [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/08-guide-s0b-domain-dns|Guide S0b Domain và DNS]] (domain strategy, bấm từng mục trên Namecheap, bàn giao CP). Làm song song với S0 được.

## Bước 4. Hai token GitHub (PQ-810)

1. **Token đọc GHCR** (cho VM kéo image): GitHub → **Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)** → **Generate new token (classic)**. Note `pps-ghcr-read`, Expiration **Custom** `2027-02-28`, tick **chỉ** `read:packages`.
2. **Token dispatch** (repo service báo `pps-deploy`): **Fine-grained tokens** → **Generate new token**. Resource owner **RMIT-Squad-9-System-Architecture**, Expiration `2027-02-28`, **Only select repositories**: `pps-deploy`, Permissions → Repository → **Contents: Read and write**. Organization có thể bắt chủ org duyệt token: vào org **Settings** → **Personal access tokens** → **Pending requests** để duyệt.

Không dán token vào chat, file trong repo. Dùng ngay ở bước 5 rồi đóng trang.

## Bước 5. GitHub Secrets

Chạy ở `codebase/pps-deploy`. Giá trị một dòng: dán khi lệnh hỏi. Giá trị nhiều dòng (known hosts): lưu trước vào `../../.local/known_hosts_ci` (thư mục `.local/` của repo master, đã gitignore) rồi nạp bằng `<`:

```bash
ORG=RMIT-Squad-9-System-Architecture
gh secret set GHCR_READ_USER -R $ORG/pps-deploy          # username GitHub của bạn
gh secret set GHCR_READ_TOKEN -R $ORG/pps-deploy         # token bước 4.1
gh secret set DEPLOY_SSH_KEY -R $ORG/pps-deploy < ~/.ssh/pps_gha_deploy
gh secret set DEPLOY_SSH_KNOWN_HOSTS -R $ORG/pps-deploy < ../../.local/known_hosts_ci   # 3 dòng env pool STT 34
for m in 1 2 3; do gh secret set DEPLOY_SSH_HOST_M$m -R $ORG/pps-deploy; done   # env pool STT 33

read -rsp "Dispatch token: " T; echo
for r in provider-client discovery-service gateway-service account-service catalogue-service \
         search-service booking-service rating-service event-notification-service pms-integration-service; do
  printf %s "$T" | gh secret set PPS_DEPLOY_DISPATCH_TOKEN -R $ORG/pps-$r
done; unset T
```

**Kiểm:** `gh secret list -R $ORG/pps-deploy` có đủ 7 tên (`DEPLOY_SSH_HOST_M1` → `M3`, `DEPLOY_SSH_KEY`, `DEPLOY_SSH_KNOWN_HOSTS`, `GHCR_READ_USER`, `GHCR_READ_TOKEN`); `gh secret list -R $ORG/pps-account-service` có `PPS_DEPLOY_DISPATCH_TOKEN`. `ENV_M1` → `ENV_M4` điền ở S2 → S4.

## Bước 6. Báo kênh squad

Gửi một tin: "Luong Chi Bach giữ phần chung Máy 4 (Kafka, Edge Proxy) từ 2026-12-15; nhờ anh Ngọc mở 443/tcp và 9093/tcp ở security list Máy 4; tên DNS: `api-cp`, `app-cp` trỏ ... (CP xác nhận IP)". Việc này là bước 10 của [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/03-machine-4-shared|runbook Máy 4]], nên làm trước họp 16/12.

> [!info] Cập nhật 2026-12-15
> Không cần nhờ mở cổng: 443 ở Máy 4 đã mở sẵn (Caddy CP đang dùng, sau chuyển cho Edge Proxy theo PQ-816); 9093 (Kafka) chỉ dùng trong tailnet, **không** mở ra Internet. Phần thông báo đã gửi Lam qua Messenger (Kafka PP dựng lại, Caddy CP sang `:9443`); tên DNS đã bàn giao ở SD-7.

## Xong S0

Báo Claude: "S0 xong". Claude cập nhật [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#1. Con trỏ hiện tại|Roadmap §1]] (đóng GĐ1) và đổi S0-1 → S0-6 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]]. Làm xong bước nào có thể tự đổi ngay ở đó.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide|05 Tra cứu máy]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|Setup secret cục bộ]]
