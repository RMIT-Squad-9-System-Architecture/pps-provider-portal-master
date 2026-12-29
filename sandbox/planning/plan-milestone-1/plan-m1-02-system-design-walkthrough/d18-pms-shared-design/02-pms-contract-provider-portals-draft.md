---
id: PLAN-M1-02
design: D18
tags: [planning, milestone-1, design-walkthrough, pms, integration, contract, pps]
aliases: [PMS Contract Provider Portals Draft, D18 PMS Contract Draft]
status: Draft
created: 2026-11-28
---
# 📝 D18 - PMS contract, phần Provider Portals (bản nháp của Team 17)

> [!abstract] Tóm tắt
> Bản nháp phần **Provider Portals** của PMS contract hai squad (S1-16), do Team 17 (PP Squad 9) viết theo PMS plan 0.1 của CP (`pms-master` PR #3) và PMS Shared Design Rationale PM1 → PM13. Nội dung contract viết bằng tiếng Anh để đưa nguyên vào PMS contract sau khi Bách review trong PR D18. Mọi điểm là **đề xuất của Squad 9**, thành "Agreed" khi Squad 10 xác nhận (AGENTS của `pms-master` §3). D18-1 → D18-4 đã chốt ngày 2026-11-28, xem bảng "Quyết định D18 đã chốt". Câu trả lời PQ-55 của CP (2026-11-28, Hải chấp nhận 4 điều kiện) đã đưa vào §2 và §5.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]] · [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]

## Điểm cần duyệt (Bách review trong PR D18)

| # | Điểm | Đề xuất trong bản nháp | Ghi chú |
|---|---|---|---|
| 1 | Giá trị `squadCode` | `SQUAD-9`, `SQUAD-10` | Plan 0.1 chỉ nói "thêm `squadCode`", chưa có giá trị · ✅ Bách đồng ý 2026-11-29; với `pms.rating.snapshot` thì `squadCode` = `partnerSquadCode` (đã sửa §2) |
| 2 | `source` của envelope thêm `PMS` | `PP`, `CP`, `PMS` | Contract Squad 9 chỉ có `CP`, `PP` · ✅ Bách đồng ý 2026-11-29; `PMS` chỉ dùng trên topic `pms.*` |
| 3 | Tên lỗi mới | `SUBSCRIPTION_INACTIVE`, `LISTING_NOT_PUBLISHED`, `STALE_LISTING_VERSION`, `BOOKING_NOT_FOUND` | Theo mẫu `<ĐỐI TƯỢNG>_NOT_FOUND` của contract Squad 9. ✅ `BOOKING_NOT_FOUND` chốt 2026-11-29 (dùng lại mã có sẵn, ở PMS tra theo `pmsBookingId`), thay cho `NOT_FOUND` của PMS plan · ✅ Bách đồng ý 2026-11-29 |
| 4 | Quote qua PMS không có giảm giá Premium | `discount` luôn `null` | Theo PM6: PMS không mang giảm giá Premium · ✅ Bách đồng ý 2026-11-29 |
| 5 | D18-1 → D18-4 | ✅ D18-1 (§5.1, §5.3), D18-2 (§3, §6), D18-3 (§4.1, §7) chốt 2026-11-28. D18-4 (§5.2) viết theo PQ-13, PQ-43 đã chốt từ trước | Không còn điểm để trống · ✅ Bách đồng ý cả D18-1 → D18-4, xác nhận 2026-11-30 (Tran Dinh Hai ghi lại; câu trả lời ngày 2026-11-29 ở dòng này ghi trùng nội dung dòng 4) |
| 6 | PQ-55 | ✅ Đã đưa câu trả lời của CP vào §2, §5.2, §5.3, §5.5 | CP đồng ý 2026-11-28, Hải chấp nhận 4 điều kiện; chờ Squad 10 · ✅ Bách đã đối chiếu K81 → K85 ngày 2026-11-29: khớp |
| 7 | Mã lỗi `BOOKING_IN_PROGRESS` | `retryable` true, dùng khi lệnh hủy tới lúc create của cùng khóa đang chạy | Theo D18-1 · ✅ Bách đồng ý 2026-11-29 |
| 8 | Gia hạn được mở từ 30 ngày trước hạn | 30 ngày | Con số đề xuất trong D18-3, đổi được · ✅ Bách đồng ý, chốt 30 ngày 2026-11-29 |

## Quyết định D18 đã chốt

| # | Câu hỏi | Kết quả | Vì sao | Ai chốt |
|---|---|---|---|---|
| D18-1 | Lệnh hủy từ PMS tới đúng lúc PP đang tạo booking cho cùng khóa (`pms_forwarded_booking` đang `RECEIVED`) | **Trả `BOOKING_IN_PROGRESS` (`retryable` true), không đổi gì; PMS gửi lại trong vòng đối soát.** Báo giá không tạo bản ghi (SM-17 T5) | Cách "semantic lock, fail and retry" của saga: đúng khi bên gửi chắc chắn thử lại, và PQ-55 đã ghi vòng đối soát không bao giờ tự dừng. Không phải thêm cột hay trạng thái vào ERD. Đã loại: ghi nhận ngay rồi tự hủy khi tạo xong (phải thêm cột `cancel_requested_at`, sửa ERD); chờ tạo xong trong cùng request (dễ vượt mốc 3 s của PMS) | Tran Dinh Hai 2026-11-28 |
| D18-2 | Rating của khách squad đối tác gửi về PP (`pms.rating.snapshot`) tính theo provider hay theo phòng | **Theo provider**: key `providerId`, mỗi provider một bản tóm tắt cho mỗi squad đối tác | SRS và contract Squad 9 định nghĩa review là của cả provider, "Room" chỉ là một tiêu chí chấm điểm, nên không có rating của một phòng. Khớp D06 §7 (key `providerId`) và PMS plan 0.1 của CP ("rating summaries of shared providers"); mỗi provider một message. Đã loại: theo phòng (phải chép cùng một số cho mọi phòng, hoặc Squad 10 tự tính theo phòng, trái SRS); cả hai (phức tạp nhất). Đây cũng là câu trả lời cho câu Minh mở ở PR #92 (PQ-63, Minh đề xuất đổi thành PQ-65) | Tran Dinh Hai 2026-11-28 |
| D18-3 | Gia hạn gói PMS thế nào để phòng không bị gỡ khỏi PMS lúc gói cũ hết hạn | **Mua trước gói nối tiếp**: trong 30 ngày cuối được mua gói năm sau; gói mới bắt đầu ngày sau khi gói cũ hết; thanh toán xong PP gửi lại listing với `subscriptionValidTo` mới | Không có khoảng hở, khách đối tác vẫn thấy phòng. Không đổi ERD vì bảng đã cho một provider nhiều gói; đúng quy ước Q4 và ghi chú "gia hạn = gói mới" của D04. Đã loại: kéo dài chính gói đang có (trái ghi chú của D04, lịch sử từng năm chỉ còn trong bảng payment); giữ như cũ (phòng bị gỡ rồi đăng lại, booking mới bị chặn trong khoảng hở) | Tran Dinh Hai 2026-11-28 |
| D18-4 | 🔁 Đã được thay bằng `OWNER_COLLECTED` (contract PMS phần 4 (bản 18/12)); phần dưới là bản nháp cũ. `PARTNER_COLLECTED` trong PMS contract nghĩa là gì | Squad gửi booking đã thu tiền; PP chủ phòng giữ phòng, ghi booking, không đụng tới tiền (không escrow, không PayPal, không hoàn tiền), giữ `total` để lễ tân xem; luật hủy theo squad thu tiền; hai squad tự thanh toán với nhau ngoài sandbox | Không phải quyết định mới: chép từ PQ-13 (2026-11-24), PQ-43 (2026-11-25, Rationale 03 R15) và PMS plan 0.1 §7 sang contract | Đã chốt ở PQ-13, PQ-43 |
| D18-5 | Lệnh hủy khi chưa biết kết quả nhận `BOOKING_NOT_FOUND` thì PMS báo CP outcome nào | **`CANCELLED`** (`cancelledBy` `CUSTOMER`, `bookingId` `null`) | Đúng việc khách đã làm; CP đã coi hủy là trường hợp được hoàn tiền (K84), không phải sửa định nghĩa `FAILED` của PMS plan. Đã loại: `FAILED` (CP phải sửa định nghĩa, khách tự hủy lại thấy "thất bại"). ✅ Team 18 xác nhận 2026-11-30 (`trandat1305`, `pms-master` PR #6) | Tran Dinh Hai 2026-11-29 (Bách hỏi ở PR #100) |
| D18-6 | Vòng đối soát không tự dừng, làm sao biết khóa treo | **Cảnh báo từ log**: mỗi lần hỏi lại ghi một dòng log có khóa, số lần hỏi, thời gian đã chờ (không có dữ liệu khách); Cloud Logging phát cảnh báo khi có dòng log với thời gian chờ quá 30 phút | Dùng lại cách cảnh báo từ log của Rationale 09 (đang dùng cho DLT), không thêm metric hay code export; 30 phút trùng mốc CP hiện "chờ hoặc hủy". Đã loại: chỉ ghi log (khóa treo âm thầm, điều Bách lo); metric và cảnh báo 30 phút (thêm metric và code export ở M2); cảnh báo từ 10 phút (trong 30 phút đầu hỏi lại mỗi phút là bình thường nên dễ báo nhầm). Cần chủ tài khoản C tạo alert policy trên project C (Máy 5, CP K79) | Tran Dinh Hai 2026-11-29 (Bách đề nghị ở PR #100) |
| D18-7 | PMS Integration lấy dữ liệu đăng phòng ở đâu, và dữ liệu phòng khi gói vừa kích hoạt (PQ-64) | **Giữ 3 bản sao**: mọi provider, mọi branch, và phòng đã bật chia sẻ (có gói hay chưa) | `pp.catalogue.listing-changed` chỉ chở `providerId`, `branchId`. Có sẵn dữ liệu cả khi phòng đổi lẫn khi gói kích hoạt, cùng mẫu với Search, Booking. Đã loại: đọc lại topic khi kích hoạt (phải quét cả topic); Catalogue chép dữ liệu provider vào event phòng (Catalogue không sở hữu hồ sơ, đổi event Search và Booking đang dùng). Tải thêm trên Máy 6 ước tính khoảng 0,1% (chưa đo) | Tran Dinh Hai 2026-11-29 (Bách giao ERD, data model) |
| D18-8 | Lưu báo giá cho khách squad đối tác ở đâu | **Dùng chung `booking_quote`**; booking qua PMS có `quote_id` | Contract hai squad yêu cầu dùng giá đã lưu theo `quoteId`, nhận quote hết hạn nếu tiền được thu trước hạn. Đã loại: bảng `partner_quote` riêng (gần trùng bảng cũ); tính lại giá khi đặt (trái contract, giá có thể lệch số khách đã trả) | Tran Dinh Hai 2026-11-29 |
| D18-9 | Lệnh hủy tới sau khi khách đã trả phòng | **Từ chối `BOOKING_ENDED`** khi hôm nay (giờ branch) đã qua `checkOut` | Không hủy được kỳ ở đã xong dù luật bên squad thu tiền lỏng; khớp phần Booking của CP (`pms-master` PR #6). Đã loại: nhận mọi lệnh hủy; chặn từ ngày nhận phòng (áp luật Squad 9 lên Squad 10) | Tran Dinh Hai 2026-11-29 |
| D18-10 | Tên mã lỗi khi chủ phòng không có booking cho khóa được hỏi | **Giữ `BOOKING_NOT_FOUND`** ở chặng PMS ↔ chủ phòng, khóa `pmsBookingId` | Đúng mẫu `<ĐỐI TƯỢNG>_NOT_FOUND`, đã có trong D18. Phần Booking của CP dùng cùng tên ở chặng Customer Portal với khóa `orderId`, nên mỗi phần ghi rõ chặng. Đã loại: `NOT_FOUND` (quá chung); `BOOKING_NOT_CREATED` (cả hai bên phải sửa) | Tran Dinh Hai 2026-11-29 |
| D18-11 | Booking Relay có giữ thông tin khách không | **Chỉ giữ khi còn có thể phải gửi lại create; có kết quả cuối thì xóa** | Giữ dữ liệu cá nhân ít nhất (BE-M05); thông tin vẫn còn ở chủ phòng và squad đặt. Đã loại: giữ thêm 30 ngày; không xóa | Tran Dinh Hai 2026-11-29 (CP hỏi ở `pms-master` PR #6 mục 12.6) |
| D18-12 | Bản ghi thanh toán giữa hai squad | **Đồng ý đề xuất của CP, sửa điều kiện**: `NOT_DUE` khi booking bị từ chối **hoặc bị hủy** | Không có message nào báo cho PMS rằng tiền đã hoàn; squad thu tiền phải hoàn mỗi khi hủy. Đã loại: chỉ lưu số liệu, không có trạng thái; không ghi gì | Tran Dinh Hai 2026-11-29 (CP hỏi ở `pms-master` PR #3 ngày 28/11) |
| D18-13 | Booking Relay kết thúc một lượt tạo booking thế nào (K88 của CP) | **Mỗi lượt đúng một outcome `CREATE_RESOLVED`**, kể cả khi đã trả lời kịp hoặc bị từ chối | Bên đặt mất câu trả lời vẫn nhận được kết quả; khớp phần Booking của CP. Đã loại: chỉ gửi sau `OUTCOME_UNKNOWN` (đơn mất câu trả lời có thể chờ mãi); để mở khi gửi Squad 10 | Tran Dinh Hai 2026-11-30 |
| D18-14 | Create tới khi đã qua `deadlineAt` mà PP chưa có gì cho khóa: có lưu lời từ chối không | **Lưu dòng khóa đã đóng (như dòng của lệnh hủy ở SM-17 T8), commit rồi mới trả `BOOKING_NOT_FOUND`** | Lời từ chối không còn phụ thuộc đồng hồ; mỗi `pmsBookingId` một dòng nên không thể vừa từ chối vừa tạo booking. Không đổi ERD hay `CHECK`. Đã loại: lưu dòng `REJECTED` (phải sửa `CHECK`); giữ nguyên (chỉ dựa vào `deadlineAt`) | Tran Dinh Hai 2026-11-30 (Squad 10 hỏi ở `pms-master` PR #6) |
| D18-15 | Bên đặt ngừng lâu, Kafka đã xóa outcome thì lấy lại bằng cách nào (Squad 10 hỏi) | **`pms.booking.outcome` giữ tin ít nhất 7 ngày; Booking Relay lưu mỗi outcome đã gửi cùng bản ghi định tuyến và gửi lại cùng `outcomeId` khi bên đặt yêu cầu** (người vận hành Team 17 chạy). Bản lưu không giữ chữ tự do (`reason`, `booking.cancellationReason`) | Trả lời được cả hai câu: giữ bao lâu và ai gửi lại. Bên đặt đã phải bỏ `outcomeId` trùng nên không hoàn tiền hai lần; không thêm topic. Đã loại: giữ tin trên Kafka mãi, không gửi lại; thêm thao tác tra trạng thái | Tran Dinh Hai 2026-11-30 (Squad 10 hỏi ở `pms-master` PR #6) |
| D18-16 | Provider tạo hai đơn mua gói rồi trả cả hai thì bị thu hai lần: có chặn không | **Chặn: mỗi provider chỉ có một gói `PENDING_PAYMENT`; bấm mua lại thì mở lại order đó** (hủy được trên trang PayPal, hoặc order tự hủy sau 3 giờ) | Không tạo được đơn thứ hai, và "tối đa một gói nối tiếp" trở thành luật được giữ. Không đổi cột hay hình ERD. Đã loại: để nguyên (thiết kế không có bước hoàn phí gói) | Tran Dinh Hai 2026-11-30 |
| D18-17 | `deadlineAt` trên chặng PMS → PP chủ phòng dài bao lâu (Team 18 đề xuất ở `pms-master` PR #6 theo yêu cầu của Squad 10) | **`sentAt` của lần gửi + 30 s, dung sai lệch giờ 5 s** (trước là 10 s và 2 s). PMS vẫn chỉ chuyển cho chủ phòng lần gửi còn trong 10 s kể từ `sentAt` của nó | Chủ phòng chậm vẫn tạo được booking trong hạn, bớt đơn `OUTCOME_UNKNOWN`. Phía bên đặt không đổi (chờ 10 s, tối đa 4 lần, PMS trả lời trong 7 s). Lần hỏi lại đầu tiên sau khoảng 1 phút, khi 35 s đã qua, nên thời gian tới `FAILED` không đổi. Đã loại: giữ 10 s, 2 s | Tran Dinh Hai 2026-11-30 (đồng ý đề xuất của Team 18) |
| D18-18 | Khi nào `BOOKING_NOT_FOUND` của chủ phòng là kết quả cuối (Team 18 K90) | **Chỉ khi chủ phòng bảo đảm không create nào còn commit được cho khóa đó.** PP Squad 9 bảo đảm bằng dòng khóa đã đóng (D18-14), nên Booking Relay kết thúc bằng `FAILED` `NOT_CREATED`. Với `BOOKING_NOT_FOUND` trơn của PP Squad 10, Booking Relay giữ `OUTCOME_UNKNOWN` và gửi lại create với cùng `pmsBookingId` và `deadlineAt` cũ theo nhịp đối soát, tới khi có kết quả chắc chắn: `CREATED`, hoặc `CANCELLED` khi khách hủy | PP Squad 10 không lưu dòng khóa đã đóng; đồng hồ lệch quá dung sai thì create muộn vẫn có thể thành booking sau khi bên đặt đã hoàn tiền. Lần hỏi lại mang `deadlineAt` cũ nên không tạo được booking. Đã loại: coi mọi `BOOKING_NOT_FOUND` sau hạn là kết quả cuối | Tran Dinh Hai 2026-11-30 (xác nhận K90 của Team 18) |
| D18-19 | Gửi lại outcome bị mất (D18-15) tra theo gì, không thấy thì trả lời gì | **Squad đặt báo `squadCode` qua issue ở `pms-master` và danh sách `orderId` bị mất qua chat riêng Microsoft Teams (bổ sung bên dưới). Người vận hành Booking Relay tra bản ghi định tuyến, kể cả bảng lưu trữ, và gửi lại mọi outcome đã lưu của đơn đó với `outcomeId` cũ.** Không thấy outcome thì báo một trong ba: có bản ghi nhưng create chưa có kết quả cuối (đối soát vẫn chạy rồi gửi `CREATE_RESOLVED`); không có bản ghi và xác minh được là Booking Relay chưa từng nhận create của đơn đó; hoặc dữ liệu đang có không chứng minh được hai trường hợp trên (ví dụ dữ liệu của PMS vừa khôi phục từ bản sao lưu cũ hơn đơn đó). Cả ba câu trả lời không phải kết quả cuối của đơn: không gửi gì, và bên đặt không được tự hoàn tiền chỉ vì câu trả lời này (Team 19 đề nghị 2026-11-30). Bổ sung 2026-12-01 (Team 19 yêu cầu ở `pms-master` PR #6): mỗi squad ghi 1 đến 2 người được nhờ cho `squadCode` của mình, bằng tài khoản GitHub và tên tài khoản RMIT trên Microsoft Teams, trong một bảng ở mục 10 phần Booking; dòng của squad nào chỉ sửa qua PR có người của squad đó duyệt. Người trong danh sách mở issue ở `pms-master` chỉ ghi `squadCode` và mã tham chiếu của yêu cầu, không ghi `orderId`; danh sách `orderId` gửi qua chat riêng Microsoft Teams với người vận hành. Trước khi tra, gửi lại hay trả lời, người vận hành kiểm người mở issue và người nhắn Teams cùng là một người trong danh sách; không phải thì chỉ trả lời là không có quyền với `squadCode` đó, không nói gì về đơn. Kết quả từng đơn (`orderId`, `outcomeId`, câu trả lời khi không thấy) chỉ gửi trong chat Teams đó; issue đóng bằng một câu chung "đã xử lý", vì repo cả hai squad đều đọc được và sẽ public trước hạn nộp | Bên đặt luôn biết đơn nào còn chờ, nên không cần tra theo khoảng thời gian; không thêm topic tra trạng thái (K82). Bên đặt làm gì với câu "không có bản ghi" là luật của Team 18 (K89). Một issue hay tin nhắn chỉ chở yêu cầu, không chứng minh người nhờ có quyền; issue giữ dấu vết của yêu cầu, còn chat riêng Teams (tài khoản RMIT gắn với người thật, chỉ hai bên đọc) giữ chi tiết đơn để squad khác không biết đơn có tồn tại hay không | Tran Dinh Hai 2026-11-30 (xác nhận mục 10 phần Booking của Đạt); bổ sung kiểm quyền Tran Dinh Hai 2026-12-01 |
| D18-20 | Câu trả lời nào trên chặng PMS → PP chủ phòng mang bảo đảm "không create nào còn commit được" (phần 2 của PMS contract, điểm mở 3) | **`BOOKING_NOT_FOUND` có `error.details.keyClosed` = `true`.** PP chủ phòng chỉ đặt cờ này sau khi đã commit dòng khóa đã đóng cho `pmsBookingId` (D18-14). PP Squad 9 luôn gửi cờ này. Không có cờ (hoặc `false`) là `BOOKING_NOT_FOUND` trơn: Booking Relay giữ chưa biết và hỏi tiếp (D18-18). Cũng áp cho lệnh hủy tới trước create: Booking Relay chỉ báo `CANCELLED` (`bookingId` `null`) khi `BOOKING_NOT_FOUND` có cờ; không cờ, không trả lời hay `BOOKING_IN_PROGRESS` thì lệnh hủy vẫn chờ, đối soát tiếp, không hoàn tiền (Team 19 yêu cầu 2026-12-01). Khi đó create còn chưa có kết quả kết thúc bằng một `CREATE_RESOLVED` `FAILED` với `failureCode` `CANCELLED` (không phải `NOT_CREATED`); create đã `CREATED` thì giữ kết quả và lệnh hủy xử lý như bình thường; bên đặt chỉ hoàn tiền một lần dù thứ tự nào (Team 18 đề xuất, Team 19 ủng hộ, 2026-12-01). Cờ áp cho cả lời từ chối create (ví dụ `SUBSCRIPTION_INACTIVE` cho một lần gửi lại): lời từ chối một lần gửi lại của khóa đã chuyển đi chỉ là kết quả cuối khi có cờ, không có thì Booking Relay đối soát tiếp; PP Squad 9 luôn gửi vì lưu dòng `REJECTED` trước khi trả lời (Team 18, Team 19 yêu cầu; `pms-master` PR #11, commit `c8b51d9`). | Cờ đi theo từng câu trả lời nên PMS không phải giữ danh sách squad nào có bảo đảm; squad đổi cách lưu khóa thì chỉ đổi cờ. Ghi trong phần 3 của PMS contract, [`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11) | Tran Dinh Hai 2026-12-01 · ⏳ Team 18, Squad 10 |

## Đề nghị cập nhật tài liệu của người khác

D18 không sửa tài liệu của Minh, Bách. Danh sách đề nghị, gồm bảng chuyển trạng thái đề nghị thêm vào SM-14 và SM-17, chỉ giữ ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/01-d18-pms-shared-design-handoff#5. Đề nghị cập nhật tài liệu của người khác|HO-M1-12 §5]] để không lệch giữa hai nơi (Bách review 2026-11-29).

---

## PMS contract, part "Provider Portals" (draft 0.1 by Squad 9 Team 17)

Status: **Proposed by Squad 9.** The contract text of this part is now part 3 of the PMS contract in [`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11) (2026-12-01); keep the two in step. Team 18 (CP Squad 9) accepted PM1 to PM13 on 2026-11-25 (PMS plan 0.1). Squad 10 has not reviewed it yet. A point becomes **Agreed** only when both squads confirm it.

### 1. Scope

This part covers every message between a Provider Portal (PP) and the PMS, in both squads:

| Operation | From | To | PMS module (builder) | Requirement |
|---|---|---|---|---|
| Publish or update a shared room | PP | PMS | Listing Publication (Squad 10 PP) | PP-PMS-S02, BE-U09, Forum D02 §1b |
| Withdraw a shared room | PP | PMS | Listing Publication | PP-PMS-S02 |
| Quote a room for a partner customer | PMS | owning PP | Booking Relay (Squad 9 PP) | BE-U09, INT-U01 |
| Create a partner booking | PMS | owning PP | Booking Relay | PP-BOOK-S02, BE-U09 |
| Cancel a partner booking | PMS | owning PP | Booking Relay | PP-BOOK-S02 |
| Receptionist decision, one-way | owning PP | PMS | Booking Relay | PP-BOOK-S02 |
| Partner rating summary, one-way | PMS | owning PP | Rating Sharing (Squad 10 CP) | PP SRS §1, PP-PMS-S02 |

The Customer Portal parts (`pms.search.*`, `pms.booking.*`, `pms.rating.summaries`, `pms.rating.reviews`) are written by Team 18 and the Squad 10 CP team.

### 2. Conventions

- **Brokers (PM4).** The PMS is a client of the Kafka broker on Machine 4 of each squad. A PP connects only to its own squad's broker. On each broker the PMS has its own SASL/SCRAM user over TLS, with ACLs only on `pms.*` topics, accepted only from Machine 5's address (Team 18 condition).
- **Topic names.** `pms.<domain>.<action>.request` and `.response` for a request and its response; one topic for a one-way message.
- **Envelope.** Every message uses the envelope of the squad contracts (Squad 9 contract `00-conventions.md` §8.2) with two changes:

| Field | Type | Rule |
|---|---|---|
| `source` | string, `PP`, `CP` or `PMS` | Producer |
| `squadCode` | string, `SQUAD-9` or `SQUAD-10` | Squad of the producer. When the PMS produces, the squad whose request or data it carries; on `pms.rating.snapshot` this equals `partnerSquadCode` |
| `deadlineAt` | timestamp, `pms.reservation.create.request` and `pms.reservation.cancel.request` only | `sentAt` of the requesting CP's attempt that the PMS is forwarding, plus 30 s (D18-17; 10 s before 2026-11-30). The PMS keeps the same value when it resends to the owning PP, also on reconciliation resends (PQ-55, D18-18) |

- **Correlation.** The `correlationId` stays the same across both hops, from the requesting CP to the owning PP and back (PM4).
- **Timing (PM5, PQ-55).** The requesting CP waits 10 s for each attempt and sends at most 4 attempts, resending after 2, 4 and 8 s, as in the squad contract (§8.3). Every attempt has its own deadline (`deadlineAt`, `sentAt` + 30 s, D18-17). The PMS forwards an attempt only while it is within 10 s of its `sentAt`. The PMS waits **3 s** for the owning PP and resends once after 1 s (7 s in total). For quotes and listings, the message then goes to `<topic>.dlt`; a create or cancel whose result is not known goes to reconciliation instead (§5.5). A receptionist's decision is outside this window and arrives later as `pms.reservation.outcome`.
- **Clocks.** Every machine of both squads that produces or consumes `pms.*` messages keeps its clock in sync through NTP, because the owning PP allows only 5 s of clock skew on `deadlineAt` (PQ-55, D18-17).
- **PP → PMS requests** (publish, withdraw) follow the squad contract rule: wait 10 s, resend after 2, 4 and 8 s with the same `correlationId`.
- **Idempotency.** The responder handles each `correlationId` once and sends the stored response again for a resend. Business keys: `roomId` and `listingVersion` for listings, `pmsBookingId` for bookings, `outcomeId` for outcomes.
- **Shared types.** `Money`, `CityRef`, `RoomType`, `ProviderCategory`, `Amenity`, `BookingStatus` and `CancelledBy` keep their meaning from the squad contracts. Every price is in `USD`.
- **Data never sent through the PMS:** passwords, login email or phone of a provider, passports, birthdays, card data, PayPal accounts, Premium discounts (PM6, PM7).
- **Guest data in the PMS (D18-11).** The Booking Relay keeps the guest fields of a create only while it may still have to send that create to the owning PP again (§5.5). It erases them once the final result is known. Its routing record keeps no guest data.

### 3. Topics

| Topic | Producer | Consumer | Key | Payload |
|---|---|---|---|---|
| `pms.listing.publish.request` | PP | PMS | `roomId` | `SharedListing` |
| `pms.listing.publish.response` | PMS | PP | `roomId` | `ListingAck` |
| `pms.listing.withdraw.request` | PP | PMS | `roomId` | `ListingWithdrawal` |
| `pms.listing.withdraw.response` | PMS | PP | `roomId` | `ListingAck` |
| `pms.reservation.quote.request` | PMS | owning PP | `roomId` | `PartnerQuoteRequest` |
| `pms.reservation.quote.response` | owning PP | PMS | `roomId` | `Quote` |
| `pms.reservation.create.request` | PMS | owning PP | `pmsBookingId` | `PartnerBookingRequest` |
| `pms.reservation.create.response` | owning PP | PMS | `pmsBookingId` | `PartnerBooking` |
| `pms.reservation.cancel.request` | PMS | owning PP | `pmsBookingId` | `PartnerCancellationRequest` |
| `pms.reservation.cancel.response` | owning PP | PMS | `pmsBookingId` | `PartnerBooking` |
| `pms.reservation.outcome` | owning PP | PMS | `pmsBookingId` | `PartnerBookingOutcome` |
| `pms.rating.snapshot` | PMS | owning PP | `providerId` | `PartnerRatingSnapshot` |

On each squad's broker, the consumer of a topic creates it, with 3 partitions (rule 8.4 of Squad 9's contract, the same rule as the Customer Portal search part). Squad 10 has not confirmed this for the topics above.

### 4. Listings

#### 4.1 Publish or update (`SharedListing`)

The PP sends a room only while its provider's PMS subscription is active (PP-PMS-S02). It sends the full static record again with a higher `listingVersion` whenever the room, its branch or its provider's public profile changes.

| Field | Type | Required | Rule |
|---|---|---|---|
| `roomId` | string (UUID) | yes | ID of the room in the owning PP |
| `listingVersion` | integer | yes | Increases on every change; the PMS keeps the highest version and ignores older ones |
| `provider` | object | yes | `providerId` (UUID), `name`, `category` (`ProviderCategory`), `logoUrl` (public URL or null), `description` (public, up to 2,000 characters, empty string when none), `publicContact.website` (URL or null), `publicContact.phone` (E.164 or null). Only public data; never the login email or phone, or payment data |
| `branch` | object | yes | `branchId`, `name`, `address`, `city` (`CityRef`, PM12) |
| `name` | string | yes | Room name |
| `roomType` | `RoomType` | yes | |
| `description` | string | yes | Room description, up to 2,000 characters, empty string when none. UTF-8; names may be in Thai or another local script (PQ-51) |
| `maxGuests` | integer | yes | Adults plus children one room can hold |
| `amenities` | array of `Amenity` | yes | |
| `imageUrls` | array of string | yes | 1 to 10 public URLs that do not expire; the first is the cover. The owning PP does not publish a room that has no image yet |
| `basePricePerNight` | `Money` | yes | Base price, without any discount |
| `totalRooms` | integer | yes | Total rooms of this type; not availability for a stay (PM6) |
| `subscriptionValidTo` | date | yes | Last day of the provider's paid PMS subscriptions, so the PMS can check it on every operation (PM10). When the provider has already paid the next year (§7), it is the last day of that next year. An ISO-8601 date, read in the time zone of `branch.city.timeZone`: the subscription covers the whole day and ends at 00:00 the next day |

Response `ListingAck`

| Field | Type | Rule |
|---|---|---|
| `roomId` | string (UUID) | |
| `pmsListingId` | string | ID given by the PMS, stable for the room |
| `listingVersion` | integer | Version the PMS now holds |
| `state` | `PUBLISHED` or `WITHDRAWN` | |

Errors: `STALE_LISTING_VERSION` (`retryable` false) when the PMS already holds a higher version; `SUBSCRIPTION_INACTIVE` (`retryable` false) when `subscriptionValidTo` is in the past.

**Only the latest request counts.** The PP applies a `ListingAck` or an error only when it answers its latest request for that room (matched by `correlationId`). An answer to an older version, including `STALE_LISTING_VERSION`, is dropped. When the room, its branch or its provider changes while a publication is not acknowledged yet, the PP sends the new record with a higher `listingVersion`.

```json
{
  "roomId": "e6a2d9c4-1f7b-4e3a-8c5d-2b9f0a7e4c16",
  "listingVersion": 7,
  "provider": {
    "providerId": "0b7f4c2e-5d1a-4e8b-9c3f-6a2d8e1b7f40",
    "name": "Saigon Riverside Hotel",
    "category": "HOTEL",
    "logoUrl": "https://img.example.com/providers/0b7f4c2e/logo.webp",
    "description": "Riverside hotel in District 1.",
    "publicContact": { "website": "https://saigon-riverside.example", "phone": "+842838000000" }
  },
  "branch": {
    "branchId": "5c1e8a7d-2f4b-4d6e-9a3c-7b0d1e5f2a84",
    "name": "Saigon Riverside Hotel - District 1",
    "address": "12 Ton Duc Thang, District 1",
    "city": { "cityCode": "VN-SGN", "name": "Ho Chi Minh City", "countryCode": "VN", "timeZone": "Asia/Ho_Chi_Minh" }
  },
  "name": "Deluxe Double",
  "roomType": "DOUBLE_BED",
  "description": "Double room with a river view",
  "maxGuests": 2,
  "amenities": ["FREE_WIFI", "PRIVATE_BATHROOM", "AIR_CONDITIONING"],
  "imageUrls": ["https://img.example.com/rooms/e6a2d9c4/1.jpg"],
  "basePricePerNight": { "currency": "USD", "value": "45.00" },
  "totalRooms": 10,
  "subscriptionValidTo": "2027-11-27"
}
```

#### 4.2 Withdraw (`ListingWithdrawal`)

| Field | Type | Required | Rule |
|---|---|---|---|
| `roomId` | string (UUID) | yes | |
| `listingVersion` | integer | yes | Higher than the last published version |
| `reason` | `PROVIDER_UNSHARED`, `ROOM_ARCHIVED` or `SUBSCRIPTION_ENDED` | yes | |

A provider that is disabled or deleted is sent as `PROVIDER_UNSHARED` for each of its rooms; an archived branch is sent as `ROOM_ARCHIVED` for each of its rooms.

Withdrawing stops new quotes and bookings for the room. Bookings already made continue (PM11).

### 5. Partner bookings

A customer of the requesting squad books a room of the owning squad. The requesting squad collects the payment on its own portal; the owning PP holds the rooms and records the booking without escrow (PM13, PQ-13).

#### 5.1 Quote (`PartnerQuoteRequest` → `Quote`)

| Field | Type | Required | Rule |
|---|---|---|---|
| `pmsListingId` | string | yes | |
| `roomId` | string (UUID) | yes | |
| `checkIn`, `checkOut` | date | yes | Same rules as the squad contract (at most 30 nights, `checkIn` not before today in the branch time zone) |
| `quantity` | integer | yes | 1 to 20 |

Response `Quote`

| Field | Type | Rule |
|---|---|---|
| `quoteId` | string (UUID) | Issued and stored by the owning PP |
| `roomId` | string (UUID) | |
| `checkIn`, `checkOut` | date | |
| `nights` | integer | |
| `quantity` | integer | |
| `pricePerNight` | `Money` | Base price |
| `subtotal` | `Money` | `pricePerNight` x `nights` x `quantity` |
| `discount` | null | Always null, because the PMS never carries Premium status (PM6) |
| `total` | `Money` | Equal to `subtotal` |
| `expiresAt` | timestamp | 15 minutes after the quote is created |

The Booking Relay adds the owning `squadCode` when it answers the requesting CP. A quote does not hold rooms.

Errors: `ROOM_NOT_FOUND`, `LISTING_NOT_PUBLISHED`, `SUBSCRIPTION_INACTIVE`, `INVALID_DATE_RANGE`, `INVALID_QUANTITY`, `NOT_ENOUGH_ROOMS`, `BOOKING_UNAVAILABLE` (`retryable` true, see §5.2).

**The owning PP stores the quote (D18-8).** The create of §5.2 uses the stored price and dates of this `quoteId`. A quote creates no forwarded-booking record in the PMS Integration Service (SM-17 T5, D18-1); the booking service keeps the quote.

#### 5.2 Create (`PartnerBookingRequest` → `PartnerBooking`)

| Field | Type | Required | Rule |
|---|---|---|---|
| `pmsBookingId` | string | yes | Given by the PMS; the owning PP creates at most one booking per value |
| `quoteId` | string (UUID) | yes | From 5.1; the owning PP uses its stored price |
| `roomId` | string (UUID) | yes | Same as the quote |
| `checkIn`, `checkOut` | date | yes | Same as the quote |
| `quantity` | integer | yes | Same as the quote |
| `requestingSquadCode` | string | yes | Squad whose customer books |
| `guest` | object | yes | `fullName`, `email`, `phone`, `countryCode` only (PM7) |
| `adults`, `children` | integer | yes | Guest counts; `adults` at least 1; `quantity` at most `adults` + `children` |
| `payment` | object | yes | `mode` `PARTNER_COLLECTED`, `status` `CAPTURED`, `collectedBySquadCode`, `amount` (`Money`, equal to the quote `total`), `capturedAt` (timestamp the requesting squad's gateway confirmed the capture). See "`PARTNER_COLLECTED`" below |

Response `PartnerBooking`

| Field | Type | Rule |
|---|---|---|
| `pmsBookingId` | string | |
| `bookingId` | string (UUID) | Booking ID in the owning PP |
| `status` | `BookingStatus` | `PENDING_APPROVAL` after create |
| `roomId` | string (UUID) | |
| `checkIn`, `checkOut` | date | |
| `quantity`, `adults`, `children` | integer | |
| `total` | `Money` | The quote `total` |
| `cancelledBy` | `CancelledBy` or null | |
| `cancellationReason` | string or null | Up to 500 characters |
| `createdAt`, `updatedAt` | timestamp | |

For its answer to the requesting CP, the Booking Relay adds the CP's `orderId`, the owning `squadCode`, and `provider`, `branch` and `roomName` from the PMS copy of the listing.

Errors, all with `retryable` false: `QUOTE_NOT_FOUND`; `QUOTE_EXPIRED`, only when `payment.capturedAt` is after the quote's `expiresAt` (a quote that expired after the capture is still accepted, and so is a capture at exactly `expiresAt`); `QUOTE_MISMATCH` (room, dates or quantity differ from the quote); `QUANTITY_EXCEEDS_GUESTS`; `PAYMENT_NOT_COMPLETED` (`mode` or `status` is wrong); `PAYMENT_AMOUNT_MISMATCH`; `NOT_ENOUGH_ROOMS`; `LISTING_NOT_PUBLISHED`; `SUBSCRIPTION_INACTIVE` (subscription ended before the booking was created, PM11).

**Codes on the Customer Portal leg.** The Booking Relay passes these codes on to the requesting CP, except `LISTING_NOT_PUBLISHED` and `SUBSCRIPTION_INACTIVE`, which it answers as `ROOM_NOT_FOUND`, the code the Customer Portal part uses for a room that is no longer shared.

**No result in time.** On the quote, create and cancel topics the owning PP may answer `BOOKING_UNAVAILABLE` with `retryable` true when it has no result inside its time budget. For a quote the Booking Relay passes it on. For a create or a cancel it counts as no result: the Booking Relay resends within its 7 s window and then reconciles (§5.5). It never turns it into `FAILED`.

**`PARTNER_COLLECTED` (D18-4).** A payment mode defined in this PMS contract, not in the squad contracts. It means:
- The requesting squad has already collected the payment, into its own PayPal platform account, before it sends the create.
- The owning PP holds the rooms and records the booking, but moves no money: no escrow, no PayPal call, no release on the check-in day, no refund on a cancel. It keeps `total` only so the receptionist can see the price of the stay.
- When the booking is rejected or cancelled, the requesting squad refunds its own capture (PM13).
- Cancellation follows the rules of the squad that collected the payment (PQ-13), with one limit set by the owning PP: a stay that has ended cannot be cancelled (§5.3, D18-9).
- No money reaches the owning squad's provider inside the system, because the PMS never carries PayPal accounts. The two squads settle outside the sandbox, from the settlement record of §8. Only the transfer itself is a known limitation (PMS plan 0.1 §7).

**Rules of the owning PP (PQ-55, agreed by Team 18 on 2026-11-28):**
- It creates nothing after `deadlineAt`, allowing 5 s of clock skew (D18-17). A request that arrives later still receives the stored result of an earlier attempt with the same `pmsBookingId`.
- A resend with the same `pmsBookingId` never creates a second booking: the owning PP answers the stored result, or the error `BOOKING_NOT_FOUND` (`retryable` false) when it never created one. After it has answered `BOOKING_NOT_FOUND` past `deadlineAt`, it never creates a booking for that `pmsBookingId`. This does not rest on the clock alone (D18-14, proposed by Team 17): when it holds nothing for the key, the owning PP first stores a closed record for that `pmsBookingId` and commits it, then answers. A create or a cancel that arrives later finds the record and gets `BOOKING_NOT_FOUND`. There is one record for each `pmsBookingId`, so the owning PP cannot both refuse the key and book it.
- When the result is not known within 7 s, the PMS continues as described in §5.5.

#### 5.3 Cancel (`PartnerCancellationRequest` → `PartnerBooking`)

| Field | Type | Required | Rule |
|---|---|---|---|
| `pmsBookingId` | string | yes | |
| `cancelledBy` | `CancelledBy` | yes | `CUSTOMER` for a request from the partner customer |
| `reason` | string | no | |

Cancellation follows the rules of the squad that collected the payment (PQ-13); that squad refunds its own capture (PM13). A booking stays cancellable after the subscription ends (PM11).

**Cancel by key (PQ-55).** The PMS may send a cancel at any time, also while the result of the create is not known, because the partner customer decides to cancel or to keep waiting. The owning PP handles the cancel by `pmsBookingId` and records that this key is cancelled, so a create with the same key that arrives later creates nothing.

**Cancel while the create is still running (D18-1).** When the owning PP is still creating the booking for this key, it answers the error `BOOKING_IN_PROGRESS` with `retryable` true and changes nothing. The PMS sends the cancel again: once after 1 s inside its 7 s window, then in the reconciliation of §5.5, which never stops on its own. Once the create has finished, the cancel is handled like any other cancel.

**A stay that has ended (D18-9).** The owning PP cancels a booking that is `PENDING_APPROVAL` or `CONFIRMED` while today, in the branch time zone, is not after `checkOut`. After that it answers `BOOKING_ENDED` and changes nothing. A cancel for a booking that is already `CANCELLED` returns the stored result.

The response `PartnerBooking` is that of §5.2, with `status` `CANCELLED` and `cancelledBy`.

Errors:
- `BOOKING_NOT_FOUND` (`retryable` false) when no booking exists for the key; the key is still recorded as cancelled. On this leg the key is `pmsBookingId` (D18-10); the Customer Portal part uses the same name on its own leg, keyed by `orderId`.
- `BOOKING_IN_PROGRESS` (`retryable` true) while the create for the key is still running.
- `BOOKING_ENDED` (`retryable` false) when the stay has ended.
- `BOOKING_UNAVAILABLE` (`retryable` true) when the owning PP has no result inside its time budget (§5.2).

#### 5.4 Receptionist decision (`PartnerBookingOutcome`, one-way)

| Field | Type | Rule |
|---|---|---|
| `outcomeId` | string (UUID) | The PMS handles each value once |
| `pmsBookingId` | string | |
| `bookingId` | string (UUID) | |
| `status` | `CONFIRMED` or `CANCELLED` | |
| `cancelledBy` | `CancelledBy` or null | `RECEPTIONIST` when the receptionist cancels |
| `reason` | string or null | Up to 500 characters, shown to the customer |
| `occurredAt` | timestamp | When the owning PP recorded the decision |

The PMS forwards the decision to the requesting CP on `pms.booking.outcome`. When the status is `CANCELLED`, the requesting squad refunds its own capture (PM13).

#### 5.5 Result not known: reconciliation by the Booking Relay (PQ-55)

Agreed by Team 18 on 2026-11-28 with four conditions, accepted by Team 17 on the same day. Squad 10 has not reviewed it yet.

| Step | Rule |
|---|---|
| 1. Answer to the requesting CP | When the owning PP has not answered a create within 7 s, the PMS answers `pms.booking.create.response` with envelope `status` `OK` and the payload state `OUTCOME_UNKNOWN`. It is not an error, so the CP stops resending. The answer and every later `pms.booking.outcome` carry the CP's `orderId` and the PMS booking reference |
| 2. Only one attempt goes on | The PMS forwards to the owning PP only an attempt that is still within 10 s of its `sentAt`; the `deadlineAt` it passes on is later, `sentAt` + 30 s (D18-17). Later attempts with the same `correlationId` receive the current result. An attempt that has expired when the PMS reads it is skipped without an answer. When attempt 4 has expired and no attempt was forwarded, the PMS knows no booking exists and sends `FAILED` on `pms.booking.outcome` |
| 3. Asking the owning PP again | The Booking Relay resends the create (or the cancel) to the owning PP with the same `pmsBookingId` every minute for 30 minutes, then about every 10 minutes until the owning PP answers. It never stops on its own. It logs every resend with the key, the number of the resend and the time waited, and no guest data. A log-based alert fires when a resend has waited more than 30 minutes, so a key that stays unknown is never silent. Every resend carries the original `deadlineAt`, so a resend can never make a booking (D18-18) |
| 4. Final result | For a create: a stored booking → `CREATED` on `pms.booking.outcome`; `BOOKING_NOT_FOUND` after `deadlineAt` → `FAILED` with `failureCode` `NOT_CREATED`, only when the owning PP guarantees that no create can still commit for that key, shown by `error.details.keyClosed` `true` (D18-20): Squad 9's PP does, with its closed record (D18-14). After a bare `BOOKING_NOT_FOUND` from Squad 10's PP the result stays unknown and step 3 continues (D18-18, Team 18 K90). For a cancel: the owning PP's `PartnerBooking` with status `CANCELLED` → `CANCELLED`; `BOOKING_NOT_FOUND` with `error.details.keyClosed` `true` (no booking was made and the cancellation is recorded, so no later create can book) → `CANCELLED` with `cancelledBy` `CUSTOMER` and `bookingId` null; a bare `BOOKING_NOT_FOUND`, no answer or `BOOKING_IN_PROGRESS` keeps the cancellation pending and step 3 continues (D18-20). The requesting squad refunds on either `CANCELLED` |
| 5. Customer and money | The partner customer decides whether to cancel or keep waiting; the requesting CP never cancels on its own. After 30 minutes the CP may offer "wait or cancel for a refund". The requesting squad refunds, once per order, only after a `CANCELLED` or `FAILED` outcome, never while the result is unknown |
| 6. Every create ends once (D18-13) | Booking Relay ends **every** create with exactly one `CREATE_RESOLVED` outcome on `pms.booking.outcome`, also when it has already answered the create in time. `CREATED` carries the booking. `FAILED` means the owning PP holds no booking for this order and never will; `failureCode` says why: the rejection code (`LISTING_NOT_PUBLISHED` and `SUBSCRIPTION_INACTIVE` go out as `ROOM_NOT_FOUND`, §5.2), `NOT_CREATED` (step 4), `DEADLINE_EXPIRED` (step 2), or `CANCELLED` when the customer cancelled before Booking Relay forwarded the create, or when the owning PP closed the key on a cancellation (`BOOKING_NOT_FOUND` with `keyClosed` `true`) while the create was still unresolved. When the create was forwarded, the customer cancelled while the result was unknown and no booking was made, the requester gets `BOOKING_CANCELLED` with `bookingId` null (D18-5) and the create ends with `FAILED` `CANCELLED` (D18-20, 2026-12-01; before, `NOT_CREATED`). A create already resolved as `CREATED` keeps that result, and the cancellation is a normal one. The requester refunds at most once per order, whatever the order of arrival. The messages are those of the Booking part (`pms-master` PR #6, sections 7 and 9) |
| 7. Lost outcomes (D18-15, proposed by Team 17) | The Booking Relay stores each `pms.booking.outcome` message with the routing record before it publishes it, and keeps it as long as the record. `reason` and `booking.cancellationReason` are free text, which may name the customer, so the stored copy keeps them null (PMS plan §3: the routing record holds no customer personal data). `pms.booking.outcome` keeps messages for at least 7 days; the consumer creates the topic (rule 8.4 of Squad 9's contract), so each squad sets this on its own broker. When the requesting squad asks, because it lost outcomes or was down for longer than that, the operator of the Booking Relay (Team 17) publishes the stored messages again with the same `outcomeId`. The requester handles a repeated `outcomeId` once and refunds once per order, so a replay never books or refunds twice. No owning PP is asked again. Each squad lists one or two people who may ask for its `squadCode`, by GitHub login and Microsoft Teams (RMIT) account, in a table in section 10 of the booking part that only a PR approved by that squad may change. A listed person opens a `pms-master` issue with only the `squadCode` and a request reference, and sends the lost `orderId`s to the operator in a private Microsoft Teams chat. Before any lookup, replay or answer, the operator checks that the issue author and the Teams sender are the same listed person; if not, the operator answers only that the person is not authorized for that `squadCode`, and says nothing about the orders. Order-level results (`orderId`, `outcomeId`, no-match answers) go only in that Teams chat; the issue is closed with a generic "handled", because both squads can read the repository and it becomes public before submission. When nothing matches, the operator says which of three cases applies: the create has no final result yet (reconciliation continues), Booking Relay can show that it never received a create for that order, or the records it has cannot prove either (for example, PMS data restored from a backup older than the order). None of these answers is a final result for the order, and none of them should make the requester refund automatically (D18-19) |

The requesting CP's side (`OUTCOME_UNKNOWN`, at most 4 attempts, no refund while the result is unknown) is written in the Booking part by Team 18 (T66). Both rules apply in both directions: when a Squad 10 customer books a Squad 9 room, PP Squad 9 is the owning PP and CP Squad 10 is the requesting CP.

### 6. Partner rating summary (`PartnerRatingSnapshot`, one-way)

The PMS sends the owning PP a summary of the ratings that partner customers wrote. The owning PP shows it to the receptionist while the subscription is active (PP-PMS-S02).

A review is about a provider as a whole, not about a room; Room is only a rating subcategory (CP SRS §2.6, PP SRS §2.7, Squad 9 contract `cp-provided/01-ratings-reviews.md`). The summary is therefore **one per provider and partner squad** (D18-2). The PMS sends a new summary when the partner CP's values change; the owning PP keeps only the latest one per `providerId` and `partnerSquadCode`, judged by `asOf`.

| Field | Type | Rule |
|---|---|---|
| `providerId` | string (UUID) | Provider of the owning PP that has at least one shared room |
| `partnerSquadCode` | string | Squad whose customers wrote the reviews |
| `overallAverage` | number or null | One decimal |
| `reviewCount` | integer | |
| `asOf` | timestamp | When the partner CP calculated the values |

### 7. Subscription and renewal

- The owning PP collects the 200 USD yearly PMS subscription of its own providers (PM9, PP-PMS-S01).
- Subscription check (PM10): the date is read in the branch time zone (§4.1). Listing Search leaves out a listing whose subscription has ended. The Booking Relay checks `subscriptionValidTo` when it reads each new quote or create request, and answers `ROOM_NOT_FOUND` from the end on. A job runs every minute to withdraw those rooms, and both checks apply even before it has run. Cancellations, outcomes and the Booking Relay's resends during reconciliation are not checked (PM11). The owning PP also checks its own subscription for a new quote or booking.
- When a subscription ends, new bookings are refused; pending and confirmed bookings continue to the end (PM11). The lecturer confirmed that when a provider's subscription ends, its rooms are no longer accessible to any platform on the PMS. Letting bookings made before that continue is Squad 9's reading of PP-PMS-S02, which the lecturer's answer does not cover.
- **Renewal (D18-3).** A provider may pay for the next year during the last 30 days of the current subscription. The next year starts the day after the current one ends. As soon as it is paid, the owning PP sends every shared room again (`pms.listing.publish`, higher `listingVersion`) with the new `subscriptionValidTo`. The PMS therefore never withdraws the rooms at the old end date, and the `pmsListingId` stays the same. A provider who renews only after the end date buys a new subscription; its rooms were withdrawn at the end date and are published again after payment.

### 8. Settlement record (D18-12)

The Booking Relay keeps, in the routing record of each partner booking, the owning `providerId`, the booking `total` and its currency, and a settlement status. The status is `DUE` from the check-in day, and `NOT_DUE` when the booking is rejected **or cancelled**. No message tells the PMS that a refund was made; the squad that collected the payment must refund every rejected or cancelled booking (§5.2). The squads pay what is due outside the sandbox from these records. A booking cancelled after the squads have already paid is corrected between them by hand.

---

## Đối chiếu với D11 của Minh (PR #92, vào `main` 2026-11-29)

| Điểm | D11 | Bản nháp này | Kết luận |
|---|---|---|---|
| Topic ngoài `pms.listing.*`, `pms.reservation.*`, `pms.rating.snapshot` | Như plan | Như plan | ✅ Khớp. `pp.pms.quote.request` trong D11 là cặp nội bộ PMS Integration → Booking (D06 Q2), không phải topic PMS |
| Chống trùng booking | `pms_booking_id` là khóa chính, `bookingId = UUIDv5(pmsBookingId)` | Khóa `pmsBookingId` | ✅ Khớp |
| `PARTNER_COLLECTED`, không escrow | Có | Có | ✅ Khớp; nghĩa chi tiết ở D18-4 |
| Khóa của `pms.rating.snapshot` | `providerId` (PQ-65, đóng 2026-11-29 theo D18-2) | Theo provider (D18-2) | ✅ Khớp |
| Nguồn dữ liệu phòng khi gói vừa kích hoạt | Lúc PR #92 ghi còn mở (**PQ-64**) | D18-7: giữ 3 bản sao | ✅ PQ-64 đóng 2026-11-29; D11 sửa 2026-11-30, chờ Minh review |
| Kiểm gói | `valid_to` + `ACTIVE` ở mỗi thao tác | `subscriptionValidTo` gửi kèm listing | ✅ Bổ sung cho nhau: PP kiểm ở phía mình, PMS kiểm ở phía PMS (PM10) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 Index]]
- [[design-rationales/integration-design-rationales/02-pms-shared-design-rationale|PMS Shared Design Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#7. PMS — giao thức phía PP đề xuất|D06 §7]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-field-guide|Field Guide 05 - PMS Integration]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#5. PQ-55 - Đối soát kết quả commit muộn với PMS|PQ-55]]
