---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-30
---
# 🧩 PLAN-M2-30 - INF-TD-02 - Design

> [!abstract] TL;DR
> Kafka đang cho mọi tài khoản đọc, ghi mọi topic. Ta tạo tài khoản riêng cho từng service, cho mọi tài khoản cũ dùng như trước trong lúc cấp quyền, rồi đóng dần từng tài khoản và cuối cùng mới mặc định từ chối.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/00-index|PLAN-M2-30]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]]

Mô tả nợ ở [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] §1.

## 1. Hiện trạng (30/12)

- `server.properties` chưa bật bộ kiểm quyền. Bảy service của PP dùng chung tài khoản `pp`.
- Broker có 6 tài khoản của CP và tài khoản `pms` của Shared PMS.
- Topic PMS phía PP đã có trong `topics.txt` từ deploy #32, nên không còn phải chờ I07 mới viết được quyền.
- Kiểm trên broker đang chạy ngày 30/12: 8 tài khoản (`pp`, `pms`, 6 của CP), chưa có tài khoản `pp-*` nào, chưa có quota, bộ kiểm quyền chưa bật. Env pool cũng ghi 7 service cùng dùng `pp`.
- Kiểm lại lúc rollout (30/12, chỉ xem): mọi group trên broker đều có trong danh sách quyền. Mọi topic cũng vậy, trừ `pp.healthcheck` (dùng để thử broker) và hai topic nội bộ của Kafka. Kafka thấy đúng địa chỉ Tailscale của máy khách, không phải địa chỉ Docker.
- Broker chạy tay trên Máy 4, không deploy qua CI. CP và PMS dùng chung broker này.

## 2. Bảng quyền

Bản viết đủ tên từng topic kèm lý do: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/02-permission-list/01-permission-list|Danh sách quyền Kafka và giải thích]].

Mỗi service còn được ghi vào `<topic>.dlt` của các topic `pp.*` mà nó đọc. Không service nào của PP được tạo, xóa hay sửa topic.

| Tài khoản | Được đọc | Được ghi | Group | `transactional.id` |
|---|---|---|---|---|
| `pp-account` | Không có | `pp.account.provider-changed` | Không có | `pp.account.provider-changed` |
| `pp-catalogue` | `pp.booking.inventory-changed` | `pp.catalogue.branch-changed`, `pp.catalogue.listing-changed` | `pp-catalogue-vn`, `pp-catalogue-th` | Bắt đầu bằng `catalogue.` |
| `pp-search` | Năm topic trạng thái `pp.*` (provider, branch, listing, inventory, rating), `rs.search.*.request`, `pp.search.top-providers.request` | `rs.search.*.response`, `pp.search.top-providers.response` | `pp-search-vn`, `pp-search-th`, `pp-search-requests` | Không dùng |
| `pp-booking` | Provider, branch, listing; bốn `rs.booking.*.request`; ba `pp.pms.*.request` | `pp.booking.inventory-changed`, `pp.booking.status-changed`, `pp.booking.payment-outcome`; bốn `rs.booking.*.response`, `rs.booking.outcome`; ba `pp.pms.*.response` | `pp-booking-vn`, `pp-booking-th`, `pp-booking-requests` | Bắt đầu bằng `booking.` |
| `pp-rating` | Ba `rs.rating.*.response` | Ba `rs.rating.*.request`, `pp.rating.summary-updated` | `pp-rating-responses` | Bắt đầu bằng `rating.` |
| `pp-event` | `pp.account.provider-changed`, `rs.event.favorite`, `pp.search.top-providers.response` | `pp.search.top-providers.request`, `rs.event.notification`, `rs.event.favorite.dlt` | `pp-event-main`, `pp-event-favorites`, `pp-event-responses` | Không dùng |
| `pp-pms` | Provider, branch, listing, `pp.booking.status-changed`, `pp.booking.payment-outcome`, ba `pp.pms.*.response`; sáu topic `pms.*` PP tạo trong `topics.txt` | Ba `pp.pms.*.request`; `pms.listing.*.request`, `pms.reservation.*.response`, `pms.reservation.outcome`, `pms.reservation.payment.outcome`, `pms.rating.request` | `pp-pms-main`, `pp-pms-status`, `pp-pms-responses`, `pp-pms-partner-requests`, `pp-pms-partner-responses`, `pp-pms-partner-events` | Chốt khi viết code I07 |
| `pp-monitor` | Xem thông tin (không đọc nội dung) mọi topic và group để đo tin dồn (INF-TD-04); đọc `pp.healthcheck` | `pp.healthcheck`, để `check-kafka.sh` thử broker | `pp-healthcheck`; các group khác chỉ xem | Không dùng |
| `pms` | Mọi topic `pms.*` | Mọi topic `pms.*`, và được **tạo** topic `pms.*` | `pms` | Không dùng |
| 6 tài khoản CP | Bảng riêng bên dưới | Bảng riêng bên dưới | Bảng riêng bên dưới | Không dùng |

