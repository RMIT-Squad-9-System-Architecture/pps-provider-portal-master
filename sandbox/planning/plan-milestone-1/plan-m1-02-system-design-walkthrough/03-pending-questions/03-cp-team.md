---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, customer-portal, pps]
aliases: [Pending Questions - CP Team, Việc của team CP, Chốt cùng team CP]
status: Active
created: 2026-11-24
---
# 🟩 Team CP (0 mục chờ)

> [!abstract] Tóm tắt
> D06 thêm PQ-53 để CP cùng chốt semantics Booking và cấp quyền Kafka. D07 bổ sung số chia quota vào PQ-53 và thêm PQ-57. Bốn việc trước đó tiếp tục chờ gửi, thực hiện hoặc xác nhận (PQ-41 CP đồng ý 2026-11-25, PQ-40 đã chốt 2026-11-29; PQ-47 đóng 2026-12-02 vì CP không phản đối; PQ-09 xong 2026-12-01). Ngày 2026-11-28 CP trả lời PQ-57 (đã chốt) và phần quota của PQ-53 (K74, K75). Phản hồi của CP ngày 2026-11-24 ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|Team PP]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]]

## 1. Tóm tắt

| PQ | Câu hỏi | PP đã quyết | Còn chờ | Trạng thái |
|---|---|---|---|---|
| PQ-09 | Xử lý PR #3 của API contract thế nào? | **Yêu cầu CP sửa 3 chỗ rồi mới merge**; câu về rating hỏi riêng, không chặn merge | Hải đăng comment (26/11) → CP sửa và merge | ✅ Xong 2026-12-01: CP merge PR #3 (Contract 1.0.0), xem Đã chốt |
| PQ-40 | Tên bảng thật của CP để thay bảng stub trong ERD của PP? | **Giữ tên stub hiện tại, đổi một lần** khi ghép data model cả squad | CP đã gửi tên bảng 2026-11-29 ([CP issue #6](https://github.com/8Knights-Squad-System-Architecture/cps-customer-portal-master/issues/6)) | ✅ Đã chốt 2026-11-29, xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]] |
| PQ-41 | Khách của CP đặt phòng Squad 10 qua PMS thì ai thu tiền? | **Đề xuất CP thu và hoàn tiền** | CP chốt trong kế hoạch PMS (T64, 26/11) | ✅ CP đồng ý 2026-11-25 (PMS plan 0.1 §7) · ✅ PMS contract phần 2 merge 2026-12-02: squad thu tiền thì hoàn tiền |
| PQ-47 | CP đồng ý ba điểm của D05 chạm tới contract (một điểm chỉ báo)? | **Đề xuất**, xem §2 | PP gửi qua PR #3, CP trả lời | ✅ Đã chốt 2026-12-02: CP không phản đối, xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]] |
| PQ-53 | CP và PP xử lý attempt hết hạn, kết quả create chưa xác định và quota giữa nhiều SASL principal thế nào? | **Đề xuất** tiếp tục dùng contract ghim cho mặt ngoài trong lúc chờ duyệt. Xem §2 | PP đưa vào bản nháp PR #3, CP xác nhận semantics. Phần quota D07 CP đồng ý 2026-11-28 (K75). D14 S1 và S3 truy deadline, trạng thái chưa xác định và resend | ✅ Đã chốt 2026-12-02 (PP duyệt); CP đồng ý chữ trong contract 2026-12-03 (người dùng xác nhận), xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Đã chốt]] |
| PQ-57 | Thêm mã `503` cho PP-API-01? | **Đề xuất** `LOCATIONS_UNAVAILABLE`, `retryable = true` | PP gửi qua PR #3, CP trả lời | ✅ CP đồng ý 2026-11-28 (K74), xem Đã chốt |

PQ-41 (ai thu tiền khi khách CP đặt phòng Squad 10) đã đóng theo PMS plan 0.1 §7 của CP (2026-11-25). PQ-09 (PR #3 của API contract) đã đóng 2026-12-01: CP merge Contract 1.0.0 (Lam Dao Duc). PQ-57 (mã `503` cho PP-API-01) đã đóng 2026-11-28: CP chọn `LOCATIONS_UNAVAILABLE` (K74). PQ-11 (CP chọn SSO provider nào) đã đóng: hai portal dùng OAuth client riêng nên CP chọn gì cũng không ảnh hưởng PP ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]]).

## 2. Chi tiết từng mục

### PQ-09 - PR #3 của API contract

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Mọi thay đổi contract đi qua PR #3 (`feature/contract-1.0.0`). X1 → X11 là 11 điểm sửa hai team thống nhất tối 24/11 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24#4. Bản nháp sửa contract của CP (X1 → X11)\|CP Alignment §4]]) |
| Đã kiểm tra | Hải đọc nhánh ở commit `45e4faf` ngày 2026-11-25: **X1 → X11 có đủ**. PR chưa merge |
| 3 chỗ yêu cầu sửa | (1) `README.md`: dòng Version còn ghi 0.2.0, chưa có dòng changelog 1.0.0. (2) `04-cross-ecosystem-pms.md`: còn ghi chưa chốt PMS lưu bản sao hay chuyển tiếp, dù hai team cùng hướng (PQ-12, CP K37). (3) Cùng file: ghi lập trường của PP về ai thu tiền booking đối tác (PQ-13, PQ-41) |
| Hỏi riêng | Dòng "CP calculates, PP relays": PP muốn CP trả lời PMS về rating trực tiếp (PQ-33). CP không đồng ý thì giữ như cũ |
| Kết quả | ✅ CP merge PR #3 ngày 2026-12-01 (Contract 1.0.0, Lam Dao Duc; Tran Dinh Hai review cho PP) |

| Cách xử lý đã cân nhắc | Ưu điểm | Nhược điểm | Kết quả |
|---|---|---|---|
| **Yêu cầu sửa 3 chỗ, hỏi riêng câu rating** | Bản merge sạch; có bằng chứng review (TW-M02); PMS chưa xong cũng không chặn | Chờ CP sửa một vòng | ✅ Chọn |
| Approve ngay, sửa sau | Contract vào `main` sớm | Bản chính thức còn chỗ cũ, phải mở PR nữa | Loại |
| Chờ chốt PMS với Squad 10 rồi mới merge | Một lần là xong | Bị Squad 10 chặn, dễ trễ S1-15 | Loại |
| PP tự sửa trên nhánh của CP | Nhanh nhất | Sửa nhánh người khác, trái đề nghị của CP | Loại |

Comment soạn sẵn: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25|Outgoing Messages §2]] (chưa gửi). Ảnh hưởng: S1-15, S1-16, D06, D11.

### PQ-40 - Tên bảng thật của CP

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | ERD của PP vẽ bảng của CP thành **stub** (bảng xám chỉ có khóa): `customer`, `order`, `review`, `event_favorite`. Hai team thống nhất stub phải mang tên bảng thật; mới có `review` đã khớp |
| Quyết định | Giữ tên hiện tại trong ERD (PQ-38, v0.2.1); đổi **một lần** ở D16 / S2-04 khi ghép data model cả squad |
| Vì sao | CP chỉ có tên bảng sau 28/11. Chờ thì trễ ERD; đổi nhiều lần thì phải sinh lại hình nhiều lần |
| Lưu ý gửi CP | Tránh đặt tên bảng là `order` vì trùng từ khóa SQL |
| Kết quả 2026-11-29 | CP gửi tên: `customer_order` (`order_id`), `customer_account` (`customer_id`); `review`, `event_favorite` giữ nguyên. PP đã đổi hai stub trong ERD v0.2.1 (S2-04) |

### PQ-41 - Khách CP đặt phòng Squad 10

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Chiều kia đã chốt ở PQ-13: khách Squad 10 đặt phòng của PP thì **Squad 10 tự thu tiền**, PP chỉ ghi nhận booking (`PARTNER_COLLECTED`). PQ-41 là chiều ngược lại |
| Đề xuất của PP | Áp cùng luật: **CP thu tiền và hoàn tiền** cho khách của mình, phía Squad 10 không giữ escrow ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PM13]]) |
| Vì sao | Một luật cho cả hai chiều; khách trả qua cổng quen thuộc; ít tích hợp nhất |
| Đã loại | Squad 10 thu tiền (khách phải trả qua cổng của squad khác); chia đôi (phải đối soát giữa hai squad) |
| Ai chốt | CP, trong T64. Tin soạn sẵn: [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/02-outgoing-messages-2026-11-25\|Outgoing Messages §3]] (chưa gửi). Ảnh hưởng: PMS contract (S1-16); D11 chỉ ghi nhận, không xử lý chiều này (walkthrough §4) |
| Kết quả | ✅ CP đồng ý 2026-11-25 (PMS plan 0.1, `pms-master` PR #3 §7): khách trả tiền trên portal của squad mình; chủ phòng từ chối hoặc hủy thì Order Service của CP hoàn tiền. Đây là ngoại lệ so với contract Squad 9 (PP giữ escrow), CP thêm vào contract. Đã chuyển sang Đã chốt |

### PQ-47 - Ba điểm của D05 chạm tới contract

> [!success] Đã chốt 2026-12-02
> Người dùng quyết định: CP không phản đối là đủ. Kiểm repo CP và contract 1.0.0 ngày 2026-12-02: không có phản hồi nào bác ba điểm; `matchScore` CP chỉ hiển thị, không tự tính; tên chữ Thái chỉ báo, không sửa schema. PP **không** xin thêm `BOOKING_UNAVAILABLE` vào bảng lỗi quote; contract giữ nguyên, mã 503 dùng quy tắc chung ở conventions §6.

| Điểm | Đề xuất của PP | Nếu CP không đồng ý |
|---|---|---|
| Tên có chữ Thái (**báo**, PQ-51) | Tên provider, branch, phòng là chữ Latin hoặc chữ Thái; `q` nhận cả hai, không phân biệt dấu tiếng Việt. Contract không giới hạn bộ chữ nên **không sửa schema**; CP cần gửi `q` dạng UTF-8 (REST thì percent-encode) và font hiển thị được chữ Thái | CP chưa có font Thái: kết quả và điểm không đổi, chỉ lỗi hiển thị; PP gợi ý provider ghi thêm tên Latin |
| Lỗi thử lại được | Quote với `roomId` lạ: `ROOM_NOT_FOUND` như contract (phòng vừa tạo có thể 404 vài giây). Tạo booking mà directory chưa kịp, hoặc một shard lỗi: `ERROR` với `retryable = true`, PP đề xuất **dùng mã đã có** `BOOKING_UNAVAILABLE`, `SEARCH_UNAVAILABLE`; bảng lỗi của **quote** chưa có `BOOKING_UNAVAILABLE`, xin thêm | Thêm mã mới qua PR #3 |
| `matchScore` | Đếm mỗi **term** và mỗi **giá trị** lọc khớp là một điểm (contract ghi "matched terms and filters") | Đếm theo bộ lọc thay vì theo giá trị, chỉ sửa bitmask |

Nguồn: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Walkthrough]] §4.2, §7.1, §7.3. Ảnh hưởng: S1-15, D06, S1-25 (font).

