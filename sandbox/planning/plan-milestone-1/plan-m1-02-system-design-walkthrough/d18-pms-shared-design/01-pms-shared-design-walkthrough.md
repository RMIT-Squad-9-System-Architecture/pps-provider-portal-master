---
id: PLAN-M1-02
design: D18
tags: [planning, milestone-1, design-walkthrough, pms, integration, pps]
aliases: [D18 Walkthrough, PMS Shared Design Walkthrough]
status: Draft
created: 2026-11-28
---
# 🔗 D18 - PMS Shared Design - Walkthrough

> [!abstract] Tóm tắt
> D18 thiết kế **PMS dùng chung giữa Squad 9 và Squad 10** và phía Provider Portal nối vào PMS: PMS giữ gì, ai làm module nào, đi qua Kafka thế nào, phòng được publish ra sao, booking của khách squad đối tác đi qua những bước nào, tiền do ai thu, rating và gói PMS xử lý thế nào. Đầu vào là PM1 → PM13 của [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]], được **Team 18 (CP) đồng ý ngày 2026-11-25** kèm điều kiện trong PMS plan 0.1 (`pms-master` PR #3); **Squad 10 chưa review**. Ngày 2026-11-28 chốt thêm PQ-55 (CP đồng ý, Tran Dinh Hai chấp nhận 4 điều kiện) và D18-1 → D18-4 (Tran Dinh Hai). Đầu ra cho các squad là [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft|bản nháp phần Provider Portals của PMS contract]]. Lý do ở [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|Rationale tích hợp 04]]. D18 không sửa tài liệu của người khác; việc cần họ cập nhật ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/01-d18-pms-shared-design-handoff#5. Đề nghị cập nhật tài liệu của người khác|HO-M1-12 §5]]. Mọi con số thời gian là đề xuất, đo lại ở M2.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/00-index|D11 PMS Integration]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào và trạng thái quyết định]] |
| 2 | [[#2. PMS gồm gì, ai làm, chạy ở đâu]] |
| 3 | [[#3. Dữ liệu đi qua PMS]] |
| 4 | [[#4. Kafka, topic và thời gian chờ]] |
| 5 | [[#5. Publish phòng]] |
| 6 | [[#6. Booking của khách squad đối tác]] |
| 7 | [[#7. Khi chưa biết kết quả]] |
| 8 | [[#8. Tiền]] |
| 9 | [[#9. Rating đối tác]] |
| 10 | [[#10. Gói PMS: hết hạn và gia hạn]] |
| 11 | [[#11. Mock khi squad đối tác trễ]] |
| 12 | [[#12. Độ phủ requirement]] |
| 13 | [[#13. Tác động tới các design khác]] |
| 14 | [[#14. Chuẩn bị vấn đáp]] |
| 15 | [[#15. Câu hỏi mở]] |

## 1. Đầu vào và trạng thái quyết định

| Nguồn | Nội dung dùng cho D18 | Trạng thái |
|---|---|---|
| Forum D02 §1b ([[assignment-requirements/forum-qna/discussion-02/03-interpretation\|Interpretation]]) | Hai squad cùng xây PMS, cả 4 team góp và nối vào; PP publish phòng; được dùng mock khi squad đối tác trễ; mỗi squad giữ một bản PMS contract | ✅ Giảng viên trả lời |
| PQ-12, PQ-13 | PMS giữ bản sao phòng, chuyển booking về PP chủ phòng; booking của squad đối tác là `PARTNER_COLLECTED` | ✅ Chốt 2026-11-24 |
| PM1 → PM13 (PQ-31 → PQ-34, PQ-36, PQ-41) | Host, module, broker, topic, thời gian, dữ liệu, rating, gói, `cityCode`, tiền chiều ngược | ✅ PP chốt đề xuất 2026-11-25 · ✅ CP đồng ý 2026-11-25 kèm điều kiện · ⏳ Squad 10 |
| Điều kiện của Team 18 (PMS plan 0.1 §5, §7) | User Kafka của PMS chỉ có ACL trên `pms.*` và chỉ nhận từ Máy 5; module dự phòng trong mock; CP hoàn tiền booking đối tác | ✅ Team 17 đồng ý (2026-11-28) |
| PQ-55 | Booking qua PMS khi chưa biết kết quả | ✅ CP đồng ý 2026-11-28, Tran Dinh Hai chấp nhận 4 điều kiện · ⏳ Squad 10 |
| D18-1 → D18-4 | Hủy khi create đang chạy, rating theo provider, gia hạn trước, `PARTNER_COLLECTED` | ✅ Tran Dinh Hai 2026-11-28 |
| D18-5, D18-6 | Outcome khi hủy nhận `BOOKING_NOT_FOUND`, cảnh báo từ log cho khóa treo | ✅ Tran Dinh Hai 2026-11-29 (review của Bách ở PR #100) · ✅ Team 18 xác nhận D18-5 2026-11-30 (`trandat1305`, `pms-master` PR #6) |
| D18-7 → D18-12 | Nguồn dữ liệu đăng phòng (PQ-64), lưu báo giá đối tác, hủy sau khi trả phòng, tên mã lỗi, xóa thông tin khách ở PMS, bản ghi thanh toán | ✅ Tran Dinh Hai 2026-11-29 · ⏳ CP, Squad 10 |
| D18-13 | Mỗi lượt tạo booking kết thúc bằng đúng một `CREATE_RESOLVED` (K88 của CP) | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Squad 10 |
| D18-14 | Create quá `deadlineAt` mà chưa có dòng: lưu dòng khóa đã đóng rồi mới trả `BOOKING_NOT_FOUND` | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Luong Chi Bach, Minh review · ⏳ Squad 10 |
| D18-15 | `pms.booking.outcome` giữ tin ít nhất 7 ngày; Booking Relay lưu outcome đã gửi và gửi lại khi bên đặt yêu cầu | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Luong Chi Bach, Minh review · ⏳ Team 18, Squad 10 |
| D18-16 | Mỗi provider chỉ có một đơn mua gói đang chờ trả tiền; bấm mua lại thì mở lại đơn đó | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Luong Chi Bach, Minh review |
| D18-17 | `deadlineAt` trên chặng PMS → PP chủ phòng = `sentAt` + 30 s, dung sai lệch giờ 5 s (Team 18 đề xuất theo yêu cầu của Squad 10) | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Team 18 ghi dòng K mới · ⏳ Squad 10 |
| D18-18 | `BOOKING_NOT_FOUND` chỉ là kết quả cuối khi chủ phòng bảo đảm không create nào còn commit được: PP Squad 9 có (D18-14), với PP Squad 10 thì đối soát tiếp | ✅ Tran Dinh Hai 2026-11-30 (theo K90 của Team 18) · ⏳ Squad 10 |
| D18-19 | Gửi lại outcome bằng tay: tra theo `squadCode` và `orderId`; không thấy thì báo rõ một trong ba trường hợp, không câu nào là kết quả cuối hay làm bên đặt tự hoàn tiền. Bổ sung 2026-12-01: người nhờ phải có trong danh sách của squad (GitHub và Teams); issue chỉ ghi `squadCode`, chi tiết đơn đi qua chat riêng Teams | ✅ Tran Dinh Hai 2026-11-30, bổ sung 2026-12-01 · ⏳ Team 18, Squad 10 |
| D18-20 | `BOOKING_NOT_FOUND` là kết quả cuối khi có `error.details.keyClosed` = `true`; PP Squad 9 luôn gửi cờ này vì đã có dòng khóa đã đóng (D18-14). Ghi trong phần 3 của PMS contract ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11)). Cũng áp cho lệnh hủy tới trước create: Booking Relay chỉ báo `CANCELLED` (`bookingId` `null`) khi `BOOKING_NOT_FOUND` có cờ; không cờ, không trả lời hay `BOOKING_IN_PROGRESS` thì lệnh hủy vẫn chờ, đối soát tiếp, không hoàn tiền (Team 19 yêu cầu 2026-12-01). Create còn chưa có kết quả khi đó kết thúc bằng `FAILED` với `failureCode` `CANCELLED`, không phải `NOT_CREATED`; create đã `CREATED` thì giữ (Team 18 đề xuất, Team 19 ủng hộ, 2026-12-01). Cờ áp cho cả lời từ chối create (ví dụ `SUBSCRIPTION_INACTIVE` cho một lần gửi lại): lời từ chối một lần gửi lại của khóa đã chuyển đi chỉ là kết quả cuối khi có cờ, không có thì Booking Relay đối soát tiếp; PP Squad 9 luôn gửi vì lưu dòng `REJECTED` trước khi trả lời (Team 18, Team 19 yêu cầu; `pms-master` PR #11, commit `c8b51d9`). | ✅ Tran Dinh Hai 2026-12-01 · ⏳ Team 18, Squad 10 |
| D06 §7, D11, D14 (PR #92), ERD 05, SM-14 → SM-17 | Phía trong PP: PMS Integration Service, bảng, state machine | D06 trên `main`; D11, D14 vào `main` 2026-11-29 (PR #92); ERD và SM của D04 |

## 2. PMS gồm gì, ai làm, chạy ở đâu

PMS là **một modular monolith với một PostgreSQL**, chạy trên **Máy 5 do Squad 9 host** (PM1, PM2, DEP-U05). Mỗi team làm một module (PM3), để đúng câu "cả 4 team góp" của Forum D02:

| Module | Việc | Team làm |
|---|---|---|
| Listing Publication | Nhận publish, gỡ phòng; giữ bản sao phòng chia sẻ | PP Squad 10 |
| Listing Search | Trả lời tìm kiếm trên bản sao | CP Squad 9 (Team 18) |
| Booking Relay | Chuyển báo giá, booking, hủy tới PP chủ phòng; trả kết quả; đối soát (§7) | **PP Squad 9 (Team 17)** |
| Rating Sharing | Hỏi CP chủ provider về rating, giữ bản mới nhất, gửi tóm tắt cho PP chủ phòng | CP Squad 10 |

Ngoài module, mỗi CP làm connector (search, booking, rating), mỗi PP làm phần publish và nhận booking (PMS Integration Service, D11), mỗi squad làm mock của squad kia (§11).

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/03-pms-landscape-view.excalidraw]]

Mỗi portal chỉ nối broker của squad mình. PMS là client của cả hai broker và chở message qua lại (PM4). Vì vậy độ phức tạp nằm trong PMS, còn 4 team chỉ phải nối một broker.

### 2.1. Cấu trúc code `pms-service` (PQ-804, chốt 2026-12-27)

Tran Nhat Minh chốt phần cấu trúc code. Code ở [pms-service PR #4](https://github.com/RMIT-Squad-9-System-Architecture/pms-service/pull/4), chờ review.

| Package | Nội dung |
|---|---|
| `common` | Phần dùng chung, không phụ thuộc module nào |
| `listing`, `search`, `booking`, `rating` | Một module mỗi team, các lớp `consumer` → `service` → `domain` ← `repository` |
| `booking.payment` | Luật thanh toán của contract part 4 (Squad 4); Booking Relay chỉ gọi qua interface `PaymentRules` |

Một PostgreSQL, mỗi module một schema và một lịch sử Flyway riêng (`booking.payment` có lịch sử riêng trong schema `booking`). Module không import class của module khác: build đỏ nếu vi phạm. Lý do và lựa chọn đã loại: [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|Rationale tích hợp 04]].

## 3. Dữ liệu đi qua PMS

| Dữ liệu | PMS giữ gì | Từ đâu | Ghi chú |
|---|---|---|---|
| Phòng chia sẻ | Chỉ **thông tin tĩnh**: tên, loại, mô tả, thành phố, địa chỉ, ảnh public, tiện nghi, giá gốc USD, tổng số phòng, `listingVersion`, hạn gói (PM6, D18-3) | PP chủ phòng | Còn phòng hay không và giá cuối luôn hỏi PP chủ phòng lúc báo giá |
| Khách | Không giữ lâu dài. Booking chỉ chở `fullName`, `email`, `phone`, `countryCode`, số khách, ngày ở (PM7). Booking Relay giữ tạm khi còn có thể phải gửi lại create, có kết quả cuối thì xóa (D18-11) | CP squad đặt | Không bao giờ có mật khẩu, passport, ngày sinh, thẻ, tài khoản PayPal, giảm giá Premium |
| Booking | Bản ghi định tuyến: PMS booking reference, squad chủ phòng, squad đặt, trạng thái, số liệu thanh toán (D18-12), và các outcome đã gửi, không giữ chữ tự do (D18-15) | PMS | Booking còn mở thì ở bảng đang dùng, xong thì chuyển sang bảng lưu trữ, không xóa (PMS plan §3) |
| Rating | Tóm tắt và review mới nhất của provider có phòng chia sẻ (PM8) | CP chủ provider | PMS gửi tóm tắt cho PP chủ phòng theo provider (D18-2, §9) |

`cityCode` dùng chung mẫu `^[A-Z]{2}-[A-Z]{3}$` cho cả hai squad (`VN-SGN`, `KR-SEL`), luôn kèm `name`, `countryCode`, `timeZone` (PM12). Tên phòng và mô tả có thể là chữ Thái (UTF-8, PQ-51).

## 4. Kafka, topic và thời gian chờ

| Hạng mục | Quy tắc | Nguồn |
|---|---|---|
| Kết nối | PMS có user SASL/SCRAM riêng trên mỗi broker, qua TLS (`SASL_SSL` 9093, CA của PP với broker Squad 9); ACL chỉ trên `pms.*`; broker chỉ nhận user này từ địa chỉ Máy 5 | PM4, điều kiện Team 18, CP K78 |
| Tên topic | `pms.<domain>.<action>.request` / `.response`; message một chiều dùng một topic | PM4 |
| Envelope | Envelope của contract squad, thêm `squadCode` (`SQUAD-9`, `SQUAD-10`), `source` thêm `PMS`; `deadlineAt` cho create và cancel | PM4, PQ-55 |
| Tương quan | `correlationId` giữ nguyên qua hai chặng CP → PMS → PP (INT-U02) | PM4 |
| Thời gian | CP chờ 10 s mỗi lần, gửi tối đa 4 lần (2, 4, 8 s). PMS chờ PP chủ phòng **3 s**, gửi lại 1 lần sau 1 s, tổng 7 s, để kịp mốc 10 s của CP (INT-U03). PMS chỉ chuyển lần gửi còn trong 10 s kể từ `sentAt`; `deadlineAt` gửi cho chủ phòng = `sentAt` + 30 s | PM5, PQ-55, D18-17 |
| Hết lượt | Quote, listing: vào `<topic>.dlt`. Create, cancel chưa biết kết quả: sang đối soát (§7) | PM5, PQ-55 |
| Đồng hồ | Mọi máy dùng `pms.*` đồng bộ NTP; chủ phòng cho phép lệch giờ 5 s với `deadlineAt` | PQ-55, D18-17 |

Danh sách 12 topic giữa PP và PMS ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft#3. Topics|bản nháp contract §3]]. Phần CP (`pms.search.*`, `pms.booking.*`, `pms.rating.summaries`, `pms.rating.reviews`) do Team 18 và CP Squad 10 viết.

## 5. Publish phòng

**Dữ liệu đăng phòng lấy ở đâu (D18-7).** `pp.catalogue.listing-changed` chỉ chở `providerId`, `branchId`. PMS Integration vì vậy giữ ba bản sao: `provider_replica` (mọi provider, từ `pp.account.provider-changed`, không lưu thông tin nhận tiền), `branch_replica` (mọi branch, từ `pp.catalogue.branch-changed`) và `listing_replica` (phòng đã bật chia sẻ). Khi gói kích hoạt, đã có sẵn dữ liệu để đăng. Provider hoặc branch đổi thì gửi lại phòng đang chia sẻ; bị khóa, xóa hoặc lưu trữ thì gỡ (SM-16).

1. Provider bật chia sẻ một phòng khi gói PMS còn hiệu lực (PP-PMS-S02). PMS Integration Service ghi publication `PENDING_PUBLISH` cùng outbox trong một giao dịch (SM-16, D11 §1). Phòng chưa có ảnh thì chưa đăng; có ảnh đầu tiên thì đăng (R16).
2. PP gửi `pms.listing.publish.request` với bản ghi tĩnh đầy đủ và `listingVersion` mới.
3. Listing Publication giữ version cao nhất, bỏ version cũ hơn (`STALE_LISTING_VERSION`), trả `pmsListingId`. PP ghi `PUBLISHED`.
4. Mỗi lần phòng đổi, PP gửi lại toàn bộ bản ghi với version cao hơn. PMS không cần ghép từng trường.
5. Gỡ phòng (`pms.listing.withdraw`) khi provider bỏ chia sẻ, phòng bị archive hoặc gói hết hạn. Booking đã có vẫn đi tiếp (PM11).

PP-to-PMS là request của PP nên PP chờ 10 s, gửi lại sau 2, 4, 8 s theo contract squad; hết lượt thì publication `FAILED` và PMS Scheduler thử lại theo lịch (SM-16 T6).

## 6. Booking của khách squad đối tác

Ví dụ: khách của CP Squad 10 đặt phòng của một provider PP Squad 9.

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/04-partner-booking-view.excalidraw]]

| Bước | Ở PP chủ phòng | Nguồn |
|---|---|---|
| Báo giá | PMS Integration không tạo dòng forwarded booking; Booking tính giá, tồn kho, **lưu báo giá** (D18-8) rồi trả. `discount` luôn `null` vì PMS không mang Premium | SM-17 T5, PM6, D18-1 |
| Tạo booking | Tra `pms_booking_id` trước; kiểm phòng `PUBLISHED`, gói còn hiệu lực, chưa qua `deadlineAt`; giữ phòng một lần; booking `PARTNER_COLLECTED`, không escrow | SM-17 T1, T2, PQ-55, PQ-13 |
| Lễ tân quyết định | Booking phát trạng thái, PMS Integration gửi `pms.reservation.outcome` qua outbox | SM-17 T3, T4 |
| Khách hủy | Hủy theo khóa `pmsBookingId`. Create của cùng khóa còn đang chạy thì trả `BOOKING_IN_PROGRESS` (`retryable` true), PMS gửi lại trong vòng đối soát | SM-17 T6, D18-1 |
| Hủy trước khi có booking | Ghi khóa là đã hủy, trả `BOOKING_NOT_FOUND`; create đến muộn không tạo được gì | PQ-55 |
| Hủy sau khi đã qua ngày trả phòng | Từ chối `BOOKING_ENDED`, không đổi gì | D18-9, SM-08 T9 |

**Vì sao D18-1 chọn "trả lỗi rồi để PMS gửi lại":** đây là cách "semantic lock, fail and retry" của saga, đúng khi bên gửi chắc chắn thử lại. PQ-55 đã ghi vòng đối soát không bao giờ tự dừng, nên không cần thêm cột hay trạng thái vào ERD.

## 7. Khi chưa biết kết quả

Trường hợp hiếm: PP chủ phòng đã tạo booking ngay sát hạn, nhưng phản hồi không về kịp, hoặc PMS khởi động lại. Nguyên tắc: **hết giờ chờ không có nghĩa là hủy**; không ai tự nhả phòng hay tự hoàn tiền khi chưa biết booking có hay không (PQ-55).

| Bước | Quy tắc |
|---|---|
| 1 | Sau 7 s chưa có kết quả, PMS trả CP `OUTCOME_UNKNOWN` (envelope `OK`, không phải lỗi) kèm `orderId` và PMS booking reference; CP ngừng gửi lại |
| 2 | PMS chỉ chuyển cho chủ phòng lần gửi còn trong 10 s kể từ `sentAt`; mỗi lần có `deadlineAt` riêng, bằng `sentAt` + 30 s (D18-17). Lần thứ 4 đã hết hạn mà chưa chuyển lần nào thì PMS biết chắc không có booking và báo `FAILED` |
| 3 | Booking Relay hỏi lại chủ phòng bằng cùng `pmsBookingId` mỗi phút trong 30 phút, sau đó khoảng 10 phút một lần cho tới khi có trả lời, cho cả create và cancel. Mỗi lần hỏi lại ghi log khóa, số lần, thời gian đã chờ; Cloud Logging cảnh báo khi một khóa đã chờ quá 30 phút (D18-6). Lần hỏi lại mang `deadlineAt` cũ nên không bao giờ tạo booking (D18-18) |
| 4 | Create: có booking → outcome `CREATED`; `BOOKING_NOT_FOUND` sau `deadlineAt` → `FAILED` chỉ khi chủ phòng bảo đảm không create nào còn commit được: PP Squad 9 có dòng khóa đã đóng (D18-14) và trả kèm `error.details.keyClosed` = `true` (D18-20); với `BOOKING_NOT_FOUND` trơn của PP Squad 10 thì giữ chưa biết và hỏi tiếp (D18-18, K90 của Team 18). Cancel: hủy được → `CANCELLED`; `BOOKING_NOT_FOUND` có `keyClosed` = `true` (chưa có booking, khóa đã ghi là đã hủy) → `CANCELLED`; không có cờ thì lệnh hủy vẫn chờ và hỏi tiếp (D18-20), `bookingId` `null` (D18-5) |
| 5 | Khách tự quyết chờ hay hủy; sau 30 phút CP hiện "Chủ phòng chưa phản hồi. Bạn có thể tiếp tục chờ hoặc hủy để được hoàn tiền". CP chỉ hoàn tiền khi nhận `CANCELLED` hoặc `FAILED` |
| 6 | Bên đặt mất outcome (ngừng lâu hơn thời hạn giữ tin, ít nhất 7 ngày, hoặc mất dữ liệu) thì báo cho Team 17; người vận hành cho Booking Relay gửi lại outcome đã lưu, cùng `outcomeId`. Bên đặt bỏ `outcomeId` trùng, nên không đặt hay hoàn tiền hai lần (D18-15). Bên đặt báo `squadCode` và các `orderId` bị mất; không thấy outcome thì người vận hành báo rõ create chưa có kết quả cuối, Booking Relay xác minh được là chưa từng nhận đơn đó, hay dữ liệu đang có không chứng minh được bên nào. Câu trả lời này không phải kết quả cuối và không làm bên đặt tự hoàn tiền. Người nhờ phải có trong danh sách 1 đến 2 người (tài khoản GitHub và Teams) mà squad đó ghi cho `squadCode` của mình. Issue ở `pms-master` chỉ ghi `squadCode` và mã tham chiếu; `orderId` và kết quả từng đơn chỉ đi qua chat riêng Microsoft Teams với người vận hành; issue đóng bằng câu chung "đã xử lý" (D18-19, bổ sung 2026-12-01) |

Booking Relay do Team 17 làm, nên vòng đối soát này là việc của PP Squad 9. Quy tắc áp cho **cả hai chiều**: khi khách Squad 9 đặt phòng Squad 10 thì PP Squad 10 là chủ phòng và phải xử lý `deadlineAt`, `BOOKING_NOT_FOUND`, hủy theo khóa.

## 8. Tiền

| Chiều | Ai thu | PP chủ phòng làm gì | Nguồn |
|---|---|---|---|
| Khách Squad 10 đặt phòng PP Squad 9 | Squad 10 thu trên portal của mình | Ghi booking `PARTNER_COLLECTED`: giữ phòng, không escrow, không gọi PayPal, không giải ngân ngày check-in, không hoàn tiền; giữ `total` để lễ tân xem | PQ-13, PQ-43, D18-4 |
| Khách CP Squad 9 đặt phòng Squad 10 | CP Squad 9 thu vào tài khoản PayPal platform của Squad 9 | PP Squad 10 ghi booking như trên | PM13, PQ-41 |
| Bị từ chối hoặc hủy | Squad đã thu tự hoàn tiền | Không làm gì với tiền | PM13 |

Luật hủy theo squad đã thu tiền (PQ-13), trừ kỳ ở đã kết thúc thì chủ phòng từ chối (D18-9). Tiền không tới provider của squad chủ phòng trong hệ thống, vì PMS không chở tài khoản PayPal; hai squad tự thanh toán ngoài sandbox. Đây là giới hạn đã biết, ghi trong PMS plan 0.1 §7. Để hai squad có số liệu chung, Booking Relay giữ bản ghi thanh toán: `providerId`, `total`, tiền tệ, trạng thái `DUE` từ ngày nhận phòng, `NOT_DUE` khi booking bị từ chối hoặc bị hủy (D18-12).

## 9. Rating đối tác

Rating và review mà khách squad đối tác viết cho provider của PP:

1. Rating Sharing (CP Squad 10 làm) hỏi CP chủ provider tóm tắt rating và giữ bản mới nhất (PM8).
2. PMS gửi `pms.rating.snapshot` cho PP chủ phòng, **key `providerId`**, một bản tóm tắt cho mỗi provider và squad đối tác (D18-2).
3. PP giữ bản có `asOf` mới nhất; lễ tân xem trên trang PMS khi gói còn hiệu lực (PP-PMS-S02).

**Vì sao theo provider:** SRS và contract Squad 9 định nghĩa review là của cả provider, "Room" chỉ là một tiêu chí chấm điểm, nên không có "rating của một phòng". Theo provider khớp D06 §7 (key `providerId`) và PMS plan của CP. ERD 05 đã đổi snapshot sang `provider_id` ở ERD v0.2.1 (PR #102, 2026-11-29).

## 10. Gói PMS: hết hạn và gia hạn

| Sự kiện | Xử lý | Nguồn |
|---|---|---|
| Mua gói | 200 USD/năm, PP mỗi squad tự thu qua PayPal của squad mình | PM9, PP-PMS-S01, SM-14, SM-15 |
| Tìm kiếm, báo giá, tạo booking | Listing Search bỏ phòng hết hạn. Booking Relay kiểm `subscriptionValidTo` khi đọc request báo giá hoặc tạo mới, trả `ROOM_NOT_FOUND`; không kiểm lệnh hủy, outcome và lượt hỏi lại. PP chủ phòng kiểm `valid_to` phía mình cho báo giá và booking mới | PM10, PM11 |
| Hết hạn | Job mỗi phút gỡ phòng; chặn booking **mới**; booking đang chờ và đã duyệt đi tiếp tới khi xong | PM10, PM11 |
| Gia hạn | Trong **30 ngày cuối** được mua gói năm sau; gói mới bắt đầu ngày sau khi gói cũ hết; thanh toán xong PP gửi lại listing với `subscriptionValidTo` mới, nên phòng không bị gỡ và `pmsListingId` giữ nguyên | D18-3 |
| Gia hạn sau khi đã hết | Mua gói mới; phòng đã bị gỡ ở ngày hết hạn được publish lại sau khi trả tiền | SM-14 T5 |

**Vì sao gia hạn trước bằng gói nối tiếp:** không có khoảng hở làm phòng biến mất khỏi nền tảng đối tác; không đổi ERD vì bảng đã cho một provider nhiều gói; đúng quy ước Q4 của D04 ("làm lại thì tạo bản ghi mới") và ghi chú "gia hạn = gói mới". SM-14 và SM-16 T3 đã sửa theo D18-3 (2026-11-29, chờ owner D04 review).

Giảng viên xác nhận gói của provider hết hạn thì phòng không còn truy cập được trên mọi nền tảng tham gia PMS ([[assignment-requirements/forum-qna/discussion-03/03-interpretation|Forum D03]]), nên chặn booking **mới** là đúng. Phần booking đã tạo trước khi hết hạn vẫn đi tiếp (PM11) là cách nhóm hiểu, câu trả lời không nói tới.

## 11. Mock khi squad đối tác trễ

Giảng viên (23/11): squad đối tác trễ thì dựng **mock application** để chứng minh hệ thống gửi và nhận được dữ liệu; có mock thì vẫn được điểm tính năng.

| Mock của Squad 9 | Làm gì | Ai |
|---|---|---|
| Portal giả của Squad 10 | Gửi và nhận đúng các cặp `pms.*` với dữ liệu cố định; mô phỏng trùng, đến muộn, timeout, outcome muộn (D06 §7) | Squad 9 |
| Listing Publication dự phòng | Bản tối giản trong mock nếu module của PP Squad 10 chưa xong | Team 17 |
| Rating Sharing dự phòng | Như trên cho module của CP Squad 10 | Team 18 |
| Broker thứ hai | PMS cần hai broker; mock dựng broker giả cho phía Squad 10 | Squad 9 |

## 12. Độ phủ requirement

| Requirement | Cách D18 đáp ứng |
|---|---|
| BE-U09 | PP nói chuyện với hệ sinh thái Squad 10 qua PMS bằng Kafka (§2, §4) |
| INT-U01 | Dùng và cung cấp dịch vụ với partner thật qua Kafka: publish phòng, nhận booking, nhận rating (§5, §6, §9) |
| INT-U02 | Mỗi request một topic gửi, một topic nhận; `correlationId` giữ nguyên qua hai chặng (§4) |
| INT-U03 | PMS gửi lại sau 1 s; PP gửi lại 2, 4, 8 s; đối soát cùng khóa khi chưa biết kết quả (§4, §7) |
| PP-PMS-S01 | Gói 200 USD/năm, trạng thái và thời hạn trên trang hồ sơ; gia hạn trước (§10) |
| PP-PMS-S02 | Chỉ publish và nhận booking khi gói còn hiệu lực; kiểm ở cả PP và PMS (§5, §6, §10) |
| DEP-U05 | PMS và database ở Máy 5 dùng chung, Squad 9 host (§2) |
| TW-S06 | PMS contract: phần Provider Portals do Team 17 viết, lưu ở `pms-master` và mỗi squad giữ một bản (§13) |
| Forum D02 §1b | Cả 4 team góp một module; PP publish phòng; có mock (§2, §11) |

## 13. Tác động tới các design khác

| Design (owner) | Tác động | Ghi ở |
|---|---|---|
| D04 (Bách) | `partner_rating_snapshot` theo provider (✅ đã vẽ ở ERD v0.2.1, PR #102); SM-14 gia hạn trước (✅ đã sửa 2026-11-29, chờ owner review); SM-17 thêm T6b, T8 và điều kiện T1 | HO-M1-12 §5 |
| D06 §7 (Minh) | Không đổi: key rating đã là `providerId`; giao thức đối soát của PQ-55 khớp §4.7 | - |
| D11, D14 (Minh, PR #92) | ✅ D11 §5, §6 và D14 S5 theo PQ-55, D18-1, D18-2; PQ-65 đóng (PR #92, 2026-11-29). Gia hạn D18-3 ở D11 §1, §4, §7, đặc tả C4 05 và D14 WT-07, WT-10 sửa ngày 2026-11-30, chờ Minh review | HO-M1-12 §5 |
| D15 (Hải) | Không đổi: Máy 5 chạy PMS, Ops Agent do chủ tài khoản C cài (CP K79) | - |
| PMS contract (S1-16) | Phần Provider Portals từ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft\|bản nháp]]; Team 18 viết phần Booking (T66) | HO-M1-12 §4 |

## 14. Chuẩn bị vấn đáp

| Question | Answer |
|---|---|
| Why does the PMS keep a copy of the rooms instead of forwarding every search? | *"Searches are many and must be fast, so the PMS answers them from a copy of static room data. Bookings are few and must be exact, so the PMS always forwards them to the Provider Portal that owns the room, which checks availability and price."* |
| Why is the PMS one application and not four microservices? | *"It runs on one shared machine and four teams build it. A modular monolith with one module per team keeps the ownership clear without four deployments and four databases on one VM."* |
| What happens if the owning Provider Portal answers too late? | *"The PMS tells the customer portal that the result is unknown, keeps asking the owner with the same booking key, and reports the final result later. Nobody refunds or releases a room while the result is unknown, and a late create after the deadline can never make a booking."* |
| Who pays whom for a partner booking? | *"The customer pays on their own platform. The owning Provider Portal only holds the room and records the booking as partner-collected. If the booking is rejected or cancelled, the squad that took the money refunds it."* |
| Why are partner ratings per provider and not per room? | *"In both SRS, a review is about the whole provider; Room is only one of the rating subcategories. So there is no per-room rating to share."* |
| What if Squad 10 is not ready? | *"We run a mock of Squad 10's portals and of their two PMS modules, as the lecturer allowed, so the integration can still be shown end to end."* |

## 15. Câu hỏi mở

Không ghi câu hỏi ở note này. Việc còn chờ:

- **Squad 10** xác nhận PM1 → PM13, PQ-55 và bản nháp contract; chọn team làm Listing Publication và Rating Sharing; cách mở mạng giữa hai squad cho Máy 5; ai tạo topic trên mỗi broker (PMS plan 0.1 §10).
- **Giảng viên** (nếu hỏi thêm): booking đã tạo trước khi gói hết hạn có được đi tiếp không (PM11). Phần phòng ngừng truy cập khi hết gói đã được xác nhận.
- **Bách review** các điểm đầu bản nháp contract trong PR D18.

Sổ câu hỏi: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]].

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft|PMS contract - Provider Portals (bản nháp)]]
- [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|Rationale tích hợp 04 - D18]]
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index|HO-M1-12]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất|D06 §7]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State machines SM-14 → SM-17]]
