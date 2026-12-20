---
id: PLAN-M2-07-04-13
tags: [planning, milestone-2, deployment, kafka, topics, guide, pps]
aliases: [Guide S10 topic Kafka, Rollout S10, Kafka Topics M2]
created: 2026-12-19
updated: 2026-12-19
---
# 📨 Guide S10 - Topic Kafka trên broker chung

> [!abstract] TL;DR
> Broker chung trên Máy 4 tắt tự tạo topic (`auto.create.topics.enable=false`). Cách làm người dùng chốt 2026-12-19:
> - **Tạo trước** chỉ 10 topic `rs.*` phía PP tạo, vì CP cần có sẵn để tích hợp ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06]] §2);
> - **Topic `pp.*` nội bộ:** dev thêm lúc làm feature, bằng một dòng trong `topics.txt` ngay trong PR của feature (§3). Code **không** tự tạo topic;
> - máy local vẫn tự tạo topic như cũ.
>
> ACL theo topic không làm ở đây: PQ-821 ghi nợ TD-06. Topic `pms.*` chờ PQ-804.

> [!warning] ⚫ Bỏ khỏi rollout (người dùng, 2026-12-19)
> Chưa có feature nào dùng Kafka trên môi trường deploy, CP chưa xong infra. Không làm gì bây giờ. Mở lại guide này khi feature Kafka đầu tiên sắp lên `main`.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/12-infra-gap-review|12 Rà soát infra]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/14-guide-s11-secrets|14 Guide S11]]

## 📍 Tiến độ (cập nhật 2026-12-19)

| Bước | Việc | Ai | Trạng thái |
|---|---|---|---|
| 0 | Chốt PQ-821 (ACL); chốt cách tạo topic | Luong Chi Bach | ✅ 2026-12-19: ghi nợ TD-06; tạo trước `rs.*`, `pp.*` theo feature |
| 1 | PR `pps-deploy`: `topics.txt` (10 topic `rs.*`), `create-topics.sh` | Claude viết, Luong Chi Bach merge | ⬜ |
| 2 | Báo kênh squad trước 30 phút (R6) | Luong Chi Bach | ⬜ |
| 3 | Chạy script trên Máy 4 | Claude (người dùng cho phép) | ⬜ |
| 4 | Kiểm `--describe` khớp `topics.txt` | Claude | ⬜ |
| 5 | Gửi danh sách 12 topic `rs.*` phía CP tạo | Luong Chi Bach | ⬜ |

Trạng thái chính thức: [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking|Plan Status Tracking]] (S10-1 → S10-4).

## 1. Vì sao không tạo trước hết, cũng không để code tự tạo

| Cách | Vì sao không chọn |
|---|---|
| Tạo trước cả 38 topic theo catalog | Topic `pp.*` chưa có code dùng; dev đổi tên lúc làm thì phải dọn topic rác trên broker chung |
| Code tự tạo topic lúc khởi động (`NewTopic`, `KafkaAdmin`) | Gõ sai tên là sinh topic rác trên broker chung với CP; khi bật ACL (TD-06) service không có quyền tạo topic, phải chuyển ra ngoài; topic đã có thì code không sửa được partition, retention, cấu hình lệch catalog mà không ai biết |
| **Lai: `rs.*` tạo trước, `pp.*` qua `topics.txt` theo PR feature** | ✅ CP có topic để tích hợp; topic gắn với feature; một file duy nhất để đối chiếu catalog; không phải sửa gì khi bật ACL |

## 2. Topic tạo trước (10)

RF 1 (một broker). 48 giờ là `retention.ms=172800000`, 7 ngày là `604800000`.

| Topic | Partition | Cleanup, retention |
|---|---|---|
| `rs.search.providers.request`, `rs.search.rooms.request` | 3 | delete, 48 giờ |
| `rs.booking.quote.request`, `rs.booking.create.request`, `rs.booking.cancel.request`, `rs.booking.eligibility.request` | 3 | delete, 48 giờ |
| `rs.rating.statistics.response`, `rs.rating.summaries.response`, `rs.rating.reviews.response` | 3 | delete, 48 giờ |
| `rs.event.favorite.dlt` | 1 | delete, 7 ngày |

48 giờ là đề xuất: D06 không ghi retention cho `rs.*`, lấy như request, response nội bộ trong [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]].

