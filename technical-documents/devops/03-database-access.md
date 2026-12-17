---
id: TD-DEVOPS-03
tags: [technical-documents, devops, database, pgadmin, ssh, pps]
aliases: [Database Access, Xem dữ liệu database server, DB tunnel]
created: 2026-12-17
updated: 2026-12-17
---
# 🗄️ Xem dữ liệu database trên server (pgAdmin qua tunnel SSH)

> [!abstract] TL;DR
> 15 PostgreSQL, 4 Redis và Elasticsearch của PP nằm ở Máy 6 và chỉ nghe trên IP Tailscale (PQ-815). Laptop không ở trong tailnet, nên muốn xem dữ liệu phải **mở tunnel SSH trước** (shortcut **PPS DB tunnel** hoặc `scripts/db-tunnel.sh`) và **giữ cửa sổ tunnel mở** suốt lúc dùng pgAdmin. Mỗi laptop cài một lần bằng `scripts/setup-db-viewer.ps1` của `pps-deploy`. User `pp_readonly` chỉ đọc. **pgAdmin hỏi mật khẩu nghĩa là tunnel đang tắt**, không phải sai mật khẩu.

**Điều hướng:** ⬆ [[technical-documents/devops/00-index|DevOps]] · ← Prev [[technical-documents/devops/02-domain-strategy|02 Domain Strategy]]

> [!important] Bắt buộc có trong Developer Guide
> Khi soạn tài liệu hướng dẫn quy trình làm việc cho developer (manual workflow, developer guide), phải đưa mục này vào: xem database server thì mở tunnel trước, giữ cửa sổ tunnel mở, và pgAdmin hỏi mật khẩu là do tunnel tắt. Luong Chi Bach yêu cầu ngày 2026-12-17.

## 1. Đường đi

```mermaid
flowchart LR
    P["pgAdmin 4 desktop<br/>trên laptop"] -->|"localhost:15411 → 15425"| T["ssh -L<br/>(cửa sổ PPS DB tunnel)"]
    T -->|"SSH 22, alias m1 → m6"| V["Máy PP bất kỳ<br/>có tài khoản của bạn"]
    V -->|"Tailscale"| M6["Máy 6<br/>15 PostgreSQL :5411 → 5425<br/>4 Redis :6381 → 6384<br/>ES :9200"]
    style T fill:#1F618D,stroke:#154360,color:#ffffff
```

| Câu hỏi | Trả lời |
|---|---|
| Vì sao phải có tunnel? | Database không mở cổng ra internet, chỉ nghe trên IP Tailscale của Máy 6. Laptop không ở trong tailnet nên phải đi nhờ qua SSH |
| Vì sao không dùng tab **SSH Tunnel** có sẵn của pgAdmin? | pgAdmin (paramiko) không đọc được alias `m6` vì alias nằm trong file SSH config được `Include` từ `.local/ssh_config`. Muốn dùng tab đó phải điền IP public vào từng server, trái quy tắc không chép IP. OpenSSH đọc được alias, nên script mở tunnel bằng OpenSSH, còn pgAdmin chỉ nối `localhost` |
| Đi qua máy nào? | Mặc định `m6`. Máy PP nào trong tailnet cũng tới được Máy 6, nên có tài khoản ở máy khác thì dùng `-Via m1` (hoặc `m2`...) |
| Có lộ cổng ra mạng không? | Không. Tunnel chỉ nghe trên `127.0.0.1` của laptop; Máy 6 không đổi gì |

## 2. Ai dùng được, cần gì

| Cần | Ghi chú |
|---|---|
| Tài khoản SSH ở ít nhất một máy PP, có alias trong SSH config | Thiết lập theo [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup\|Thiết lập `.local`]]. Ngày 2026-12-17 Máy 6 có tài khoản `bachluong`, `hai`, `minh`. Chưa có tài khoản ở máy nào thì nhờ infra PIC (Luong Chi Bach) cấp, không dùng chung khóa |
| Windows, Git for Windows (Git Bash), pgAdmin 4 desktop 9.x | pgAdmin tải ở `https://www.pgadmin.org/download/` |
| Mật khẩu user `pp_readonly` | Env pool, dòng `PP_DB_READONLY_PASSWORD`; một mật khẩu cho cả 15 database. Không gửi qua chat |
| Chứng chỉ CA nội bộ PP | Script tự lấy từ Máy 6 qua `ssh m6`. Không có tài khoản Máy 6 thì nhận file `ca.crt` riêng từ infra PIC rồi truyền `-CaFile` |

## 3. Cài một lần trên mỗi laptop

1. Mở pgAdmin 4 một lần, đặt **master password** (mật khẩu riêng của bạn, khóa các mật khẩu pgAdmin lưu), rồi đóng pgAdmin.
2. Mở PowerShell trong `codebase/pps-deploy` và chạy:

   ```powershell
   .\scripts\setup-db-viewer.ps1            # có tài khoản Máy 6
   .\scripts\setup-db-viewer.ps1 -Via m1    # chỉ có tài khoản Máy 1
   ```

   Bị chặn vì ExecutionPolicy thì chạy `powershell -ExecutionPolicy Bypass -File .\scripts\setup-db-viewer.ps1`. Khi được hỏi, dán mật khẩu `pp_readonly` (không hiện chữ).
3. Mở lại pgAdmin: bên trái có nhóm **PPS Máy 6** với 15 server `m6-account-vn` → `m6-pms-integration`.

Script làm 4 bước; bước nào đã xong thì bỏ qua, chạy lại không sao:

