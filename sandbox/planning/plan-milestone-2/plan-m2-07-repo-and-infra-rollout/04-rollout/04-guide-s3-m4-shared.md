---
id: PLAN-M2-07-04-04
tags: [planning, milestone-2, deployment, guide, kafka, eureka, gateway, edge-proxy, pps]
aliases: [Guide S3 Máy 4, Rollout S3]
created: 2026-12-15
updated: 2026-12-25
---
# 🔀 Guide S3 - Máy 4 (`shared-m4-gateway`): Kafka, Edge Proxy, Eureka PP, Gateway PP

> [!abstract] TL;DR
> Máy dùng chung với CP. PP dựng phần chung (Kafka `SASL_SSL` 9093, Edge Proxy 443 chia theo tên miền) và phần của mình (Eureka PP 2 peer, Gateway PP, Caddy giữ chứng chỉ `api-pp`). **Không động vào container, cổng, file của CP.** Hai stack: `/opt/pps/m4-shared` (Kafka, Edge, chạy tay) và phần PP (CI deploy nếu PQ-807 được duyệt, không thì chạy tay ở `/opt/pps/m4`). Cần S0, S1 xong.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/03-guide-s2-m6-database|03 Máy 6]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/05-guide-s4-app-machines|05 Máy 1, 2, 3]]

> [!warning] Trước mỗi lần bật hoặc đổi Kafka, Edge Proxy
> Báo kênh squad trước ít nhất 30 phút, không làm khi team kia demo hay phỏng vấn (R6). Tránh cổng CP dùng: 8180, 9180, 9100, 8089.

> [!info] User SSH Máy 4, 5, 6 (kiểm 2026-12-15)
> Ba máy tài khoản anh Ngọc dùng user **`bachluong`** (không phải `bach` như Máy 1, 2, 3): sudo không hỏi mật khẩu, **chưa** thuộc nhóm `docker` (dùng `sudo docker` hoặc thêm nhóm ở bước Docker). Alias `m4`, `m5`, `m6` đã đặt `User bachluong` trong `.local/ssh_config`.

> [!danger] Máy 4 đã có bản tạm của CP (kiểm 2026-12-15), xử lý theo PQ-816
> Oracle Linux 9.8, Docker có, `firewalld` bật; CP chạy Gateway CP (8180, 9180), Eureka CP (8762), cAdvisor (8089), node-exporter (9100), Caddy tạm (80, 443), Cloudflare Tunnel, Kafka tạm (9093). Không động vào container CP. Đã chốt (PQ-816):
> - **Bước 4 Kafka:** PP dựng Kafka chung (Lam: bản `cp-kafka-tmp` chỉ để test); chạy thử cổng **9094** cạnh bản tạm, giờ hẹn mới chuyển về 9093.
> - **Bước 5 Eureka PP:** cổng **8771, 8772** (8762 là của CP).
> - **Bước 6 Edge:** chạy thử ở cổng phụ trước; tới giờ hẹn Lam chuyển Caddy CP sang `:9443`, PP bật Edge ở 443.
> Trao đổi với Lam 2026-12-15: Kafka tạm chỉ để CP thử, Lam đề nghị PP dựng lại rồi cấp access; còn chờ danh sách user CP và giờ chuyển (S3-0).
> Chưa xong S3-0 thì không làm bước 2 trở đi.

## Bước 1. Xem máy và phần CP đang có

```bash
ssh m4 'head -2 /etc/os-release; free -h | head -2; df -h /; docker ps --format "{{.Names}} {{.Ports}}" 2>/dev/null; sudo ss -ltnp | grep LISTEN'
```

**Kiểm:** ghi lại hệ điều hành (chốt T6) và mọi cổng đang nghe. Cổng 443, 9093, 8761, 8762, 8080, 8443 phải trống; đang bị chiếm thì dừng, hỏi CP.

## Bước 2. Docker, tường lửa

