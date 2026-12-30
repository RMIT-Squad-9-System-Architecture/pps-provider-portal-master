---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-27
updated: 2026-12-30
---
# 🧩 PLAN-M2-30 - INF-TD-02 - Design

> [!abstract] TL;DR
> Kafka đang cho mọi tài khoản đọc, ghi mọi topic. Ta tạo tài khoản riêng cho từng service, cấp quyền trước, rồi mới chuyển sang mặc định từ chối.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/00-index|PLAN-M2-30]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]]

Mô tả nợ ở [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/07-inf-td|INF-TD]] §1.

## 1. Hiện trạng (30/12)

- `server.properties` chưa bật bộ kiểm quyền. Bảy service của PP dùng chung tài khoản `pp`.
- Broker có 6 tài khoản của CP và tài khoản `pms` của Shared PMS.
- Topic PMS phía PP đã có trong `topics.txt` từ deploy #32, nên không còn phải chờ I07 mới viết được quyền.
- Kiểm trên broker đang chạy ngày 30/12: 8 tài khoản (`pp`, `pms`, 6 của CP), chưa có tài khoản `pp-*` nào, chưa có quota, bộ kiểm quyền chưa bật. Env pool cũng ghi 7 service cùng dùng `pp`.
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
| `pp-monitor` | Chỉ xem thông tin topic và group để đo tin dồn (INF-TD-04), không đọc nội dung tin | Không có | Chỉ xem | Không dùng |
| `pms` | Mọi topic `pms.*` | Mọi topic `pms.*`, và được **tạo** topic `pms.*` | `pms` | Không dùng |
| 6 tài khoản CP | Bảng riêng bên dưới | Bảng riêng bên dưới | Bảng riêng bên dưới | Không dùng |

> [!note] Phần nào đã có trong code (đối chiếu 30/12)
> Topic và group của Account, Catalogue, Search, Booking, Rating và Event khớp với code trên `main`, trừ các quyền cấp trước cho code chưa viết: toàn bộ dòng `pp-pms`, ba `pp.pms.*` và `pp.booking.status-changed` của Booking (I07) và `pp-event-main` của Event. Các tên này lấy từ D06 và Kafka catalog. Khi code I07 xong phải so lại bảng này.

Dấu `*` chỉ để viết gọn. Script ghi đủ tên từng topic, trừ `pms` dùng tiền tố `pms.`.

### Quyền của 6 tài khoản CP (Lam xác nhận 30/12)

Lấy từ code CP trên `main` (`47d436d`, 29/12) và SDD của CP, `13-backend-infrastructure-container.md` §5.2, §5.3. Dòng "Theo thiết kế" là topic có trong SDD hoặc `Topics.java` nhưng code trên `main` chưa dùng.

