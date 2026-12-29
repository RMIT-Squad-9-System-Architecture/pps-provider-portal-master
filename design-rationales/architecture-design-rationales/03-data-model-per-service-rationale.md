---
tags: [design-rationale, architecture, data-model, erd, pps]
aliases: [Data Model per Service Rationale, D04 Rationale]
status: Proposed
created: 2026-11-24
---
# 🧭 Data Model per Service Rationale (D04)

> [!abstract] Tóm tắt
> Ghi lại các lựa chọn khi thiết kế data model Provider Portal v0.1: ký hiệu crow's foot dùng chung với CP, tham chiếu liên service bằng stub + nét đứt, enum ghi `ENUM(...)` đủ giá trị, và các mẫu soft delete, archive table, object key, outbox/inbox, directory cho shard, local replica. Trạng thái: **Proposed - chưa duyệt** (chờ team PP review); CP đã nhận bộ ký hiệu ERD (CP K45, 2026-11-24); riêng R11 → R14 người dùng đã chốt 2026-11-24 (§2a, §2b). **Cập nhật 2026-11-24 sau phản hồi CP** ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment]]): R5 đổi sang URL công khai (CP P1), R13 đổi sang phương án A - release vào ngày check-in (CP C4), R14 đổi sang cả squad dùng Excalidraw (CP C3).

**Điều hướng:** ⬆ [[design-rationales/architecture-design-rationales/00-index|Architecture Design Rationales]] · ← Prev [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|D02/D03 Rationale]]

## 1. Bối cảnh

| Nguồn | Yêu cầu |
|---|---|
| M1-D01, M1-P01 | Data model hoàn chỉnh, hỗ trợ mọi tính năng |
| BE-U03, Forum D01 Q2 | Database per service, ERD chia boundary theo service |
| Forum D01 Q1, Q3 | Một ký hiệu thống nhất với CP; tham chiếu liên service nhất quán |
| Người dùng (2026-11-24) | Crow's foot; enum ghi `ENUM(VALUE1, VALUE2...)`; dùng mẫu nâng cao như soft delete, chỉ lưu ID/key còn lấy object từ object storage; có state machine |

## 2. Quyết định đề xuất

