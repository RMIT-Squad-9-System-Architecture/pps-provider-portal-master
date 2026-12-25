---
id: PLAN-M1-02
design: D14
tags: [planning, milestone-1, design-walkthrough, sequence, pps]
aliases: [D14 Walkthrough, Feature Flow Traces Walkthrough]
status: in-progress
updated: 2026-11-27
---
# D14 - Walkthrough truy vết luồng tính năng

> [!abstract] Phạm vi
> Sáu sequence truy vết giao tiếp của Provider Portal để trình bày Milestone 1. S1 là luồng chính, từ Customer Portal tạo booking đến lễ tân duyệt và giải ngân vào ngày check-in 🎁. Các bảng ở §7 và §8 giữ chi tiết những nhánh cần cho vấn đáp và bàn giao.
>
> Đặc tả v1 chờ review. ✅ là quyết định có nguồn xác nhận, 📝 là đề xuất còn chờ, 🤝 là việc cần đối tác xác nhận. [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Sổ Pending Questions]] ghi trạng thái từng mục.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index|D14]] · [[technical-documents/c4/09-sequence-feature-flows|C4 Note 09]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]]

## 0. Đầu vào, quyết định và luồng ứng viên

| Đầu vào | Áp dụng tại D14 |
|---|---|
| [[technical-documents/c4/02-container-provider-portal\|D08]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#9. Màn hình, gói và API\|D09 §9]] | Tên và điểm giao tiếp của container, FE bắt đầu từ Page → gói → HttpUtil. D09 ✅ PQ-58. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#12. Tác động tới các design sau\|D05 §12]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1\|D05 §7.8]] | Định tuyến shard, ghi trước khi trả lời, ngưỡng ES → B1. Giao thức ✅ PQ-48, ngưỡng ✅ PQ-62 (số đo ở GĐ2). |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency\|D06 §4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất\|D06 §7]] | Correlation, resend, ranh giới CP và Shared PMS. 📝 PQ-42 · ✅ PQ-52, PQ-53, PQ-55. |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#6. Token và phiên đăng nhập\|D07 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#7. Login và circuit breaker\|D07 §7]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover\|D07 §8]] | E1 và E2 ✅, cấu hình breaker, retry, refresh và readiness ✅ PQ-61 (con số đo ở GĐ2). |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough\|D11]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#6. Duyệt và hủy từng bước\|D12 §6]] | Lifeline Booking và PMS Integration theo HO-M1-07/08. API FE ✅ PQ-60, hành vi FE ✅ PQ-59 và PMS 📝 PQ-42/55/64/65. |

| Mã | Quyết định của Tran Nhat Minh ngày 2026-11-27 |
|---|---|
| Q0 | Bàn giao đủ sơ đồ và note 09, walkthrough, rationale và handoff, cùng cập nhật truy vết. |
| Q1 | Sáu sequence chính thức. S1 là luồng chính. Các luồng còn lại ở §7. |
| Q2 | Participant phẳng. Dùng container D08/D09 và 2–4 component trong service trọng tâm khi có sơ đồ component. FE là một lifeline. S2 và S3 tách instance khi cần thấy failover. |
| Q3 | Mỗi sơ đồ chia phase và có một khung `alt`, tối đa hai operand và 14 message. |
| Q4 | Một note 09 chứa đặc tả, sáu cặp Excalidraw/SVG từ 09-1 đến 09-6. Số 07 dành cho S2-08. |
| Q5 | Nhãn gồm số và động từ ngắn. Nét liền chỉ lời gọi đồng bộ, nét đứt chỉ reply hoặc Kafka. Bảng message giữ kênh, requirement và trạng thái. |

| Luồng ứng viên | Trình bày | Lý do |
|---|---|---|
| CP tạo booking → lễ tân duyệt → escrow 🎁 | Vẽ S1 | Kết nối cửa Kafka, cửa FE, DB và PayPal trong luồng chính. |
| Login → refresh → logout, gồm mở lại trang bằng refresh | Vẽ S2 | Thấy breaker theo instance, đổi token và hai kết quả khi kiểm thu hồi. |
| Booking failover | Vẽ S3 | So sánh chuyển instance qua Gateway và nhóm tiêu thụ Kafka. |
| Search `ANY`, ES → B1 → ES 🎁 | Vẽ S4 | Thấy chuyển chế độ tìm kiếm và điều kiện phục hồi theo thời gian. |
| Shared PMS tạo booking | Vẽ S5 | Thấy hai chặng broker, kiểm gói và phản hồi retryable. |
| Publish phòng lên Shared PMS | Vẽ S6 | Thấy thay đổi từ Catalogue, outbox, kết quả và thử lại. |
| Đăng ký, kích hoạt và SSO | Chỉ walkthrough WT-01 | Tách quy tắc đăng ký cục bộ khỏi login S2. |
| Login cache miss | Chỉ walkthrough WT-02 | Bảng định tuyến thể hiện cả email và điện thoại. |
| Đổi shard tài khoản (SM-04) | Chỉ walkthrough WT-03 | Các điểm commit và điều kiện rollback cần bảng bước. |
| Mất Máy 6 | Chỉ walkthrough WT-04 | Tập trung vào phạm vi sự cố và khôi phục hạ tầng. |
| Thống kê rating CP và rating đối tác | Chỉ walkthrough WT-05 | Giữ rõ hai nguồn rating và khóa snapshot còn mở. |
| Thông báo sự kiện favorite 🎁 | Chỉ walkthrough WT-06 | Bảng bước giữ rõ lịch và vai trò của CP. |
| Mua gói PMS | Chỉ walkthrough WT-07 | Vòng đời thanh toán gói nằm riêng với escrow S1. |
| PMS quote | Chỉ walkthrough WT-08 | Dùng chung đường relay với S5, chỉ đọc giá và tồn kho. |
| PMS cancel/outcome và CP/FE hủy | Chỉ walkthrough WT-09 | Tách các outcome và nguồn tiền theo từng kênh. |
| Hết hạn gói | Chỉ walkthrough WT-10 | Nêu rõ kiểm hạn khi nhận yêu cầu và quy trình gỡ phòng. |
| Booking gửi lại chi tiết | S3 10–12 và walkthrough WT-11 | Sơ đồ cho thấy lần gửi lại, bảng giữ fingerprint và shard binding. |

## 1. S1 - CP tạo booking, lễ tân duyệt và release escrow 🎁

[[technical-documents/c4/09-1-sequence-booking-approval-escrow.excalidraw|Sơ đồ 09-1]]. Booking Request Listener nhận từ Kafka. Reservation Service và Booking REST Controller xử lý hai cửa vào cùng kho của Booking. Booking Scheduler, Shard Booking Repository và PayPal Client xuất hiện trong bước giải thích.

| Message | Diễn giải |
|---|---|
| 1–3 | CP gửi `rs.booking.create.request`. Kafka giao cho Booking Request Listener, rồi Reservation Service xử lý yêu cầu tạo. |
| 4–5 | Directory xác định shard, Shard Booking Repository giữ đêm, lưu booking `PENDING_APPROVAL` và escrow `HELD` khi CP đã capture. Sau commit, phía Booking phát phản hồi tạo vào Kafka theo correlation hiện hành. |
| 6–9 | Page xác nhận duyệt qua Gateway và Booking REST Controller, với `If-Match`. Reservation Service kiểm quyền của lễ tân, ghi `CONFIRMED` và đưa `BOOKING_CONFIRMED` vào outbox cho CP. Escrow còn `HELD`. |
| 10–12 | Gateway trả booking xác nhận nếu kịp. Với `504 OUTCOME_UNKNOWN`, FE đọc lại `GET /bookings/{bookingId}` để xác định kết quả trước khi cho thao tác tiếp. |
| 13–14 | Booking Scheduler gọi Escrow Service đầu ngày check-in theo giờ chi nhánh. Nếu duyệt vào hoặc sau ngày check-in, Reservation Service gọi release ngay. Booking ghi operation trước khi PayPal Client gọi release với `PayPal-Request-Id`. |

API ✅ PQ-60 và mốc release ✅ R13. Shard và lỗi FE theo ✅ PQ-48/59/61; Kafka theo ✅ PQ-52. Chi tiết tiền dùng 📝 R13a. [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#1. CP tạo booking qua Kafka|D10 §1]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#3. Lễ tân duyệt và release escrow|D10 §3]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#6. Duyệt và hủy từng bước|D12 §6]]

## 2. S2 - Login, refresh và logout

[[technical-documents/c4/09-2-sequence-login-refresh-logout.excalidraw|Sơ đồ 09-2]]. Provider Web App gọi Gateway, Gateway chọn một trong hai Account instance. Account chỉ truy vấn shard đã định tuyến. Account ghi thu hồi và Gateway đọc Token Revocation Store.

| Message | Diễn giải |
|---|---|
| 1–4 | FE gửi email hoặc số điện thoại đã chuẩn hóa và mật khẩu. Gateway thấy `account-1` từ chối kết nối và gửi lại một lần qua `account-2`. Account tìm đúng shard và xác thực mật khẩu của tài khoản đã kích hoạt. Access JWE về bộ nhớ của FE, refresh token vào cookie HttpOnly. |
| 5–7 | Tab giữ lock refresh gửi cookie, Account rotate refresh token và trả access token mới cùng cookie đã thay. Các tab dùng cookie chung và có access token riêng. Khi mở lại Page cần đăng nhập mà bộ nhớ trống, Security gọi cùng đường refresh qua HttpUtil. |
| 8–10 | Account ghi `revoked_at` cho cả family trong shard rồi đặt `revoked:{jti}` và `revoked:sid:{familyId}` với TTL. |
| 11–14 | Khi một API được gọi lại với JWE cũ, Gateway kiểm `revoked:ready`, `jti` và `sid`. Store đọc được và có dấu thu hồi → `401 TOKEN_REVOKED`. Store lỗi hoặc chưa sẵn sàng → `503` theo E1. |

Nơi giữ token và fail-closed ✅ E2, E1. One-tab refresh ✅ F5 (PQ-58). Breaker, retry có chọn lọc, rotate và đường ghi thu hồi ✅ PQ-61. Định tuyến chi tiết ở WT-02. [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#6. Token và phiên đăng nhập|D07 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#7. Login và circuit breaker|D07 §7]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#7.2. Nhiều tab (F5)|D09 §7.2]]

## 3. S3 - Hai cửa vào của Booking khi một instance dừng

[[technical-documents/c4/09-3-sequence-booking-failover.excalidraw|Sơ đồ 09-3]]. Hai Booking instance cùng truy cập dữ liệu Booking. Gateway chọn đích cho cửa FE, Kafka chuyển partition trong consumer group cho cửa CP.

| Message | Diễn giải |
|---|---|
| 1–4 | Lễ tân đi qua Gateway. Khi `booking-1` từ chối kết nối, Gateway thử `booking-2`. Backend kiểm trạng thái và `version`. Nếu đã `CONFIRMED` thì trả trạng thái hiện tại. |
| 5–9 | CP gửi Kafka tạo booking. Sau khi mất heartbeat, Kafka gán lại partition, giao request chưa commit cho `booking-2`. Booking gửi kết quả sau commit, giữ correlation của lần gửi. |
| 10–12 | Nếu CP hết thời gian chờ, CP gửi lại cùng `orderId`. Booking đọc kết quả terminal đã lưu và bọc lại theo correlation hiện hành. WT-11 giải thích kiểm fingerprint và shard đã giữ. |

Hai đường tự chuyển ✅ A12. Cùng DB, không có standby ✅ PQ-44. Chi tiết Gateway ✅ PQ-61, Kafka ✅ PQ-52, semantics với CP ✅ PQ-53. `session.timeout.ms` 10 s là cấu hình, thời gian phục hồi thực tế còn gồm rebalance và xử lý lại. [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover|D07 §8]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#6. Failover hai cửa vào|D10 §6]]

## 4. S4 - Search ANY qua Elasticsearch, lùi B1 và quay lại 🎁

[[technical-documents/c4/09-4-sequence-search-es-fallback.excalidraw|Sơ đồ 09-4]]. CP gọi Search qua Kafka. Search kiểm Search Cache trước, dùng Elasticsearch cho FTS và PostgreSQL của shard theo `cityCode` để lọc, xếp hạng.

| Message | Diễn giải |
|---|---|
| 1–7 | Nhận `rs.search.providers.request`. Với cache miss của `ANY`, ES khớp term theo city, Search lọc/xếp hạng ở shard liên quan và trả `rs.search.providers.response`. |
| 8–10 | Trong các request sau, khi ít nhất 50% trong cửa sổ 20 lần gọi vượt 200 ms, breaker instance mở 30 s. Số mẫu tối thiểu là 10 và tỷ lệ lỗi 50% cũng có thể mở breaker. Search chạy B1 FTS trên PostgreSQL. |
| 11–12 | Nếu dưới 3 trong 5 lượt thử chậm/lỗi, breaker cho dùng lại ES. Nếu breaker mở ba lần trong 10 phút, Search ghi cờ `SLOW` vào cả hai shard để cả hai instance dùng B1. |
| 13–14 | Sau nhánh `SLOW`, job thử mẫu Latin/Thái, giữ cờ ít nhất 15 phút. Chỉ gỡ khi đủ 20 lần liên tiếp dưới 100 ms và không shard nào có `STALE`. |

CL-02 xác nhận công nghệ FTS. Ngưỡng, B1 và cờ vận hành là ✅ PQ-62 (số đo ở GĐ2). Kafka được vẽ ở phase đầu để dành chỗ cho nhánh phục hồi, các lời gọi Search sau đó vẫn dùng đường CP/Kafka. Các cờ theo shard được giải thích ở §8. [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.3. `ANY` bằng Elasticsearch + PostgreSQL|D05 §7.3]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1|D05 §7.8]]

**Provider tìm phòng ([[assignment-requirements/clarifications/04-2026-11-30-room-search-requirement|CL-04]], 2026-12-01).** Cùng luồng S4, chỉ khác điểm vào: Provider Web App → API Gateway (`/search/**`, JWE) → Search, thay cho CP → Kafka; kết quả trả qua REST. ES, B1, breaker và cờ `SLOW`, `STALE` giữ nguyên. Kết quả cho provider có thêm rating tổng; comment tải riêng qua `/ratings/**`. Hình S4 chưa vẽ nhánh này (Tran Dinh Hai ghi 2026-12-01, chờ Tran Nhat Minh review).

## 5. S5 - Shared PMS tạo booking

[[technical-documents/c4/09-5-sequence-pms-create.excalidraw|Sơ đồ 09-5]]. Partner Request Listener và Booking Reply Listener nối Kafka với Partner Booking Relay Service. Relay lưu tiến độ qua PMS Integration Repository và dùng Booking trên chặng Kafka nội bộ.

| Message | Diễn giải |
|---|---|
| 1–4 | Shared PMS gửi `pms.reservation.create.request`. Relay tra `pms_booking_id` trước, kiểm publication `PUBLISHED` và gói `ACTIVE` còn hạn cho yêu cầu mới (yêu cầu mới còn phải chưa qua `deadlineAt` và khóa chưa bị đóng, 📝 PQ-55; yêu cầu quá hạn thì lưu dòng khóa đã đóng rồi trả `BOOKING_NOT_FOUND`, ✅ D18-14), rồi ghi `RECEIVED` và request chờ. |
| 5–6 | Relay gửi `pp.pms.booking-create.request` tới Booking, giữ nguyên `correlationId` của chặng Shared PMS. Booking dùng khóa nguồn để xác định shard và UUIDv5 như WT-11. |
| 7–12 | Booking tạo booking có `payment_mode = PARTNER_COLLECTED` và trả `pp.pms.booking-create.response`. Booking Reply Listener chuyển kết quả. Relay ghi `FORWARDED` và `booking_id`, commit, rồi trả PMS qua Kafka với cùng `correlationId`. |
| 13–14 | Booking hết ngân sách chặng nội bộ thì Relay trả retryable nếu còn đường trả. Shared PMS dự kiến gửi lại một lần sau 1 s với cùng khóa. |

Booking đối tác tự thu tiền ✅ PQ-13/43. Giao thức ngoài, ngân sách PMS 3 s mỗi lần và chặng trong tối đa 2 s là 📝 PQ-42/52. Quy tắc dữ liệu ✅ PQ-48. Kết quả chưa biết 📝 PQ-55 (CP đồng ý 2026-11-28, chờ Squad 10): Booking Relay trong PMS hỏi lại cùng khóa; PP không tạo booking sau `deadlineAt` và trả kết quả đã lưu hoặc `BOOKING_NOT_FOUND`. [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#4. Create từ PMS|D11 §4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#5. Ba cặp request/response với PMS Integration|D10 §5]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4.1. Thời gian chờ và gửi lại theo luồng|D06 §4.1]]

## 6. S6 - Publish phòng lên Shared PMS

[[technical-documents/c4/09-6-sequence-pms-publish.excalidraw|Sơ đồ 09-6]]. Catalogue và Shared PMS đi qua Kafka. Listing Event Listener, Publication Service, Outbox Relay và Partner Event Listener thuộc PMS Integration.

| Message | Diễn giải |
|---|---|
| 1–4 | Catalogue phát `pp.catalogue.listing-changed`. Publication Service kiểm gói, cờ chia sẻ và listing version, lưu `PENDING_PUBLISH` và outbox trong cùng giao dịch. |
| 5–7 | Outbox Relay của PMS Integration đọc outbox đã commit và phát `pms.listing.publish.request` với thông tin phòng tĩnh. |
| 8–11 | PMS trả `pms.listing.publish.response`. Partner Event Listener chuyển kết quả, Publication Service lưu `PUBLISHED` và `pms_listing_id`. |
| 12 | Khi PMS từ chối hoặc không trả sau khi hết số lượt gửi, publication thành `FAILED`. PMS Scheduler đưa việc về `PENDING_*` để thử lại. |

Kafka tích hợp theo BE-U09 và Forum D02. D11 dùng `pms.listing.publish` làm tên gốc của cặp topic trong outbox. Chi tiết `pms.*` 📝 PQ-42, outbox nội bộ ✅ PQ-52. Khi vừa kích hoạt gói, dữ liệu phòng lấy từ ba bản sao của PMS Integration (✅ D18-7, đóng PQ-64; WT-07). Gỡ phòng khi hết hạn ở WT-10. [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#2. Publish, cập nhật và gỡ phòng|D11 §2]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất|D06 §7]] · [[technical-documents/c4/05-component-pms-integration-service#4. Topic, group và thời gian chờ|C4 PMS §4]]

## 7. Luồng chỉ có trong walkthrough

| Mã và luồng | Các bước | Nguồn và trạng thái |
|---|---|---|
| WT-01 Đăng ký, kích hoạt và SSO | **1.** Đăng ký local qua Page → Auth → Gateway → Account, kiểm trường và giữ định danh trong `account_directory` theo nước cư trú. **2.** Ghi account trên shard, phát email kích hoạt, xử lý token trước khi cho login bằng mật khẩu. **3.** Google SSO xác thực code, tra subject. Tài khoản mới được hỏi các trường bắt buộc còn thiếu, bỏ phần mật khẩu và bước xác minh email của local. **4.** Lưu tài khoản SSO đúng shard và cấp JWE của ứng dụng có danh tính Google, `providerId` và role. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.1. Định danh và `account_directory`\|D05 §5.1]] ✅ PQ-48 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#7.5. SSO Google\|D07 §7.5]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#7.3. Đăng nhập Google\|D09 §7.3]] ✅ PQ-58 |
| WT-02 Login cache miss | **1.** Account tra route email hoặc phone trong Account Routing Cache. **2.** Cache miss thì tra `account_directory`, chọn một shard xác thực. Nếu cache cũ chỉ tới bản đã chuyển, đọc lại directory một lần. **3.** Không có định danh thì trả lỗi đăng nhập. Directory hoặc shard không đọc được thì trả `503 AUTH_DATA_UNAVAILABLE`, không cộng bộ đếm khóa. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#4.2. Request tới đúng shard bằng gì\|D05 §4.2]] ✅ PQ-48 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#7.3. Không bao giờ lẫn "sai mật khẩu" với "hệ thống lỗi"\|D07 §7.3]] ✅ PQ-61 |
| WT-03 Đổi shard tài khoản (SM-04) | **1.** Cập nhật tại shard hiện tại nếu đích không đổi. Khi đổi shard, ghi `MIGRATING` và migration lease ở global. **2.** Đóng băng ghi account trên nguồn, sao chép toàn bộ dữ liệu trong giao dịch đích, ghi `COPIED`. **3.** Chuyển directory sang đích bằng giao dịch global, đưa về `ACTIVE` và phát outbox. **4.** Xóa cache route, xác nhận đích đầy đủ rồi mới dọn nguồn. Rollback trước bước đổi directory, sau đó tiếp tục từ bước đã commit. Job gặp lần chuyển chưa đóng băng được nguồn thì rollback, người dùng lưu lại (D05 §5.2). | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.2. Chuyển shard tài khoản (SM-04, PP-PROFILE-U02)\|D05 §5.2]] ✅ PQ-48 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#6.3. Account đổi shard\|D06 §6.3]] ✅ PQ-52 |
| WT-04 Mất Máy 6 | **1.** FE tĩnh còn phục vụ, Gateway còn sống trả `503` cho chức năng dựa vào Máy 6. B1 cũng dừng vì PostgreSQL ở Máy 6. **2.** Khi reboot, khởi động lại container trên volume cũ để WAL phục hồi. Mất đĩa thì restore từ bản ngoài Máy 6. **3.** Đối soát directory rồi mới mở ghi, đối soát Booking/PayPal/CP/PMS và phục hồi generation của bản sao khi cần. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9.1. Khi một thành phần mất\|D05 §9.1]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9.2. Bốn sự cố và cách khôi phục\|D05 §9.2]] · ✅ PQ-44, PQ-48, PQ-50, PQ-52 |
| WT-05 Thống kê rating và rating đối tác | **1.** Lễ tân mở Rating. Rating Service gửi `rs.rating.statistics.request` theo `providerId` và nhận response tương ứng qua Kafka. **2.** Hiển thị số CP tính, gửi lại nếu lỗi theo chính sách tích hợp. **3.** Đường riêng của Shared PMS đưa `pms.rating.snapshot` tới Partner Event Listener và lưu bản tóm tắt mới để đọc ở trang PMS. Bản tóm tắt theo provider, một dòng cho mỗi squad đối tác (D18-2). | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#2. Contract CP có 22 topic\|D06 §2]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency\|D06 §4]] ✅ PQ-52 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#6. Rating đối tác\|D11 §6]] 📝 PQ-42 · ✅ D18-2 |
| WT-06 Thông báo sự kiện favorite 🎁 | **1.** CP phát `rs.event.favorite`; Event lưu lịch theo `favorite_id`. **2.** Gửi ngay nếu sự kiện đang diễn ra hoặc favorite nằm trong cửa sổ hai tháng trước sự kiện. Với favorite sớm hơn, lên lịch tại mốc hai tháng. Ví dụ CP dùng mốc 11/02 cho sự kiện 12/04/2027, tương ứng 60 ngày theo SM-13. **3.** Đến hạn, hỏi Search hai provider có rating cao nhất trong thành phố, ghi gợi ý và phát `rs.event.notification` qua outbox. CP hiển thị cho khách Premium còn hiệu lực đã favorite. **4.** Lịch chưa publish: `REMOVED` hủy lịch (SM-13 T9); `ADDED` gửi lại với ngày mới tính lại giờ gửi (T8). Đã publish thì bỏ qua (T10). Hủy bằng xóa dòng (✅ PQ-66). | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#2. Contract CP có 22 topic\|D06 §2]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-13 Event favorite schedule\|SM-13 (dự thảo)]] · [[assignment-requirements/vi/02-customer-portal-srs-vi\|CP-EVENT-U03]] · [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement\|CL-01]] |
| WT-07 Mua gói PMS | **1.** FE gọi PMS Subscription Controller, kiểm quyền và gói hiện tại. **2.** Đã có gói chờ trả tiền thì mở lại order đó, không tạo gói mới (D18-16). Chưa có thì tạo gói `PENDING_PAYMENT`, tạo order PayPal để provider duyệt, rồi capture khi quay lại. **3.** Gói trở thành `ACTIVE` trong một năm, hiển thị ngày hiệu lực và đưa phòng đã bật chia sẻ vào hàng chờ publish. **4.** Gói nối tiếp, mua trong 30 ngày cuối, bắt đầu ngày sau khi gói cũ hết và gửi lại phòng đang chia sẻ với hạn mới. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#1. Mua gói PMS qua PayPal\|D11 §1]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#2. Publish, cập nhật và gỡ phòng\|D11 §2]] ✅ PQ-61, D18-3 · ✅ D18-7 · 📝 SM-14/15/16 |
| WT-08 Quote PMS | **1.** Từ `pms.reservation.quote.request`, Relay kiểm gói và publication. **2.** Ghi request chờ, gửi `pp.pms.quote.request` trong deadline với cùng `correlationId`. Booking đọc giá, tồn kho tại shard và lưu báo giá `source = PMS_PARTNER` (D18-8). **3.** Relay nhận response nội bộ và trả kết quả với correlation đó. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#3. Quote từ PMS\|D11 §3]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#5. Ba cặp request/response với PMS Integration\|D10 §5]] 📝 PQ-42/48/52 |
| WT-09 Cancel/outcome | **1.** Với booking CP, Booking kiểm quyền, trạng thái và `version`, trả outcome cho CP và theo dõi refund riêng. **2.** Với booking đối tác, Relay tra mapping và chuyển cancel tới Booking; đã qua `checkOut` thì Booking trả `BOOKING_ENDED` (D18-9). **3.** Booking phát `pp.booking.status-changed`. PMS Integration ghi outbox `pms.reservation.outcome`. Nếu event chưa có mapping thì park, sau đó xử lý lại. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#4. Hủy, hoàn tiền và chặn hủy\|D10 §4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#5. Cancel từ PMS và outcome\|D11 §5]] · 📝 PQ-42/52/55 |
| WT-10 Gói PMS hết hạn | **1.** Kiểm `valid_to` ngay ở đường nhận request. Job đánh dấu `EXPIRED`; không có gói nối tiếp đã trả tiền thì xếp hàng withdraw cho phòng đã chia sẻ. **2.** Không có gói nối tiếp thì từ chối booking mới; có thì giữ phòng và vẫn nhận booking. Theo PM11, booking đã nhận có thể đi tới outcome hoặc cancel, chờ xác nhận cách hiểu với partner. **3.** Gia hạn trước bằng gói nối tiếp; gói đã hết hạn thì mua gói mới, đều qua WT-07. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#7. Hết hạn gói\|D11 §7]] ✅ D18-3 (sửa 2026-11-30, chờ Tran Nhat Minh review) · 📝 PQ-42, SM-14/16/17 |
| WT-11 Booking gửi lại | **1.** Tính khóa nghiệp vụ từ nguồn, thao tác và `orderId` hoặc `pmsBookingId`; UUIDv5 và fingerprint giữ nguyên khi chỉ đổi correlation. **2.** Giữ shard đầu tiên trong `booking_global`. Fingerprint khác thì từ chối xung đột. **3.** Dùng cùng shard để chạy hoặc đọc `request_response`, trả kết quả với correlation hiện tại sau commit, rồi commit offset sau ack. **4.** Kết quả chưa xác định giữ nguyên khóa để đối soát. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.3. Tạo booking và gửi lại\|D05 §5.3]] ✅ PQ-48 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4.6. Ghi kết quả và commit offset\|D06 §4.6]] ✅ PQ-52 · ✅ PQ-53/55 |

