---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-23
updated: 2026-12-23
---
# 🚚 PLAN-M2-13 - Phát hành I03 đến I06

> [!abstract] TL;DR
> Một trang cho cả bốn domain của Tran Dinh Hai: merge gì trước, chuẩn bị gì trên server, deploy tay thế nào khi GitHub Actions hết phút.
> Bắt đầu **sau khi I01 xong bước 8** của runbook trong [#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27). Chưa bước nào ở đây được chạy trên server.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|06-rollout]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test|Kiểm Kafka]]

## Thứ tự

```mermaid
flowchart LR
    A["I01 xong bước 8<br/>và S5-09"] --> B["Biến ENV_M1, ENV_M2<br/>rồi Deploy #26"]
    B --> C["Topic, pg_trgm"]
    C --> D["Catalogue #4"] --> E["Booking #5"] --> F["Event #5"] --> G["Search #5"]
    G --> H["Rating #6<br/>chờ CP có dữ liệu mẫu"]
    I["Client #8"] --> J["UI #9"]
    style A fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style H fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style B fill:#1F618D,stroke:#154360,color:#ffffff
```

| # | PR | Đi sau | Vì sao |
|---|---|---|---|
| 1 | `pps-deploy` [#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) | #27 và runbook I01 bước 8 | Đụng #27 ở `machines/m1`, `m2/compose.yaml` và `topics.txt` |
| 2 | `pps-catalogue-service` [#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) | S5-09 [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/5) | Booking, Search cần chi nhánh và phòng |
| 3 | `pps-booking-service` [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5) | S5-09 [#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/4) | Dữ liệu mẫu cần phòng mẫu của Catalogue |
| 4 | `pps-event-notification-service` [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) | S5-09 [#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/4) | Không chờ service nào |
| 5 | `pps-search-service` [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5) | S5-09 [#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/4), `pg_trgm` | Thiếu `pg_trgm` thì không khởi động |
| 6 | `pps-rating-service` [#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) | S5-09 [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/5), CP báo có dữ liệu mẫu | Xem cảnh báo dưới |
| 7 | `pps-provider-client` [#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9) | [#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8) | Không chờ backend: màn vẫn dùng mock |

> [!warning] Rating chờ CP
> Team CP nhắn ở [#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6): đừng nối PP với CP thật tới khi CP báo dữ liệu mẫu (24 đánh giá cho `owner.vn`, 8 cho `owner.th`) đã lên. Rating hỏi CP mỗi 10 phút và khi mở màn, nên câu trả lời đầu tiên của CP sẽ đưa số mẫu về 0. Không hỏng dữ liệu: CP có mẫu thì lần hỏi sau có số lại.

> [!warning] Sau khi S5-09 merge
> Catalogue, Booking, Search, Rating phải gộp `main` mới rồi mới merge được: chuyển sang `pps-security-lib`, bỏ token giả. Tran Dinh Hai làm việc này.

## Bước 1. Biến môi trường (Luong Chi Bach)

Làm **trước** khi merge #26. Merge rồi mà chưa có biến thì lần deploy sau của Catalogue, Booking, Search thiếu mật khẩu và không lên.

| Biến | `ENV_M1` | `ENV_M2` |
|---|---|---|
| `PP_DB_CATALOGUE_{VN,TH}_{APP,MIGRATION}_PASSWORD` | 4 | |
| `PP_DB_BOOKING_{VN,TH}_{APP,MIGRATION}_PASSWORD` | 4 | 4 |
| `PP_DB_SEARCH_{VN,TH}_{APP,MIGRATION}_PASSWORD` | 4 | 4 |
| `R2_ROOM_IMAGES_PUBLIC_URL` | Có sẵn | Thêm |
| `R2_PROVIDER_LOGOS_PUBLIC_URL` | Có sẵn | Có sẵn cho Account; Search, Event dùng chung |

Mật khẩu đã sinh cho Máy 6. Trong `codebase/pps-deploy`, ở nhánh của #26 đã gộp `main` mới:

```bash
scripts/build-env.sh m1      # phải in complete
scripts/build-env.sh m2
gh secret set ENV_M1 -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m1
gh secret set ENV_M2 -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m2
```

Không đặt `PPS_DEV_TOKEN_ENABLED` và `PPS_EVENT_SUGGESTIONS_ENABLED` trên server. Biến thứ hai chỉ bật khi có M2-09.3.

## Bước 2. Merge #26, tạo topic trên Máy 4 (Luong Chi Bach)

Báo kênh squad trước vì Kafka dùng chung với CP. Script chỉ tạo và chỉnh, không xóa topic.

```bash
git switch main && git pull
scp machines/m4-shared/kafka/topics.txt machines/m4-shared/kafka/create-topics.sh m4:/opt/pps/m4-shared/kafka/
ssh m4 'cd /opt/pps/m4-shared && docker compose exec -T kafka sh -c "$(cat kafka/create-topics.sh)" < kafka/topics.txt'
```

**Kiểm:** dòng cuối là `OK 24/24` (22 topic của #26, 2 của #27), không có `WRONG`.

## Bước 3. Extension `pg_trgm` trên Máy 6 (Luong Chi Bach)

Migration `V2__name_trigram.sql` của Search cần extension này, mà chỉ superuser tạo được.

1. Thêm vào cuối `machines/m6/init/20-app-users.sh`, sau dòng `SQL`:

```sh
case "$POSTGRES_DB" in
  search_vn | search_th)
    psql -v ON_ERROR_STOP=1 --quiet --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
      -c 'CREATE EXTENSION IF NOT EXISTS pg_trgm' ;;
esac
```

2. Chép lên Máy 6 rồi chạy lại script. Chạy lại an toàn, service không phải dừng:

```bash
scp machines/m6/init/20-app-users.sh m6:/opt/pps/m6/init/
scripts/create-db-users.sh m6
```

**Kiểm:** 15 dòng `OK`, không có `FAIL`.

## Bước 4. CI bằng tay trước mỗi lần merge

GitHub Actions hết phút, nên PR đỏ với câu "job was not started" không phải lỗi code. Cần Docker đang chạy.

| Repo | Lệnh | Kết quả lần cuối ở laptop |
|---|---|---|
| Catalogue | `mvn clean package` | 29/29 |
| Booking | Như trên | 21/21 |
| Rating | Như trên | 8/8 |
| Search | Như trên | 19/19 |
| Event Notification | Như trên | 11/11 |
| Client | `npm ci && npm run lint && npm run build && npm test` | 53/53 |
| Deploy | `bash tests/scripts-smoke.sh` | Đạt, trước khi gộp #27 |

- `mvn clean package` chạy đủ test. `-DskipTests` chỉ kiểm biên dịch, không thay được CI.
- Sau S5-09, máy chạy cần `PACKAGES_TOKEN` (quyền `read:packages`) để tải `pps-security-lib`.
- Số trên là trước khi gộp S5-09, nên phải chạy lại sau khi gộp.

## Bước 5. Deploy tay từng service

Dùng `scripts/deploy-manual.sh` có từ #27: build image arm64 từ `main`, đẩy lên GHCR, đưa lên từng máy. Phải đứng ở `main` mới nhất của `pps-deploy`; điều kiện (`docker login`, `PACKAGES_TOKEN`, alias `m1d`, `m2d`, `m3d`) ghi trong runbook của #27.

```bash
bash scripts/deploy-manual.sh catalogue           # chỉ in lệnh, xem trước
bash scripts/deploy-manual.sh catalogue --go      # làm thật
```

Merge một PR, deploy, kiểm xong mới sang PR tiếp theo:

| # | Lệnh | Máy | Kiểm xong mới đi tiếp |
|---|---|---|---|
| 1 | `deploy-manual.sh catalogue --go` | M1 | `healthy`, log có `Seed checked` |
| 2 | `deploy-manual.sh booking --go` | M1, M2 | `healthy` cả hai, log M1 có `Every seed booking is in place` |
| 3 | `deploy-manual.sh event-notification --go` | M2 | `healthy` |
| 4 | `deploy-manual.sh search --go` | M1, M2 | `healthy` cả hai |
| 5 | `deploy-manual.sh rating --go` | M1 | `healthy` |
| 6 | `deploy-manual.sh provider-client --go` | M3 | Mở được `app-pp` |

`scripts/status.sh` cho biết container nào `healthy`.

## Bước 6. Kiểm

| Domain | Trang |
|---|---|
| Luồng Kafka không cần CP | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test\|Kiểm Kafka]] |
| I03 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/03-verify-on-main\|Kiểm trên main]] |
| I04 | [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/06-rollout/03-verify-on-main\|Kiểm trên main]] |
| I05 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/03-verify-on-main\|Kiểm trên main]] |
| I06 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/03-verify-on-main\|Kiểm trên main]] |

## Topic do CP tạo

Thiếu topic nào thì service vẫn chạy, nhưng tin nằm chờ trong outbox hoặc request của CP không tới.

| Luồng | Topic của CP |
|---|---|
| Search | `rs.search.providers.response`, `rs.search.rooms.response` |
| Booking | `rs.booking.quote.response`, `rs.booking.create.response`, `rs.booking.cancel.response`, `rs.booking.eligibility.response`, `rs.booking.outcome` |
| Rating | `rs.rating.statistics.request`, `rs.rating.reviews.request`, `rs.rating.summaries.request` |
| Event | `rs.event.favorite`, `rs.event.notification` (PP dùng từ M2-09.3) |

## Quay lại

`remote-deploy.sh` tự quay về bản trước nếu service không `healthy` trong 240 giây. Quay tay:

```bash
DEPLOY_TAG=sha-xxxxxxx bash scripts/deploy-manual.sh booking --go    # tag cũ, không build lại
```

Không cần quay ngược database: migration chỉ thêm bảng và cột.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