| Tài khoản | Được đọc và tạo | Được ghi | Group |
|---|---|---|---|
| `cp-search-service` | Hai `rs.search.*.response`, ba `pms.search.*.response` | Hai `rs.search.*.request`, ba `pms.search.*.request` | Bắt đầu bằng `cp-search-service-` |
| `cp-order-service` | `rs.booking.{quote,create,cancel}.response`, `rs.booking.outcome`, `cp.review.created`, `cp.review.archived` | `rs.booking.{quote,create,cancel}.request`, `cp.order.outcome` | Bắt đầu bằng `cp-order-service-`; `cp-order-booking-outcomes`, `cp-order-provider-reviews` |
| Theo thiết kế, `cp-order-service` | `cp.membership.changed` (PR #111 đang mở); ba `pms.booking.*.response`, `pms.booking.outcome` | Ba `pms.booking.*.request` | `cp-order-memberships` (PR #111); `cp-order-pms-outcomes`, bắt đầu bằng `cp-order-service-pms-replies-` (PR #74) |
| `cp-review-service` | Ba `rs.rating.*.request`, `rs.booking.eligibility.response`, `cp.order.outcome`, `pms.rating.{summaries,reviews}.request`, `pms.rating.{partner-summaries,partner-reviews}.response` | Ba `rs.rating.*.response`, `rs.booking.eligibility.request`, `cp.review.created`, `cp.review.archived`, `pms.rating.{summaries,reviews}.response`, `pms.rating.{partner-summaries,partner-reviews}.request` | Bắt đầu bằng `cp-review-service` |
| `cp-premium-service` | Chưa có trên `main` | `cp.notification.requested` | Chưa có |
| Theo thiết kế, `cp-premium-service` | `rs.event.notification`; được tạo cả hai topic `rs.event.favorite` và `rs.event.notification` | `rs.event.favorite`, `cp.membership.changed` | `cp-premium-event-notification` (contract `03-regional-event-topics.md`) |
| `cp-identity-service` | Không có | `cp.account.registered`, `cp.account.locked` | Không có |
| `cp-notification-service` | `cp.account.registered`, `cp.account.locked`, `cp.notification.requested`, `cp.order.outcome` | Không có | `cp-notification` |

Code CP không dùng `transactional.id`. Đối chiếu broker đang chạy ngày 30/12 (chỉ xem): mọi group CP trên broker đều nằm trong bảng này; các topic "Theo thiết kế" của Premium, `pms.search.*` và `pms.booking.*` chưa có người dùng thật.

> [!warning] Không cấp group chỉ theo SDD §5.3 của CP
> Mục đó ghi mỗi tài khoản được dùng group bắt đầu bằng tên của nó. Ba group trong code không theo luật này: `cp-notification`, `cp-order-booking-outcomes`, `cp-order-provider-reviews`. Cấp thiếu thì ở nấc 2, CP ngừng gửi email và không nhận được `rs.booking.outcome`. Contract `02-booking-outcomes.md` ghi `cp-order-booking-outcome`, thiếu chữ "s" so với code đang chạy; cấp theo code. Lam chốt giữ tên trong code và CP sẽ sửa contract (30/12).

`cp.order.confirmed` và `cp.order.cancelled` không được cấp quyền: CP đã thay bằng `cp.order.outcome`. Ngoài 6 service, CP không có công cụ nào khác dùng các tài khoản này.

PR đổi quyền trên broker cần người của cả hai team review (CP K80).

## 3. Bốn chỗ dễ sai

| Chỗ | Vì sao | Cách làm |
|---|---|---|
| Tài khoản `pms` cần quyền tạo topic | D06 §8 không cho app tạo topic, nhưng contract PMS cho phép và Shared PMS tự tạo topic lúc khởi động. Không có quyền thì PMS báo lỗi mỗi 30 giây | Chỉ cấp quyền tạo trên tiền tố `pms.`; ghi ngoại lệ vào D06 |
| Broker tự khóa chính mình | Lệnh quản trị và cổng nội bộ trong container không đăng nhập, Kafka coi là `User:ANONYMOUS` | Đặt `super.users=User:ANONYMOUS`. Hai cổng này chỉ mở bên trong container, bên ngoài không vào được |
| Giới hạn `pms` chỉ vào từ Máy 5 | Kafka chạy trong Docker, có thể thấy địa chỉ của Docker thay vì của Máy 5 | Xem địa chỉ thật trong log broker trước. IP lấy từ `.env`, không ghi vào repo |
| Service vẫn "healthy" khi Kafka từ chối | Kiểm sức khỏe chưa chắc bao gồm Kafka, nên CI có thể báo xanh | Sau mỗi lần deploy phải xem log và tin dồn |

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

## 4. Bật theo hai nấc

| Nấc | Cấu hình broker | Ai bị chặn |
|---|---|---|
| 1 | Bật bộ kiểm quyền, `allow.everyone.if.no.acl.found=true` | Topic chưa có quyền nào thì vẫn mở như cũ. Topic đã cấp quyền thì chỉ tài khoản trong danh sách dùng được |
| 2 | `allow.everyone.if.no.acl.found=false` | Mọi thứ không có trong danh sách |

Ở nấc 1, một topic bị khóa ngay khi có quyền đầu tiên. Vì vậy script phải cấp cho CP, `pms` và tài khoản `pp` cũ **trước**, rồi mới cấp cho tài khoản mới.

Mỗi nấc cần khởi động lại broker một lần. Trong lúc đó tin của PP nằm chờ trong outbox; CP và PMS cũng mất kết nối, nên phải báo Lam trước ít nhất 30 phút; chi tiết ở [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy#⏰ Nhắc trước khi làm với Kafka (PQ-3003)|mục nhắc của rollout]].

## 5. Test phải có

`pps-deploy` không có unit test Java. Thử script trên broker ở laptop, thêm vào `tests/scripts-smoke.sh` phần không cần broker.

| Trường hợp biên | Phải thấy |
|---|---|
| Chạy script cấp quyền hai lần | Kết quả như chạy một lần |
| Thiếu mật khẩu của một tài khoản | Dừng trước khi đổi gì, không in mật khẩu |
| Tài khoản đã có sẵn | Không lỗi, không tạo trùng |
| Broker không trả lời giữa chừng | Báo lỗi rõ, chạy lại được từ đầu |
| Ghi vào topic của service khác, đọc bằng group của service khác | Bị từ chối |
| Tên gần giống tiền tố: `pp-booking` với group `pp-booking-x`, `pms` với topic `pmsx.test` | Đúng như bảng quyền, không mở rộng ngoài ý muốn |
| Topic chưa có quyền nào, ở nấc 1 và nấc 2 | Nấc 1 vẫn mở, nấc 2 bị từ chối |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]]
