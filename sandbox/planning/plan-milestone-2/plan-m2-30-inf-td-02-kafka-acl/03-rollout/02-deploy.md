---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🚢 Rollout chung - Năm khối nợ trong một đợt

> [!abstract] TL;DR
> Bảy repo, một tên nhánh, mỗi repo một PR, merge trong một buổi. Riêng phân quyền Kafka là PR thứ 8, merge sau khi chuẩn bị xong broker. Xong một bước thì dừng, chờ Luong Chi Bach đồng ý rồi mới sang bước sau.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/01-config-and-secrets|Cấu hình và secret]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main|Kiểm trên main]]

## ⏰ Nhắc trước khi làm với Kafka (PQ-3003)

> [!success] PQ-3003 đã xác nhận lần cuối ngày 31/12
> Luong Chi Bach chốt theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/05-communicate/02-form|form CP đã điền]]. Vẫn báo Lam trước 30 phút và chờ trả lời trước mỗi lần khởi động lại Kafka.

- [ ] **Giờ làm:** form ghi CP trực 18:00 đến 23:00 ngày 02/01. Ngày 30/12 Luong Chi Bach cho biết khung này chỉ ghi cho có, Lam Dao Duc hỗ trợ được bất cứ lúc nào. Vì vậy PP làm được ngay khi code xong. Vẫn báo Lam Dao Duc trước mỗi lần khởi động lại Kafka ít nhất 30 phút và chờ Lam trả lời.
- [ ] **Code của S4 phải xong trước S6.** Hạn của cả đợt vẫn là 02/01. Script đã viết ngày 30/12, ở nhánh `feature/bach/s6-kafka-acl`.
- [ ] **Ở S6, đóng tài khoản CP xong thì nhắn Lam Dao Duc** kiểm các luồng của CP. CP không phải khởi động lại service nào, trừ khi log có dòng bị từ chối.
- [x] **So lại bảng quyền với code CP mới nhất.** Ngày 31/12 so với `4e9ab7d`: vẫn khớp. Lam Dao Duc xác nhận trên code `47d436d` và PR #74, #111. Ngày 30/12 đã so lại với `20bb556`: vẫn khớp.
- [ ] **CP sửa contract** cho đúng tên group `cp-order-booking-outcomes`: file `cp-provided/02-booking-outcomes.md` dòng 11 thiếu chữ "s" trên `main`. Ngày 30/12 Luong Chi Bach bảo Claude sửa hộ; đã sửa ở máy, **chưa tạo PR**. Đây là file của CP, nên Lam Dao Duc phải duyệt PR trước **18:00 ngày 01/01**, hạn của bản contract cho Milestone 2. Việc này không chặn S6, vì script cấp quyền theo tên trong code.
- [x] ~~PR phân quyền cần Lam Dao Duc review~~ Bỏ ngày 31/12: Luong Chi Bach tự merge. Xem [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/06-next-steps|Đang ở đâu, làm gì tiếp]].

## 📄 Contract có phải sửa không?

**Phần của PP không phải sửa gì.** Chỉ có một tên group sai trong file của CP, xem mục nhắc ở trên. Claude đã so thiết kế với contract trên `main` (`dd55d06`) ngày 30/12:

| Vụ | Contract đã ghi | PP phải sửa? |
|---|---|---|
| Tài khoản và quyền Kafka | Mỗi service một tài khoản, chỉ dùng topic của mình (`00-conventions.md` §3) | Không |
| Giới hạn tốc độ ghi | PP tổng 5 MiB/giây, CP tổng 1 MiB/giây (`03-quality-attributes.md` §4). Cách chia trong Design cộng lại đúng hai số này | Không |
| Gợi ý sự kiện (S6-11) | Đủ topic, topic tin lỗi và mẫu tin (`02-kafka-topics.md`, `pp-provided/03-event-suggestions.md`) | Không |

Tên tài khoản, bảng quyền và cách PP chia 5 MiB là chuyện nội bộ, nên PP ghi ở D06 và DevOps registry.

**Nhớ cập nhật repo contract `8knights-squad-room-scanner-api-contract` nếu cần.** Claude so lại ở hai lúc: khi viết xong script (S4) và khi đóng nợ (S9).

- [ ] Có đổi tên topic, bên đọc, bên ghi hay bên tạo topic không? Có thì sửa `02-kafka-topics.md`
- [ ] Có đổi tổng giới hạn ghi 5 MiB hoặc 1 MiB không? Có thì sửa `03-quality-attributes.md` §4
- [ ] Có đổi cách đăng nhập hay luật phân quyền không? Có thì sửa `00-conventions.md` §3
- [ ] Tạo PR cho tên group `cp-order-booking-outcomes`, Lam Dao Duc duyệt
- [ ] Có sửa thì thêm một dòng vào lịch sử phiên bản trong `README.md`, và CP phải đồng ý. Không có gì đổi thì ghi "không đổi" vào bằng chứng của S9