| # | Quyết định | Phương án thay thế | Vì sao chọn |
|---|---|---|---|
| R1 | Crow's foot, PostgreSQL types, 3 cột key / name / type | Chen, UML class | Thể hiện được bảng, kiểu, khóa, cardinality; CP K39 đã chọn crow's foot |
| R2 | Tham chiếu liên service = cột `RF` + nét đứt tới **stub** đặt **ngoài** boundary, gom vào **một khung đại diện cho mỗi service được tham chiếu**; mỗi service một file ERD | (a) Kéo nét đứt tới bảng thật trong một sơ đồ chung; (b) stub nằm trong boundary (v0.1 cũ) | (a) ~20 tham chiếu chồng chéo, khó đọc; (b) đặt stub trong boundary làm người đọc tưởng bảng đó thuộc service đang vẽ. Stub ngoài boundary giữ đúng ranh giới sở hữu, mỗi file tự đứng được, bản gộp D16 chỉ cần thay stub |
| R3 | Enum ghi đủ giá trị trong kiểu dữ liệu, tên khớp contract | Bảng lookup cho mỗi enum | Requirement dùng "phân loại cố định của domain" (PP-ROOM-M01); một nguồn tên với contract |
| R4 | Soft delete cho branch, ảnh, tài khoản; archive table cho phòng | Soft delete cho phòng | PP-ROOM-S04 bắt chuyển sang bảng riêng; các bảng khác cần giữ tham chiếu nhưng không có yêu cầu bảng riêng |
| R5 | Chỉ lưu object key; khi trả ra ngoài, URL = base URL công khai của bucket (`R2_ROOM_IMAGES_PUBLIC_URL` / `R2_PROVIDER_LOGOS_PUBLIC_URL`) + key, **công khai, không hết hạn** (đổi 2026-11-24 theo CP P1, người dùng duyệt) | URL có chữ ký hết hạn 1 giờ (bản cũ); lưu nguyên URL trong DB; lưu ảnh trong DB | Ảnh phòng và logo là nội dung công khai, ký URL không bảo vệ thêm gì; CP cache trang search, giữ gợi ý event và snapshot phòng trong order - URL hết hạn sẽ thành ảnh hỏng. Vẫn chỉ lưu key nên đổi domain/CDN không sửa dữ liệu, DB nhỏ (D03 R9) |
| R6 | Outbox + processed_message trong mọi DB | Publish trực tiếp sau commit | Không mất event khi Kafka sập (D03 R13); idempotent consumer |
| R7 | Directory global + Redis cache cho account, booking, room, provider; ghi **directory trước, shard sau**, có bù trừ (2026-11-25, [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]] G1, G4) | Hàm băm ID → shard; nhét mã nước vào ID | Contract đã chốt UUID; directory cho phép đổi shard (PP-PROFILE-U02) và email duy nhất (G08) |
| R8 | Booking giữ `room_replica`, `provider_replica`, tồn kho theo đêm | Hỏi Catalogue qua Kafka mỗi lần giữ phòng | Giữ phòng là transaction cục bộ (D03 R5, T1) |
| R9 | JSONB snapshot cho giá trị tại thời điểm quyết định | Join lại bảng gốc | G06: đổi chính sách không ảnh hưởng booking cũ |
| R10 | Mỗi cột `status` có state machine dạng bảng | Chỉ mô tả trong code | Giải trình được trong phỏng vấn; khớp contract lifecycle |
| R11 | Bộ đếm login sai = Redis sorted set (cửa sổ trượt 60 s); `login_attempt` chỉ còn làm log audit và nguồn dự phòng (**đã chốt bởi người dùng 2026-11-24**, chi tiết §2a) | `COUNT` trên `login_attempt` mỗi lần login (v0.2); Redis `INCR` + `EXPIRE` (cửa sổ cố định) | Đếm atomic, không có race khi hai lần sai đến cùng lúc; không có truy vấn khoảng thời gian trên bảng tăng nhanh ở đường login; đúng nghĩa "trong 60 giây" |

## 2a. R11 - Bộ đếm login sai bằng Redis

Trạng thái: **đã chốt bởi người dùng 2026-11-24**. Team PP review vẫn theo §4.

**Bối cảnh.** PP-LOGIN-M02: sai 5 lần trong 60 giây thì khóa; email và phone dùng chung một bộ đếm. Bản v0.2 kiểm điều kiện bằng `COUNT(login_attempt WHERE NOT succeeded AND attempted_at > now - 60 s)` mỗi lần login.

| Phương án | Ưu | Nhược |
|---|---|---|
| A. `COUNT` trên `login_attempt` (v0.2) | Một nguồn dữ liệu, không thêm hạ tầng | Mỗi lần login là một truy vấn khoảng thời gian trên bảng tăng nhanh nhất của Account; hai lần sai song song cùng đọc được 4 → không khóa (race) nếu không khóa hàng; bị dò mật khẩu thì tải dồn lên PostgreSQL |
| B. **Redis sorted set, cửa sổ trượt** (chọn) | Một Lua script chạy atomic nên không có race; độ phức tạp O(log n); key tự hết hạn; đúng nghĩa "trong 60 giây bất kỳ" | Thêm một keyspace cần giữ nhất quán với DB; cần xử lý khi Redis lỗi |
| C. Redis `INCR` + `EXPIRE 60` (cửa sổ cố định) | Đơn giản nhất | 4 lần sai cuối cửa sổ này + 4 lần đầu cửa sổ sau = 8 lần sai trong 60 s mà không bị khóa → không đáp ứng chặt PP-LOGIN-M02 |

