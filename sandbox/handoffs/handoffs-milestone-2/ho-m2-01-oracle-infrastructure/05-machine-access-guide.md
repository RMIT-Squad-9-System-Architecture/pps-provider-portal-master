---
id: HO-M2-01-05
tags: [handoffs, milestone-2, deployment, devops, oracle, tailscale, ssh, pps]
aliases: [Machine Access Guide, Tra cứu máy và cách truy cập]
created: 2026-12-14
updated: 2026-12-27
---
# 🗺️ HO-M2-01 - Tra cứu 10 máy và cách truy cập

> [!abstract] Tóm tắt
> Một trang để tra nhanh: 10 VM tên gì, chạy gì, ai có user SSH nào, địa chỉ lấy ở đâu, lệnh SSH và kiểm tra mạng. Dành cho Luong Chi Bach (CI/CD), thành viên squad và các session agent mới chưa có context. Mạng giữa các VM là Tailscale (PQ-125); SSH và CI dùng IP public cổng 22.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/00-index|HO-M2-01]] · Chi tiết: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|Oracle Infrastructure Handoff]]

> [!warning] Không ghi IP, khóa hay auth key vào repo
> Repo sẽ public (TW-E02). IP public nằm trong env pool (Excel OneDrive, chỉ squad xem). IP Tailscale xem bằng `tailscale status` trên bất kỳ máy nào trong tailnet. Auth key Tailscale do Tran Dinh Hai giữ riêng.

## 1. Mười máy

Tên đặt theo mẫu `<team>-<số máy trong Excel>-<vai trò>` (chốt 2026-12-14). Tên này dùng chung cho tên Tailscale và hostname trong máy.

| Máy theo Excel | Tên (Tailscale, hostname) | Team | Tài khoản Oracle | Chạy gì | Tag Tailscale | Đã vào tailnet |
|---|---|---|---|---|---|---|
| Máy 1 PP | `pp-m1-services` | PP | Hải | Service PP bản 1 (Account, Booking, Search...) | `tag:pp` | ✅ 2026-12-14 |
| Máy 2 PP | `pp-m2-services` | PP | Hải | Service PP bản 2 | `tag:pp` | ✅ 2026-12-14 |
| Máy 3 PP | `pp-m3-frontend` | PP | Hải | Frontend PP | `tag:pp` | ✅ 2026-12-14 |
| Máy database CP | `cp-db` | CP | Hải | PostgreSQL, Redis của CP (Lam quản lý) | `tag:cp` | ✅ 2026-12-14 |
| Máy 4 (12 GB) | `shared-m4-gateway` | Chung | Ngọc A | Edge Proxy, 2 Gateway, Eureka, Kafka, Redis | `tag:shared` | ✅ 2026-12-14 |
| Máy 1 CP | `cp-m1-services` | CP | Ngọc A | Service CP bản 1 | `tag:cp` | ✅ 2026-12-14 |
| Máy 3 CP | `cp-m3-frontend` | CP | Ngọc A | Frontend CP | `tag:cp` | ✅ 2026-12-14 |
| Máy 6 PP (12 GB) | `pp-m6-db` | PP | Ngọc B | PostgreSQL, Redis, Elasticsearch của PP | `tag:pp` | ✅ 2026-12-14 |
| Máy 2 CP | `cp-m2-services` | CP | Ngọc B | Service CP bản 2 | `tag:cp` | ✅ 2026-12-14 |
| Máy 5 | `shared-m5-pms` | Chung | Ngọc B | Shared PMS, kèm PostgreSQL và Redis | `tag:shared` | ✅ 2026-12-14 |

Tên trên Oracle Console có thể còn tên cũ (`PP-Machine-1-...`). Tên Console chỉ là nhãn, không ảnh hưởng SSH hay mạng.

