---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-23
updated: 2026-12-27
---
# 🚚 PLAN-M2-13 - Phát hành I03 đến I06

> [!abstract] TL;DR
> Một trang cho cả bốn domain của Tran Dinh Hai: merge gì trước, chuẩn bị gì trên server, kiểm gì sau mỗi lần deploy.
> PR của I01 đã merge ngày 2026-12-25, bảy PR ở đây đã gộp `main` đó. Bắt đầu **sau khi runbook I01 xong bước 8** (Luong Chi Bach xác nhận). Chưa bước nào ở đây được chạy trên server.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|06-rollout]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test|Kiểm Kafka]]

## Thứ tự

```mermaid
flowchart LR
    A["Runbook I01<br/>xong bước 8"] --> B["Biến ENV_M1, ENV_M2<br/>rồi Deploy #26"]
    B --> C["Topic, pg_trgm"]
    C --> D["Catalogue #4"] --> E["Booking #5"] --> F["Event #5"] --> G["Search #5"]
    G --> H["Rating #6"]
    J["UI #9, merge lúc nào cũng được"]
    style A fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style B fill:#1F618D,stroke:#154360,color:#ffffff
```

| # | PR | Đi sau | Vì sao |
|---|---|---|---|
| 1 | `pps-deploy` [#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) | Runbook I01 bước 8 | Thêm biến, topic; Catalogue lên 1 GB RAM vì xử lý ảnh |
| 2 | `pps-catalogue-service` [#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) | #26 | Booking, Search cần chi nhánh và phòng |
| 3 | `pps-booking-service` [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/5) | #26 | Dữ liệu mẫu cần phòng mẫu của Catalogue |
| 4 | `pps-event-notification-service` [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5) | #26 | Không chờ service nào |
| 5 | `pps-search-service` [#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5) | #26, bước 3 | Thiếu `pg_trgm` thì không khởi động |
| 6 | `pps-rating-service` [#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6) | #26 | CP đã có dữ liệu mẫu, xem ghi chú dưới |
| 7 | `pps-provider-client` [#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9) | Không | Không chờ backend: màn vẫn dùng mock |

> [!note] Rating không còn chờ CP
> Team CP báo ngày 2026-12-23 ở [#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6): dữ liệu mẫu đã có trên server CP (24 đánh giá cho `owner.vn`, 8 cho `owner.th`), và 3 topic `rs.rating.*.request` đã có. Hai server chưa thử trao đổi qua Kafka, vì 3 topic `rs.rating.*.response` của PP chỉ có sau bước 2.

> [!success] Đã gộp S5-09 ngày 2026-12-26
> Token giả ở laptop đã xóa. Catalogue, Booking, Rating đọc `providerId` từ token thật qua `pps-security-lib`.

## Bước 1. Biến môi trường (Luong Chi Bach)

Làm **trước** khi merge #26. Merge rồi mà chưa có biến thì lần deploy sau của Catalogue, Booking, Search thiếu mật khẩu và không lên.

| Biến | `ENV_M1` | `ENV_M2` |
|---|---|---|
| `PP_DB_CATALOGUE_{VN,TH}_{APP,MIGRATION}_PASSWORD` | 4 | |
| `PP_DB_BOOKING_{VN,TH}_{APP,MIGRATION}_PASSWORD` | 4 | 4 |
| `PP_DB_SEARCH_{VN,TH}_{APP,MIGRATION}_PASSWORD` | 4 | 4 |
| `R2_ROOM_IMAGES_PUBLIC_URL` | Có sẵn | Thêm |
| `R2_PROVIDER_LOGOS_PUBLIC_URL` | Có sẵn | Có sẵn cho Account; Search, Event dùng chung |

Mật khẩu đã sinh cho Máy 6. Trong `codebase/pps-deploy`, ở nhánh của #26:

```bash
scripts/build-env.sh m1      # phải in complete
scripts/build-env.sh m2
gh secret set ENV_M1 -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m1
gh secret set ENV_M2 -R RMIT-Squad-9-System-Architecture/pps-deploy < .secrets/env-m2
```

Không đặt `PPS_EVENT_SUGGESTIONS_ENABLED` trên server, chỉ bật khi có M2-09.3.

## Bước 2. Merge #26, tạo topic trên Máy 4 (Luong Chi Bach)

Báo kênh squad trước vì Kafka dùng chung với CP. Script chỉ tạo và chỉnh, không xóa topic.

```bash
git switch main && git pull
scp machines/m4-shared/kafka/topics.txt machines/m4-shared/kafka/create-topics.sh m4:/opt/pps/m4-shared/kafka/
ssh m4 'cd /opt/pps/m4-shared && docker compose exec -T kafka sh -c "$(cat kafka/create-topics.sh)" < kafka/topics.txt'
```

**Kiểm:** dòng cuối là `OK 24/24` (22 topic của #26, 2 của Account), không có `WRONG`.

## Bước 3. Extension `pg_trgm` trên Máy 6 (Luong Chi Bach)

Migration `V2__name_trigram.sql` của Search cần extension này, mà chỉ superuser tạo được.

Lệnh tạo đã có trong `machines/m6/init/20-app-users.sh` từ #26. Chỉ cần chép lên Máy 6 rồi chạy lại. Chạy lại an toàn, service không phải dừng:

```bash
scp machines/m6/init/20-app-users.sh m6:/opt/pps/m6/init/
scripts/create-db-users.sh m6
```

**Kiểm:** 15 dòng `OK`, không có `FAIL`.

## Bước 4. CI xanh trước mỗi lần merge

CI tự chạy trên runner của PP ở Máy 3, xem [[sandbox/planning/plan-milestone-2/plan-m2-18-cicd-pipeline-fallback/00-index|PLAN-M2-18]]. Mỗi lúc chỉ một job, nên nhiều PR cùng lúc thì xếp hàng. Muốn chạy ở laptop thì cần Docker:

| Repo | Lệnh | Kết quả lần cuối ở laptop |
|---|---|---|
| Catalogue | `mvn clean package` | 51/51 |
| Booking | Như trên | 45/45 |
| Rating | Như trên | 24/24 |
| Search | Như trên | 27/27 |
| Event Notification | Như trên | 16/16 |
| Client | `npm ci && npm run lint && npm run build && npm test` | 199/199 |
| Deploy | `bash tests/scripts-smoke.sh` | 13/13 |

- `mvn clean package` chạy đủ test. `-DskipTests` chỉ kiểm biên dịch, không thay được CI.
- Máy chạy cần `PACKAGES_TOKEN` (quyền `read:packages`) để tải `pps-security-lib`.
- Số trên chạy ngày 2026-12-27, sau khi gộp I01 và sửa theo review. Có cả test đăng nhập của I01 trong mỗi service.

## Bước 5. Merge là deploy

Merge vào `main` thì CI build image, đẩy lên GHCR và `pps-deploy` tự đưa lên máy, khoảng 4 phút. Xem ở tab **Actions** của `pps-deploy`.

Merge một PR, chờ deploy xanh, kiểm xong mới sang PR tiếp theo:

| # | Service | Máy | Kiểm xong mới đi tiếp |
|---|---|---|---|
| 1 | `catalogue` | M1 | `healthy`, log có `Seed checked` |
| 2 | `booking` | M1, M2 | `healthy` cả hai, log M1 có `Every seed booking is in place` |
| 3 | `event-notification` | M2 | `healthy` |
| 4 | `search` | M1, M2 | `healthy` cả hai |
| 5 | `rating` | M1 | `healthy` |
| 6 | `provider-client` | M3 | Mở được `app-pp` |

`scripts/status.sh` cho biết container nào `healthy`.

> [!warning] Sau lần đầu, mỗi lần đổi bản Catalogue, Booking, Rating phải tắt hết bản cũ trước
> Từ bản này, outbox chỉ giữ tín hiệu, không giữ nội dung. Bản có relay kiểu cũ mà còn chạy thì sẽ gửi tín hiệu thiếu nội dung. Lần đầu lên `main` không có bản cũ nên không gặp.

**Dự phòng khi CI không chạy được:** `bash scripts/deploy-manual.sh <service> --go`. Bỏ `--go` thì chỉ in lệnh. Điều kiện ghi trong runbook I01.

## Bước 6. Kiểm

| Domain | Trang |
|---|---|
| Luồng Kafka không cần CP | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test\|Kiểm Kafka]] |
| I03 | [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/03-verify-on-main\|Kiểm trên main]] |
| I04 | [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/06-rollout/03-verify-on-main\|Kiểm trên main]] |
| I05 | [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/03-verify-on-main\|Kiểm trên main]] |
| I06 | [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/06-rollout/03-verify-on-main\|Kiểm trên main]] |

## Topic do CP tạo

CP đã tạo đủ 12 topic, mỗi topic 3 partition (Lam báo ngày 2026-12-23, kiểm trên broker).

| Luồng | Topic của CP |
|---|---|
| Search | `rs.search.providers.response`, `rs.search.rooms.response` |
| Booking | `rs.booking.quote.response`, `rs.booking.create.response`, `rs.booking.cancel.response`, `rs.booking.eligibility.response`, `rs.booking.outcome` |
| Rating | `rs.rating.statistics.request`, `rs.rating.reviews.request`, `rs.rating.summaries.request` |
| Event | `rs.event.favorite`, `rs.event.notification` (PP dùng từ M2-09.3) |

## Quay lại

`remote-deploy.sh` tự quay về bản trước nếu service không `healthy` trong 240 giây. Quay tay: chạy workflow **deploy** của `pps-deploy` với tag `sha-<7 ký tự>` cũ.

Quay Catalogue, Booking, Rating về bản có relay kiểu cũ (trước 2026-12-27): tắt hết bản mới, và đợi outbox không còn dòng `PENDING` rồi mới bật bản cũ. Lý do: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/06-outbox-relay|Outbox relay]].

Không cần quay ngược database: migration chỉ thêm bảng, cột và index.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