## 1. Gộp thế nào

Bảy repo dùng chung tên nhánh `feature/bach/s6-debt-batch`: `pps-deploy`, Booking, Catalogue, Search, Event Notification, Rating, client. GitHub không gộp nhiều repo vào một PR, nên có 7 PR, mỗi repo merge đúng một lần. Phần phân quyền Kafka là **PR thứ 8**, tách riêng ở `pps-deploy` (nhánh `feature/bach/s6-kafka-acl`), vì cần Lam Dao Duc duyệt và chỉ merge được sau S6. Bảy PR kia merge được trước, không phải chờ Kafka. Review vẫn ghi nhãn theo từng khối nợ.

| Khối nợ | Repo có code | Plan |
|---|---|---|
| I03-TD | Catalogue, Search, client, `pps-deploy` (biến xóa ảnh) | [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/00-index\|PLAN-M2-42]] |
| I04-TD | Không có | [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/00-index\|PLAN-M2-43]] |
| I05-TD | Booking | [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/00-index\|PLAN-M2-44]] |
| I06-TD | Event Notification (sửa mẫu tin lỗi), Rating (lỗi dữ liệu không chặn các tin sau), `pps-deploy` (script chạy lại) | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/00-index\|PLAN-M2-45]] |
| INF-TD-02 | `pps-deploy` | Plan này |

## 2. Các bước

Bước S1 đến S4: xong mỗi task code thì một agent riêng kiểm, sửa và review. Chưa push cho tới S5. Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]].

| Bước | Việc | Ai | Xong khi |
|---|---|---|---|
| **S0** | Chốt các câu đang mở. Viết rõ D19, D20, SM-05, dòng T11 của SM-13, ngoại lệ tạo topic của CP và `pms` ở D06, và DevOps registry. Không đổi contract và ERD. Thử I04-TD vì không cần chờ ai | Luong Chi Bach chốt và thử I04, Claude sửa tài liệu | Design khớp với cách làm |
| **S1** | Code Catalogue và Search, không đổi database | Claude | Test xanh |
| **S2** | Code Booking và phần lưu trữ phòng ở hai service | Claude | Test đặt phòng cùng lúc lưu trữ xanh |
| **S3** | Code Event Notification, client | Claude | Test xanh |
| **S4** | Code `pps-deploy`: tài khoản, quyền, script kiểm; truyền `PPS_EVENT_SUGGESTIONS_ENABLED` vào Event, mặc định tắt ([[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/01-design\|S6-11]]); script chạy lại yêu thích bị dừng ([[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design\|TD-I06-08]]) | Claude | Thử được trên broker ở laptop; script khớp danh sách quyền; đã so với contract |
| **S5** | Build và test sạch trên bản clone mới, Luong Chi Bach đồng ý thì push, mở 7 PR, review. PR thứ 8 mở riêng khi test Kafka xanh | Claude kiểm và push; Tran Dinh Hai hoặc Tran Nhat Minh duyệt | Đủ 7 PR được duyệt, CI xanh. PR thứ 8 được Lam Dao Duc và một reviewer của PP duyệt trước khi merge |
| **S6** | Chuẩn bị broker, nấc 1 | Claude chạy qua SSH; Luong Chi Bach đồng ý trước khi khởi động lại Kafka và báo Lam | CP, PMS và PP vẫn gửi nhận bình thường; đạt chặng A, B của [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main\|Kiểm trên main]] |
| **S7** | Merge 7 PR theo mục 4; merge PR phân quyền sau S6, rồi deploy lại 7 service có dùng Kafka | Luong Chi Bach merge, Claude kiểm | Mọi service chạy bằng tài khoản riêng; đạt chặng C |
| **S8** | Khóa quyền, nấc 2 | Claude chạy qua SSH; Luong Chi Bach đồng ý trước khi khởi động lại Kafka và báo Lam | Đạt chặng D trước khi khóa, chặng E sau khi khóa |
| **S9** | Ghi bằng chứng, so lại contract và cập nhật nếu cần, đóng nợ | Luong Chi Bach kiểm, Claude cập nhật | Sổ nợ, tracker, issue #312 đến #315 và #322 đã đổi |

## 3. S6 - Chuẩn bị broker

Lý do của thứ tự này: [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/01-design|Design]] §4. Dòng có ⏸ phải chờ Luong Chi Bach đồng ý ngay lúc đó.

