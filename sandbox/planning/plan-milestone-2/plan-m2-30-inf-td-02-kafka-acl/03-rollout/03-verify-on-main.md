---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🔎 INF-TD-02 - Kiểm trên main

> [!abstract] TL;DR
> Kiểm hai chiều: việc được phép thì vẫn chạy, việc không được phép thì bị từ chối. Claude kiểm trên laptop trước, rồi kiểm trên server theo năm chặng. Lam Dao Duc xác nhận phần CP.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Deploy cả đợt]]

Có hai vòng kiểm. Vòng 1 không đạt thì không push, không đụng vào server.

## 1. Vòng 1 - Trên laptop (Claude tự làm, trước khi push)

Claude dựng một Kafka tạm trong Docker, cùng image và cấu hình với Máy 4, tạo đủ các tài khoản với mật khẩu thử. Không kết nối tới server nào.

- [ ] **Danh sách khớp:** so từng dòng quyền trong script với [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/02-permission-list/01-permission-list|Danh sách quyền]], `topics.txt`, code PP và code CP mới nhất
- [ ] **Được phép:** mỗi tài khoản của PP, CP và `pms` đọc và ghi được đúng các topic của mình
- [ ] **Bị chặn:** mỗi tài khoản bị từ chối ở topic và group của service khác. Tài khoản PP không tạo được topic
- [ ] **Hai nấc:** ở nấc 1, `pp` cũ và CP vẫn chạy; ở nấc 2, thứ không có trong danh sách bị từ chối
- [ ] **Quay lại:** từ nấc 2 về nấc 1, rồi về cấu hình cũ, Kafka vẫn chạy và không mất tin
- [ ] **Trường hợp biên:** đủ bảng test ở [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design]] §5
- [ ] **Mật khẩu:** log và kết quả script không in mật khẩu nào
- [ ] **Agent riêng** kiểm lại và review; `scripts-smoke.sh`, shellcheck và CI xanh

Vòng 1 **không** chứng minh được: mật khẩu thật đã khớp giữa các máy, địa chỉ của Máy 5 mà Kafka thấy, và code CP, PMS thật chạy được. Các điểm này chỉ kiểm được ở vòng 2.

## 2. Vòng 2 - Trên server

Claude chạy lệnh qua SSH theo AGENTS §3f.11 và ghi kết quả vào mục 5. **Claude hỏi lại Luong Chi Bach ngay trước mỗi lần khởi động lại Kafka.** Mỗi chặng đạt hết mới sang chặng sau.

### Chặng A - Trước khi đổi gì (chỉ xem)

| # | Kiểm | Đạt khi |
|---|---|---|
| A1 | Ghi lại tài khoản, topic, group, tin dồn, quota và số lỗi trong log của PP, CP, PMS | Có bản "trước" để so |
| A2 | Lưu bản `compose.yaml`, `.env` và `kafka/` đang dùng ở Máy 4 | Có file để quay lại |
| A3 | So topic và group đang có trên Kafka với danh sách quyền | Không có tên nào lạ. Có thì hỏi trước khi làm tiếp |
| A4 | So mật khẩu mới giữa env pool, Máy 4 và env của Máy 1, 2 bằng mã băm, không in giá trị | Khớp hết |

### Chặng B - Sau nấc 1 (S6)

B1 đến B5 chạy trước khi đóng tài khoản nào. B6 đến B8 chạy lúc đóng.

| # | Kiểm | Đạt khi |
|---|---|---|
| B1 | Kafka chạy lại | `healthy`; topic và group còn đủ như A1 |
| B2 | Đăng nhập thử 8 tài khoản mới bằng `check-kafka-access.sh` và `check-kafka.sh` | Vào được hết. Dòng `pms` bị từ chối từ Máy 1 sẽ báo FAIL cho tới khi đóng `pms`, đó là đúng |
| B3 | Đọc lại quyền và quota từ Kafka | Khớp từng dòng với danh sách; PP cộng lại 5 MiB, CP cộng lại 1 MiB |
| B4 | Xem log từ chối quyền của Kafka | Không có dòng nào của service đang chạy |
| B5 | Xem tin dồn của PP, CP, PMS | Không tăng so với A1 |
| B6 | `audit` sau khi các luồng CP và PMS đã chạy qua | Không còn dòng `NOT LISTED` của CP và `pms`; địa chỉ của `pms` đúng Máy 5 |
| B7 | Sau mỗi lần `close`: log từ chối và tin dồn của tài khoản đó | Không có dòng từ chối, tin dồn không tăng |
| B8 | Lam Dao Duc kiểm các luồng của CP | Lam xác nhận bình thường |

