---
tags: [design-rationale, integration, pms, kafka, milestone-1, pps]
aliases: [D18 Rationale, PMS Shared Design D18 Rationale, Rationale tích hợp 04]
status: proposed
created: 2026-11-28
---
# 🔗 PMS Shared Design (D18) - Design Rationale

> [!abstract] Tóm tắt
> Ghi lý do các quyết định D18 đưa thêm vào PM1 → PM13 của [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]: PQ-55 (booking qua PMS khi chưa biết kết quả, CP đồng ý 2026-11-28 kèm 4 điều kiện, Tran Dinh Hai chấp nhận) và D18-1 → D18-4 (Tran Dinh Hai, 2026-11-28). Mọi điểm là **đề xuất của Squad 9**: Team 17 và Team 18 đã đồng ý, **Squad 10 chưa review**, nên status là `proposed`. Chi tiết payload ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/02-pms-contract-provider-portals-draft|bản nháp PMS contract]]; giải thích từng luồng ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough|walkthrough D18]].

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/integration-design-rationales/00-index|Integration Rationale Index]] · ← Prev [[design-rationales/integration-design-rationales/03-messaging-integration-rationale|Messaging & Integration]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái phê duyệt]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | BE-U09, INT-U01 → INT-U03, PP-PMS-S01, PP-PMS-S02, DEP-U05, TW-S06; Forum D02 §1b |
| Đã chốt trước | PM1 → PM13 (PP 2026-11-25, CP đồng ý 2026-11-25 ở PMS plan 0.1); PQ-12, PQ-13, PQ-43 |
| Vấn đề D18 giải | (1) booking có thể đã được tạo ở PP chủ phòng mà PMS và CP không biết; (2) lệnh hủy tới khi create đang chạy; (3) rating đối tác gắn theo provider hay phòng; (4) gia hạn gói làm phòng bị gỡ; (5) `PARTNER_COLLECTED` chưa có trong PMS contract |
| Nguồn quyết định | Trả lời của Lam (CP) cho handoff PQ-55, 2026-11-28 (CP K81 → K85); Tran Dinh Hai chọn D18-1 → D18-3 ngày 2026-11-28 |

## 2. Quyết định

