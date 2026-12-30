---
id: HO-M2-01-06-03
tags: [handoffs, milestone-2, deployment, devops, runbook, security, secrets, ssh, pps]
aliases: [Setup secret cục bộ, Local Secrets Setup]
created: 2026-12-15
updated: 2026-12-15
---
# 🔐 Giữ IP và secret ở máy cá nhân (`.local/`)

> [!abstract] TL;DR
> Mỗi người giữ IP thật, host key và secret trong thư mục `.local/` ở gốc repo. `.gitignore` chặn thư mục này, hook `.githooks/pre-commit` chặn thêm một lớp (IP, khóa, token, giá trị trong `.local/*.env`). `~/.ssh/config` gọi `.local/ssh_config` bằng một dòng `Include`, nên gõ `ssh m1` là vào máy mà repo không có IP nào. Nguồn chung vẫn là env pool; `.local/` chỉ là bản sao của từng người.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/00-index|06 Runbook]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet|02 Cheatsheet]]

## 1. Ở đâu có gì

| Nơi | Chứa gì | Lên git? |
|---|---|---|
| Repo (sẽ public, TW-E02) | Runbook, cheatsheet dùng alias, mẫu có placeholder ở note này | Có |
| `.local/` ở gốc repo | `ssh_config`, `hosts.env` (IP, fingerprint), `secrets.env` (mật khẩu, token) | **Không** |
| Env pool (OneDrive squad) | IP, host key, biến không bí mật | Không |
| GitHub Secrets | `DEPLOY_SSH_KEY`, token, mật khẩu cho CI | Không |
| `~/.ssh/` | Private key của mình, `known_hosts` | Không |

```mermaid
flowchart LR
    EP["Env pool<br/>(OneDrive)"] -- "chép tay" --> L[".local/<br/>ssh_config, hosts.env"]
    L -- "Include" --> S["~/.ssh/config"]
    S --> C["ssh m1"]
    R["Repo: cheatsheet<br/>chỉ alias"] --> C
    H["pre-commit hook"] -. "chặn IP, secret" .-> R
    style L fill:#fadbd8,stroke:#c0392b,color:#1a1a1a
    style R fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style H fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 2. Cài một lần (Windows, Git Bash)

1. Tạo thư mục ở gốc repo:
   ```bash
   mkdir -p .local && git check-ignore -v .local/ssh_config   # phải in ra dòng .gitignore
   ```
2. Tạo `.local/ssh_config` theo mẫu §3, điền IP từ env pool (STT 33) hoặc từ Tran Dinh Hai, anh Ngọc.
3. Thêm vào **đầu** `~/.ssh/config` (Windows: `C:\Users\<tên>\.ssh\config`), sửa đường dẫn theo chỗ clone repo. Hai dòng để chạy được cả `ssh` của Git Bash lẫn OpenSSH của Windows; dòng không khớp bị bỏ qua:
   ```
   Include /d/<đường dẫn repo>/.local/ssh_config
   Include D:/<đường dẫn repo>/.local/ssh_config
   ```
4. Bật hook cho bản clone này:
   ```bash
   git config core.hooksPath .githooks
   ```
5. Thử: `ssh -G m1 | grep ^hostname` in ra IP; `ssh m1 hostname` in ra `pp-m1-services`. Lần đầu so fingerprint với env pool rồi mới gõ `yes`.

## 3. Mẫu file (chỉ placeholder)

`.local/ssh_config`:

```
Host m1 m1d
  HostName <IP public Máy 1 PP, env pool STT 33>
Host m2 m2d
  HostName <IP public Máy 2 PP>
Host m3 m3d
  HostName <IP public Máy 3 PP>
# Máy 4, 5, 6 (tài khoản anh Ngọc) dùng user khác Máy 1, 2, 3: đặt User ở đây, trước khối chung
Host m4
  HostName <IP public shared-m4-gateway>
  User <user anh Ngọc cấp, ví dụ bachluong>
Host m5
  HostName <IP public shared-m5-pms>
  User <user anh Ngọc cấp>
Host m6
  HostName <IP public pp-m6-db>
  User <user anh Ngọc cấp>

Host m1 m2 m3 m4 m5 m6
  User <bach | minh | hai>
  IdentityFile ~/.ssh/<khóa của bạn>
  IdentitiesOnly yes
  ServerAliveInterval 30

# Chỉ người giữ khóa gha-pps-deploy
Host m1d m2d m3d
  User deploy
  IdentityFile ~/.ssh/<khóa deploy>
  IdentitiesOnly yes
```

`.local/hosts.env` (dùng `source .local/hosts.env` trong Git Bash):

```
PP_M1_IP=<...>
PP_M2_IP=<...>
PP_M3_IP=<...>
SHARED_M4_IP=<...>
SHARED_M5_IP=<...>
PP_M6_IP=<...>
TS_M1=<IP Tailscale, lấy bằng tailscale status>
TS_M2=<...>
TS_M3=<...>
TS_M4=<...>
TS_M5=<...>
TS_M6=<...>
```

`.local/secrets.env`: mỗi dòng `KEY=VALUE` (mật khẩu, token mình giữ). Hook đọc file này để chặn commit chứa đúng các giá trị đó.

## 4. Hook pre-commit chặn gì

| Chặn | Ví dụ |
|---|---|
| File trong `.local/`, `.env`, `ssh_config`, `*.pem`, `*.key`, khóa SSH | `git add -f .local/hosts.env` |
| IPv4 thật trong dòng thêm mới | IP public, IP Tailscale `100.x.x.x`. Bỏ qua `127.*`, `0.0.0.0`, `10.*`, `172.16-31.*`, `192.168.*` |
| Khóa và token | `BEGIN ... PRIVATE KEY`, `ghp_`, `github_pat_`, `tskey-`, `AKIA...`, fingerprint `SHA256:...` |
| Giá trị trong `.local/*.env` dài từ 8 ký tự | Mật khẩu DB lỡ dán vào note |

Bị chặn thì thay giá trị bằng placeholder `<...>` hoặc alias. Không dùng `git commit --no-verify` để vượt hook.

> [!warning] Lỡ commit hoặc push IP, secret
> Báo Luong Chi Bach và Tran Dinh Hai ngay. Secret: xoay (đổi) giá trị trước, rồi mới xóa khỏi lịch sử Git. Repo phải sạch cả lịch sử trước khi public (AGENTS §3f.6).

## 5. Lưu ý

- Thư mục bắt đầu bằng dấu chấm nên Obsidian không index `.local/`. Nếu ổ chứa repo đồng bộ lên OneDrive, Google Drive thì `.local/` cũng lên theo.
- Agent (Claude, Codex...) không in hay chép nội dung `.local/` sang file khác; không đọc, trừ phiên của Luong Chi Bach khi Luong Chi Bach đã cho phép việc đó (AGENTS §3f.6 và §3f.11).
- `.gitignore` không có tác dụng với file đã được track: hook là lớp thứ hai.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/02-command-cheatsheet|02 Cheatsheet]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/05-machine-access-guide|05 Tra cứu máy và cách truy cập]]
- [[technical-documents/devops/00-index|DevOps registry]]
