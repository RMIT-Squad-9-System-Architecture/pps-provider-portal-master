---
id: PLAN-M1-02
tags: [planning, milestone-1, terms, payment, escrow, booking, pps]
aliases: [Escrow vs Direct Payment, Escrow và thanh toán trực tiếp]
created: 2026-11-24
---
# 💳 Escrow vs Direct Payment - hai cách thanh toán booking

> [!abstract] Tóm tắt
> Cả hai đều là **khách trả online bằng thẻ trước khi ở** (không phải COD). Khác nhau ở **ai giữ tiền trong lúc chờ lễ tân duyệt**: với **Direct Payment** (PP SRS Medium) tiền vào thẳng tài khoản provider, hủy thì provider phải tự chuyển một khoản mới trả khách (payout); với **Escrow** (PP SRS Ultimo) tiền nằm ở **bên trung gian**, lễ tân duyệt thì mới chuyển cho provider, hủy thì trả lại khoản đang giữ (refund). Đề bài ghi escrow **thay thế** direct payment cho các booking dùng escrow (PP-MONEY-U01). Note này chỉ giải thích; việc chọn làm một hay cả hai đang chờ team chốt (D01 - A09).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/00-index|Terms]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling#A09 - Escrow là bắt buộc hay tùy chọn?|D01 - A09]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Hình dung trong một phút]] |
| 2 | [[#2. Các bên tham gia]] |
| 3 | [[#3. Direct Payment (Medium)]] |
| 4 | [[#4. Escrow (Ultimo)]] |
| 5 | [[#5. So sánh trực tiếp]] |
| 6 | [[#6. Ví dụ có số tiền]] |
| 7 | [[#7. Ánh xạ vào PP SRS và ai làm gì]] |
| 8 | [[#8. Làm cả hai được không?]] |
| 9 | [[#9. Bảng thuật ngữ nhanh]] |

## 1. Hình dung trong một phút

| Cách                                        | Ví dụ đời thường                                              | Tiền nằm ở đâu khi chờ duyệt          | Khách hủy thì                                 |
| ------------------------------------------- | ------------------------------------------------------------- | ------------------------------------- | --------------------------------------------- |
| COD *(không có trong đề, chỉ để phân biệt)* | Giao hàng thu tiền                                            | Chưa trả gì                           | Không mất gì                                  |
| **Direct Payment**                          | Chuyển khoản thẳng cho chủ homestay để giữ phòng              | **Tài khoản của provider**            | Chủ homestay phải **tự chuyển lại** cho khách |
| **Escrow**                                  | Mua trên Shopee: tiền nằm ở Shopee tới khi xác nhận nhận hàng | **Bên trung gian** (payment provider) | Bên trung gian **trả lại** khoản đang giữ     |

```mermaid
flowchart LR
    subgraph D["Direct Payment"]
        K1["Khách"] -- "trả tiền" --> P1["Provider<br/>(giữ tiền ngay)"]
    end
    subgraph E["Escrow"]
        K2["Khách"] -- "trả tiền" --> M2["Bên trung gian<br/>(giữ hộ)"]
        M2 -- "chỉ khi lễ tân duyệt" --> P2["Provider"]
    end
    style D fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style E fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
    style P1 fill:#935116,stroke:#6E2C00,color:#ffffff
    style M2 fill:#6C3483,stroke:#4A235A,color:#ffffff
```
![[Pasted image 20261124005154.png]]

Câu hỏi then chốt để nhớ: **"Trong lúc lễ tân chưa duyệt, tiền đang ở trong túi ai?"**

## 2. Các bên tham gia

| Bên                      | Vai trò                                                                   | Trong hệ thống của mình                                                  |
| ------------------------ | ------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Khách                    | Người đặt phòng, trả tiền                                                 | Người dùng Customer Portal                                               |
| **CP** (Customer Portal) | Bên **trả tiền** (payer): thu tiền khách, gửi booking cho PP              | Team partner trong squad                                                 |
| **PP** (Provider Portal) | Bên **thụ hưởng** (beneficiary): lưu reservation, lễ tân duyệt/hủy        | Team mình                                                                |
| Provider                 | Khách sạn/homestay, lễ tân dùng tài khoản provider                        | Người dùng PP                                                            |
| Payment provider         | Cổng thanh toán **sandbox** bên thứ ba (ví dụ Stripe, PayPal - chưa chốt) | Hệ thống ngoài (D02)                                                     |
| Ngân hàng                | Nơi tiền cuối cùng về tay provider                                        | Chỉ xuất hiện ở thao tác Payout; đề bài **không** yêu cầu ngân hàng thật |

```mermaid
flowchart TB
    KH["Khách"] --> CP["Customer Portal<br/>(payer)"]
    CP -- "booking + tham chiếu thanh toán" --> PP["Provider Portal<br/>(beneficiary)"]
    CP -- "thu tiền khách" --> PG["Payment provider sandbox<br/>(Stripe / PayPal)"]
    PP -- "release / refund / payout" --> PG
    PG -. "payout" .-> BK["Ngân hàng của provider"]
    LT["Lễ tân<br/>(tài khoản provider)"] -- "duyệt / hủy" --> PP
    style CP fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style PP fill:#1F618D,stroke:#154360,color:#ffffff
    style PG fill:#6C3483,stroke:#4A235A,color:#ffffff
```


![[Pasted image 20261124005231.png|399]]
## 3. Direct Payment (Medium)

Nguồn: PP-MONEY-M01, M02, M03.

### 3.1. Luồng thành công: đặt → duyệt

| Bước | Ai làm | Việc |
|---|---|---|
| 1 | Khách + CP | Khách trả tiền qua sandbox; tiền vào **thẳng tài khoản thanh toán của provider** |
| 2 | CP | **Chỉ sau khi thanh toán thành công** mới gửi booking order cho PP, kèm **tham chiếu thanh toán** |
| 3 | PP | Lưu reservation, giữ phòng, trạng thái "chờ duyệt" |
| 4 | Lễ tân | Duyệt → booking được xác nhận. **Không thu tiền lần hai** (tiền đã ở provider từ bước 1) |
| 5 | PP → CP | Báo kết quả xác nhận để CP hiển thị/gửi email cho khách |

```mermaid
sequenceDiagram
    actor K as Khách
    participant CP as Customer Portal
    participant PG as Payment sandbox
    participant PP as Provider Portal
    actor LT as Lễ tân
    K->>CP: Chọn phòng, bấm thanh toán
    CP->>PG: Thu tiền khách
    PG-->>CP: Thành công + paymentRef
    Note over PG: Tiền đã nằm ở tài khoản provider
    CP->>PP: Booking order + paymentRef
    PP-->>CP: Đã nhận, chờ duyệt
    LT->>PP: Duyệt booking
    Note over PP: Không thu tiền lần hai
    PP-->>CP: Booking CONFIRMED
    CP-->>K: Email xác nhận
```


![[Pasted image 20261124005323.png]]

### 3.2. Luồng hủy: payout riêng

Điểm đặc biệt của Medium: **không** được dùng refund API trên khoản thanh toán gốc. Provider phải tạo **một giao dịch mới**, chuyển từ tài khoản của provider sang khách (payout/transfer), có tham chiếu riêng.

```mermaid
sequenceDiagram
    actor K as Khách
    participant CP as Customer Portal
    participant PP as Provider Portal
    participant PG as Payment sandbox
    K->>CP: Yêu cầu hủy booking đã trả tiền
    CP->>PP: Cancel request
    PP->>PP: Hủy reservation, trả phòng về kho
    PP->>PG: Tạo payout MỚI provider → khách
    PG-->>PP: payoutRef, trạng thái PENDING
    PP-->>CP: Booking CANCELLED + payout PENDING
    PG-->>PP: Payout SUCCEEDED hoặc FAILED (+ lý do)
    PP-->>CP: Cập nhật trạng thái payout
    CP-->>K: Hiển thị kết quả hoàn tiền
```

![[Pasted image 20261124005418.png]]

PP-MONEY-M03 yêu cầu tách hai trạng thái: **booking đã hủy** và **payout** (pending / failed / succeeded) - booking có thể đã hủy xong nhưng tiền chưa về.

```mermaid
stateDiagram-v2
    [*] --> PAID_PENDING_REVIEW: CP gửi order kèm paymentRef
    PAID_PENDING_REVIEW --> CONFIRMED: Lễ tân duyệt
    PAID_PENDING_REVIEW --> CANCELLED: Khách hoặc lễ tân hủy
    CONFIRMED --> CANCELLED: Hủy sau khi duyệt
    CANCELLED --> PAYOUT_PENDING: Provider tạo payout riêng
    PAYOUT_PENDING --> PAYOUT_SUCCEEDED
    PAYOUT_PENDING --> PAYOUT_FAILED
    PAYOUT_SUCCEEDED --> [*]
```

![[Pasted image 20261124005518.png|265]]
### 3.3. Điểm yếu (lý do đề bài đưa escrow lên Ultimo)

| Điểm yếu | Hậu quả |
|---|---|
| Provider giữ tiền ngay từ đầu | Khách phụ thuộc vào thiện chí/khả năng chi trả của provider khi hủy |
| Hoàn tiền là một giao dịch mới | Có thể **thất bại** (tài khoản provider không đủ tiền, lỗi cổng) → khách mất tiền dù booking đã hủy |
| Hai tham chiếu tách rời (payment gốc + payout) | Đối soát phức tạp hơn |

## 4. Escrow (Ultimo)

Nguồn: PP-MONEY-U01. Escrow = **bên thứ ba giữ tiền của khách cho tới khi điều kiện giải ngân đã thống nhất được thỏa** - ở đây điều kiện là **lễ tân duyệt**.

### 4.1. Năm thao tác của escrow

| # | Thao tác | Nghĩa | Ví dụ đời thường | Ai khởi tạo (theo SRS) |
|---|---|---|---|---|
| 1 | **Authorize** | "Đặt cọc tạm" trên thẻ khách: khóa một khoản nhưng **chưa trừ** | Khách sạn quẹt thẻ giữ cọc lúc check-in | CP |
| 2 | **Capture** | Trừ thật khoản đã authorize; tiền về **bên trung gian** | Shopee trừ tiền khi đặt hàng | CP, **trước** khi lễ tân review |
| 3 | **Release / Transfer** | Chuyển tiền đã capture cho provider | Shopee trả tiền cho shop khi đơn hoàn tất | PP, sau khi **lễ tân duyệt** |
| 4 | **Payout** | Rút từ tài khoản của provider ở cổng thanh toán về **ngân hàng** | Shop rút tiền Shopee về ngân hàng | Provider / cổng thanh toán |
| 5 | **Refund** | Trả lại khoản đã capture cho khách | Shopee hoàn tiền khi hủy đơn | PP, khi **hủy** |

```mermaid
flowchart LR
    A["1. Authorize<br/>khóa tạm trên thẻ"] --> C["2. Capture<br/>tiền về bên trung gian"]
    C --> H{"Lễ tân?"}
    H -- "Duyệt" --> R["3. Release/Transfer<br/>tiền sang provider"]
    R --> P["4. Payout<br/>provider rút về ngân hàng"]
    H -- "Hủy" --> F["5. Refund<br/>trả lại khách"]
    style A fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style C fill:#6C3483,stroke:#4A235A,color:#ffffff
    style R fill:#1E8449,stroke:#145A32,color:#ffffff
    style P fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style F fill:#922B21,stroke:#641E16,color:#ffffff
```

![[Pasted image 20261124005651.png]]

Vì sao CP phải **capture trước** khi lễ tân duyệt mà không chỉ authorize? Khoản authorize trên thẻ thường **tự hết hạn sau vài ngày** (tùy cổng thanh toán), trong khi đề bài nói booking chờ duyệt **không tự hết hạn** (PP-BOOK-S02). Capture xong thì tiền nằm an toàn ở bên trung gian bao lâu cũng được.

### 4.2. Luồng thành công: đặt → duyệt → release vào ngày check-in

```mermaid
sequenceDiagram
    actor K as Khách
    participant CP as Customer Portal
    participant PG as Payment sandbox (escrow)
    participant PP as Provider Portal
    actor LT as Lễ tân
    K->>CP: Chọn phòng, bấm thanh toán
    CP->>PG: Authorize
    PG-->>CP: authorizeRef
    CP->>PG: Capture
    PG-->>CP: captureRef
    Note over PG: Tiền ĐANG GIỮ ở bên trung gian
    CP->>PP: Booking + captureRef (captured-and-held)
    PP-->>CP: Đã nhận, chờ duyệt
    LT->>PP: Duyệt booking
    Note over PG: Tiền VẪN GIỮ tới ngày check-in
    PP-->>CP: Booking CONFIRMED
    CP-->>K: Email xác nhận
    Note over PP: Đầu ngày check-in (giờ branch), job release chạy
    PP->>PG: Release/Transfer cho provider
    PG-->>PP: transferRef
    Note over PP: Không thu tiền khách lần hai
    PP-->>CP: FUNDS_UPDATED (ESCROW_RELEASE)
```

![[Pasted image 20261124005810.png]]
### 4.3. Luồng hủy: trả lại khoản đang giữ

SRS: *"On cancellation, PP initiates the return of the held payment to the customer and reports the actual outcome."* PP là bên **khởi tạo** việc trả lại.

```mermaid
sequenceDiagram
    actor K as Khách
    participant CP as Customer Portal
    participant PP as Provider Portal
    participant PG as Payment sandbox (escrow)
    K->>CP: Yêu cầu hủy
    CP->>PP: Cancel request
    PP->>PP: Hủy reservation, trả phòng về kho
    PP->>PG: Refund khoản đang giữ
    PG-->>PP: refundRef, PENDING
    PP-->>CP: Booking CANCELLED + refund PENDING
    PG-->>PP: Refund SUCCEEDED hoặc FAILED (+ lý do)
    PP-->>CP: Kết quả thực của refund
    CP-->>K: Hiển thị kết quả hoàn tiền
```
![[Pasted image 20261124005848.png]]
### 4.4. Vòng đời trạng thái tiền trong escrow

```mermaid
stateDiagram-v2
    [*] --> AUTHORIZED: CP authorize
    AUTHORIZED --> CAPTURED_HELD: CP capture
    CAPTURED_HELD --> RELEASED: Đã duyệt và tới ngày check-in, PP release
    CAPTURED_HELD --> REFUND_PENDING: Hủy trước check-in, PP khởi tạo refund
    REFUND_PENDING --> REFUNDED
    REFUND_PENDING --> REFUND_FAILED
    REFUND_FAILED --> REFUND_PENDING: Gửi lại
    RELEASED --> PAID_OUT: Provider payout về ngân hàng
    REFUNDED --> [*]
    PAID_OUT --> [*]
```
![[Pasted image 20261124005858.png|547]]

**Luật hủy của PP (chốt 2026-11-24, phương án A theo CP C4, [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13 - Luật hủy booking dùng escrow|Rationale R13]]):** lễ tân duyệt thì tiền **vẫn giữ**; PP release vào đầu ngày check-in (giờ branch), hoặc ngay khi duyệt vào/sau ngày đó. Vì vậy khách hủy trước check-in luôn đi luồng 4.3 (tiền còn `CAPTURED_HELD`); từ ngày check-in khách không hủy được (`CHECK_IN_REACHED`, đã có trong contract). Không có cạnh `RELEASED → REFUND_PENDING`; lễ tân hủy sau khi tiền đã release xử lý theo PQ-37. Ảnh chụp sơ đồ (Pasted image) ở mục 4 là bản cũ trước 2026-11-24 - xem mermaid. Lời gọi PayPal đi qua circuit breaker; PayPal chết thì booking vẫn đổi trạng thái, tiền báo `PENDING` và job gửi lại sau ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13a - Circuit breaker cho lời gọi PayPal (release / refund)|R13a]]).

Trạng thái `REFUND_PENDING / REFUNDED / REFUND_FAILED` chính là phần PP-MONEY-M03 còn giữ ở Ultimo: vẫn phải báo CP kết quả thực, phân biệt booking đã hủy với tiền đã về hay chưa (xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline#4. Giải thích các ID không còn hiệu lực đầy đủ|D01 baseline §4]]).

## 5. So sánh trực tiếp

| Tiêu chí | Direct Payment (Medium) | Escrow (Ultimo) |
|---|---|---|
| Khách trả lúc nào | Trước khi CP gửi booking | Trước khi lễ tân review (authorize + capture) |
| Tiền nằm ở đâu khi chờ duyệt | Tài khoản provider | **Bên trung gian** |
| Lễ tân duyệt thì | Chỉ xác nhận | Xác nhận; tiền vẫn giữ, PP release cho provider vào **ngày check-in** |
| Khách hủy thì | Provider tạo **payout mới** | PP **refund** khoản đang giữ |
| Hoàn tiền có thể thất bại vì provider? | Có (provider hết tiền, lỗi tài khoản) | Hầu như không - tiền chưa tới provider |
| Số thao tác với cổng thanh toán | 2 (pay, payout) | 5 (authorize, capture, release, payout, refund) |
| Provider nhận tiền | Ngay | Sau khi duyệt |
| An toàn cho khách | Thấp hơn | Cao hơn |
| Độ phức tạp thiết kế | Thấp hơn | Cao hơn (nhiều trạng thái, nhiều tham chiếu) |
| ID trong PP SRS | PP-MONEY-M01, M02, M03 | PP-MONEY-U01 (+ phần giữ lại của M03) |

Tiền "nằm ở đâu" theo thời gian:

```mermaid
flowchart TB
    subgraph DP["Direct Payment"]
        direction LR
        d1["Khách trả"] --> d2["Ở provider<br/>(chờ duyệt)"] --> d3["Ở provider<br/>(đã duyệt)"]
        d2 -. "hủy" .-> d4["Provider payout<br/>về khách"]
    end
    subgraph ES["Escrow"]
        direction LR
        e1["Khách trả"] --> e2["Ở bên trung gian<br/>(chờ duyệt)"] --> e3["Ở provider<br/>(đã duyệt)"]
        e2 -. "hủy" .-> e4["Refund<br/>về khách"]
    end
    style d2 fill:#935116,stroke:#6E2C00,color:#ffffff
    style e2 fill:#6C3483,stroke:#4A235A,color:#ffffff
    style DP fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style ES fill:#f4ecf7,stroke:#6C3483,color:#1a1a1a
```
![[Pasted image 20261124005927.png]]
## 6. Ví dụ có số tiền

Khách đặt 2 đêm × 50 USD = **100 USD** ở một homestay tại Đà Nẵng, rồi đổi ý hủy trước khi lễ tân duyệt.

| Thời điểm | Direct Payment | Escrow |
|---|---|---|
| Khách bấm thanh toán | Thẻ khách −100; provider +100 | Thẻ khách khóa 100 (authorize) → trừ 100 (capture); bên trung gian giữ 100 |
| Booking chờ duyệt | Provider đang có 100 | Bên trung gian giữ 100, provider chưa có gì |
| Khách hủy | Provider phải tạo payout 100 sang khách. Nếu tài khoản provider chỉ còn 30 → **payout FAILED**, khách chưa nhận lại tiền | PP gọi refund 100 → bên trung gian trả lại khách |
| Kết quả | Booking CANCELLED, payout có thể PENDING/FAILED một thời gian | Booking CANCELLED, refund thường SUCCEEDED |

Nếu lễ tân **duyệt** thay vì hủy: Direct Payment không có gì xảy ra thêm với tiền; Escrow thì tiền vẫn ở bên trung gian tới ngày check-in, khi đó PP release 100 cho provider, sau đó provider có thể payout 100 về ngân hàng.

## 7. Ánh xạ vào PP SRS và ai làm gì

| Thao tác | CP làm | PP làm | ID |
|---|---|---|---|
| Thu tiền (direct) | ✅ | Nhận paymentRef | PP-MONEY-M01 |
| Payout hoàn tiền (direct) | Hiển thị kết quả | ✅ Khởi tạo, báo trạng thái | PP-MONEY-M02, M03 |
| Authorize + Capture (escrow) | ✅ | Nhận tham chiếu khoản captured-held | PP-MONEY-U01 |
| Release/Transfer (escrow) | - | ✅ Sau khi lễ tân duyệt | PP-MONEY-U01 |
| Refund (escrow) | Hiển thị kết quả | ✅ Khởi tạo khi hủy, báo kết quả thực | PP-MONEY-U01 (+ M03 phần giữ lại) |
| Duyệt chỉ cho lễ tân, khách/lễ tân đều hủy được, báo CP | - | ✅ | PP-MONEY-S01 (phần giữ lại) |

Ở cấp Ultimo, mọi trao đổi giữa PP và CP ở bảng trên đi qua **Kafka request/response** (INT-U01 → U03); PP gọi payment sandbox là gọi **hệ thống ngoài** - thể hiện ở D02 và BE component D10.

```mermaid
flowchart LR
    CP["Customer Portal"] -- "Kafka: booking + captureRef" --> RES["Reservation Service"]
    RES -- "Kafka nội bộ: release / refund" --> PAY["Payment/Escrow Service"]
    PAY -- "HTTPS" --> PG["Payment sandbox<br/>(hệ thống ngoài)"]
    RES -- "Kafka: kết quả booking + refund" --> CP
    style RES fill:#1F618D,stroke:#154360,color:#ffffff
    style PAY fill:#1F618D,stroke:#154360,color:#ffffff
    style PG fill:#6C3483,stroke:#4A235A,color:#ffffff
    style CP fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

Tên service ở sơ đồ trên là **ứng viên** từ PLAN-M1-01, chờ D03 chốt.

## 8. Làm cả hai được không?

Được - câu trong PP-MONEY-U01 ghi escrow thay thế direct payment *"**for bookings using escrow**"*, nghĩa là hai kiểu có thể cùng tồn tại, mỗi booking dùng một kiểu.

```mermaid
flowchart TB
    B["Booking mới"] --> M{"paymentMode?"}
    M -- "ESCROW" --> E["Luồng §4<br/>authorize → capture → release / refund"]
    M -- "DIRECT" --> D["Luồng §3<br/>pay → confirm / payout"]
    style M fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style E fill:#6C3483,stroke:#4A235A,color:#ffffff
    style D fill:#935116,stroke:#6E2C00,color:#ffffff
```

| Hạng mục                                         | Chỉ escrow                  | Cả hai                                                                 |
| ------------------------------------------------ | --------------------------- | ---------------------------------------------------------------------- |
| Đáp ứng đề nếu escrow **thay thế** Medium        | ✅                           | ✅ (thừa)                                                               |
| Đáp ứng đề nếu giảng viên muốn Medium **vẫn có** | ❌ thiếu M01, M02            | ✅                                                                      |
| Chi phí thiết kế M1                              | Thấp                        | Thêm `paymentMode` + một nhánh luồng                                   |
| Chi phí code M2                                  | Một luồng                   | Gần gấp đôi phần thanh toán; CP cũng phải hỗ trợ hai luồng             |
| Lý do nghiệp vụ                                  | Đơn giản, an toàn cho khách | Provider uy tín nhận tiền nhanh (direct), provider mới bắt buộc escrow |

Trạng thái: ✅ **chốt chỉ làm escrow** (người dùng 2026-11-25, theo CP K47; PQ-03). Contract vẫn giữ `DIRECT`, `RETURN_PAYOUT` cho Medium nhưng squad không dùng. Đã hỏi ở [[assignment-requirements/forum-qna/discussion-03/00-index|Forum D03]], thầy chưa trả lời; nếu thầy yêu cầu cả luồng Medium thì mở lại. Phân tích ở trên giữ để tham khảo.

## 9. Bảng thuật ngữ nhanh

| Thuật ngữ | Nghĩa ngắn |
|---|---|
| Payer | Bên trả tiền - CP thay mặt khách |
| Beneficiary | Bên thụ hưởng - PP / provider |
| Sandbox | Môi trường thử của cổng thanh toán, tiền giả, không cần ngân hàng thật |
| Direct payment | Khách trả thẳng cho provider |
| Payout | Chuyển tiền **ra** từ tài khoản ở cổng thanh toán (sang khách ở Medium, về ngân hàng ở Escrow) |
| Refund | Hoàn lại trên chính khoản thanh toán gốc |
| Escrow | Bên trung gian giữ tiền tới khi đủ điều kiện giải ngân |
| Authorize | Khóa tạm một khoản trên thẻ, chưa trừ |
| Capture | Trừ thật khoản đã authorize |
| Release / Transfer | Chuyển tiền đang giữ cho provider |
| Held | Trạng thái tiền đã capture, đang được giữ, chưa release |
| paymentRef / captureRef / refundRef / payoutRef | Mã tham chiếu giao dịch, PP phải lưu để đối soát và báo CP |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/terms/00-index|Terms]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi#2.6. Reservation (Primary Resource), duyệt booking và kết quả tiền|PP SRS 2.6 (VI)]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/01-requirement-baseline|D01 - Requirement Baseline]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling|D01 - Xử lý điểm bất thường SRS]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/00-index|D10 - BE Component Reservation & Payment-Escrow]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]]