WT-07 → WT-09 sửa ngày 2026-11-30 theo D18-7 → D18-9 (Tran Dinh Hai sửa, chờ Tran Nhat Minh review). Hình S6 và note C4 09 sửa cùng ngày.

## 8. Khi hỏng

| Luồng / nhánh | Hành vi | Trạng thái còn lại | Nguồn |
|---|---|---|---|
| S1 Duyệt trùng hoặc `version` lệch | Trả trạng thái hiện tại nếu đã xác nhận. Với xung đột version mới, trả `409 VERSION_CONFLICT`; FE đọc lại. | Booking giữ trạng thái đã commit và escrow giữ tiến độ hiện tại. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#3. Lễ tân duyệt và release escrow\|D10 §3]] ✅ PQ-60 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#6. Duyệt và hủy từng bước\|D12 §6]] ✅ PQ-59 |
| S1 PayPal tạm lỗi hoặc breaker mở | Scheduler gửi lại cùng khóa khi breaker cho phép. Thao tác booking vẫn xử lý được. | Operation `REQUESTED`, escrow `RELEASE_PENDING`, báo trạng thái tiền pending. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#7. Khi từng thành phần hỏng\|D10 §7]] 📝 R13a |
| S2 Sai thông tin hoặc hết instance | Sai thông tin trả `401`, khi không còn instance Account trả `503 AUTH_SERVICE_UNAVAILABLE`. Chỉ tính lỗi kết nối/instance vào breaker. | Không cấp token. Sự cố hệ thống không tăng số lần sai. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#7. Login và circuit breaker\|D07 §7]] ✅ PQ-61 |
| S2 Hai tab refresh đồng thời | Nếu token đã rotate trong 10 s, Account trả `409 REFRESH_IN_PROGRESS` và FE thử lại với cookie mới. | Family vẫn còn hiệu lực. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#6.4. Refresh (E5 📝)\|D07 §6.4]] ✅ PQ-61 · ✅ PQ-58 |
| S2 Không ghi được Redis lúc logout | Trả `503 LOGOUT_PENDING`, xóa cookie, job ghi lại revocation key. | Family đã revoked trong DB. API yêu cầu auth trả `503` khi store không đọc được theo E1. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#6.3. Logout và thu hồi (E1 ✅, E4 📝)\|D07 §6.3]] · E1 ✅, E4 ✅ PQ-61 |
| S3 Kết nối nhận request rồi chờ hết hạn hoặc shard lỗi | Gateway trả `504` cho ghi có kết quả bất định, FE đọc lại. Khi shard mất, instance còn sống báo lỗi phụ thuộc. CP có thể gửi lại theo deadline. | Trạng thái đã commit được giữ trên shard gốc. Mất Máy 6 xử lý theo WT-04. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover\|D07 §8]] ✅ PQ-61 · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough#7. Khi từng thành phần hỏng\|D10 §7]] ✅ PQ-48, PQ-52 |
| S4 Một request ES lỗi hoặc nhận kết quả không đầy đủ | Request chạy B1 khi ES lỗi, quá 400 ms hoặc trả kết quả không đầy đủ. Nếu B1 quá tải, trả `SEARCH_UNAVAILABLE` retryable. | Các request sau vẫn theo breaker và cờ hiện hành của shard. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1\|D05 §7.8]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9.1. Khi một thành phần mất\|D05 §9.1]] ✅ PQ-62 |
| S4 Index trễ, dựng lại hoặc ES chậm dai dẳng | Outbox cũ nhất > 45 s đặt `STALE` theo shard. Đặt `SLOW` trên cả hai shard nếu tỷ lệ chậm ≥ 20% mỗi phút trong 5 phút liên tiếp, với ít nhất 10 lần gọi mỗi phút. Tái diễn `SLOW` trong 60 phút sau khi gỡ thì thêm `MANUAL`. | `search_engine_flag` giữ B1 khi còn cờ `STALE`, `SLOW`, `REBUILD` hoặc `MANUAL`. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1\|D05 §7.8]] ✅ PQ-62 |
| S5 Gói hết hạn hoặc publication không hợp lệ | Relay từ chối yêu cầu mới trước khi forward Booking. Với yêu cầu đã có khóa, đọc trạng thái đã lưu để trả correlation hiện tại. | `REJECTED` cho yêu cầu mới thất bại ở bước kiểm. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#4. Create từ PMS\|D11 §4]] 📝 PQ-42, SM-17 |
| S5 Booking commit sát deadline | Booking Relay trong PMS hỏi lại cùng khóa (mỗi phút trong 30 phút, sau đó khoảng 10 phút một lần); PP trả kết quả đã lưu. Outcome đã có được gửi qua outbox. | `RECEIVED` trong thời gian chờ đối soát, booking có thể đã tồn tại ở PP. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#5. Cancel từ PMS và outcome\|D11 §5]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4.7. Request quá hạn và kết quả bất định\|D06 §4.7]] 📝 PQ-55 |
| S5 Cancel khi chưa có booking hoặc create đang chạy | Chưa có booking: ghi khóa đã hủy, trả `BOOKING_NOT_FOUND`. Create đang chạy: trả `BOOKING_IN_PROGRESS` retryable, PMS gửi lại. | `CANCELLED` không có `booking_id`, hoặc giữ `RECEIVED`. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#5. Cancel từ PMS và outcome\|D11 §5]] 📝 PQ-55, D18-1 |
| S6 Broker tạm dừng trước ack | Relay giữ bản ghi ở outbox. Khi Kafka phục hồi, gửi lại và listener đọc tiếp từ offset đã commit. | `PENDING_PUBLISH` hoặc `PENDING_WITHDRAW`, version vẫn theo listing cuối đã lưu. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough#8. Khi từng thành phần hỏng\|D11 §8]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#5.6. Khi broker, partner hoặc shard gián đoạn\|D06 §5.6]] ✅ PQ-52 |
| PP-API-01 Danh sách địa điểm tạm gián đoạn | API danh sách địa điểm trả `503 LOCATIONS_UNAVAILABLE` với `retryable = true`. | Request đọc không thay đổi dữ liệu địa điểm. S4 tiếp tục theo contract PP-API-02. | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team\|PQ-57]] ✅ CP đồng ý (K74) |