| Hạng mục | Quyết định |
|---|---|
| Key | `login:fail:{providerId}`. Gắn với `providerId` (tra từ `account_directory` / Login Routing Cache) nên email và phone cộng chung một bộ đếm |
| Thao tác khi login sai (Lua, atomic) | `ZREMRANGEBYSCORE key 0 (now - 60000)` → `ZADD key now attemptId` → `c = ZCARD key` → `PEXPIRE key 60000` → trả `c` |
| Khi `c >= 5` | Một transaction DB: `provider_account.status` `ACTIVE` → `LOCKED` (optimistic lock, Q1 của state machine) + tạo `account_lock`; sau đó `DEL key`. Request song song cũng thấy `c >= 5` sẽ sửa được 0 dòng nên không tạo thêm `account_lock` |
| Khi login đúng | `DEL key` (lần sai trước đó không còn được tính) |
| Instance | **Token Revocation Store** (Redis riêng của Account, không cho evict key). Không dùng Login Routing Cache vì cache được phép evict, mất bộ đếm = nới điều kiện khóa. Gateway vẫn chỉ đọc được `revoked:*` theo ACL (D03 R7) |
| `login_attempt` | Vẫn `INSERT` đồng bộ mỗi lần thử (append-only, rẻ). Dùng cho audit, điều tra theo `source_ip` (D07) và làm nguồn dự phòng; cần index `(provider_id, attempted_at)` |
| Redis lỗi | Circuit breaker mở → Account đếm bằng `COUNT` trên `login_attempt` qua index trên (cách A). Chậm hơn nhưng vẫn khóa đúng; không bỏ qua bước khóa |
| Hạn giữ `login_attempt` | ✅ Tran Nhat Minh chốt 2026-12-25: job hằng ngày của Account Service xóa dòng cũ hơn 90 ngày |
| Hạn giữ outbox của Account | ✅ Tran Nhat Minh chốt 2026-12-25: cùng job xóa dòng `outbox_message` `PUBLISHED` cũ hơn 7 ngày (📝 ước tính của nhóm); dòng `PENDING`, `FAILED` giữ lại |

**Trade-off.** Thêm một loại key trên instance Redis đã có (không thêm instance, D03 vẫn 4 Redis). Bộ đếm và log nằm ở hai nơi, nhưng chỉ Redis quyết định khóa, còn DB là bản ghi lịch sử, nên không cần đồng bộ hai chiều.

## 2b. R12 - R14: quyết định chốt từ D04 Pending Decisions

Nguồn: người dùng chốt 2026-11-24 trên [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis|D04 Pending Decisions]] (D1 "chốt đề xuất", D2 "chọn cái nào cũng được nhưng phải document flow và update design", D4 "chốt như đề xuất"). D3 (thanh toán booking PMS) chốt sau đó cùng ngày: `PARTNER_COLLECTED` (PQ-13).

