---
id: PLAN-M2-07-04-09
tags: [planning, milestone-2, deployment, monitoring, datadog, guide, pps]
aliases: [Guide S7 Datadog, Rollout S7, Datadog M2]
created: 2026-12-15
updated: 2026-12-17
---
# 🐶 Guide S7 - Giám sát bằng Datadog

> [!abstract] TL;DR
> Người dùng chọn **Datadog** (đăng ký 2026-12-15) thay đề xuất OCI Monitoring của PQ-124. Mỗi máy M1 → M6 chạy một container Datadog Agent (Claude viết sẵn ở `pps-deploy/monitoring/datadog/`, S1-11); agent chỉ gọi **ra** cổng 443, không mở cổng nào. Phạm vi đã chốt (PQ-814): số đo máy, container, HTTP check 3 tên miền, **log container của service PP** (xem được `System.out.println`); **tắt** APM, process để không tốn tiền và RAM. Người dùng bấm UI theo §2 → §7; mỗi máy cài agent ngay sau khi máy đó có Docker.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/07-monitoring|07 Theo dõi]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/10-guide-db-viewer|10 S8 Xem dữ liệu DB]]

## 1. Thứ tự phụ thuộc

```mermaid
flowchart LR
    A["§2 Site, gói"] --> K["§3 API key<br/>vào .local"]
    K --> C["S1-11 code agent<br/>(Claude PR)"]
    C --> M["§4 Agent từng máy<br/>(sau khi máy có Docker)"]
    M --> V["§5 Kiểm host, container"]
    V --> D["§6 Dashboard"]
    V --> N["§7 Monitor, cảnh báo"]
    style K fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style M fill:#1F618D,stroke:#154360,color:#ffffff
    style N fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

§2, §3 làm ngay. §4 làm theo máy: M1 → M3 (đã có Docker) trước, M6 sau S2, M4 sau S3, M5 sau S5.

## 2. Site và gói

1. Nhìn **thanh địa chỉ** trình duyệt khi đang ở Datadog, ghi giá trị `DD_SITE`:

   | Địa chỉ trình duyệt | `DD_SITE` |
   |---|---|
   | `app.datadoghq.com` | `datadoghq.com` |
   | `us3.datadoghq.com` | `us3.datadoghq.com` |
   | `us5.datadoghq.com` | `us5.datadoghq.com` |
   | `app.datadoghq.eu` | `datadoghq.eu` |
   | `ap1.datadoghq.com` | `ap1.datadoghq.com` |

2. Bấm **avatar** (góc trên phải, cạnh **Ask Bits**) → **Plan & Usage**. Ghi gói và ngày hết trial vào tracker DD-1.
3. 📝 Cần kiểm: trial thường 14 ngày; hết trial về gói Free giới hạn **5 host**, giữ số đo 1 ngày, trong khi squad cần **6 host**. Nếu có GitHub Student Developer Pack, xem ưu đãi Datadog trong pack (Pro cho sinh viên) trước khi trial hết. Không nhập thẻ, không nâng gói khi chưa thống nhất (AGENTS §3f.5).

**Kiểm:** biết `DD_SITE` và ngày hết trial.

## 3. API key

1. **Avatar** → **Organization Settings** → cột trái mục **ACCESS** → **API Keys**.
2. Bấm **+ New Key** → **Name** gõ `pps-agent-main` → **Create Key**.
3. Bấm biểu tượng **copy** cạnh key. Không dán vào chat, issue hay note.
4. Trên laptop, ở gốc repo master: mở `.local/secrets.env` bằng editor, thêm hai dòng rồi lưu:

   ```bash
   DD_API_KEY=<dán key>
   DD_SITE=<giá trị ở §2>
   ```

5. Không cần **Application Key** (chỉ dùng khi gọi API Datadog từ script).

**Kiểm:** `grep -c '^DD_' .local/secrets.env` ra `2`; Datadog hiện key `pps-agent-main` trong danh sách.

## 4. Cài agent từng máy

Cần PR S1-11 đã merge vào `pps-deploy`. Agent chạy bằng Docker Compose ở `/opt/pps/datadog`, đặt `mem_limit 320m`, tag `env:main`, `team:pp`, `machine:mX`. Trên Máy 4, Máy 5 (dùng chung) agent **chỉ thu container của PP và phần chung** (lọc theo tên, đã cấu hình sẵn), nhưng vẫn đọc được Docker của cả máy: **báo kênh squad cho CP trước 30 phút** khi cài ở hai máy này.

Ví dụ với `m1`; làm lần lượt `m1`, `m2`, `m3`, rồi `m6`, `m4`, `m5` khi máy đó có Docker:

```bash
cd codebase/pps-deploy
M=m1
ssh $M 'sudo install -d -o $(id -un) -g $(id -gn) /opt/pps/datadog'   # user bach (Máy 1, 2, 3) hoặc bachluong (Máy 4, 5, 6)
scp -r monitoring/datadog/. $M:/opt/pps/datadog/
grep '^DD_' ../../.local/secrets.env | ssh $M 'cat > /opt/pps/datadog/.env && echo "DD_HOSTNAME=$(hostname)" >> /opt/pps/datadog/.env && echo "DD_TAGS=env:main team:pp machine:'$M'" >> /opt/pps/datadog/.env && chmod 600 /opt/pps/datadog/.env'
ssh $M 'cd /opt/pps/datadog && docker compose up -d && sleep 30 && docker exec datadog-agent agent status | grep -E "API Key|Hostname:|docker|http_check" | head'
```

Máy 1 bật thêm HTTP check (kiểm `app-pp`, `api-pp`, `pms` từ ngoài vào): `ssh m1 'mv /opt/pps/datadog/conf.d/http_check.d/conf.yaml.m1 /opt/pps/datadog/conf.d/http_check.d/conf.yaml'`; máy khác không bật.

Máy 4, Máy 5 (dùng chung) thêm bộ lọc để chỉ thu container PP và phần chung: `ssh $M 'printf "DD_CONTAINER_EXCLUDE=name:.*\nDD_CONTAINER_INCLUDE=name:^pps-m4 name:^pps-m5 name:^datadog-agent$\n" >> /opt/pps/datadog/.env'` trước khi `docker compose up -d`.

**Kiểm mỗi máy:** `API Key valid`; mục `Logs Agent` báo `Running` và không có nguồn log nào của PostgreSQL, Redis, Elasticsearch; `Hostname:` đúng tên máy (ví dụ `pp-m1-services`); `free -m` còn trên 400 MB sau khi bật. RAM thiếu thì `docker compose down` và báo Claude.

**Đã cài 2026-12-17 (6 máy, DD-3 → DD-5):** agent `healthy`, 0 check lỗi, gửi 0 lỗi, agent dùng 75 → 180 MiB. Ghi chú khi cài từ laptop Windows:

- File trong repo có thể xuống dòng CRLF: đổi sang LF trước khi chép (`tr -d '\r'`), kể cả các dòng `DD_` lấy từ `.local/secrets.env`; giá trị dính `\r` làm key sai.
- Agent tự bật check `elastic`, `redisdb` theo `auto_conf.yaml`, gọi không TLS, không mật khẩu nên lỗi mỗi 15 giây trên Máy 6. Compose tắt bằng `DD_IGNORE_AUTOCONF` (`pps-deploy` PR #12); tích hợp thật làm ở §9.
- `agent status` mục log hiện nguồn theo tên image; muốn biết container nào thì đối chiếu ID trong `Path` với `docker ps --no-trunc`.

## 5. Kiểm trên UI

1. Menu trái **Infrastructure** → **Infrastructure List** (hoặc **Hosts**): thấy máy vừa cài, cột trạng thái xanh, có tag `machine:mX`.
2. **Infrastructure** → **Containers**: ô tìm kiếm gõ `host:pp-m1-services` → thấy container service PP, không thấy `datadog-agent` báo lỗi.
3. **Integrations** (dưới cùng menu trái) → ô tìm gõ `Docker` → ô **Docker** có chữ **Detected** hoặc **Installed**; nếu có nút **Install** thì bấm.

**Kiểm:** đủ máy đã cài trong Infrastructure List.

Đọc Infrastructure List: cột **SERVICE** để `-` là bình thường (chỉ có khi bật APM, đã tắt). Cột **ERRORS** đếm log `status:error`: Datadog xếp mọi dòng container ghi ra stderr là lỗi, nên con số gồm cả log thông tin của nginx, Caddy. Lần đầu bật, agent đọc lại log từ lúc container khởi động; Máy 4 báo 247 (2026-12-17) gồm lỗi chứng chỉ Caddy cũ hôm 2026-12-16 và Edge chặn bot quét (đã lọc, `pps-deploy` PR #13). Gateway, Eureka, Kafka 0 dòng lỗi.

## 6. Dashboard

Claude viết sẵn `monitoring/datadog/dashboard-pps-main.json` (S1-11): RAM trống và CPU theo máy, đĩa, RAM từng container, số container đang chạy, HTTP check 3 tên miền.

1. Menu trái **Dashboards** → nút xanh **+ New Dashboard** (góc trên phải).
2. **Dashboard name** gõ `PPS Main - Overview` → **New Dashboard**.
3. Trong dashboard trống: bấm biểu tượng **bánh răng** (Configure, góc trên phải) → **Import dashboard JSON** → dán nội dung file JSON → **Yes, Replace**.
4. Góc trên trái chọn khung thời gian **Past 1 Hour**; bấm **ngôi sao** để đánh dấu.

**Kiểm:** mọi widget có số; widget nào báo `No data` thì chụp tên widget gửi Claude.

## 7. Monitor và cảnh báo

Tạo 5 monitor. Cách chung: menu trái **Monitoring** → **Monitors** → **+ New Monitor** → chọn loại → điền theo bảng → mục **Configure notifications & automations**: tiêu đề và nội dung như cột "Tên", ô người nhận gõ `@` rồi chọn email của bạn → **Create**.

| # | Loại (**New Monitor**) | Định nghĩa | Ngưỡng | Tên |
|---|---|---|---|---|
| 1 | **Host** | Chọn host theo tag `env:main` | Báo khi **không gửi dữ liệu 10 phút** | `[PPS] {{host.name}} mất kết nối` |
| 2 | **Metric** | `avg:system.mem.pct_usable{env:main} by {host}`, kiểu **Threshold**, **below** | Alert `0.08`, Warning `0.15` | `[PPS] {{host.name}} sắp hết RAM` |
| 3 | **Metric** | `max:system.disk.in_use{env:main} by {host}`, **above** | Alert `0.85`, Warning `0.75` | `[PPS] {{host.name}} đĩa gần đầy` |
| 4 | **Metric** | `max:network.http.can_connect{env:main} by {url}`, evaluate **maximum** over **last 1 minute**, **below** | Alert `0.5` (mọi lần kiểm trong 1 phút đều lỗi, khoảng 4 lần) | `[PPS] {{url.name}} không truy cập được` |
| 5 | **Metric** | `max:container.uptime{env:main} by {container_name}`, evaluate **maximum** over **last 15 minutes**, **below** | Alert `300` (giây) | `[PPS] {{container_name.name}} restart liên tục` |

Monitor 4 (sửa 2026-12-17): form **Service Check** không liệt kê `http.can_connect` và không cho gõ tên; dùng metric `network.http.can_connect` (1 vào được, 0 không vào được) do cùng check HTTP gửi. Vừa tạo mà báo **NO DATA** quá 3 phút thì Edit, **Advanced options**, đặt **Delay monitor evaluation by** `60` giây.

Monitor 5 (sửa 2026-12-17): Docker không gửi `container.restarts` (chỉ có trên Kubernetes; đã kiểm `agent check container`, `agent check docker` trên Máy 1). Dùng `container.uptime`: container restart liên tục thì không chạy nổi 5 phút, nên uptime lớn nhất trong 15 phút dưới 300 giây. Deploy thường không báo nhầm vì tên container giữ nguyên, cửa sổ 15 phút vẫn còn uptime lớn của bản cũ; chỉ container **mới tạo lần đầu** có thể báo một lần trong 5 phút đầu.

Muốn người khác nhận cảnh báo: nút **Invite** (dưới cùng menu trái) → nhập email → role **Datadog Read Only Role** (hoặc **Standard** cho người cần tạo monitor) → **Send Invites**. Mỗi người một tài khoản, không dùng chung mật khẩu.

**Kiểm:** **Monitors** → **Manage Monitors** có 5 monitor trạng thái **OK**. Thử: `ssh m1 'cd /opt/pps/datadog && docker compose stop'`, sau khoảng 10 phút có email monitor 1, rồi `docker compose start`.

## 8. Log: xem `System.out.println` để debug

Mọi thứ service in ra màn hình (`System.out.println`, `log.info` của Spring, stack trace) đều vào **stdout** của container; agent đọc stdout của container PP và phần chung (service, Gateway, Eureka, Caddy, Kafka, PMS, backup) và gửi lên Datadog. **Không** thu log của kho dữ liệu: 15 PostgreSQL, 4 Redis, Elasticsearch (Máy 6), `pms-postgres`, `pms-redis` (Máy 5), lọc theo tên bằng `DD_CONTAINER_EXCLUDE_LOGS` trong compose (`pps-deploy` PR #11), vì dòng lỗi của database có thể chứa câu SQL kèm dữ liệu người dùng; RAM, CPU của chúng vẫn được thu. Container CP không bị thu (bộ lọc Máy 4, Máy 5 ở §4).

1. Menu trái **Logs** → **Explorer**. Ô tìm gõ `service:pps-booking-service` (tên service), góc trên phải chọn **Past 15 Minutes**.
2. Xem trực tiếp khi đang thử API: nút **Live Tail** (góc trên), lọc như trên; gọi API, dòng `println` hiện sau vài giây.
3. Bấm một dòng: bảng bên phải có `host`, `container_name`, thời gian; tab **Context** xem các dòng trước, sau.
4. Tìm chữ: gõ thêm `"ten-bien"` (trong ngoặc kép) sau bộ lọc service. Lọc lỗi: `status:error`.
5. Giới hạn tiền: **Logs** → **Configuration** → **Indexes** → index `main` → bấm bút: **Retention** chọn ngắn nhất, **Daily quota** đặt mức nhỏ (ví dụ 1 GB) → **Save**.

Lưu ý cho dev:

- Dùng được `System.out.println`, nhưng `log.info` / `log.error` (SLF4J) tốt hơn: có mức log, tên class, lọc `status:error` được; `println` luôn hiện là mức `info`.
- **Không in** mật khẩu, token, số thẻ, dữ liệu cá nhân người dùng: log nằm trên Datadog, ai có quyền xem đều thấy.
- Stack trace nhiều dòng được gộp thành một mục (agent bật tự nhận nhiều dòng).
- 📝 Cần kiểm: hết trial, gói Free có thể **không** có log. Khi đó tắt `DD_LOGS_ENABLED` trong `/opt/pps/datadog/.env` và xem bằng `ssh m1 docker logs -f <container>`.

### 8.1. Xem log từng service

Mỗi dòng log có 3 tag để lọc: `service` (tên image), `host` (tên máy), `container_name`. Tên dưới đây đối chiếu từ `agent status` của 6 máy ngày 2026-12-17:

| Service | Máy | Bộ lọc ở ô tìm kiếm | Tách từng bản |
|---|---|---|---|
| Account | 1, 2 | `service:pps-account-service` | Thêm `host:pp-m1-services` hoặc `host:pp-m2-services` |
| Booking | 1, 2 | `service:pps-booking-service` | Như Account |
| Search | 1, 2 | `service:pps-search-service` | Như Account |
| Catalogue | 1 | `service:pps-catalogue-service` | - |
| Rating | 1 | `service:pps-rating-service` | - |
| Event Notification | 2 | `service:pps-event-notification-service` | - |
| PMS Integration | 2 | `service:pps-pms-integration-service` | - |
| Gateway | 4 | `service:pps-gateway-service` | - |
| Eureka | 4 | `service:pps-discovery-service` | `container_name:pps-m4-eureka-1-1` hoặc `pps-m4-eureka-2-1` |
| Kafka | 4 | `service:kafka` | - |
| Edge (proxy SNI) | 4 | `service:nginx` | - |
| Caddy | 3, 4, 5 | `service:caddy` | Thêm `host:` của máy |
| Frontend | 3 | `service:pps-provider-client` | - |
| Shared PMS | 5 | `service:pms-service` | `container_name:pps-m5-pms-1-1` hoặc `pps-m5-pms-2-1` |
| Backup | 6 | `service:postgres` (container `pg-backup`, image PostgreSQL), `service:rclone` (`pg-backup-upload`) | - |

Không có log của PostgreSQL, Redis, Elasticsearch, DB của PMS: cố ý, xem §8.

Cách xem:

1. Menu trái **Logs** → **Explorer**. Gõ bộ lọc ở bảng vào ô tìm kiếm, góc trên phải chọn khung thời gian (ví dụ **Past 15 Minutes**).
2. Không muốn gõ: cột trái (facet) mục **Service** tick tên service, mục **Host** tick máy.
3. Xem trực tiếp khi đang thử API: nút **Live Tail**, giữ nguyên bộ lọc.
4. Lưu bộ lọc dùng lại: lưu thành **Saved View** (nút lưu view cạnh ô tìm kiếm), đặt tên `PPS <service>`, ví dụ `PPS booking`. Mỗi người mở view là thấy đúng service đó.
5. Tìm lỗi của service Java: hiện log Spring in ra stdout dạng chữ nên Datadog xếp mọi dòng là `info`; `status:error` **chưa** bắt được lỗi Spring. Tạm tìm bằng chữ: `service:pps-booking-service ("ERROR" OR "Exception")`. Chỉ nginx, Caddy (stderr, `level`) mới có `status:error` đúng.
6. Một request đi qua nhiều service: bỏ bộ lọc service, gõ giá trị `X-Request-Id` / `correlationId` trong ngoặc kép (cần service in giá trị này vào log, Rationale 09).
7. Không có tài khoản Datadog: xem thẳng trên máy, ví dụ `ssh m1 docker logs -f --since 10m pps-m1-booking-1`.

Việc sau (GĐ4, khi service có code nghiệp vụ): cho service Spring ghi log JSON (Spring Boot structured logging, `logging.structured.format.console`) hoặc thêm pipeline Grok trong **Logs** → **Pipelines**, để `status:error`, tên class, `correlationId` thành trường lọc được.

## 9. Sau đợt này (chưa làm)

- APM (`dd-java-agent`) tốn tiền và RAM: chỉ bật khi gói cho phép và team đồng ý.
- Integration PostgreSQL, Redis, Kafka, Elasticsearch cần user chỉ đọc trên từng hệ thống: làm sau [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/10-guide-db-viewer|Guide S8 xem dữ liệu DB]] §2.
- Số đo nghiệp vụ (p95 Search, Kafka lag, tuổi outbox, Rationale 09 §1) đẩy qua DogStatsD: future works, ghi nợ TD-04 ([[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/06-technical-debt|Technical Debt]]). Rà `main` 2026-12-17: service mới là khung, chưa endpoint Search, chưa Kafka, chưa outbox, nên chưa có gì để đo. Làm khi service đầu tiên có code tương ứng (GĐ4).

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale|Rationale 09 Observability]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/07-monitoring|Theo dõi hằng ngày]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup|Thiết lập `.local`]]