### Chặng C - Sau mỗi service đổi tài khoản (S7)

| # | Kiểm | Đạt khi |
|---|---|---|
| C1 | Xem service đang đăng nhập bằng tài khoản nào | Đúng tài khoản riêng, không còn `pp` |
| C2 | Xem log service và log từ chối của Kafka | Không có lỗi đăng nhập, lỗi quyền |
| C3 | Xem tin dồn của các group service đó dùng | Về 0 |

### Chặng D - Ngay trước nấc 2

Sau `grant`, mọi topic và group đã đóng với tài khoản không có quyền, vì `pp-monitor` có quyền xem trên tất cả. Nấc 2 chỉ khóa thêm hai thứ: quyền trên cả cụm Kafka (như tạo topic) và `transactional.id` chưa có trong danh sách. Vì vậy biết trước được ai sẽ bị chặn. D3 phải xong **trước** khi đóng `pp`.

| # | Kiểm | Đạt khi |
|---|---|---|
| D1 | Liệt kê topic, group và `transactional.id` đang dùng mà không có trong `access.txt` | Danh sách rỗng, hoặc từng tên đều đã xác nhận không ai dùng |
| D2 | Xem lại C1 ở cả 10 container; `audit "<giờ UTC lúc watch on>"` trong 15 phút trước khi đóng `pp` | Không có dòng nào của `pp` |
| D3 | Lam Dao Duc trả lời là sẵn sàng | Có trả lời, không chỉ là đã nhắn |

### Chặng E - Sau nấc 2 (S8)

Chạy lại B1, B3, B4, B5, C1, C2, C3, rồi thêm:

| # | Kiểm | Đạt khi |
|---|---|---|
| E1 | Mỗi tài khoản `pp-*` của service thử ghi vào `pp.healthcheck` (chỉ `pp-monitor` được ghi) | Bị từ chối |
| E2 | Tài khoản PP thử đọc topic `cp.*`; `pms` thử đọc topic `pp.*` | Bị từ chối |
| E3 | Mỗi tài khoản `pp-*` thử xem group của service khác | Bị từ chối |
| E4 | Mỗi tài khoản `pp-*` thử tạo topic | Bị từ chối |
| E5 | Dùng `pms` từ một máy khác Máy 5 | Bị từ chối |
| E6 | Đổi tên một phòng thử trên web, xem Search, rồi đổi lại tên cũ | Search thấy tên mới |
| E7 | CP tìm phòng, lấy giá, đặt, hủy; mở màn Ratings của PP | Chạy trọn vòng |
| E8 | Lam Dao Duc xem các luồng riêng của CP | Lam xác nhận bình thường |
| E9 | Xem lại log và tin dồn sau 30 phút, và sáng hôm sau | Không có lỗi quyền mới |

> [!warning] Hai điều không được làm khi thử
> - Không **đọc tin** bằng group của service đang chạy: làm vậy lấy mất tin thật. E3 chỉ xem thông tin group.
> - Không thử ghi vào topic nghiệp vụ. Nếu quyền cấu hình sai, tin thử sẽ lọt vào service thật. Cũng không thử trên `.dlt`, vì script chạy lại tin lỗi sẽ đọc nó. Chỉ thử trên `pp.healthcheck`.

## 3. Khi nào dừng và quay lại?

Gặp một trong các điều sau thì quay lại theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/04-rollback|Rollback]] trước, tìm nguyên nhân sau:

- Kafka không `healthy` sau 3 phút.
- CP hoặc PMS báo mất kết nối, hoặc tin dồn của họ tăng liên tục trong 5 phút.
- Một service bị từ chối quyền mà cấp thêm đúng quyền đó vẫn không hết.

Chỉ thiếu một quyền thì cấp thêm quyền đó, không cần khởi động lại Kafka.

## 4. Ai cần làm gì khi kiểm?

| Người | Việc |
|---|---|
| Claude | Chạy và ghi kết quả mọi mục, trừ các mục bên dưới |
| Luong Chi Bach | Đồng ý trước mỗi lần khởi động lại Kafka và mỗi lần đóng tài khoản; nhắn Lam; đăng nhập web PP bằng một tài khoản provider thử cho E6, E7 |
| Lam Dao Duc | B8, D3, E8, và phần CP của E7 |

Kiểm riêng từng khối nợ: [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main|I03-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/03-rollout/01-verify-on-main|I04-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/02-verify-on-main|I05-TD]] · [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/03-rollout/02-verify-on-main|I06-TD]].

## 5. Bằng chứng