| Bước | Kết quả | Ở đâu |
|---|---|---|
| 1. CA | `pp-ca.crt` | `.local/` của vault (Git ignore); không có vault thì `%APPDATA%\pps-db` |
| 2. Mật khẩu | `pgpass.conf` (file mật khẩu của libpq, pgAdmin đọc khi nối) | Như trên |
| 3. pgAdmin | 15 server: `Host` `pp-m6-db`, `hostaddr` `127.0.0.1`, cổng 15411 → 15425, user `pp_readonly`, `sslmode=verify-full`, `gssencmode=disable` | Cấu hình pgAdmin `%APPDATA%\pgAdmin\pgadmin4.db` |
| 4. Shortcut | **PPS DB tunnel** chạy `db-tunnel.sh` trong cửa sổ Git Bash thu nhỏ | Desktop |

`Host` để `pp-m6-db` (tên trong chứng chỉ) còn `hostaddr` là `127.0.0.1`, nhờ vậy kiểm chứng chỉ `verify-full` vẫn đúng dù nối qua `localhost`.

## 4. Dùng hằng ngày

1. Nhấp đúp **PPS DB tunnel** trên Desktop. Cửa sổ Git Bash nằm thu nhỏ ở taskbar: **để nguyên, không đóng, không bấm Ctrl+C**. Không có shortcut thì mở Git Bash ở thư mục vault và chạy `bash codebase/pps-deploy/scripts/db-tunnel.sh` (thêm `m1` nếu đi qua Máy 1).
2. Trong pgAdmin: **PPS Máy 6** → server → **Databases** → tên database → **Schemas** → **public** → **Tables** → chuột phải bảng → **View/Edit Data**. Viết SQL: **Tools** → **Query Tool** → **F5**.
3. Xem xong: đóng cửa sổ tunnel.

## 5. Bảng cổng

| Kho | Database / tên | Cổng Máy 6 | Cổng trên laptop |
|---|---|---|---|
| PostgreSQL | `account_vn`, `account_th`, `account_global` | 5411, 5412, 5413 | 15411, 15412, 15413 |
| PostgreSQL | `catalogue_vn`, `catalogue_th`, `catalogue_global` | 5414, 5415, 5416 | 15414, 15415, 15416 |
| PostgreSQL | `search_vn`, `search_th`, `search_global` | 5417, 5418, 5419 | 15417, 15418, 15419 |
| PostgreSQL | `booking_vn`, `booking_th`, `booking_global` | 5420, 5421, 5422 | 15420, 15421, 15422 |
| PostgreSQL | `rating`, `event_notification`, `pms_integration` | 5423, 5424, 5425 | 15423, 15424, 15425 |
| Redis | account routing, revocation, search cache, booking routing | 6381, 6382, 6383, 6384 | 16381, 16382, 16383, 16384 |
| Elasticsearch | Search | 9200 | 19200 |

Quy tắc: cổng laptop = cổng Máy 6 + 10000. Nguồn: `machines/m6/compose.yaml` của `pps-deploy`.

## 6. Lỗi thường gặp

| Hiện tượng | Nguyên nhân | Cách sửa |
|---|---|---|
| pgAdmin hiện ô hỏi mật khẩu khi bấm vào server | **Tunnel đang tắt**: pgAdmin không nối được nên tưởng sai mật khẩu | Bấm **Cancel**, mở **PPS DB tunnel**, rồi chuột phải server → **Connect Server**. Không cần gõ mật khẩu |
| `connection timeout expired` hoặc `connection refused` | Tunnel đang tắt | Như trên |
| Ô mật khẩu hiện ngay khi mở pgAdmin, trước khi bấm server | Master password của pgAdmin | Mật khẩu bạn tự đặt khi cài. Quên thì bấm **Reset Master Password**; 15 server vẫn còn vì mật khẩu database nằm ở `pgpass.conf` |
| Mỗi lần nối chờ khoảng 8 giây | libpq trên Windows thử GSSAPI trước | Server phải có `gssencmode=disable` (script đã đặt; tự thêm tay thì vào **Parameters**) |
| Cửa sổ tunnel hiện `Tunnel closed` | Mất mạng, máy ngủ, SSH lỗi, hoặc một tunnel khác đang giữ cổng | Đọc dòng lỗi phía trên, bấm Enter, mở lại shortcut. Đang có tunnel khác thì dùng luôn cái đó |
| `** WARNING: connection is not using a post-quantum key exchange` | OpenSSH trên VM cũ hơn trên laptop | Vô hại, kết nối vẫn mã hóa |
| `permission denied` khi `INSERT`, `UPDATE`, `CREATE` | `pp_readonly` chỉ đọc | Đúng thiết kế, xem §7 |
| Tunnel do agent (Claude Code) chạy ngầm tự tắt | Agent dừng tiến trình chạy ngầm khi laptop thiếu RAM | Mở tunnel bằng shortcut hoặc Git Bash riêng, không nhờ agent chạy ngầm |

## 7. Quy tắc

- Chỉ đọc. Sửa dữ liệu qua API của service hoặc migration Flyway; trường hợp khẩn dùng user chủ database và ghi câu lệnh vào issue.
- Không chép dữ liệu thật, ảnh chụp có IP, mật khẩu vào repo, issue, PR hay nhóm chat. Không gửi file `pgpass.conf` cho người khác.
- Không mở cổng database ra public, không dựng pgAdmin web hay Kibana trên VM (PQ-815).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/10-guide-db-viewer|Guide S8 (rollout, Redis Insight, Elasticsearch)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/02-closed-history|PQ-815 (xem DB bằng app desktop qua SSH)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database|Guide S2 Máy 6]]
- [[technical-documents/devops/01-local-environment|Local Environment (database trên laptop, không cần tunnel)]]
- `pps-deploy` README, mục Scripts: `db-tunnel.sh`, `setup-db-viewer.ps1` ([#15](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/15), [#16](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/16))