| # | Quyết định | Phương án bị loại | Vì sao |
|---|---|---|---|
| R12 (D1) | Sai 5 lần trong 60 s → khóa **15 phút**, tự mở khi hết hạn (`AUTO_EXPIRY`) hoặc mở ngay khi reset mật khẩu (`PASSWORD_RESET`) | Chỉ mở bằng reset mật khẩu; khóa tăng dần | Provider tự xử lý được, đủ làm chậm dò mật khẩu; PP-LOGIN-M02 bắt ghi lại thời gian khóa + chính sách khôi phục → nay đã có |
| R13 (D2) | Escrow: **phương án A - release vào ngày check-in**. Lễ tân duyệt thì tiền vẫn `HELD`; job release vào đầu ngày `check_in` theo múi giờ của branch, hoặc release ngay nếu duyệt vào/sau ngày đó. Khách hủy trước check-in luôn được refund khoản đang giữ. **Đổi 2026-11-24** từ phương án B theo CP C4, người dùng duyệt | B. Release ngay khi duyệt, cấm hủy sau release (chốt đầu ngày 2026-11-24, nay bỏ) | B mâu thuẫn luật hủy đã có trong contract ("customer cancels before check-in" → refund) và buộc thêm lỗi 409 mới cho CP. A giữ đúng contract: trước check-in luôn hủy được, từ check-in đã có `CHECK_IN_REACHED`. Vẫn khớp PP-MONEY-U01: tiền giữ tới khi lễ tân duyệt **và** tới ngày khách không còn hủy được, release không thu tiền khách lần nữa, hủy thì trả "khoản đang giữ". Demo được trong ngày bằng booking check-in hôm nay. Nhược: provider nhận tiền muộn hơn, thêm job theo lịch |
| R14 (D4) | **Cả squad vẽ bằng Excalidraw** theo [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]] (CP C3, K46, 2026-11-24; Mermaid chỉ để nháp). Bản gộp squad data model: Dat (CP T05) chép các file ERD của PP rồi thay stub bằng bảng thật, Bach review trên PR, task S2-04 của PP gắn vào cùng PR | Khác công cụ, cùng ký hiệu (bản chốt đầu ngày, nay không cần); cả hai dùng draw.io | Forum D01 Q1 yêu cầu một ký hiệu; CP tự đổi sang Excalidraw nên bản gộp ghép trực tiếp, không phải chỉnh tay nét, màu, font |
| R15 (PQ-43) | (a) **Cập nhật 28/12 theo contract PMS phần 4 (bản 18/12):** booking từ PMS có `payment_mode = OWNER_COLLECTED`, tức Provider Portal chủ phòng tự thu và tự hoàn tiền. Link PayPal, lần thu và lần hoàn nằm ở bảng `owner_payment` của shard, khóa `(requesting_squad, order_id)`; trên `reservation`, `payment_gateway = NONE`, `payment_reference` và `payment_status` `NULL`. Tên cũ `PARTNER_COLLECTED` (squad của khách thu tiền) đã bỏ; `pms_forwarded_booking` thêm `total_amount`, `currency`. (b) Booking global thêm `room_directory_replica` (`room_id` → `shard_id`) nạp từ `pp.catalogue.listing-changed`, Redis `room:{roomId}:shard` đứng trước | (a) Thêm giá trị enum giả như `NOT_APPLICABLE`; tách bảng thanh toán riêng. (b) Đọc `room_directory` của Catalogue; hỏi Catalogue qua Kafka; dò cả hai shard | (a) Khách trả tiền trước khi có booking, và có khoản không bao giờ thành booking, nên không ghi được trên `reservation`; giá trị giả làm sai nghĩa; tách bảng phải join cho mọi booking. (b) Đọc DB service khác trái BE-U03; hỏi Kafka làm mỗi lần báo giá phụ thuộc Catalogue; dò shard trái BE-M07. Bản sao có thể trễ vài giây với phòng mới: trả lỗi thử lại được |
| R16 | Phòng hiện cho khách có **1 đến 10 ảnh**, ảnh đầu là ảnh bìa: không tải được ảnh thứ 11, không xóa được ảnh cuối cùng, phòng chưa có ảnh thì Search không trả và PMS Integration chưa đăng | Cho tải không giới hạn rồi chỉ gửi 10 ảnh đầu; không đặt giới hạn | Contract squad (PP-API-04) và contract PMS §4.1 đã bắt 1 đến 10 ảnh; SRS §2.4 để team tự định ra giới hạn ảnh. Một giới hạn lúc tải lên thì khách hai bên thấy cùng bộ ảnh và không phải thêm luật cắt bớt |

### R13 - Luật hủy booking dùng escrow

Phương án A (CP C4, người dùng duyệt 2026-11-24). Ngày tính theo múi giờ của branch; hai nước của squad (VN, TH) đều UTC+7, Booking lấy múi giờ theo shard (`vn` → `Asia/Ho_Chi_Minh`, `th` → `Asia/Bangkok`) nên **không thêm cột**.

