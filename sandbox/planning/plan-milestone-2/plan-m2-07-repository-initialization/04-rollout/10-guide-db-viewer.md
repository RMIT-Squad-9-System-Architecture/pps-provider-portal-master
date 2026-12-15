---
id: PLAN-M2-07-04-10
tags: [planning, milestone-2, deployment, database, guide, pgadmin, pps]
aliases: [Guide S8 xem dữ liệu DB, DB Viewer M2, Rollout S8]
created: 2026-12-15
updated: 2026-12-15
---
# 🗄️ Guide S8 - Xem dữ liệu PostgreSQL, Redis, Elasticsearch bằng app desktop

> [!abstract] TL;DR
> Bước cuối của Rollout (PQ-815, chốt 2026-12-15): xem bảng bằng **pgAdmin 4 bản desktop** trên laptop, đi **đường hầm SSH qua Máy 6**, đăng nhập user **chỉ đọc** `pp_readonly`. Không dựng pgAdmin web, Kibana trên VM, không mở cổng database. Redis xem bằng Redis Insight, Elasticsearch bằng `curl` qua đường hầm. Cần S2 xong và PR S1-12 (script tạo user chỉ đọc) đã merge.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/09-guide-s7-datadog|09 Datadog]]

## 1. Cách đi

```mermaid
flowchart LR
    L["Laptop<br/>pgAdmin 4 desktop"] -->|"SSH 22<br/>user bachluong"| M6["Máy 6"]
    M6 -->|"100.x:5411 → 5425<br/>TLS verify-full"| PG["15 PostgreSQL"]
    M6 -->|"100.x:6381 → 6384<br/>TLS"| R["4 Redis"]
    M6 -->|"100.x:9200<br/>HTTPS"| ES["Elasticsearch"]
    style M6 fill:#1F618D,stroke:#154360,color:#ffffff
```

Database chỉ nghe IP Tailscale của Máy 6. pgAdmin mở đường hầm SSH tới Máy 6 rồi từ Máy 6 nối vào database; laptop không cần mở cổng nào. Thành viên không có SSH Máy 6 mà laptop đã vào tailnet thì bỏ tab **SSH Tunnel**, nối thẳng IP Tailscale (nếu luật Tailscale cho phép).

Cổng nào là database của service nào: xem `machines/m6/env.example` trong `pps-deploy`.

## 2. Chuẩn bị (một lần, sau S2)

1. PR S1-12 đã merge: `scripts/create-readonly.sh` tạo `pp_readonly` (quyền `pg_read_all_data`) trên 15 PostgreSQL, user Redis `readonly`, user ES `viewer`; mật khẩu sinh vào `.secrets/m6.env`.
2. Chạy từ laptop: `cd codebase/pps-deploy && scripts/create-readonly.sh m6`. **Kiểm:** 20 dòng `OK readonly`.
3. Chép mật khẩu `PP_READONLY_*` sang `.local/secrets.env` (không gửi qua chat). Thành viên khác nhận qua env pool.
4. Chép CA nội bộ `codebase/pps-deploy/.secrets/tls/ca.crt` sang `.local/pp-ca.crt`.
5. Mở sẵn 2 giá trị cần dán: `source .local/hosts.env && echo $PP_M6_IP $TS_M6` (không dán vào chat).

**Kiểm:** có đủ mật khẩu, `.local/pp-ca.crt`, hai IP.

## 3. Cài pgAdmin 4 desktop

1. Trình duyệt mở `https://www.pgadmin.org/download/` → **Windows** → tải bản mới nhất (`pgadmin4-<phiên bản>-x64.exe`).
2. Chạy file cài → **Install for me only** → **Next** liên tục → **Install** → **Finish**.
3. Mở **pgAdmin 4** từ Start. Lần đầu hỏi **master password**: đặt một mật khẩu riêng (khóa các mật khẩu pgAdmin lưu), ghi vào trình quản lý mật khẩu của bạn.

**Kiểm:** cửa sổ pgAdmin hiện cây **Servers** bên trái.

## 4. Kết nối database đầu tiên

1. Chuột phải **Servers** → **Register** → **Server...**
2. Tab **General**: **Name** gõ `m6-<service>` (ví dụ `m6-booking`).
3. Tab **Connection**:
   - **Host name/address**: IP Tailscale Máy 6 (`$TS_M6`).
   - **Port**: cổng database của service (ví dụ `5411`).
   - **Maintenance database**: tên database của service.
   - **Username**: `pp_readonly`; **Password**: từ `.local/secrets.env`; bật **Save password**.
