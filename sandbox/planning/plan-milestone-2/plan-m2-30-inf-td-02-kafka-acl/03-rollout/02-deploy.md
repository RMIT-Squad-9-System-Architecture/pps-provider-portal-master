---
id: PLAN-M2-30
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🚢 Rollout chung - Năm khối nợ trong một đợt

> [!abstract] TL;DR
> Một tên nhánh, mỗi repo một PR, merge trong một buổi. Riêng broker Kafka chạy tay, trước và sau buổi merge. Xong một bước thì dừng, chờ Luong Chi Bach đồng ý rồi mới sang bước sau.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/01-config-and-secrets|Cấu hình và secret]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main|Kiểm trên main]]

## ⏰ Nhắc trước khi làm với Kafka (PQ-3003)

> [!warning] PQ-3003 mới tạm chốt ngày 30/12
> Luong Chi Bach tạm chốt theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/05-communicate/02-form|form CP đã điền]]. **Trước khi bắt đầu S6, Claude nhắc lại mục này và Luong Chi Bach xác nhận lần cuối.**

- [ ] **Giờ làm:** form ghi CP trực 18:00 đến 23:00 ngày 02/01. Ngày 30/12 Luong Chi Bach cho biết khung này chỉ ghi cho có, Lam Dao Duc hỗ trợ được bất cứ lúc nào. Vì vậy PP làm được ngay khi code xong. Vẫn báo Lam Dao Duc trước mỗi lần khởi động lại Kafka ít nhất 30 phút và chờ Lam trả lời.
- [ ] **Code của S4 phải xong trước S6.** Hạn của cả đợt vẫn là 02/01. Ngày 30/12 chưa viết script tạo tài khoản và cấp quyền.
- [ ] **Ở S6, cấp quyền xong thì nhắn Lam Dao Duc** khởi động lại các service CP có đọc Kafka, rồi mới kiểm.
- [ ] **So lại bảng quyền với code CP mới nhất.** Lam Dao Duc xác nhận trên code `47d436d` và PR #74, #111. Code CP đổi sau đó thì phải hỏi lại.
- [ ] **CP sửa contract** cho đúng tên group `cp-order-booking-outcomes`: file `cp-provided/02-booking-outcomes.md` dòng 11 thiếu chữ "s" trên `main`. Ngày 30/12 Luong Chi Bach bảo Claude sửa hộ; đã sửa ở máy, **chưa tạo PR**. Đây là file của CP, nên Lam Dao Duc phải duyệt PR trước **18:00 ngày 01/01**, hạn của bản contract cho Milestone 2. Việc này không chặn S6, vì script cấp quyền theo tên trong code.
- [ ] **PR phân quyền cần Lam Dao Duc review**, ngoài người duyệt của PP.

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

Bảy repo dùng chung tên nhánh `feature/bach/s6-debt-batch`: `pps-deploy`, Booking, Catalogue, Search, Event Notification, Rating, client. GitHub không gộp nhiều repo vào một PR, nên có 7 PR, mỗi repo merge đúng một lần. Review vẫn ghi nhãn theo từng khối nợ.

| Khối nợ | Repo có code | Plan |
|---|---|---|
| I03-TD | Catalogue, Search, client | [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/00-index\|PLAN-M2-42]] |
| I04-TD | Không có | [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/00-index\|PLAN-M2-43]] |
| I05-TD | Booking | [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/00-index\|PLAN-M2-44]] |
| I06-TD | Event Notification (sửa mẫu tin lỗi), `pps-deploy` (script chạy lại) | [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/00-index\|PLAN-M2-45]] |
| INF-TD-02 | `pps-deploy` | Plan này |

## 2. Các bước

Bước S1 đến S4: xong mỗi task code thì một agent riêng kiểm, sửa và review. Chưa push cho tới S5. Chi tiết: [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]].