Cả 10 là các topic D06 §2 ghi "Bên tạo: PP" (gồm `rs.event.favorite.dlt`, DLT PP đề xuất). 12 topic `rs.*` còn lại do CP tạo (Bước 5).

## 3. Thêm topic `pp.*` khi làm feature (cho dev)

Ai làm feature dùng topic mới thì trong cùng đợt PR:

1. Lấy tên, partition, cleanup, retention từ [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]] §1. Topic chưa có trong catalog thì sửa catalog trước.
2. Mở PR `pps-deploy` thêm dòng vào `machines/m4-shared/kafka/topics.txt`: topic gốc và `<topic>.dlt` (1 partition, delete 7 ngày).
3. Infra (Luong Chi Bach) merge, chạy lại Bước 3, 4 **trước khi** deploy feature lên `main`. Script chạy lại an toàn: chỉ tạo topic còn thiếu.

Lúc develop ở máy local không cần làm gì: Kafka local tự tạo topic (`KAFKA_AUTO_CREATE_TOPICS_ENABLE=true`).

> [!warning] Không thêm `NewTopic`, `TopicBuilder` hay `KafkaAdmin` tạo topic trong code service. Topic chỉ có từ `topics.txt`.

## Bước 1: PR `pps-deploy` (Claude viết, người dùng merge)

| File | Nội dung |
|---|---|
| `machines/m4-shared/kafka/topics.txt` (mới) | Mỗi dòng: tên, partition, cleanup, retention. Lúc đầu 10 dòng ở §2 |
| `machines/m4-shared/kafka/create-topics.sh` (mới) | Chạy trong container `kafka` qua `localhost:9090` như `create-users.sh`: `--create --if-not-exists`, topic đã có thì `kafka-configs --alter` cho đúng cleanup, retention; cuối cùng so `--describe` với file, in `OK <n>/<tổng>` |
| `README.md` | Dòng cho script và quy tắc §3 |

**Kiểm:** CI xanh (ShellCheck), người dùng merge.

## Bước 2: báo kênh squad (R6)

Broker dùng chung với CP. Mẫu tin nhắn: "PP sắp tạo 10 topic `rs.*` (phần PP tạo theo D06) trên broker Máy 4 lúc <giờ>. Không đổi cấu hình broker, không restart, không động vào topic của CP."

## Bước 3: chạy trên Máy 4 (sau 30 phút)

```bash
cd codebase/pps-deploy
scp machines/m4-shared/kafka/topics.txt machines/m4-shared/kafka/create-topics.sh m4:/opt/pps/m4-shared/kafka/
ssh m4 'cd /opt/pps/m4-shared && docker compose exec -T kafka sh /scripts/create-topics.sh'
```

## Bước 4: kiểm

```bash
bash scripts/check-kafka.sh m1
```

| Kiểm | Mong đợi |
|---|---|
| Dòng cuối của `create-topics.sh` | `OK 10/10` (sau này `OK <n>/<n>` theo số dòng `topics.txt`) |
| `check-kafka.sh` | `OK produce`, `OK consume` (broker vẫn khỏe) |

## Bước 5: gửi CP danh sách topic họ tạo

Gửi Lam 12 tên: `rs.search.{providers,rooms}.response`, `rs.booking.{quote,create,cancel,eligibility}.response`, `rs.booking.outcome`, `rs.rating.{statistics,summaries,reviews}.request`, `rs.event.favorite`, `rs.event.notification`; kèm "3 partition, RF 1 theo D06 §2". Việc tạo là của CP; PP không kiểm, không nhắc lại (scope PP).

## Lỗi thường gặp

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| Service báo `UNKNOWN_TOPIC_OR_PARTITION` trên môi trường deploy | Feature lên `main` nhưng chưa thêm dòng vào `topics.txt`, hoặc chưa chạy lại script | §3; chạy lại Bước 3 |
| Tên trong code khác catalog | Dev đặt tên khi làm | Sửa code theo catalog, không tạo topic tên lạ |
| `InvalidConfigurationException` | Gõ sai cleanup, retention trong `topics.txt` | Sửa file, chạy lại: script `--alter` |

## 🔗 Liên kết kiến thức
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]] (nguồn tên, partition, retention topic `pp.*`)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06]] §2 (topic `rs.*`), §8 (ACL)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|Technical Debt]] (TD-06 ACL)
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/04-guide-s3-m4-shared|Guide S3 Máy 4]]