| Ngày | Việc | Kết quả |
|---|---|---|
| 30/12 | A1, A3: xem Kafka ở Máy 4, không đổi gì | 8 tài khoản cũ; mọi group có trong danh sách quyền; topic cũng vậy, trừ `pp.healthcheck` và hai topic nội bộ. Chưa ghi số lỗi trong log của các service |
| 31/12 | Tạo 8 mật khẩu `pp-*` trên laptop, ghi vào env pool | Tám giá trị khác nhau, khác mật khẩu `pp`. Chưa đưa lên máy nào, chưa đổi GitHub secret |
| 31/12 | A1: đếm lỗi trong log service | 10 container của PP và 2 container PMS: 0 dòng ERROR. PMS ở Máy 5 chạy bản 17/12, chưa nối Kafka |
| 31/12 | A2: sao lưu cấu hình Kafka ở Máy 4, chép bản mới vào thư mục tạm | Bản sao giống hệt bản đang chạy; `docker compose config` của bản mới đạt. Kafka chưa khởi động lại |
| 31/12 | Đổi `ENV_M1`, `ENV_M2` | Chỉ thêm biến mới, giá trị cũ giữ nguyên. Mật khẩu `pp-account` đã tạo lại một lần vì lỡ hiện trong phiên làm việc, trước khi có hiệu lực |
| 31/12 | So lại code CP `4e9ab7d` với `20bb556` | Không đổi topic, group hay cấu hình Kafka |
| 31/12 01:53 | Khởi động lại Kafka lần 1 với `KAFKA_ALLOW_UNLISTED=true`, Lam và Luong Chi Bach đã đồng ý | Khỏe lại sau 19 giây. `open` 8 tài khoản cũ xong lúc 01:53:57. Mọi group nối lại như trước, 10 container PP không có lỗi, không dòng nào bị từ chối |
| 31/12 01:57 | Tạo 8 tài khoản mới, `grant`, `check`, `watch on` | 226 quyền, 14 giới hạn, không thừa không thiếu. Audit lần đầu: CP không có dòng ngoài danh sách; chỉ có `pp`, đúng dự kiến |
| 31/12 08:28 | `audit` từ 01:57 đến 08:23, rồi `watch off` | CP không có dòng nào ngoài danh sách; ngoài ra chỉ có `pp` (77 dòng) và các lần từ chối do bài thử tài khoản. Log bật hơn 6 tiếng thay vì tối đa 1 tiếng, vì phiên làm việc bị gián đoạn; chiếm 2,3 GB, đĩa còn trống 37 GB. Chưa có dòng nào của `cp-identity-service` và `pms` trong lần xem đầu, cần Lam thử luồng tài khoản |
| 31/12 08:35 | `check-kafka-access.sh` từ Máy 1 | 7 tài khoản service của PP đạt 35/35 câu: đăng nhập được, thấy topic của mình, bị từ chối ở chỗ khác. Chưa thử `pp-monitor` và `pms`. Group trên Kafka giống hệt trước khi khởi động lại |
| 31/12 08:39 đến 11:09 | Merge 8 PR theo thứ tự: pps-deploy#33, Booking#14, Catalogue#9, Search#10, Event#10, Rating#10, client#11, pps-deploy#35 | Booking `ada205a`, Catalogue `757d400`, Search `5033b93`, Event `77adfaf`, Rating `37a5caf` đều khỏe, log không có lỗi, group nối đủ. Bản cũ để quay về: Booking `a8f4039`, Catalogue `c0cb74f`, Search `1da11d6`, Event `2a61cb6`, Rating `0b871ed`, web `4489616` |
| 31/12 11:27 đến 11:45 | Web `b33ec66` lên Máy 3. Deploy lại 7 service có dùng Kafka, từng cái một, giữ nguyên tag | Cả 10 container dùng tài khoản riêng, khỏe, log không có ERROR; broker không từ chối lần nào, không có lần đăng nhập sai |
| 31/12 14:30 (07:30 UTC) | Sự cố: Kafka tự khởi động lại, không báo trước | Xảy ra đúng lúc Claude chạy 4 công cụ đọc tin song song trong container Kafka (giới hạn 1 GiB, Kafka dùng khoảng 800 MB), nên khả năng cao là hết bộ nhớ; chưa có log chứng minh. Quyền vẫn còn đủ. 10 container PP khỏe, 0 ERROR; các group của PP và CP đã nối lại. Từ nay mỗi lần chỉ chạy một công cụ trong container này |
| 31/12 14:32 đến 15:07 (07:32 đến 08:07 UTC) | `watch on`, Luong Chi Bach thử trên web CP, rồi `audit` | 238 kiểu dùng, đều có trong danh sách; 0 lần bị từ chối; không có dòng nào của `pp`. CP đã tìm phòng, lấy giá, gửi 1 lệnh đặt, hỏi quyền đánh giá. Chưa thấy đăng ký tài khoản, hủy đơn, thông báo của Premium, tạo đánh giá |
| 31/12 | Luong Chi Bach quyết định không thử thêm trên web CP | Chấp nhận các luồng chưa thấy trong log: đăng ký tài khoản, hủy đơn, gửi đánh giá. Nếu sau khi thu quyền có lỗi thì ghi defect và sửa; `access open <tài khoản>` trả lại quyền ngay |
| 31/12 16:03 đến 16:06 (09:03 đến 09:06 UTC) | Luong Chi Bach đồng ý; `close` lần lượt `cp-search-service`, `cp-review-service`, `cp-order-service`, `cp-premium-service`, `cp-notification-service`, `cp-identity-service`, `pms`. Không khởi động lại Kafka | Cả 7 lần OK, 0 lần bị từ chối. `check` đủ 226 quyền, 14 giới hạn; chỉ còn `pp` đang mở. Các group của CP, PMS, PP vẫn nối; 10 container PP khỏe, dùng tài khoản riêng, 0 ERROR |
| 31/12 16:32 (09:32 UTC) | D1, D2: `audit` từ lúc `watch on` 16:18 | 208 kiểu dùng, đều có trong danh sách, không có `pp`. 10 container PP đều dùng tài khoản riêng |
| 31/12 16:36 đến 16:40 (09:36 đến 09:40 UTC) | S8 ở Máy 4, Luong Chi Bach yêu cầu làm trước 17:00: `close pp`, đổi `KAFKA_ALLOW_UNLISTED=false`, tạo lại container Kafka. Claude chưa nhận được xác nhận nào về việc Lam đã trả lời (D3) | Khỏe lại sau 18 giây. `default result=DENIED`, không còn tài khoản nào mở, `check` đủ 226 quyền và 14 giới hạn. Các group của PP, CP, PMS đã nối lại; 0 lần bị từ chối, 0 lần đăng nhập hỏng |
| 31/12 16:45 đến 16:52 (09:45 đến 09:52 UTC) | E7: Luong Chi Bach thử web CP sau khi khóa | Tìm Bangkok ra phòng. Đặt phòng, trả bằng PayPal sandbox lúc 16:48, đơn lên Confirmed. Trên Kafka có đủ tin lấy giá, tạo đơn, trả lời, kết quả đơn, hỏi quyền đánh giá; 0 lần bị từ chối. Web không có nút hủy đơn và nút đánh giá nên chưa thử được hai luồng này. Luong Chi Bach báo đã đăng ký tài khoản, nhưng từ lúc khóa không có tin mới ở `cp.account.registered`, nên luồng này chưa có bằng chứng |
| 31/12 16:45 đến 17:16 (09:45 đến 10:16 UTC) | E8, E9: đọc log mỗi phút trong 30 phút | 33 lượt đều sạch: Kafka, 10 container PP, 2 container PMS không có ERROR, 0 lần bị từ chối. Luong Chi Bach báo Lam đang cho agent theo dõi CP và chưa thấy vấn đề |
| 31/12 17:15 đến 17:19 (10:15 đến 10:19 UTC) | E1 đến E5: `check-kafka-access.sh` từ Máy 1, riêng phần `pms` từ Máy 5 | Đạt 38/38 câu. 7 tài khoản PP đăng nhập được và thấy topic của mình; bị từ chối khi ghi `pp.healthcheck`, đọc topic CP, xem group của service khác, tạo topic. `pms` dùng được từ Máy 5, không đọc được topic `pp.*`, bị từ chối từ Máy 1. 30 dòng từ chối trên Kafka đều do bài thử này |
| 31/12 17:19 | So lại contract và topic với `access.txt` | Không đổi: mục SASL và ACL trong `00-conventions.md` đã đúng như đang chạy. Hai topic `cp.order.confirmed`, `cp.order.cancelled` không có trong danh sách vì CP đã bỏ (K101) |

Chưa có bằng chứng: E6 (đổi tên phòng rồi xem Search), hủy đơn, gửi đánh giá, đăng ký tài khoản CP sau khi khóa; `pp-monitor` chưa ai dùng nên chưa thử. Luong Chi Bach chấp nhận đóng nợ, có lỗi thì ghi defect. Nên xem lại log sáng 01/01 (E9).