| Trạng thái booking | Thời điểm | Trạng thái escrow | Ai hủy | Kết quả |
|---|---|---|---|---|
| `PENDING_APPROVAL` | Bất kỳ trước check-in | `HELD` | Khách hoặc lễ tân | ✅ `CANCELLED` + refund (`REFUND_PENDING` → `REFUNDED`) |
| `CONFIRMED` | Hôm nay < `check_in` | `HELD` (chưa tới ngày release) | Khách hoặc lễ tân | ✅ `CANCELLED` + refund khoản đang giữ |
| `CONFIRMED` | Hôm nay ≥ `check_in` | Bất kỳ | Khách | ❌ `422 CHECK_IN_REACHED` (lỗi **đã có** trong PP-API-08) |
| `CONFIRMED` | Hôm nay ≥ `check_in` | `HELD` / `FAILED` (release chưa xong, tiền còn giữ) | Lễ tân | ✅ Chốt (PQ-37): `CANCELLED` + refund khoản đang giữ ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|PQ-37]]) |
| `CONFIRMED` | Hôm nay ≥ `check_in` | `RELEASE_PENDING` / `RELEASED` | Lễ tân | ❌ Chốt (PQ-37): PP FE khóa nút "Hủy", BE trả lỗi nội bộ `FUNDS_RELEASED`; không có escrow để refund (PQ-37, CP P3) |
| Mọi trạng thái, `payment_mode = SIMULATED` / `OWNER_COLLECTED` | - | Không có escrow | - | Như SM-08 T3, T4; không áp luật này. `OWNER_COLLECTED` hoàn tiền qua `owner_payment` |

```mermaid
sequenceDiagram
    autonumber
    actor K as Khách
    participant CP as Customer Portal
    participant BK as Booking Service
    participant JOB as Job release ngày check-in
    participant PG as PayPal sandbox
    Note over CP,BK: CP hiển thị luật: hủy và được hoàn tiền tới trước ngày check-in
    K->>CP: Đặt phòng, CP authorize + capture
    CP->>BK: rs.booking.create.request (CAPTURED_HELD)
    BK->>BK: reservation PENDING_APPROVAL, escrow HELD
    BK->>BK: Lễ tân duyệt: CONFIRMED, escrow vẫn HELD
    BK-->>CP: BOOKING_CONFIRMED, funds NONE / NOT_APPLICABLE
    alt Khách hủy trước ngày check-in
        K->>CP: Hủy
        CP->>BK: rs.booking.cancel.request
        BK->>PG: Refund khoản đang giữ (idempotency key)
        BK-->>CP: BOOKING_CANCELLED, funds ESCROW_REFUND PENDING rồi SUCCEEDED
    else Tới đầu ngày check-in (giờ branch)
        JOB->>BK: Quét CONFIRMED + ESCROW + HELD + check_in <= hôm nay
        BK->>BK: escrow RELEASE_PENDING, payment_operation REQUESTED
        BK->>PG: Release cho provider
        PG-->>BK: Thành công, escrow RELEASED
        BK-->>CP: FUNDS_UPDATED, funds ESCROW_RELEASE SUCCEEDED
        K->>CP: Hủy trong ngày check-in
        CP->>BK: rs.booking.cancel.request
        BK-->>CP: 422 CHECK_IN_REACHED
    end
```

| Hạng mục | Thay đổi |
|---|---|
| Data model | **Không thêm cột**: job đọc `reservation.status`, `payment_mode`, `check_in` và `escrow_transaction.status` có sẵn; cần index `(status, check_in)` trên `reservation` cho job. ERD không phải sinh lại |
| State machine | SM-08 T2 không còn kích hoạt release; thêm T2a "duyệt vào/sau ngày check-in"; T6 khách hủy từ ngày check-in nhận `CHECK_IN_REACHED`, T7 luật lễ tân hủy (PQ-37). SM-09 T2 do job ngày check-in kích hoạt; T4 chỉ refund khi `HELD` / `FAILED`; T8 chỉ còn cho lễ tân. SM-11 thêm dòng `CONFIRMED` + `HELD` ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-09 Escrow transaction\|SM-09]]) |
| API contract | **Không thêm lỗi mới** cho PP-API-08 (bỏ `CANCELLATION_NOT_ALLOWED` của bản B). Sửa câu chữ release theo bản nháp X1 → X4 của CP (dòng Approve, bước 3 Escrow operations, ví dụ PP-API-11, bảng outcome của CP); đưa vào PR #3 theo CP P4 |
| PP FE | Booking `CONFIRMED` hiển thị "Tiền giữ tới ngày check-in"; từ ngày check-in, nút "Hủy" theo PQ-37 |
| Giới hạn đã biết | Provider nhận tiền muộn hơn (từ ngày check-in thay vì lúc duyệt). Provider muốn hủy sau khi tiền đã release (ví dụ overbooking ngày check-in) phải xử lý ngoài hệ thống (PQ-37); ghi vào report như trade-off |