## 9. Độ phủ requirement và thay đổi truy vết

| Requirement | Bằng chứng D14 |
|---|---|
| PP-REG-U02 | WT-01 bước 3–4, hỏi trường SSO còn thiếu và lưu account không có quyền mật khẩu local. |
| PP-LOGIN-S01 | S2 1–4 và WT-02, đăng nhập local bằng email hoặc điện thoại. |
| PP-LOGIN-U01 | WT-01 bước 3–4, xác thực Google và phát access JWE của ứng dụng. |
| PP-LOGIN-U03 | WT-02 bước 1–3, tra directory rồi xác thực tại shard của tài khoản. |
| PP-LOGIN-U06 | S2 2–4, fallback instance, bổ sung hết instance ở §8 và half-open trong D07 §7.1. |
| PP-PROFILE-U02 | WT-03 bước 1–4, di chuyển cả bản ghi và tái định tuyến. |
| PP-SEARCH-U01 | S4 3–5 và 10, đọc phục vụ tìm kiếm theo shard liên quan. |
| PP-BOOK-U01 | S3 1–4 và 5–12, hai cửa vào tiếp tục dùng điểm vào bình thường và dữ liệu Booking. |
| PP-MONEY-U01 🎁 | S1 1–5, 9 và 13–14, giữ tiền đến check-in rồi release vào PayPal. Refund ở WT-09. |
| PP-EVENT-U02 🎁 | WT-06 bước 1–3, lịch gửi và quyền hiển thị phía CP. |
| M1-P02 | S1–S6 thể hiện đường qua container, component, store và đối tác. WT-01 đến WT-11 bổ sung truy vết bằng bảng bước. |
| PP-BOOK-S01/S02 | S1 1–5 lưu booking và giữ phòng khi chờ duyệt. Quy tắc tồn kho và số khách xem D10 §1–§2. |
| PP-MONEY-M03 | S1 9 và WT-09, kết quả booking và tiến độ tiền là các trạng thái riêng. |
| PP-LOGIN-M01/M03/M04, PP-LOGIN-U02/U04 | S2 4–14 phát/rotate/thu hồi JWE. WT-02 giữ bước tra cache route trước xác thực. |
| PP-SEARCH-M01 🎁, PP-SEARCH-U02 | S4 1–7 có Kafka request/response và FTS; 8–14 có B1 và phục hồi ES. |
| PP-PMS-S01 | WT-07 bước 1–3, mua và hiển thị gói. |
| PP-PMS-S02 | S5 4 và S6 4 kiểm gói. WT-10 theo dõi hết hạn, điều kiện gỡ và hạn chế booking mới. |
| BE-U07, BE-U08 | S2 2–4, S3 2–4 và mục hết instance ở §8. Cấu hình Discovery và breaker chi tiết ở D07. |
| BE-U09 | S5, S6 truy vết từ Shared PMS qua Kafka, bổ sung WT-08 và WT-09. |
| INT-U01 | S1, S3, S4, S5 và S6 xác định các chặng Kafka với CP và Shared PMS. Kiểm thử partner thật ở M2/S1-16. |
| INT-U02 | S1 1–5, S4 1–7, S5 1–12 và S6 5–11 truy vết kênh gửi/nhận riêng, correlation theo từng chặng. |
| INT-U03 | S3 10–12, S5 13–14, S6 12 và WT-11 giữ quy tắc gửi lại theo từng luồng. |
| ARCH-D01/D02/D03 | D14 dẫn tên và ranh giới về D08/D09 và component D10–D13. Bằng chứng số lượng sơ đồ nộp ở các design tương ứng. |
| ARCH-D04/D05/D06 | Note 09 giữ participant phẳng, nhất quán tên/ID và gắn yêu cầu, công nghệ, kênh cho từng quan hệ. |