> [!note] Phần nào đã có trong code (đối chiếu 30/12)
> Topic và group của Account, Catalogue, Search, Booking, Rating và Event khớp với code trên `main`, trừ các quyền cấp trước cho code chưa viết: toàn bộ dòng `pp-pms`, ba `pp.pms.*` và `pp.booking.status-changed` của Booking (I07) và phần Event đọc `pp.account.provider-changed` (group `pp-event-main`, kèm `.dlt`). Các tên này lấy từ D06 và Kafka catalog. Khi code I07 xong phải so lại bảng này.

Dấu `*` chỉ để viết gọn. File `machines/m4-shared/kafka/access.txt` trong `pps-deploy` ghi đủ tên từng topic. Chỉ ba chỗ dùng tiền tố: topic `pms.` của tài khoản `pms`; `transactional.id` của Catalogue, Booking, Rating; group trả lời riêng của từng instance CP.

### Quyền của 6 tài khoản CP (Lam xác nhận 30/12)

Lấy từ code CP trên `main` (`47d436d`, 29/12; so lại với `20bb556` ngày 30/12) và SDD của CP, `13-backend-infrastructure-container.md` §5.2, §5.3. Dòng "Theo thiết kế" là topic có trong SDD hoặc `Topics.java` nhưng code trên `main` chưa dùng.