### R13a - Circuit breaker cho lời gọi PayPal (release / refund)

Áp dụng [[knowledge/w8/04-circuit-breaker/00-index|W8 Circuit Breaker]]. Trạng thái: **đề xuất của agent khi chốt R13, chờ team review** (tham số cần đo lại trên PayPal sandbox).

| Hạng mục | Thiết kế |
|---|---|
| Đặt ở đâu | **Trong Booking Service**, bọc client gọi PayPal (East-West ra hệ thống ngoài, không phải ở Gateway). Gateway đã có breaker riêng cho đích login (D03) - khác mục đích ([[knowledge/w7/09-north-south-vs-east-west\|W7 N-S vs E-W]]) |
| Thư viện | Resilience4J, breaker tên `paypal`; mỗi instance Booking giữ trạng thái breaker riêng trong bộ nhớ (2 instance có thể lệch nhau vài giây - chấp nhận được) |
| Tính là lỗi (`recordExceptions`) | Timeout, lỗi IO / mất kết nối, HTTP `5xx`, `429` |
| **Không** tính là lỗi | Lỗi nghiệp vụ `4xx` (ví dụ capture không hợp lệ): PayPal vẫn sống, không được ngắt mạch oan (tránh false positive, slide 24); vẫn ghi `payment_operation` `FAILED` + `failure_reason` (PP-MONEY-M03) |
| Tham số đề xuất | `timeout 5s` · `slidingWindowSize 10` · `failureRateThreshold 50` · `waitDurationInOpenState 30s` · `permittedNumberOfCallsInHalfOpenState 2`. Lý do: tutorial dùng 5 / 50% / 10 s cho demo; PayPal là hệ thống ngoài, thử lại quá dày dồn tải lúc nó hồi phục nên chờ 30 s |
| Fallback khi OPEN | **Queue lại** (thao tác ghi, không cần kết quả ngay - slide 24): `payment_operation` giữ `REQUESTED` chưa gửi; job đối soát (mỗi phút, đã có ở SM-10 T4) quét lại dòng `REQUESTED` / `UNKNOWN` và gửi **cùng `idempotency_key`** - breaker còn `OPEN` thì lần quét đó fail fast, không tốn lời gọi. **Không thêm cột**, ERD giữ nguyên |
| Quyết định nghiệp vụ không bị chặn | Lễ tân **vẫn duyệt / hủy được** khi PayPal chết: booking đổi trạng thái ngay, CP nhận `funds.status = PENDING` (SM-11) - đúng PP-MONEY-M03 "phân biệt booking đã hủy với tiền pending / thất bại / thành công" |
| Vì sao an toàn khi gửi lại | `PayPal-Request-Id = idempotency_key` (D03 R14) → gọi lại sau timeout không release / refund hai lần |
| Giám sát | Breaker mở liên tục = tín hiệu PayPal / mạng có vấn đề ("reveal deeper problem", slide 23); log sự kiện chuyển trạng thái breaker |

```mermaid
sequenceDiagram
    autonumber
    participant LT as Job release / Lễ tân
    participant BK as Booking Service
    participant CB as Circuit breaker paypal
    participant PG as PayPal sandbox
    participant JOB as Job đối soát
    LT->>BK: Job ngày check-in (hoặc lễ tân duyệt vào/sau ngày check-in)
    BK->>BK: 1 transaction: escrow RELEASE_PENDING, payment_operation REQUESTED, outbox
    BK->>CB: Gọi release
    alt Breaker CLOSED
        CB->>PG: POST release (PayPal-Request-Id)
        PG-->>BK: Thành công, escrow RELEASED, outbox FUNDS_UPDATED
    else Breaker OPEN (PayPal lỗi nhiều)
        CB-->>BK: Fail fast, không gọi PayPal
        BK->>BK: Giữ payment_operation REQUESTED
        JOB->>CB: Hết wait 30 s, breaker HALF_OPEN, gửi lại cùng idempotency key
        CB->>PG: POST release
        PG-->>BK: Thành công, escrow RELEASED
    end
```