4. Tab **Parameters**: bấm **+** thêm dòng **SSL mode** = `verify-full`; bấm **+** thêm dòng **Root certificate** = đường dẫn `.local/pp-ca.crt` (bấm biểu tượng thư mục để chọn). Báo lỗi sai tên máy thì đổi **SSL mode** sang `verify-ca`.
5. Tab **SSH Tunnel**:
   - **Use SSH tunneling**: bật.
   - **Tunnel host**: IP public Máy 6 (`$PP_M6_IP`); **Tunnel port**: `22`.
   - **Username**: `bachluong`.
   - **Authentication**: chọn **Identity file** → **Identity file**: chọn `C:\Users\<bạn>\.ssh\id_ed25519`.
6. Bấm **Save**.

**Kiểm:** server hiện trong cây, không báo lỗi. Lỗi thì đọc thông báo:

| Thông báo | Nguyên nhân | Sửa |
|---|---|---|
| `Failed to create the SSH tunnel` | Sai IP public, user hoặc file khóa | Thử `ssh m6 hostname` trên Git Bash trước |
| `connection refused` | Sai cổng hoặc database chưa chạy | `ssh m6 'docker ps'` |
| `password authentication failed` | Sai mật khẩu `pp_readonly` | Lấy lại từ `.secrets/m6.env` |
| `certificate verify failed` | Sai file CA | Chọn lại `.local/pp-ca.crt` |

## 5. Xem bảng

1. Mở cây: `m6-<service>` → **Databases** → `<tên database>` → **Schemas** → **public** → **Tables**.
2. Chuột phải một bảng → **View/Edit Data** → **All Rows** (bảng lớn chọn **First 100 Rows**).
3. Viết SQL: chọn database → menu **Tools** → **Query Tool** → gõ câu `SELECT` → **F5** để chạy.

**Kiểm:** mở được bảng `flyway_schema_history`; thử `UPDATE` trong Query Tool bị báo `permission denied` (đúng vì user chỉ đọc).

## 6. Thêm 14 database còn lại

1. Chuột phải **Servers** → **Register** → **Server Group...** → tên `PPS Máy 6` → **Save**.
2. Kéo `m6-<service>` vào nhóm.
3. Chuột phải server đó → **Copy Server**, rồi chuột phải nhóm → **Paste**; chuột phải server mới → **Properties** → đổi **Name**, **Port**, **Maintenance database** → **Save**. Lặp lại cho đủ 15.

**Kiểm:** nhóm `PPS Máy 6` có 15 server, mở được bảng ở từng cái.

## 7. Redis và Elasticsearch

- **Redis Insight** (tải ở `https://redis.io/insight/`): **Add Redis database** → **Connection settings**: host IP Tailscale Máy 6, cổng `6381` → `6384`, username `readonly`, mật khẩu; tab **Security**: bật **Use TLS**, **CA Certificate** chọn `.local/pp-ca.crt`; tab **SSH Tunnel**: bật, host IP public Máy 6, user `bachluong`, private key `id_ed25519` → **Add Redis Database**.
- **Elasticsearch** (không có Kibana):

  ```bash
  ssh -N -L 19200:$(ssh m6 tailscale ip -4):9200 m6      # để cửa sổ này mở
  curl --cacert .local/pp-ca.crt -u viewer:<mật khẩu> "https://localhost:19200/_cat/indices?v"
  ```

  `localhost` lệch tên trong chứng chỉ thì thêm `-k` chỉ khi xem. Muốn giao diện: extension trình duyệt **Elasticvue** trỏ `https://localhost:19200`.

## 8. Quy tắc

- Chỉ đọc. Sửa dữ liệu: qua API service hoặc migration Flyway; trường hợp khẩn dùng user chủ database, ghi lại câu lệnh vào issue.
- Không chép dữ liệu thật hay ảnh có IP vào repo, issue, PR.
- Không mở cổng database ra public, không dựng web admin database trên VM (PQ-815).

Xong bước nào đổi S8-1 → S8-6 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/03-guide-s2-m6-database|Guide S2 Máy 6]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|Thiết lập `.local`]]