| Tài khoản | Được đọc và tạo | Được ghi | Group |
|---|---|---|---|
| `cp-search-service` | Hai `rs.search.*.response`, ba `pms.search.*.response` | Hai `rs.search.*.request`, ba `pms.search.*.request` | Bắt đầu bằng `cp-search-service-` |
| `cp-order-service` | `rs.booking.{quote,create,cancel}.response`, `rs.booking.outcome`, `cp.review.created`, `cp.review.archived`, `cp.membership.changed` | `rs.booking.{quote,create,cancel}.request`, `cp.order.outcome` | Bắt đầu bằng `cp-order-service-`; `cp-order-booking-outcomes`, `cp-order-provider-reviews`, `cp-order-memberships` |
| Theo thiết kế, `cp-order-service` | Ba `pms.booking.*.response`, `pms.booking.outcome` | Ba `pms.booking.*.request` | `cp-order-pms-outcomes`, bắt đầu bằng `cp-order-service-pms-replies-` (PR #74) |
| `cp-review-service` | Ba `rs.rating.*.request`, `rs.booking.eligibility.response`, `cp.order.outcome`, `pms.rating.{summaries,reviews}.request`, `pms.rating.{partner-summaries,partner-reviews}.response` | Ba `rs.rating.*.response`, `rs.booking.eligibility.request`, `cp.review.created`, `cp.review.archived`, `pms.rating.{summaries,reviews}.response`, `pms.rating.{partner-summaries,partner-reviews}.request` | `cp-review-service`, và bắt đầu bằng `cp-review-service-` |
| `cp-premium-service` | `rs.event.notification`; được tạo cả hai topic `rs.event.favorite` và `rs.event.notification` | `cp.notification.requested`, `rs.event.favorite` | `cp-premium-event-notification` |
| Theo thiết kế, `cp-premium-service` | Không có | `cp.membership.changed` | Không có |
| `cp-identity-service` | Không có | `cp.account.registered`, `cp.account.locked` | Không có |
| `cp-notification-service` | `cp.account.registered`, `cp.account.locked`, `cp.notification.requested`, `cp.order.outcome` | Không có | `cp-notification` |

Code CP không dùng `transactional.id`. Đối chiếu broker đang chạy ngày 30/12 (chỉ xem): mọi group CP trên broker đều nằm trong bảng này; `pms.search.*` và `pms.booking.*` chưa có trên broker.

> [!warning] Không cấp group chỉ theo SDD §5.3 của CP
> Mục đó ghi mỗi tài khoản được dùng group bắt đầu bằng tên của nó. Năm group trong code không theo luật này: `cp-notification`, `cp-order-booking-outcomes`, `cp-order-provider-reviews`, `cp-order-memberships`, `cp-premium-event-notification`. Cấp thiếu thì ở nấc 2, CP ngừng gửi email và không nhận được `rs.booking.outcome`. Contract `02-booking-outcomes.md` ghi `cp-order-booking-outcome`, thiếu chữ "s" so với code đang chạy; cấp theo code. Lam chốt giữ tên trong code và CP sẽ sửa contract (30/12).

`cp.order.confirmed` và `cp.order.cancelled` không được cấp quyền: CP đã thay bằng `cp.order.outcome`. Ngoài 6 service, CP không có công cụ nào khác dùng các tài khoản này.

PR đổi quyền trên broker cần người của cả hai team review (CP K80).

## 3. Bốn chỗ dễ sai

| Chỗ | Vì sao | Cách làm |
|---|---|---|
| Tài khoản `pms` cần quyền tạo topic | D06 §8 không cho app tạo topic, nhưng contract PMS cho phép và Shared PMS tự tạo topic lúc khởi động. Không có quyền thì PMS báo lỗi mỗi 30 giây | Chỉ cấp quyền tạo trên tiền tố `pms.`; ghi ngoại lệ vào D06 |
| Broker tự khóa chính mình | Lệnh quản trị và cổng nội bộ trong container không đăng nhập, Kafka coi là `User:ANONYMOUS` | Đặt `super.users=User:ANONYMOUS`. Hai cổng này chỉ mở bên trong container, bên ngoài không vào được |
| Giới hạn `pms` chỉ vào từ Máy 5 | Sai địa chỉ thì PMS mất kết nối | `audit` so địa chỉ thật trong log với `M5_TS_IP` trước khi đóng `pms`. IP lấy từ `.env`, không ghi vào repo |
| Service vẫn "healthy" khi Kafka từ chối | Kiểm sức khỏe không bao gồm việc đọc Kafka, nên CI vẫn báo xanh. Service của PP và CP bị từ chối **một lần** là ngừng đọc cho tới khi khởi động lại | Không để tài khoản đang chạy bị từ chối lúc nào (mục 4). Sau mỗi lần deploy phải xem log và tin dồn |

**Giới hạn tốc độ ghi (quota)** đặt theo tài khoản, cùng lúc với cấp quyền:

| Tài khoản | Tối đa mỗi giây | Nguồn |
|---|---|---|
| `pp-search` | 3072 KiB | [[technical-documents/sdd/01-edge-security-resilience\|SDD Edge §8]], K75 |
| `pp-booking` | 1024 KiB | Như trên |
| `pp-catalogue`, `pp-rating`, `pp-pms` | 256 KiB mỗi tài khoản | Như trên |
| `pp-account`, `pp-event` | 128 KiB mỗi tài khoản | Như trên |
| `cp-review-service` | 704 KiB | K75: tổng của CP là 1 MiB; Lam đồng ý cách chia ngày 30/12 |
| `cp-search-service` | 128 KiB | Như trên |
| `cp-order-service` | 96 KiB | Như trên |
| `cp-premium-service` | 48 KiB | Như trên |
| `cp-identity-service`, `cp-notification-service` | 24 KiB mỗi tài khoản | Như trên |
| `pms` | 5 MiB | Contract PMS phần 1 §4.2 |

## 4. Bật từng bước, không ai bị từ chối giữa chừng

Kafka có một luật dễ gây sự cố: topic vừa có quyền **đầu tiên** thì mọi tài khoản không có tên trong quyền đó bị từ chối ngay. Vì service bị từ chối một lần là ngừng đọc, ta không cấp quyền lẻ ngay từ đầu. Mọi bước dưới đây dùng script `machines/m4-shared/kafka/access.sh`.

| Bước | Làm gì | Ai bị từ chối | Khởi động lại Kafka |
|---|---|---|---|
| 1. Bật bộ kiểm quyền | `KAFKA_ALLOW_UNLISTED=true` | Không ai, vì chưa có quyền nào | **Lần 1** |
| 2. `open` | Cho 8 tài khoản cũ dùng mọi thứ như trước. Trong lúc ghi, script mở tạm cho tất cả, nên không có khoảng hở | Không ai | Không |
| 3. Tạo 8 tài khoản `pp-*`, rồi `grant` | Thêm đủ quyền và quota trong `access.txt` | Không tài khoản cũ nào | Không |
| 4. `audit` | Đọc log của Kafka, liệt kê việc các tài khoản cũ đang làm mà danh sách không có | Không ai, đây là bước thử | Không |
| 5. `close` CP và `pms` | Bỏ quyền "dùng mọi thứ", từng tài khoản một | Chỉ việc không có trong danh sách | Không, và `open` lại được ngay |
| 6. Merge, deploy lại 7 service PP | Mỗi service đổi sang tài khoản riêng. `pp` cũ vẫn mở | Không ai | Không |
| 7. `close pp` | Script từ chối làm nếu `pp` còn được dùng trong 15 phút gần nhất | Service còn sót dùng `pp` | Không |
| 8. Khóa hẳn | `KAFKA_ALLOW_UNLISTED=false` | Mọi thứ không có trong danh sách | **Lần 2** |

Bước 1 tương ứng "nấc 1", bước 8 là "nấc 2" trong các file rollout. Bước 8 làm ngay sau bước 7, vì giữa hai bước này mọi tài khoản còn tạo được topic.

`audit` chỉ thấy việc service **đã làm** trong lúc ghi log. Luồng nào không ai dùng thì không hiện, nên vẫn phải so danh sách với code.

Trong lúc Kafka khởi động lại, tin của PP nằm chờ trong outbox; CP và PMS cũng mất kết nối, nên phải báo Lam trước ít nhất 30 phút; chi tiết ở [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy#⏰ Nhắc trước khi làm với Kafka (PQ-3003)|mục nhắc của rollout]].

## 5. Test phải có

`tests/kafka-access-test.sh` dựng một Kafka tạm cùng cấu hình Máy 4 và chạy đủ các bước ở mục 4, trong lúc các máy khách giả của PP, CP, PMS đọc ghi liên tục. CI chạy test này ở mỗi PR. Phần không cần broker nằm trong `tests/scripts-smoke.sh`.

| Trường hợp biên | Phải thấy |
|---|---|
| Chạy script cấp quyền hai lần | Kết quả như chạy một lần |
| Thiếu mật khẩu của một tài khoản | Dừng trước khi đổi gì, không in mật khẩu |
| Tài khoản đã có sẵn | Không lỗi, không tạo trùng |
| Broker không trả lời giữa chừng | Báo lỗi rõ, chạy lại được từ đầu |
| Ghi vào topic của service khác, đọc bằng group của service khác | Bị từ chối |
| Tên gần giống tiền tố: `pp-booking` với group `pp-booking-x`, `pms` với topic `pmsx.test` | Đúng như bảng quyền, không mở rộng ngoài ý muốn |
| Topic chưa có quyền nào | Nấc 1 trước `grant`: vẫn mở. Sau `grant` và ở nấc 2: bị từ chối |
| Gõ sai tên tài khoản, `grant` trước `open`, danh sách rỗng | Dừng, không đổi gì |
| Đóng `pp` khi còn service dùng, đóng tài khoản còn thiếu quyền | Từ chối đóng |
| `pms` vào từ địa chỉ khác Máy 5 | `audit` nêu ra trước khi đóng; đóng rồi thì bị từ chối |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