```mermaid
flowchart LR
    subgraph H["Tài khoản Hải"]
        P1["pp-m1-services"]
        P2["pp-m2-services"]
        P3["pp-m3-frontend"]
        DB["cp-db"]
    end
    subgraph A["Tài khoản Ngọc A"]
        M4["shared-m4-gateway"]
        C1["cp-m1-services"]
        C3["cp-m3-frontend"]
    end
    subgraph B["Tài khoản Ngọc B"]
        M6["pp-m6-db"]
        C2["cp-m2-services"]
        M5["shared-m5-pms"]
    end
    H <-- "Tailscale<br/>UDP 41641" --> A
    A <-- "Tailscale" --> B
    H <-- "Tailscale" --> B
    style H fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style A fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style B fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 2. Địa chỉ lấy ở đâu

| Cần gì | Lấy ở đâu |
|---|---|
| IP public Máy 1, 2, 3 PP (SSH, CI) | Env pool STT 33 `DEPLOY_SSH_HOST_M1..M3` |
| Host key Máy 1, 2, 3 PP (`known_hosts`) | Env pool STT 34 `DEPLOY_SSH_KNOWN_HOSTS` |
| IP public máy tài khoản Ngọc | Hỏi anh Ngọc hoặc Tran Dinh Hai |
| IP Tailscale (100.x) mọi máy | Chạy `tailscale status` trên một máy bất kỳ trong tailnet. IP 100.x cố định, chỉ đổi khi máy bị xóa khỏi tailnet |
| Địa chỉ cho service (DB, Redis, Kafka, Eureka) | Env pool. Máy 4 (Kafka, Eureka, `TRUSTED_PROXY_CIDRS`) đã điền phần địa chỉ; Máy 6 do Luong Chi Bach điền khi dựng xong. Xem W10 trong [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff\|handoff §5]] |

## 3. User SSH

Mọi user chỉ đăng nhập bằng khóa ed25519, không có mật khẩu.

| User | Máy | Quyền | Dùng cho |
|---|---|---|---|
| `opc` | 4 máy tài khoản Hải | sudo, docker | Tran Dinh Hai (quản trị) |
| `bach` | `pp-m1-services`, `pp-m2-services`, `pp-m3-frontend` | sudo, docker | Luong Chi Bach |
| `minh` | `pp-m1-services`, `pp-m2-services`, `pp-m3-frontend` | sudo, docker | Tran Nhat Minh |
| `deploy` | `pp-m1-services`, `pp-m2-services`, `pp-m3-frontend` | **chỉ docker, không sudo** | GitHub Actions. Khóa `gha-pps-deploy`, private key chỉ ở GitHub Secrets `DEPLOY_SSH_KEY` |
| `lam` | `cp-db` | sudo, docker | Lam (CP) |
| `bach` | `shared-m4-gateway`, `shared-m5-pms`, `pp-m6-db` | sudo | Luong Chi Bach. Anh Ngọc để Luong Chi Bach (trưởng nhóm PP) quyết quyền sudo của user PP trên 3 máy này (2026-12-15) |
| `hai` | `shared-m4-gateway`, `pp-m6-db` | sudo (cấp 2026-12-27) | Tran Dinh Hai |
| `minh` | `shared-m4-gateway`, `pp-m6-db` | sudo (cấp 2026-12-27) | Tran Nhat Minh |
| `minh` | `shared-m5-pms` ⏳ | Luong Chi Bach cấp | Tran Nhat Minh (PMS) |

Thêm thiết bị (laptop, PC): chủ user tự thêm một dòng khóa `.pub` mới vào `~/.ssh/authorized_keys` của mình, hoặc gửi `.pub` cho Tran Dinh Hai. Không ghi đè dòng cũ.

## 4. Lệnh thường dùng

SSH vào máy (từ máy cá nhân):

```bash
ssh <user>@<IP public>              # ví dụ ssh bach@<DEPLOY_SSH_HOST_M1>
ssh -i ~/.ssh/<khóa> <user>@<IP>    # nếu khóa không ở chỗ mặc định
```

Kiểm tra mạng Tailscale (chạy trong một VM):

```bash
tailscale status                         # liệt kê máy, tên, IP 100.x
tailscale ping -c 3 shared-m4-gateway    # kết quả "via <IP>:41641" là nối thẳng; "via DERP" là đi vòng
ping -c 3 <IP 100.x>                     # ping thường phải dùng IP
```

> [!note] Vì sao `ping shared-m4-gateway` báo không tìm thấy tên
> Các máy nối với `--accept-dns=false` để không đổi DNS của hệ điều hành. Chỉ `tailscale ping` hiểu tên; `ping`, `curl` và cấu hình service dùng IP 100.x.

## 5. Quy tắc mạng

| Quy tắc | Chi tiết |
|---|---|
| Cổng mở ra Internet | TCP 22 (SSH, chỉ nhận khóa) và UDP 41641 (Tailscale nối thẳng). Cổng web mở thêm theo vai trò máy (xem handoff §4.2, dòng "Cổng đã mở") |
| Service gọi nhau | Qua IP Tailscale 100.x, không qua IP public |
| CI deploy | SSH qua IP public cổng 22 bằng user `deploy`; workflow không cần bước Tailscale |
| ACL Tailscale | Ba tag `tag:pp`, `tag:cp`, `tag:shared` nối được với nhau mọi cổng; người dùng tailnet nối được tới mọi máy có tag |
| Tường lửa trong máy | `firewalld` mở `41641/udp`, giao diện `tailscale0` ở zone `trusted` |

## 6. Ai quản lý

| Phần | Người |
|---|---|
| Tailnet (chủ), 4 máy tài khoản Hải | Tran Dinh Hai |
| 6 máy tài khoản Ngọc, nối máy CP vào tailnet | Anh Ngọc (PIC Tailscale phía CP) |
| `cp-db` (dữ liệu CP) | Lam |
| CI/CD, user `deploy`, GitHub Secrets | Luong Chi Bach |
| Dựng `pp-m6-db` (DB, Redis, ES, backup) và phần chung `shared-m4-gateway` (Edge Proxy, Kafka, Eureka), quyền sudo user PP trên máy tài khoản Ngọc | Luong Chi Bach (từ 2026-12-15) |

## 7. Ghi chú cho agent

- Không in hay ghi vào repo, PR, issue: IP public, private key, auth key Tailscale, mật khẩu.
- Gọi máy bằng tên ở §1. Không đổi tên, hostname hay tag nếu chưa hỏi Tran Dinh Hai.
- Hostname 4 máy tài khoản Hải được giữ qua khởi động lại (`PRESERVE_HOSTINFO=2` trong `/etc/oci-hostname.conf`, `preserve_hostname: true` trong `/etc/cloud/cloud.cfg.d/99-preserve-hostname.cfg`).
- Thêm user SSH: nhóm `docker`; sudo chỉ cho người, không cho `deploy`; chạy `restorecon -R ~/.ssh` sau khi sửa `authorized_keys` (SELinux trên Oracle Linux).

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/01-oracle-infrastructure-handoff|HO-M2-01 Oracle Infrastructure Handoff]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan hạ tầng M2]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|PLAN-M2-01 §10 Hạ tầng Oracle]]
- [[technical-documents/devops/00-index|DevOps registry]]