Oracle Linux: như [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/03-guide-s2-m6-database#Bước 2. Cài Docker|Guide Máy 6 bước 2, 3]] (bỏ dòng `max_map_count`), thêm `sudo firewall-cmd --permanent --add-port={443,9093}/tcp && sudo firewall-cmd --reload`.

Ubuntu (Docker đã có thì bỏ qua cài):

```bash
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker bachluong
sudo ufw status            # nếu active: sudo ufw allow 443/tcp; sudo ufw allow 9093/tcp; sudo ufw allow in on tailscale0
sudo install -d -o bachluong -g bachluong /opt/pps/m4-shared /opt/pps/m4
```

Security list (Oracle Console tài khoản Ngọc A): nhờ anh Ngọc mở `443/tcp`, `9093/tcp` (đã nhắn ở S0 bước 6).

**Kiểm:** `ssh m4 'docker version --format {{.Server.Arch}}'` ra `arm64`. Từ laptop: `nc -vz -w 3 api-pp.roomscanner.me 443` báo `refused` (cổng mở nhưng chưa có gì nghe) thay vì `timed out`.

## Bước 3. Chứng chỉ, mật khẩu (trên laptop, `codebase/pps-deploy`)

```bash
TS_M4=$(ssh m4 'tailscale ip -4')
scripts/sign-cert.sh shared-m4-gateway "$TS_M4" kafka.roomscanner.me
scripts/gen-secrets.sh m4        # .secrets/m4.env: admin Kafka, user SCRAM `pp`, user CP, user Eureka PP
scp -r .secrets/tls machines/m4-shared/. m4:/opt/pps/m4-shared/
scripts/build-env.sh m4-shared   # .secrets/env-m4-shared; lần đầu điền HOST_TS_IP (IP Tailscale Máy 4) rồi chạy lại
scp .secrets/env-m4-shared m4:/opt/pps/m4-shared/.env && ssh m4 'chmod 600 /opt/pps/m4-shared/.env'
```

Chép mật khẩu vào env pool STT 15, 27 (mục bí mật). **Kiểm:** `ssh m4 'cd /opt/pps/m4-shared && docker compose config --quiet && echo valid'`.

**Chứng chỉ Eureka cho HTTPS** (nhánh `feature/minh/eureka-tls`, chưa merge, mặc định tắt). Người giữ khóa CA chạy, với `TS_M4` như trên:

```bash
scripts/sign-cert.sh pp-m4-eureka "$TS_M4" eureka-1 eureka-2
```

rồi gửi **riêng** `.secrets/tls/pp-m4-eureka.crt` và `.key` cho người build `ENV_M4`; người đó đặt hai file vào `.secrets/tls/` trước khi chạy `scripts/build-env.sh m4`. Không dán khóa vào kênh chung, issue hay PR. Thứ tự bật ba công tắc: README của `pps-deploy`, mục Eureka over HTTPS; biến: [[technical-documents/devops/00-index|DevOps registry]].

## Bước 4. Kafka

Cấu hình ở `machines/m4-shared/kafka/` lấy mẫu từ bản tạm của Lam (KRaft, `SASL_SSL` SCRAM-SHA-512), đổi sang CA nội bộ PP. Bản tạm `cp-kafka-tmp` đang giữ 9093 trên IP Tailscale, nên làm hai đợt.

**Đợt 1, chạy thử cạnh bản tạm (cổng 9094).** Báo kênh squad trước 30 phút. Trên m4, `cd /opt/pps/m4-shared`:

```bash
KAFKA_HOST_PORT=9094 docker compose up -d kafka
docker compose logs -f kafka        # chờ dòng "Kafka Server started", Ctrl+C
docker compose exec kafka /scripts/create-users.sh      # user pp và user CP từ .env
```

**Kiểm:**

- `docker compose ps kafka` ra `healthy`; `sudo ss -ltnp | grep 9094` thấy cổng; `cp-kafka-tmp` vẫn `Up` (không bị ảnh hưởng).
- Từ laptop: `KAFKA_PORT=9094 scripts/check-kafka.sh m1`: ra `OK produce`, `OK consume` với user `pp`.
- Gửi Lam: file CA (`PP_INTERNAL_CA_CERT`), user và mật khẩu CP (gửi riêng), địa chỉ `<IP Tailscale Máy 4>:9094` để CP thử.

**Đợt 2, giờ hẹn (cùng lúc chuyển Caddy CP sang 9443, bước 6).** Lam tắt `cp-kafka-tmp` và đổi service CP sang Kafka PP; ngay sau đó trên m4:

```bash
docker compose up -d kafka          # KAFKA_HOST_PORT mặc định 9093
```

**Kiểm:** `scripts/check-kafka.sh m1` OK ở 9093; Lam xác nhận service CP gửi, nhận được. Lỗi thì Lam bật lại `cp-kafka-tmp`, Kafka PP về 9094.

## Bước 5. Eureka PP, Gateway PP

Cần image của `pps-discovery-service`, `pps-gateway-service` đã lên GHCR (merge `main` ở S1).

Deploy bằng CI (PQ-807): tạo user `deploy` trên m4 giống C1 (nhóm `docker`, không sudo, khóa `gha-pps-deploy`), thêm dòng host key Máy 4 vào `DEPLOY_SSH_KNOWN_HOSTS`, thêm secret `DEPLOY_SSH_HOST_M4`, `ENV_M4`; rồi deploy `discovery`, sau đó `gateway` theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/05-guide-s4-app-machines#Bước 3. Deploy lần đầu|Guide S4 bước 3]].

Lần đầu nếu CI chưa sẵn sàng có thể chạy tay: `scp -r machines/m4/. m4:/opt/pps/m4/`, đặt `.env`, `docker login ghcr.io` bằng token đọc, `docker compose up -d eureka-1 eureka-2 gateway`.

**Kiểm:**
- `docker compose ps`: `eureka-1`, `eureka-2`, `gateway` đều `healthy`.
- Xem bảng Eureka từ laptop: `source ../../.local/hosts.env; ssh -L 8771:$TS_M4:8771 m4`, mở `http://localhost:8771` (user, mật khẩu Eureka PP): thấy 2 peer và `GATEWAY-SERVICE`. Sau khi đóng HTTP (`EUREKA_PLAIN_OFF`, nhánh `feature/minh/eureka-tls`, chưa merge) thì dùng `scripts/check-eureka.sh m1`.

## Bước 6. Edge Proxy và chứng chỉ `api-pp`

Edge Proxy là nginx `stream` nghe 443, đọc tên miền (SNI), chuyển nguyên luồng TLS: `api-pp` → Caddy PP (giữ chứng chỉ Let's Encrypt, chuyển vào Gateway PP), `api-cp` → đích CP gửi (chưa có thì từ chối), tên khác thì đóng. Edge gửi IP người dùng bằng PROXY protocol cho Caddy PP (T4).

Báo kênh squad trước 30 phút. Trên m4:

```bash
# phần PP: caddy-api đã chạy cùng lần deploy gateway (deploy.yml, thư mục /home/deploy/pps)
cd /opt/pps/m4-shared && docker compose up -d edge        # phần chung
docker compose logs edge | tail; docker logs caddy-api 2>&1 | grep -i certificate | tail -3
```

**Kiểm** (từ laptop):

```bash
curl -sS https://api-pp.roomscanner.me/actuator/health          # {"status":"UP"}
echo | openssl s_client -connect api-pp.roomscanner.me:443 -servername api-pp.roomscanner.me 2>/dev/null | grep -E "issuer|Verify return"
```

Issuer là Let's Encrypt, `Verify return code: 0 (ok)`. Gateway ghi đúng IP người dùng (xem log gateway khi gọi): nếu không, sửa `TRUSTED_PROXY_CIDRS` (env pool STT 8).

## Bước 7. Cập nhật

- Env pool STT 8, 15, 27, 29 đổi `Đã điền`.
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/bach/03-machine-4-shared|Runbook Máy 4]]: bước 1 → 7, 9, 11 ✅; chốt T1 (PQ-807), T4, T6.
- Báo kênh squad: Kafka, Edge Proxy chạy; gửi CP chứng chỉ CA (`PP_INTERNAL_CA_CERT`) để client CP tin Kafka. Đổi S3-1 → S3-7 ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]]; báo Claude "S3 xong".

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan §3 Máy 4 dùng chung]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|PP Kafka message catalog]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge (D07)]]