| Trade-off | Ghi chú |
|---|---|
| Khi breaker mở lâu, escrow nằm ở `RELEASE_PENDING` lâu hơn → provider nhận tiền muộn hơn. Theo R13 (phương án A) release chỉ chạy từ ngày check-in, lúc đó khách đã không hủy được (`CHECK_IN_REACHED`), nên breaker mở không chặn quyền hủy của khách | Chấp nhận: khoảng chờ ngắn (30 s / lần thử); lễ tân thấy trạng thái tiền trên PP FE |
| Thêm tham số phải tinh chỉnh | Đo p95 / p99 của PayPal sandbox khi làm M2 rồi chỉnh `timeout` |

## 3. Tác động thuộc tính chất lượng

| Thuộc tính | Tác động |
|---|---|
| Reliability | Outbox, idempotency key, optimistic lock → không mất event, không chuyển tiền hai lần; R13 chỉ refund khoản còn `HELD` / `FAILED`, không bao giờ refund khoản đã release |
| Scalability | Shard theo country + directory → truy vấn chỉ một shard |
| Maintainability | Quy ước chung với CP, state machine rõ ràng |
| Security | Chỉ lưu object key; URL công khai chỉ dùng cho ảnh phòng và logo (nội dung công khai, R5); token chỉ lưu hash; dữ liệu riêng tư không vào read model search |
| Performance | Read model riêng cho search (FTS), cache Redis; đếm login sai trên Redis, không truy vấn `login_attempt` ở đường login (R11) |
| Trade-off chung | Nhiều bảng hơn, eventual consistency giữa replica và nguồn, cần job dọn outbox/directory |

## 4. Trạng thái phê duyệt

| Mục | Trạng thái |
|---|---|
| Team PP review (S1-17 → S1-19) | ⏳ Chờ |
| CP đồng ý ký hiệu (S1-14) | ✅ CP nhận toàn bộ HO-M1-03 (CP C1, K45, 2026-11-24) |
| R11 bộ đếm login sai bằng Redis | ✅ Người dùng chốt 2026-11-24 (hạn giữ `login_attempt` 90 ngày: ✅ Tran Nhat Minh 2026-12-25) |
| R12 khóa 15 phút + reset mật khẩu | ✅ Người dùng chốt 2026-11-24 |
| R13 luật hủy escrow | ✅ Phương án A - release ngày check-in (CP C4, người dùng duyệt 2026-11-24; thay phương án B); ✅ luật lễ tân hủy từ ngày check-in (PQ-37, chốt theo đề xuất 2026-11-24); ⏳ sửa contract X1 → X4 trong PR #3 |
| R14 công cụ vẽ | ✅ Cả squad dùng Excalidraw (CP C3, K46, 2026-11-24) |
| R5 URL ảnh công khai | ✅ Người dùng nhận CP P1 2026-11-24 |
| D3 thanh toán booking PMS | 🔁 `PARTNER_COLLECTED` (PQ-13, 2026-11-24) đã được thay bằng `OWNER_COLLECTED` theo contract PMS phần 4 (bản 18/12) |
| R15 schema thanh toán booking PMS (nay là `OWNER_COLLECTED`), `room_directory_replica` | ✅ Tran Dinh Hai chốt 2026-11-25 (PQ-43); hình ERD v0.2.1 (Tran Dinh Hai vẽ 2026-11-29, Bách approve, merge ở PR #102 ngày 2026-11-29) |
| R16 số ảnh của phòng | ✅ Tran Dinh Hai chốt 2026-11-30 · ⏳ Luong Chi Bach review SM-05, SM-16 và field guide · ⏳ Minh review D03, D11, note C4 05, catalog |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