### Thay đổi truy vết

| Vị trí | Thay đổi để review |
|---|---|
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|D01 Matrix]] | Giữ D14 ở tất cả ID đã gắn. Gắn S1/S2/S3/S4 vào dòng có sơ đồ, WT-01/02/03/06 vào dòng có bảng bước. |
| G01 | D14 có task S1-27 (#76), xác nhận PQ-28. S2/S3 và WT-02/03/06 cung cấp bằng chứng về hành vi theo thời gian và failover. Trạng thái thiết kế chờ review. |
| M1-P02 | D08 cung cấp topology. Note 09 cung cấp sáu đường giao tiếp. §7 giữ các luồng trong phạm vi truy vết chưa vẽ. |
| D05 §12 và D07 §8 | D05 dẫn sang S4, S3 10–12 và WT-02/03/04/11. D07 dẫn sang S2 và S3. |
| HO-M1-10 | D15 nhận việc đo failover và ES → B1. D17 nhận ví dụ quality attribute. D18 rà lại chặng Shared PMS của S5/S6 khi chốt contract. |

## 🔗 Liên kết kiến thức

- [[technical-documents/c4/09-sequence-feature-flows|C4 Note 09: Sequence Feature Flows]] · [[technical-documents/c4/00-index|Mục lục C4]]
- [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale|Rationale 10]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix|Ma trận truy vết D01]] · [[assignment-requirements/vi/03-provider-portal-srs-vi|SRS Provider Portal]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]]
