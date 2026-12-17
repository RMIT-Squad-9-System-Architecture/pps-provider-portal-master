---
id: PLAN-M2-07-04-10
tags: [planning, milestone-2, deployment, database, guide, pgadmin, pps]
aliases: [Guide S8 xem dữ liệu DB, DB Viewer M2, Rollout S8]
created: 2026-12-15
updated: 2026-12-17
---
# 🗄️ Guide S8 - Xem dữ liệu PostgreSQL, Redis, Elasticsearch bằng app desktop

> [!abstract] TL;DR
> Bước cuối của Rollout (PQ-815, chốt 2026-12-15): xem bảng bằng **pgAdmin 4 bản desktop** trên laptop, user **chỉ đọc** `pp_readonly`. Không dựng pgAdmin web, Kibana trên VM, không mở cổng database. **Đổi cách 2026-12-17:** không dùng tab SSH Tunnel của pgAdmin; OpenSSH mở tunnel bằng `scripts/db-tunnel.sh` (shortcut **PPS DB tunnel**), pgAdmin nối `localhost:15411` → `15425`. Mỗi laptop cài một lần bằng `scripts/setup-db-viewer.ps1`. Hướng dẫn dùng hằng ngày cho cả team: [[technical-documents/devops/03-database-access|Database Access]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/09-guide-s7-datadog|09 Datadog]]

## 1. Cách đi

```mermaid
flowchart LR
    L["Laptop<br/>pgAdmin 4 desktop"] -->|"localhost:15411 → 15425"| T["ssh -L<br/>db-tunnel.sh"]
    T -->|"SSH 22, alias m1 → m6"| V["Máy PP có tài khoản"]
    V -->|"Tailscale<br/>TLS verify-full"| PG["Máy 6: 15 PostgreSQL<br/>4 Redis, ES"]
    style T fill:#1F618D,stroke:#154360,color:#ffffff
```

Database chỉ nghe IP Tailscale của Máy 6; laptop không ở trong tailnet nên phải đi qua SSH. Ban đầu guide dùng tab **SSH Tunnel** của pgAdmin, nhưng khi làm (2026-12-17) gặp hai chỗ vướng:

| Vướng | Cách xử lý |
|---|---|
| pgAdmin (paramiko) không đọc alias `m6` trong SSH config được `Include` từ `.local/ssh_config`; dùng tab đó phải điền IP public vào 15 server | `scripts/db-tunnel.sh` mở tunnel bằng OpenSSH (đọc được alias), forward 20 cổng về `127.0.0.1` (cổng Máy 6 + 10000). IP Tailscale lấy lúc chạy bằng `tailscale ip -4 pp-m6-db`, đi qua được mọi máy PP |
| libpq trên Windows thử GSSAPI, mỗi lần nối chờ khoảng 8 giây | `gssencmode=disable` ở mỗi server: còn 0,7 giây |

`Host` của server là `pp-m6-db` (tên trong chứng chỉ), `hostaddr` là `127.0.0.1`, nên `verify-full` vẫn đúng khi nối qua `localhost`.

## 2. Chuẩn bị

1. `pp_readonly` đã có trên 15 PostgreSQL từ S2 (init `machines/m6/init/10-readonly.sh`, mật khẩu `PP_DB_READONLY_PASSWORD` dùng chung); không cần chạy `create-readonly.sh`.
2. Tài khoản SSH ở một máy PP, có alias trong SSH config. Mật khẩu `pp_readonly` lấy ở env pool.
3. Cài pgAdmin 4 desktop (`https://www.pgadmin.org/download/` → **Windows**), mở một lần đặt **master password**, đóng lại.

**Kiểm:** `ssh m6 hostname` (hoặc máy bạn có tài khoản) trả tên máy.

## 3. Cài bằng script

PowerShell trong `codebase/pps-deploy`: `.\scripts\setup-db-viewer.ps1` (thêm `-Via m1` nếu không có tài khoản Máy 6). Script lấy CA vào `.local/pp-ca.crt`, ghi `.local/pgpass.conf`, import 15 server vào nhóm **PPS Máy 6**, tạo shortcut **PPS DB tunnel** trên Desktop. Chi tiết từng bước và lỗi thường gặp: [[technical-documents/devops/03-database-access|Database Access]] §3, §6.

**Kiểm:** script in `OK` hoặc `skip` cho 4 bước; mở lại pgAdmin thấy nhóm **PPS Máy 6** có 15 server.

## 4. Kết nối và kiểm

1. Nhấp đúp **PPS DB tunnel**, giữ cửa sổ mở.
2. pgAdmin: **PPS Máy 6** → `m6-account-global` → **Databases** → `account_global` → **Schemas** → **public** → **Tables** → `flyway_schema_history` → **View/Edit Data**.
3. **Tools** → **Query Tool**: `UPDATE` hay `CREATE TABLE` phải báo `permission denied`.

**Kiểm:** mở được bảng, ghi bị từ chối. pgAdmin hỏi mật khẩu nghĩa là tunnel tắt (Cancel, mở tunnel, **Connect Server**).

## 5. Xem bảng

1. Mở cây: server → **Databases** → `<tên database>` → **Schemas** → **public** → **Tables**.
2. Chuột phải một bảng → **View/Edit Data** → **All Rows** (bảng lớn chọn **First 100 Rows**).
3. Viết SQL: chọn database → **Tools** → **Query Tool** → gõ `SELECT` → **F5**.

## 6. Đủ 15 database

Script đã import cả 15, không phải copy server bằng tay. Bảng cổng: [[technical-documents/devops/03-database-access#5. Bảng cổng|Database Access §5]].

## 7. Redis và Elasticsearch

Tunnel `db-tunnel.sh` đã forward sẵn Redis `localhost:16381` → `16384` và ES `localhost:19200`.

- **Redis Insight** (tải ở `https://redis.io/insight/`): **Add Redis database** → host `127.0.0.1`, cổng `16381` → `16384`, username `readonly`, mật khẩu `PP_REDIS_READONLY_PASSWORD` (env pool); tab **Security**: bật **Use TLS**, **CA Certificate** chọn `.local/pp-ca.crt`, tắt kiểm tên máy nếu báo lệch (chứng chỉ ghi `pp-m6-db`, không ghi `127.0.0.1`). Không cần tab SSH Tunnel.
- **Elasticsearch** (không có Kibana): khi tunnel đang mở,

  ```bash
  curl --cacert .local/pp-ca.crt --resolve pp-m6-db:19200:127.0.0.1 -u pp_viewer:<mật khẩu> "https://pp-m6-db:19200/_cat/indices?v"
  ```

  `--resolve` giữ tên `pp-m6-db` để kiểm chứng chỉ đúng. Muốn giao diện: extension trình duyệt **Elasticvue** trỏ `https://localhost:19200`.

## 8. Quy tắc

- Chỉ đọc. Sửa dữ liệu: qua API service hoặc migration Flyway; trường hợp khẩn dùng user chủ database, ghi lại câu lệnh vào issue.
- Không chép dữ liệu thật hay ảnh có IP vào repo, issue, PR.
- Không mở cổng database ra public, không dựng web admin database trên VM (PQ-815).

Xong bước nào đổi S8-1 → S8-6 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]].

## 🔗 Liên kết kiến thức
- [[technical-documents/devops/03-database-access|Database Access (hướng dẫn dùng hằng ngày cho cả team)]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database|Guide S2 Máy 6]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|Thiết lập `.local`]]