| Bước | Việc | Ai | Xong khi |
|---|---|---|---|
| **S0** | Chốt các câu đang mở. Viết rõ D19, D20, SM-05, dòng T11 của SM-13, ngoại lệ tạo topic của `pms` ở D06, và DevOps registry. Không đổi contract và ERD. Thử I04-TD vì không cần chờ ai | Luong Chi Bach chốt và thử I04, Claude sửa tài liệu | Design khớp với cách làm |
| **S1** | Code Catalogue và Search, không đổi database | Claude | Test xanh |
| **S2** | Code Booking và phần lưu trữ phòng ở hai service | Claude | Test đặt phòng cùng lúc lưu trữ xanh |
| **S3** | Code Event Notification, client | Claude | Test xanh |
| **S4** | Code `pps-deploy`: tài khoản, quyền, script kiểm; truyền `PPS_EVENT_SUGGESTIONS_ENABLED` vào Event, mặc định tắt ([[sandbox/planning/plan-milestone-2/plan-m2-46-s6-11-event-suggestions/01-design\|S6-11]]); script chạy lại yêu thích bị dừng ([[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design\|TD-I06-08]]) | Claude | Thử được trên broker ở laptop; script khớp danh sách quyền; đã so với contract |
| **S5** | Build và test sạch trên bản clone mới, Luong Chi Bach đồng ý thì push, mở 7 PR, review | Claude kiểm và push; Tran Dinh Hai hoặc Tran Nhat Minh duyệt | Đủ 7 PR được duyệt, CI xanh |
| **S6** | Chuẩn bị broker, nấc 1 | Claude chạy qua SSH; Luong Chi Bach đồng ý trước khi khởi động lại Kafka và báo Lam | CP, PMS và PP vẫn gửi nhận bình thường; đạt chặng A, B của [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main\|Kiểm trên main]] |
| **S7** | Merge một buổi theo mục 4 | Luong Chi Bach merge, Claude kiểm | Mọi service chạy bằng tài khoản riêng; đạt chặng C |
| **S8** | Khóa quyền, nấc 2 | Claude chạy qua SSH; Luong Chi Bach đồng ý trước khi khởi động lại Kafka và báo Lam | Đạt chặng D trước khi khóa, chặng E sau khi khóa |
| **S9** | Ghi bằng chứng, so lại contract và cập nhật nếu cần, đóng nợ | Luong Chi Bach kiểm, Claude cập nhật | Sổ nợ, tracker, issue #312 đến #315 và #322 đã đổi |

## 3. S6 - Chuẩn bị broker

- [ ] Đi hết mục [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy#⏰ Nhắc trước khi làm với Kafka (PQ-3003)|Nhắc trước khi làm với Kafka]], báo Lam trước ít nhất 30 phút
- [ ] Làm đủ [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/01-config-and-secrets|Cấu hình và secret]]
- [ ] Ghi lại danh sách topic và group đang có trên broker, so với bảng quyền
- [ ] Bật nấc 1, khởi động lại Kafka, chờ `healthy`
- [ ] Tạo 8 tài khoản mới
- [ ] Cấp quyền theo thứ tự: CP, `pms`, `pp` cũ, rồi mới tới tài khoản mới
- [ ] Nhắn Lam khởi động lại các service CP có đọc Kafka, rồi nhờ Lam xác nhận CP vẫn gửi nhận được; xem log PMS ở Máy 5
- [ ] Thử đăng nhập từng tài khoản mới bằng script

## 4. S7 - Thứ tự merge

| # | Repo | Vì sao ở vị trí này | Chờ gì mới sang repo sau |
|---|---|---|---|
| 1 | `pps-deploy` | Service deploy sau đó nhận luôn tài khoản mới. Merge repo này không tự deploy service nào | CI xanh |
| 2 | Booking | Phải biết đóng phòng trước khi Catalogue hỏi | Ổn ở Máy 1 và Máy 2 |
| 3 | Catalogue | Bắt đầu dùng cách lưu trữ mới | Lưu trữ được một phòng thử |
| 4 | Search | Không phụ thuộc hai bản trên | Tìm phòng được |
| 5 | Event Notification | Công tắc gợi ý vẫn tắt | Không có lỗi trong log |
| 6 | Rating | Không phụ thuộc bản khác | Không có lỗi trong log |
| 7 | Client | Nút mới cần API mới của Catalogue | Mở được các màn |

- [ ] Sau repo thứ 7: chạy lại deploy cho Account và PMS Integration với tag đang chạy (`sha-7985948`, `sha-7718741`). Hai service này không có code mới nhưng cần nhận tài khoản mới.
- [ ] Sau **mỗi** lần deploy: xem log có lỗi đăng nhập hay lỗi quyền Kafka không, và tin dồn của service đó có giảm về 0 không.

## 5. S8 - Khóa quyền

- [ ] Xem trên broker: không còn kết nối nào dùng `pp`
- [ ] Gỡ quyền của `pp`, chờ 15 phút, không có lỗi
- [ ] Báo Lam trước ít nhất 30 phút, chờ Lam trả lời. Bật nấc 2, khởi động lại Kafka
- [ ] Chạy hết [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/03-verify-on-main|Kiểm trên main]]
- [ ] Đạt hết thì xóa tài khoản `pp` và secret `PP_KAFKA_PP_PASSWORD`

## 6. Lịch

> [!note] Hạn 02/01 23:59 (PQ-3002, chốt 30/12)
> I03-TD, I05-TD, I06-TD và INF-TD-02 cùng hạn 02/01, vì merge trong một buổi. Các nợ này phải xong trước đợt test T03 đến T06 ngày 06/01.

Lam đã xác nhận bảng quyền của CP ngày 30/12 (PQ-3003, tạm chốt). Nếu không kịp làm S6 trong khung giờ của CP thì vẫn merge được phần code nghiệp vụ, `pps-deploy` để lại, và các service tiếp tục dùng `pp`.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-30-inf-td-02-kafka-acl/02-permission-list/01-permission-list|Danh sách quyền Kafka và giải thích]]
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD Sprint 6]]
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]]