- [x] Đi hết mục [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy#⏰ Nhắc trước khi làm với Kafka (PQ-3003)|Nhắc trước khi làm với Kafka]], báo Lam trước ít nhất 30 phút
- [x] Làm đủ (trừ mật khẩu `pms`, không chặn) [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/01-config-and-secrets|Cấu hình và secret]]
- [x] Ghi lại topic, group và tin dồn đang có trên broker, so với danh sách quyền
- [x] ⏸ Tráo file, bật nấc 1, khởi động lại Kafka bằng `docker compose up -d --wait kafka`. Không dùng `docker compose restart`: lệnh đó không đọc lại `.env`
- [x] Chạy `open` cho 8 tài khoản cũ ngay sau đó, rồi tìm dòng bị từ chối trong log
- [x] Tạo 8 tài khoản mới (chỉ nêu tên tài khoản mới, không ghi lại mật khẩu của CP và `pms`), `grant`, `check`
- [ ] `watch on` tối đa một giờ; nhờ Lam đi qua các luồng của CP; chạy `audit "<giờ UTC lúc watch on>"`, lưu kết quả, `watch off`
- [ ] ⏸ `close` từng tài khoản CP rồi `pms`, sau mỗi tài khoản xem log và tin dồn. Lỗi thì `open` lại
- [ ] Lam xác nhận CP vẫn gửi nhận được; xem log PMS ở Máy 5

## 4. S7 - Thứ tự merge

| # | Repo | Vì sao ở vị trí này | Chờ gì mới sang repo sau |
|---|---|---|---|
| 1 | `pps-deploy` | Có script chạy lại tin lỗi và công tắc xóa ảnh (mặc định tắt). Công tắc gợi ý sự kiện nằm ở PR phân quyền. Merge repo này không tự deploy service nào | CI xanh |
| 2 | Booking | Phải biết đóng phòng trước khi Catalogue hỏi | Ổn ở Máy 1 và Máy 2 |
| 3 | Catalogue | Bắt đầu dùng cách lưu trữ mới | Lưu trữ được một phòng thử |
| 4 | Search | Không phụ thuộc hai bản trên | Tìm phòng được |
| 5 | Event Notification | Công tắc gợi ý vẫn tắt | Không có lỗi trong log |
| 6 | Rating | Không phụ thuộc bản khác | Không có lỗi trong log |
| 7 | Client | Nút mới cần API mới của Catalogue | Mở được các màn |

- [ ] Sau **mỗi** lần deploy: xem log có lỗi đăng nhập hay lỗi quyền Kafka không, và tin dồn của service đó có giảm về 0 không.

### PR phân quyền (PR thứ 8)

- [ ] Trong buổi merge không push thêm vào PR này: test Kafka chiếm máy CI, làm các lần deploy phải chờ
- [x] Tài khoản, quyền đã có trên Kafka; `ENV_M1`, `ENV_M2` đã có mật khẩu mới (31/12). Không phải chờ đóng quyền CP. Merge khi chưa có thì mọi lần deploy lên Máy 1, Máy 2 sẽ dừng với lỗi thiếu biến
- [ ] Merge, rồi deploy lại **từng** service với tag đang chạy: Account, Catalogue, Search, Booking, Rating, Event Notification, PMS Integration. Account và PMS Integration không có code mới trong đợt này, tag đang chạy là `sha-7985948` và `sha-7718741`. Xem log và tin dồn của service này xong mới sang service sau
- [ ] Sai mật khẩu thì deploy lại tag cũ **không** cứu được, vì compose mới vẫn còn. Phải revert PR rồi deploy lại

## 5. S8 - Khóa quyền

- [ ] Báo Lam trước ít nhất 30 phút và chờ Lam trả lời. Xong bước này mới đóng `pp`
- [ ] Xem cả 10 container của PP có dùng Kafka (Account, Booking, Search chạy ở hai máy): không còn cái nào khai tài khoản `pp`. Phải xem tay, vì service chỉ ghi như Account có thể im lặng rất lâu và không hiện trong log
- [ ] `watch on`, ghi lại giờ UTC, chờ hơn 15 phút, rồi `audit "<giờ đó>"`: không còn dòng nào của `pp`
- [ ] Sửa sẵn `.env` thành `KAFKA_ALLOW_UNLISTED=false`
- [ ] ⏸ `close pp` rồi chạy ngay `docker compose up -d --wait kafka`, không để khoảng trống giữa hai việc. Sau đó xem `/tmp/server.properties` trong container đã ghi `allow.everyone.if.no.acl.found=false`
- [ ] Chạy `scripts/check-kafka-access.sh` và hết [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main|Kiểm trên main]]
- [ ] ⏸ Đạt hết thì xóa tài khoản `pp` và secret `PP_KAFKA_PP_PASSWORD`

## 6. Lịch

> [!note] Hạn 02/01 23:59 (PQ-3002, chốt 30/12)
> I03-TD, I05-TD, I06-TD và INF-TD-02 cùng hạn 02/01, vì merge trong một buổi. Các nợ này phải xong trước đợt test T03 đến T06 ngày 06/01.

Lam đã xác nhận bảng quyền của CP ngày 30/12 (PQ-3003, xác nhận lần cuối 31/12). Nếu chưa làm được S6 thì vẫn merge 7 PR nghiệp vụ; PR phân quyền để lại, và các service tiếp tục dùng `pp`.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/02-permission-list/01-permission-list|Danh sách quyền Kafka và giải thích]]
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD Sprint 6]]
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]]