### PQ-53 - Deadline, đối soát Booking và quyền Kafka

> [!success] Đã chốt 2026-12-02
> Người dùng duyệt đề xuất của PP. Quota và ACL đã chốt ở K75. Phần còn lại (lookup booking theo `orderId`, cách truyền deadline cho `rs.booking.*`) là quyết định phía PP. **Ngày 2026-12-03 người dùng xác nhận CP đã đồng ý chữ trong contract.** Lúc ghi, repo contract (`d290c63`, 1.0.0) và repo CP chưa có commit nào nêu việc này, nên khi contract được sửa thì ghi commit vào đây; nhãn chờ PQ-53 ở các design đã đổi thành ✅.

| Điểm | Cần CP và PP thống nhất |
|---|---|
| Attempt hết hạn | Đề xuất dùng `sentAt`, dung sai lệch đồng hồ và ngân sách còn lại để xử lý attempt cũ. Chốt cách truyền deadline, thời điểm kiểm tra trước khi bắt đầu và trước hiệu ứng, và phản hồi khi request còn ít thời gian. Mọi bổ sung mặt ngoài đi qua PR #3 |
| Create chưa xác định | PP có thể đã commit hold khi CP hết bốn lần gửi hoặc khởi động lại trước khi nhận response muộn. Chốt khi nào order là terminal và khi nào ghi chưa xác định, cách nhận response muộn và ai hủy/nhả hold hoặc đối soát escrow. PP-API-09 hiện tra theo `bookingId`; nếu mất create response, CP có thể chỉ có `orderId`. Xin chốt lookup theo `orderId` hoặc kênh đối soát outcome tương đương |
| Chống trùng và lỗi terminal | Chốt scope theo operation/nguồn và business key, xử lý payload khác cùng key, giữ lỗi/kết quả terminal theo cửa sổ contract 24 giờ kể cả khi đổi correlation, và cho phép chạy lại lỗi retryable trước kết quả terminal. Đề xuất trả lại kết quả đã lưu với correlation hiện tại. Rà chênh lệch với D05 §5.3 ở PQ-48 và lỗi D05 ở PQ-47 |
| SASL/SCRAM và quota | Đề xuất một principal mỗi service, ACL theo topic và group dùng thật. Contract đang tính 5 MiB/s theo principal. Xin CP xác nhận cơ chế giữ trần tổng PP khi có nhiều principal, giao D07 định lượng phân bổ. Nếu CP giữ một principal PP, đổi cấu hình credential và gom các grant PP cần dùng vào principal chung, giữ topic/group của service |
| Số chia quota (D07) | Đề xuất chia 5 MiB/s: search 3072, booking 1024, catalogue / rating / pms 256, account / event 128 KiB/s ([[technical-documents/sdd/01-edge-security-resilience#8. Kafka\|SDD §8]]). Quota theo principal tính cả `pp.*`; hỏi CP giữ trần cho tổng hay chỉ phần `rs.*`. Chiều CP → PP: đề xuất 1 MiB/s cho `rs.*` nếu CP tách principal. ✅ CP chọn A 2026-11-28 (K75): mỗi service một principal; 5 MiB/s là trần tổng mọi topic của PP (`rs.*`, `pp.*`, `pms.*`); bảng chia ở SDD, đổi bảng không phải sửa contract; các principal của CP tổng 1 MiB/s, tính cả `cp.*`, `pms.*` |

**Kiểm repo CP và contract 1.0.0 (2026-12-02).** Chưa có phản hồi của CP cho phần còn lại. (1) Quota, principal: ✅ K75, commit `c8db3a7`. (2) Attempt: `00-conventions` chỉ có quy tắc chung (chờ 10 s, gửi lại sau 2, 4, 8 s, cùng `correlationId`); `sentAt` và `deadlineAt` của K85, K91 chỉ áp dụng cho đường PMS. (3) Create chưa xác định: CP ghi đây là điểm mở của chính CP (`technical-documents/c4/03-component-order-service.md`: sau 4 lần gửi giữ đơn `PAID`, chờ `rs.booking.outcome`, "agree a lookup by `orderId` with PP in the contract"), nên bước tiếp theo là **PP đề xuất**. (4) Chống trùng: contract EXP-PP-06 idempotent theo `orderId`, lưu 24 giờ, lặp lại trả `Booking` đã lưu (200), khớp D05 §5.3; trường hợp cùng khóa khác nội dung vẫn là đề xuất của PP. **Còn lại cho PP:** (a) lookup booking theo `orderId` (PP-API-09 hiện tra theo `bookingId`) hoặc kênh outcome tương đương; (b) cách truyền deadline cho `rs.booking.*`. Gửi qua PR mới trên contract repo vì PR #3 đã merge (AGENTS §6.3 #7c). Đường PMS (K81 → K91) là tiền lệ, không phải câu trả lời cho PQ-53.

Nguồn: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging & Integration]]. Ảnh hưởng: D07, D10, D11 và S1-15. Các thay đổi mặt ngoài giữ trạng thái đề xuất cho đến khi hai team thống nhất qua contract.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging & Integration]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment 2026-11-24]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