| # | Quyết định | Nguồn |
|---|---|---|
| PQ-55a | Sau 7 s chưa có kết quả, PMS trả CP `OUTCOME_UNKNOWN` (envelope `OK`) kèm `orderId` và PMS booking reference, rồi báo kết quả cuối qua `pms.booking.outcome` | CP K81 → K85 |
| PQ-55b | Booking Relay đối soát với PP chủ phòng bằng cùng khóa: mỗi phút trong 30 phút, rồi khoảng 10 phút một lần tới khi có trả lời, cho cả create và cancel; không có topic hỏi trạng thái | CP K81 → K85 |
| PQ-55c | `deadlineAt` = `sentAt` của lần gửi PMS đang xử lý + 10 s, chuyển nguyên sang chủ phòng; dung sai 2 s (từ 2026-11-30 thay bằng D18-17: + 30 s, dung sai 5 s); mọi máy đồng bộ NTP. Lần thứ 4 hết hạn mà chưa chuyển lần nào thì `FAILED` | CP K81 → K85 |
| PQ-55d | Chủ phòng không tạo gì sau `deadlineAt`; gửi lại cùng khóa trả kết quả đã lưu hoặc `BOOKING_NOT_FOUND`; hủy theo khóa và ghi lại khóa đã hủy. Khách tự quyết hủy; squad thu tiền chỉ hoàn khi `CANCELLED` hoặc `FAILED` | PQ-55 |
| D18-1 | Lệnh hủy tới khi create của cùng khóa đang chạy: trả `BOOKING_IN_PROGRESS` (`retryable` true), không đổi gì; PMS gửi lại trong vòng đối soát. Báo giá không tạo bản ghi | Tran Dinh Hai |
| D18-2 | `pms.rating.snapshot` theo `providerId`, một bản tóm tắt cho mỗi provider và squad đối tác | Tran Dinh Hai |
| D18-3 | Gia hạn trước: trong 30 ngày cuối được mua gói năm sau, bắt đầu ngày sau khi gói cũ hết; trả tiền xong PP gửi lại listing với `subscriptionValidTo` mới | Tran Dinh Hai |
| D18-4 | `PARTNER_COLLECTED` trong PMS contract: squad đặt đã thu tiền; PP chủ phòng giữ phòng, không đụng tới tiền, giữ `total` để xem; luật hủy theo squad thu tiền; hai squad tự thanh toán ngoài sandbox | PQ-13, PQ-43 |
| D18-5 | Lệnh hủy khi chưa biết kết quả nhận `BOOKING_NOT_FOUND` (chưa có booking, khóa đã ghi là đã hủy): PMS báo CP outcome **`CANCELLED`**, `cancelledBy` `CUSTOMER`, `bookingId` `null`; CP hoàn tiền như mọi lần hủy. Là đề xuất của PP, CP xác nhận vì `pms.booking.outcome` thuộc phần Booking của Team 18. ✅ Team 18 xác nhận 2026-11-30 (`trandat1305`, `pms-master` PR #6) | Bách review PR #100 (2026-11-29) |
| D18-6 | Vòng đối soát không tự dừng: Booking Relay ghi log mỗi lần hỏi lại (khóa, số lần hỏi, thời gian đã chờ; không ghi dữ liệu khách) và **cảnh báo từ log** khi thời gian chờ quá 30 phút, theo cách cảnh báo từ log của [[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]] | Bách review PR #100 (2026-11-29) |
| D18-7 | PMS Integration giữ ba bản sao: mọi provider, mọi branch, và phòng đã bật chia sẻ (đóng PQ-64) | Tran Dinh Hai 2026-11-29 |
| D18-8 | Báo giá đối tác lưu chung `booking_quote`; booking qua PMS có `quote_id` | Tran Dinh Hai 2026-11-29 |
| D18-9 | Chủ phòng từ chối hủy khi đã qua `checkOut` (`BOOKING_ENDED`) | Tran Dinh Hai 2026-11-29 |
| D18-10 | Giữ `BOOKING_NOT_FOUND` ở chặng PMS ↔ chủ phòng | Tran Dinh Hai 2026-11-29 |
| D18-11 | Booking Relay chỉ giữ thông tin khách khi còn có thể gửi lại; có kết quả cuối thì xóa | Tran Dinh Hai 2026-11-29 |
| D18-12 | Đồng ý bản ghi thanh toán của CP; `NOT_DUE` khi bị từ chối hoặc bị hủy | Tran Dinh Hai 2026-11-29 |
| D18-13 | Đồng ý K88 của CP: Booking Relay kết thúc mỗi lượt tạo booking bằng đúng một `CREATE_RESOLVED`, kể cả khi đã trả lời kịp hoặc bị từ chối | Tran Dinh Hai 2026-11-30 |
| D18-14 | Create tới khi đã qua `deadlineAt` mà chủ phòng chưa có gì cho khóa: lưu dòng khóa đã đóng (`CANCELLED`, không có `booking_id`) và commit rồi mới trả `BOOKING_NOT_FOUND` | Tran Dinh Hai 2026-11-30 |
| D18-15 | `pms.booking.outcome` giữ tin ít nhất 7 ngày (con số đề xuất, chưa đo; bằng `pp.booking.status-changed`). Booking Relay lưu mỗi outcome trước khi gửi, cùng bản ghi định tuyến, không giữ chữ tự do; khi bên đặt yêu cầu thì người vận hành cho gửi lại cùng `outcomeId` | Tran Dinh Hai 2026-11-30 |
| D18-16 | Mỗi provider chỉ có một gói `PENDING_PAYMENT` (guard SM-14 T1 và unique index một phần); bấm mua lại thì mở lại order đang chờ, hoặc tạo order cho chính gói đó nếu lần gọi PayPal trước lỗi (SM-14 T1b) | Tran Dinh Hai 2026-11-30 |
| D18-17 | `deadlineAt` gửi cho chủ phòng = `sentAt` của lần gửi + 30 s, chủ phòng cho phép lệch giờ 5 s; PMS vẫn chỉ chuyển lần gửi còn trong 10 s kể từ `sentAt` | Team 18 đề xuất ở `pms-master` PR #6 (2026-11-30) theo yêu cầu của Squad 10; Tran Dinh Hai đồng ý |
| D18-18 | `BOOKING_NOT_FOUND` chỉ là kết quả cuối khi chủ phòng bảo đảm không create nào còn commit được cho khóa: PP Squad 9 có dòng khóa đã đóng (D18-14) nên Booking Relay báo `FAILED` `NOT_CREATED`; với `BOOKING_NOT_FOUND` trơn của PP Squad 10, Booking Relay giữ `OUTCOME_UNKNOWN` và hỏi lại với `deadlineAt` cũ tới khi có `CREATED` hoặc `CANCELLED` | K90 của Team 18; Tran Dinh Hai xác nhận 2026-11-30 |
| D18-19 | Gửi lại outcome bằng tay tra theo `squadCode` và `orderId` của bên đặt (cả bảng lưu trữ); không thấy thì báo rõ một trong ba: create chưa có kết quả cuối, Booking Relay xác minh được là chưa từng nhận đơn đó, hoặc dữ liệu không chứng minh được bên nào (Team 19 thêm trường hợp thứ ba 2026-11-30). Không câu nào là kết quả cuối hay làm bên đặt tự hoàn tiền. Bổ sung 2026-12-01 (Team 19 yêu cầu ở `pms-master` PR #6): mỗi squad ghi 1 đến 2 người được nhờ cho `squadCode` của mình, bằng tài khoản GitHub và tên tài khoản RMIT trên Microsoft Teams, trong một bảng ở mục 10 phần Booking; dòng của squad nào chỉ sửa qua PR có người của squad đó duyệt. Người trong danh sách mở issue ở `pms-master` chỉ ghi `squadCode` và mã tham chiếu của yêu cầu, không ghi `orderId`; danh sách `orderId` gửi qua chat riêng Microsoft Teams với người vận hành. Trước khi tra, gửi lại hay trả lời, người vận hành kiểm người mở issue và người nhắn Teams cùng là một người trong danh sách; không phải thì chỉ trả lời là không có quyền với `squadCode` đó, không nói gì về đơn. Kết quả từng đơn (`orderId`, `outcomeId`, câu trả lời khi không thấy) chỉ gửi trong chat Teams đó; issue đóng bằng một câu chung "đã xử lý", vì repo cả hai squad đều đọc được và sẽ public trước hạn nộp | Mục 10 phần Booking của Đạt; Tran Dinh Hai xác nhận 2026-11-30; bổ sung kiểm quyền Tran Dinh Hai 2026-12-01 |
| D18-20 | `BOOKING_NOT_FOUND` mang bảo đảm khi `error.details.keyClosed` = `true`; PP chủ phòng chỉ đặt cờ sau khi commit dòng khóa đã đóng; PP Squad 9 luôn gửi. Trả lời điểm mở 3 của phần 2 PMS contract, ghi ở phần 3 ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11)). Cũng áp cho lệnh hủy tới trước create: Booking Relay chỉ báo `CANCELLED` (`bookingId` `null`) khi `BOOKING_NOT_FOUND` có cờ; không cờ, không trả lời hay `BOOKING_IN_PROGRESS` thì lệnh hủy vẫn chờ, đối soát tiếp, không hoàn tiền (Team 19 yêu cầu 2026-12-01). Create còn chưa có kết quả khi đó kết thúc bằng `FAILED` với `failureCode` `CANCELLED`, không phải `NOT_CREATED`; create đã `CREATED` thì giữ (Team 18 đề xuất, Team 19 ủng hộ, 2026-12-01). Cờ áp cho cả lời từ chối create (ví dụ `SUBSCRIPTION_INACTIVE` cho một lần gửi lại): lời từ chối một lần gửi lại của khóa đã chuyển đi chỉ là kết quả cuối khi có cờ, không có thì Booking Relay đối soát tiếp; PP Squad 9 luôn gửi vì lưu dòng `REJECTED` trước khi trả lời (Team 18, Team 19 yêu cầu; `pms-master` PR #11, commit `c8b51d9`). | Tran Dinh Hai 2026-12-01 |

## 3. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án loại | Vì sao |
|---|---|---|
| PQ-55, trả CP | PMS im lặng để CP hết giờ · trả `503` retryable | CP không biết booking có hay không, khách có thể đặt trùng · gửi lại vẫn có thể không kịp |
| PQ-55, tra cứu | Thêm cặp `pms.booking.status.*` · dùng lại lệnh create để hỏi | PMS ngừng chạy thì không ai trả lời, PMS chạy thì đã tự đẩy outcome · dễ hiểu nhầm |
| PQ-55, thất bại | Sau 30 phút tự báo `FAILED` · CP hoàn tiền ngay khi hết 10 s | Có thể hoàn tiền cho booking đã có · khách có booking mà không trả tiền |
| PQ-55, dừng đối soát | Dừng sau 30 phút | Chủ phòng chạy lại ở phút 40 thì đơn kẹt mãi, lệnh hủy cũng kẹt (điều kiện của CP) |
| D18-1 | Ghi `cancel_requested_at` rồi tự hủy khi create xong · chờ create xong trong cùng request | Thêm cột và bước chuyển, sửa ERD · dễ vượt mốc 3 s của PMS |
| D18-2 | Theo phòng · cả hai | Không có rating theo phòng trong SRS (review là của provider, Room chỉ là tiêu chí); phải chép số hoặc Squad 10 tự tính · phức tạp nhất |
| D18-3 | Kéo dài chính gói đang có · giữ như cũ | Trái ghi chú "gia hạn = gói mới" của D04 · phòng bị gỡ rồi đăng lại, booking mới bị chặn trong khoảng hở |
| D18-5 | Báo `FAILED` | PMS plan chỉ cho `FAILED` ở hai trường hợp của create nên CP phải sửa định nghĩa; khách tự hủy mà thấy "thất bại" |
| D18-6 | Chỉ ghi log · metric và cảnh báo 30 phút · cảnh báo từ 10 phút | Khóa treo âm thầm, phải tự đọc log · thêm metric và code export ở M2 trong khi log đã đủ dữ liệu · trong 30 phút đầu hỏi lại mỗi phút là bình thường nên dễ báo nhầm |
| D18-7 | Đọc lại topic compact khi gói kích hoạt · Catalogue chép dữ liệu provider, branch vào event phòng | Phải quét cả topic mỗi lần kích hoạt và khi provider đổi hồ sơ · Catalogue không sở hữu hồ sơ provider, đổi event Search và Booking đang dùng, PQ-64 vẫn mở |
| D18-8 | Bảng `partner_quote` riêng · tính lại giá khi đặt | Gần trùng bảng cũ, luật hết hạn viết hai lần · trái contract phải dùng giá đã lưu, giá lệch số khách đã trả |
| D18-9 | Nhận mọi lệnh hủy · chặn từ ngày nhận phòng | An toàn tiền phụ thuộc hoàn toàn squad đối tác · áp luật Squad 9 lên khách Squad 10, trái PQ-13 |
| D18-10 | `NOT_FOUND` · `BOOKING_NOT_CREATED` | Quá chung, phải mở lại quyết định · cả hai bên phải sửa, thêm tên mới |
| D18-11 | Giữ thêm 30 ngày · không xóa | Giữ dữ liệu cá nhân khi không còn cần · trái BE-M05 và kế hoạch PMS |
| D18-12 | Chỉ lưu số liệu, không trạng thái · không ghi gì | Mỗi bên tính một kiểu · không có số liệu chung để đối soát |
| D18-13 | Chỉ gửi `CREATE_RESOLVED` sau `OUTCOME_UNKNOWN` · để mở | Đơn mà bên đặt không nhận được câu trả lời có thể chờ mãi, và CP phải đổi phần đã viết · Squad 10 nhận một điểm bỏ ngỏ về module của Team 17 |
| D18-14 | Lưu dòng `REJECTED` · giữ nguyên, chỉ dựa vào `deadlineAt` | Phải sửa `CHECK` và cách lưu dòng khóa đã đóng mà Luong Chi Bach đã chọn · không có bản ghi nào cho lời từ chối, trong khi Squad 10 yêu cầu lời từ chối được lưu trước khi CP hoàn tiền, và việc từ chối phụ thuộc đồng hồ của máy xử lý |
| D18-15 | Giữ tin trên Kafka mãi, không gửi lại · thêm thao tác tra trạng thái | Mỗi squad một broker, một bản sao, mất dữ liệu là mất kết quả mà không có đường khôi phục, và phụ thuộc cấu hình broker, consumer của squad đặt (dù ít việc code hơn, đủ cho một dự án ngắn) · thêm cặp topic và mở lại quyết định không có tra trạng thái (CP K82), Team 18 và Squad 10 đều phải sửa |
| D18-16 | Để nguyên · chặn bằng cách báo lỗi khi bấm mua lại | Provider bị thu hai lần mà thiết kế không có bước hoàn phí gói · đóng trang PayPal thì không có đường quay lại để trả hay hủy, và gói chờ chưa có order (gọi PayPal lỗi) sẽ khóa provider mãi |
| D18-17 | Giữ 10 s, dung sai 2 s | Chủ phòng chậm hơn vài giây là đơn rơi vào `OUTCOME_UNKNOWN`; Squad 10 xin nới |
| D18-18 | Coi mọi `BOOKING_NOT_FOUND` sau hạn là kết quả cuối | PP Squad 10 không lưu dòng khóa đã đóng; đồng hồ lệch quá dung sai thì create muộn vẫn thành booking sau khi bên đặt hoàn tiền |
| D18-19 | Tra theo khoảng thời gian · thêm topic tra trạng thái · nhận yêu cầu qua chat · ghi `orderId` và kết quả trong issue · gửi chi tiết qua email RMIT · repo riêng tư cho phát lại · gửi yêu cầu bằng message Kafka có kiểm SASL · trưởng nhóm squad duyệt từng issue | Bên đặt luôn biết đơn nào còn chờ · mở lại quyết định không có tra trạng thái (K82) · tin nhắn chat không chứng minh người nhờ có quyền và không để lại dấu vết trên GitHub · cả hai squad đọc được issue, repo sẽ public, lộ đơn của squad khác · chậm hơn chat và phải ghi địa chỉ email · thêm repo và quyền truy cập ở hai org · thêm topic và ACL, trái K82, không kịp M1 · chậm hơn và vẫn phải tin tài khoản GitHub |
| D18-20 | Booking Relay giữ danh sách squad nào có bảo đảm · mã lỗi riêng thay cho `BOOKING_NOT_FOUND` | Phải cấu hình trong PMS và sai khi một squad đổi cách lưu khóa · thêm mã làm phần 2 và requester phải đổi, trong khi Booking Relay không bao giờ chuyển mã của chặng này cho CP |

## 4. Trade-off và rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Vòng đối soát không dừng làm Booking Relay gửi mãi khi chủ phòng ngừng hẳn | Sau 30 phút chỉ còn khoảng 10 phút một lần; khách được chọn hủy; đó là chi phí nhỏ so với hoàn tiền nhầm |
| Hủy khi create đang chạy chậm khoảng 1 phút (D18-1) | Khách chỉ được hoàn tiền khi có outcome `CANCELLED`; CP vẫn hiện "đang chờ" |
| `BOOKING_NOT_FOUND` chỉ đúng nếu mọi máy đồng bộ giờ | Yêu cầu NTP ghi vào contract cho cả hai squad |
| Cảnh báo khóa treo (D18-6) cần alert policy trên project C, nơi chủ tài khoản C quản lý Máy 5 (CP K79); ngưỡng 30 phút chưa đo | Nhờ chủ tài khoản C và CP qua HO-M1-12 §3; thử bằng drill tắt mock chủ phòng ở GĐ5 (HO-M1-11 §5) |
| Ba bản sao (D18-7) làm PMS Integration lệch khi event tới chậm; provider đổi hồ sơ thì phải gửi lại mọi phòng đang chia sẻ | `source_version` bỏ event cũ; thiếu bản sao provider hoặc branch thì chưa gửi (SM-16). Tải thêm trên Máy 6 ước tính khoảng 0,1% ở trần contract, **chưa đo**; đã ghi ở D05 §3.2 ngày 2026-11-30 |
| Squad 10 không đồng ý một phần | Mọi điểm ghi "Proposed by Squad 9"; mock theo Forum D02 nếu Squad 10 trễ |
| D18-13 buộc Booking Relay gửi thêm một outcome cho mỗi lượt tạo, kể cả lượt thành công | Lưu trạng thái đã gửi trong bản ghi định tuyến và gửi lại tới khi được broker xác nhận; bên đặt bỏ outcome trùng theo `outcomeId` và chỉ áp dụng cái đến trước giữa câu trả lời và outcome. Đây là việc thêm cho module Booking Relay, **chưa làm thử** |
| D18-14: dòng do lệnh hủy và dòng do create quá hạn giống hệt nhau, và tên `CANCELLED` không đúng hẳn với dòng thứ hai | Hai dòng cùng một nghĩa: khóa đã đóng, không bao giờ có booking; field guide 05 §3.4 ghi rõ. Mỗi khóa quá hạn thêm một lần ghi |
| D18-15 thêm dữ liệu lưu và một công cụ gửi lại phải làm, test ở M2; gửi lại bằng tay nên bên đặt phải phát hiện và báo; tin gửi lại không có `reason` | Chỉ lưu thông điệp đã gửi, không thêm topic. Kafka giữ ít nhất 7 ngày nên gửi lại là trường hợp hiếm. Bên đặt vẫn biết kết quả và hoàn tiền đúng, chỉ thiếu lý do hiển thị |
| D18-16: muốn đổi sang đơn mới thì phải hủy đơn cũ trên trang PayPal hoặc đợi tối đa 3 giờ. Luật không bao phủ trường hợp kết quả capture không rõ rồi order bị hủy sau 3 giờ | Mở lại đúng order đang chờ nên provider luôn trả tiếp hoặc hủy được. Kết quả capture không rõ cần đối soát với PayPal trước khi hủy; chưa thiết kế |
| D18-17: chủ phòng vẫn có thể tạo booking tới 35 s sau `sentAt`, khi bên đặt đã nhận `OUTCOME_UNKNOWN`; Booking Relay phải giữ hai mốc khác nhau (10 s để chuyển lần gửi, 30 s cho chủ phòng) | Bên đặt chờ và không hoàn tiền khi chưa biết; `CREATE_RESOLVED` báo kết quả. Hai mốc ghi rõ ở mục 4.3 phần Booking và bản nháp phần Provider Portals |
| D18-18: đơn với PP Squad 10 có thể chờ lâu nếu Squad 10 chỉ trả `BOOKING_NOT_FOUND` | Khách hủy được bất cứ lúc nào; lệnh hủy theo khóa cho `CANCELLED` và bên đặt hoàn tiền. Cảnh báo khi một khóa chờ quá 30 phút (D18-6) |
| ERD 05, SM-14, SM-17 (D04) và D11 chưa đổi theo D18 | Đề nghị owner cập nhật ở HO-M1-12 §5. Phần ERD 05 và field guide 05 đã làm ở PR #102 (ERD v0.2.1, 2026-11-29); SM-14, SM-17 và D11 còn chờ owner |
| Tên lỗi lệch giữa PMS plan (`NOT_FOUND`) và bản nháp contract | ✅ Chốt `BOOKING_NOT_FOUND` (Tran Dinh Hai 2026-11-29): đúng mẫu `<ĐỐI TƯỢNG>_NOT_FOUND` và đã có trong contract Squad 9; báo Lam sửa chữ trong PMS plan · ✅ PMS plan đã sửa, `pms-master` PR #3 merge 2026-11-30 |
| Phần "booking đã tạo trước khi hết hạn vẫn đi tiếp" của PM11 là cách nhóm đọc PP-PMS-S02; giảng viên chỉ xác nhận phòng ngừng truy cập khi hết gói ([[assignment-requirements/forum-qna/discussion-03/03-interpretation\|Forum D03]]) | Ghi vào contract rõ đây là cách Squad 9 hiểu; hỏi thêm giảng viên nếu có dịp |

## 5. Tác động tới quality attributes

| Quality attribute | Tác động |
|---|---|
| Reliability | Không mất booking và không hoàn tiền nhầm khi phản hồi bị mất: đối soát cùng khóa, `deadlineAt`, ghi khóa đã hủy (INT-U02, INT-U03) |
| Availability | Gia hạn trước giữ phòng luôn hiển thị trên nền tảng đối tác |
| Consistency | Một nguồn rating (CP chủ provider), một key (`providerId`); PP chủ phòng luôn quyết định còn phòng và giá |
| Security | PMS chỉ có ACL trên `pms.*`, chỉ nhận từ Máy 5; không chở mật khẩu, thẻ, tài khoản PayPal |
| Modifiability | Mỗi team một module; contract chia phần theo team viết |

## 6. Trạng thái phê duyệt

| Hạng mục | Trạng thái |
|---|---|
| PQ-55 | ✅ CP đồng ý 2026-11-28 (K81 → K85, ghi vào PMS plan `c15733d`); Tran Dinh Hai chấp nhận 4 điều kiện · ⏳ Squad 10 |
| D18-1 → D18-4 | ✅ Tran Dinh Hai 2026-11-28 · ⏳ Squad 10 (phần chạm contract) |
| D18-5, D18-6 | ✅ Tran Dinh Hai 2026-11-29 theo review của Bách · ✅ Team 18 xác nhận D18-5 2026-11-30 (`trandat1305`, `pms-master` PR #6) · ⏳ Squad 10 |
| D18-7 → D18-12 | ✅ Tran Dinh Hai 2026-11-29 · ⏳ Luong Chi Bach review ERD · ⏳ CP, Squad 10 (phần chạm contract) |
| D18-13 | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Squad 10 |
| D18-14 | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Luong Chi Bach review SM-17, field guide 05 · ⏳ Minh review D11, D14, note C4 05 · ⏳ Squad 10 |
| D18-15 | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Luong Chi Bach, Minh review · ⏳ Team 18, Squad 10 |
| D18-16 | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Luong Chi Bach review SM-14, field guide 05 · ⏳ Minh review D11, D14, note C4 05 |
| D18-17 | ✅ Tran Dinh Hai 2026-11-30 · ⏳ Team 18 ghi dòng K mới, sửa PMS plan §5 · ⏳ Squad 10 |
| D18-18 | ✅ Tran Dinh Hai 2026-11-30 (theo K90 của Team 18) · ⏳ Squad 10 |
| D18-19 | ✅ Tran Dinh Hai 2026-11-30, bổ sung kiểm quyền 2026-12-01 · ⏳ Team 18, Squad 10 |
| D18-20 | ✅ Tran Dinh Hai 2026-12-01 · ⏳ Team 18, Squad 10 (`pms-master` PR #11) |
| Bản nháp PMS contract phần Provider Portals | 🟡 Bách review lần 1 ngày 2026-11-29 (PR #100), đã sửa theo review |

## Cấu trúc code `pms-service` (PQ-804)

**Quyết định (Tran Nhat Minh, 2026-12-27):** một Maven module, chia package theo module nghiệp vụ; mỗi module một schema và một lịch sử Flyway; ArchUnit kiểm ranh giới; thanh toán của Booking Relay đứng sau interface `PaymentRules`. Code ở [pms-service PR #4](https://github.com/RMIT-Squad-9-System-Architecture/pms-service/pull/4), chờ review.

| Lựa chọn đã loại | Vì sao |
|---|---|
| Mỗi module một Maven module | Thêm cấu hình build cho 4 team trong thời gian còn lại; ArchUnit đủ giữ ranh giới |
| Một bộ migration chung | Bốn team đánh số version đụng nhau |
| Squad 4 sửa thẳng code Booking Relay | Hai squad sửa cùng file; interface tách được việc và review |

## 🔗 Liên kết kiến thức
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[design-rationales/integration-design-rationales/03-messaging-integration-rationale|Messaging & Integration Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough|D18 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index|HO-M1-12]]
