---
id: PLAN-M1-02
design: D12
tags: [planning, milestone-1, design-walkthrough, frontend, booking, pps]
aliases: [D12 Walkthrough, Booking Components Walkthrough]
status: proposed
created: 2026-11-25
---
# 🧾 D12 - Walkthrough Booking Components

> [!abstract] Tóm tắt
> Frontend component diagram số 1: gói **Booking Components**, nơi lễ tân xem danh sách quy trình, duyệt, hủy, archive booking và thử lại thao tác tiền. Bên trong có UI → hook → service, dùng headless table của D13. **B1 → B7 team duyệt 2026-11-28** (PQ-59). API REST giữa frontend và Booking do D12 đề xuất và **D10 đã xác nhận** (PQ-60, Tran Nhat Minh xác nhận ở D10, 2026-11-26). Sơ đồ: [[technical-documents/c4/06-component-booking-components|C4 L3 - Booking Components]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/00-index|D12 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Frontend]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough|D13 Headless]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào]] |
| 2 | [[#2. Vì sao chọn duyệt booking]] |
| 3 | [[#3. Các component]] |
| 4 | [[#4. Bốn danh sách quy trình]] |
| 5 | [[#5. API đề xuất cho frontend]] |
| 6 | [[#6. Duyệt và hủy từng bước]] |
| 7 | [[#7. Hiển thị tiền và booking đối tác]] |
| 8 | [[#8. Độ phủ requirement và thay đổi truy vết]] |
| 9 | [[#9. Tác động tới các design sau]] |
| 10 | [[#10. Chuẩn bị vấn đáp]] |

## 1. Đầu vào

| Nguồn | Dùng gì | Trạng thái |
|---|---|---|
| ARCH-D03, ARCH-D04, ARCH-D05 | Một component nghiệp vụ + headless của nó; container khác không vẽ bên trong | Requirement |
| PP-BOOK-S02, PP-ROOM-M02, PP-MONEY-S01, M03, U01 🎁 | Giữ phòng không tự hết hạn, danh sách quy trình, duyệt, hủy, trạng thái tiền | Requirement |
| [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-08 Reservation status\|SM-08]], SM-09, SM-11 | Trạng thái booking, escrow, tiền | ✅ / đề xuất theo từng dòng |
| PQ-37, A13 | Luật lễ tân hủy từ ngày check-in; lễ tân dùng tài khoản provider | ✅ |
| PQ-24 | Danh sách của lễ tân truy vấn cả hai shard | ✅ |
| PQ-13, PQ-43 | Booking đối tác `OWNER_COLLECTED` (contract PMS phần 4 (bản 18/12), thay `PARTNER_COLLECTED`) | ✅ |
| D07, D09 | Mã lỗi, `504`, quy tắc phụ thuộc, tên container | ✅ PQ-61, PQ-58 (2026-11-28) |
| D10 | API Booking | ✅ D10 xác nhận API của §5 (PQ-60, 2026-11-26), xem [[technical-documents/c4/04-component-booking-service#4. API REST cho frontend (PQ-60)\|C4 L3 Booking Service §4]] |

## 2. Vì sao chọn duyệt booking

| Ứng viên | Nhận xét |
|---|---|
| **Booking** (chọn) | Chạm Primary Resource; có danh sách, hành động, xác nhận, lỗi khó (kết quả chưa biết); dùng chung mẫu bảng với phòng nên chứng minh được headless |
| Property | Nhiều form và ảnh, ít quy tắc trạng thái |
| Rating | Chỉ đọc |
| PMS | Phụ thuộc contract hai squad chưa chốt |

Cũng khớp tên task S2-07. A11 đặt màn hình PP-ROOM-M02 cạnh chỗ duyệt, nên danh sách và duyệt nằm chung gói.

## 3. Các component

![[technical-documents/c4/06-component-booking-components.excalidraw]]

| Component | Tầng | Trách nhiệm |
|---|---|---|
| Booking Workflow | UI | Bốn danh sách, bộ lọc, nút archive; truyền loader, hành động và template cho headless table |
| Booking Row | UI | Template một dòng: khách, kỳ ở, huy hiệu trạng thái và tiền |
| Booking Detail | UI | Khách, kỳ ở, giá, giảm giá đã áp, trạng thái tiền |
| Decision Panel | UI | Nút Duyệt, Hủy (có lý do), Thử lại tiền |
| `useBookingWorkflow` | Hook | Bộ lọc trên URL, hàm tải trang, archive và khôi phục |
| `useBookingDetail` | Hook | Tải một booking, tải lại sau quyết định |
| `useBookingDecision` | Hook | Chạy hành động, xử lý lỗi, đọc lại khi kết quả chưa biết |
| Booking API | Service | Gọi REST qua HttpUtil |
| Booking Mapper | Service | DTO → model hiển thị, tách khỏi tên trường của backend |

**B1, B2:** UI chỉ gọi hook; hook gọi service; service là nơi **duy nhất** biết URL (FE-L02 → L04). Gói không có store riêng: dữ liệu danh sách nằm trong hook, chỉ phiên, city và thông báo lấy từ State Management (FE-L05).

**Ảnh và icon:** như mọi gói tính năng (D09), tầng UI của Booking Components tải icon và ảnh từ container `Assets` (C4 06 v2).

## 4. Bốn danh sách quy trình

PP-ROOM-M02 đòi danh sách quy trình đã định nghĩa, pending mới nhận lên đầu, và archive khỏi quy trình.

| Danh sách | Gồm | Sắp xếp |
|---|---|---|
| Chờ duyệt | `PENDING_APPROVAL`, chưa archive | Mới nhận **lên đầu** |
| Đã xác nhận | `CONFIRMED`, chưa archive | Check-in gần nhất lên đầu |
| Đã hủy | `CANCELLED`, chưa archive | Mới hủy lên đầu |
| Đã archive | Có dòng `workflow_archive` | Mới archive lên đầu |

**B5 - archive khác hủy:** archive chỉ ẩn khỏi danh sách đang xử lý, không đổi `status`, không nhả phòng, khôi phục được. Chỉ archive khi `CONFIRMED` hoặc `CANCELLED` (đề xuất SM-08), để booking chờ duyệt không bị ẩn mất.

Booking **không tự hết hạn** khi chờ duyệt (PP-BOOK-S02), nên màn hình không có đồng hồ đếm ngược.

**Một nước lỗi:** danh sách đọc hai shard (PQ-24). Nếu shard Thái lỗi, vẫn hiện booking Việt Nam kèm dải cảnh báo "tạm thời chưa tải được Thái Lan", không báo lỗi cả trang.

## 5. API đề xuất cho frontend

> [!success] Đã chốt ở D10 (PQ-60, Tran Nhat Minh xác nhận ở D10, 2026-11-26)
> Contract với CP chỉ có API cho partner. D10 giữ nguyên bảng dưới và thêm ba hành vi ở cuối mục (lặp lại an toàn, luật `409`, `504 OUTCOME_UNKNOWN`). Tiền tố `/api/v1`, đi qua Gateway, danh tính JWE. Nguồn chuẩn: [[technical-documents/c4/04-component-booking-service#4. API REST cho frontend (PQ-60)|C4 L3 Booking Service §4]].

| API | Việc | Lỗi riêng |
|---|---|---|
| `GET /bookings?list=&branchId=&q=&sort=&cursor=&limit=` | Một trang danh sách, keyset; trả `nextCursor` và `total` (bổ sung 2026-12-20, PQ-1901) | `DATA_SHARD_UNAVAILABLE` khi cả hai shard lỗi |
| `GET /bookings/{bookingId}` | Chi tiết | `404` |
| `POST /bookings/{bookingId}/approval` | Duyệt | `409 VERSION_CONFLICT`, `409 INVALID_STATE` |
| `POST /bookings/{bookingId}/cancellation` | Hủy, có `reason` | như trên, `FUNDS_RELEASED` (PQ-37) |
| `PUT` / `DELETE /bookings/{bookingId}/workflow-archive` | Archive / khôi phục | `409 INVALID_STATE` |
| `POST /bookings/{bookingId}/funds-retry` | Tạo thao tác tiền mới khi `FAILED` (SM-09 T7) | `409 INVALID_STATE` |

**Bổ sung 2026-12-20 ([[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/05-pending-questions/02-closed-history|PQ-1901]], chờ D10 xác nhận):** `sort=<cột>,<asc|desc>` cho sắp xếp theo cột (cursor mã hóa giá trị cột và `bookingId`); `total` là tổng số dòng khớp bộ lọc trên cả hai shard, để hiện "10 trên 48". Không có nhảy tới trang N.

Thao tác ghi gửi `If-Match: <version>`. Phản hồi luôn trả trạng thái mới để màn hình không phải đoán. Trang danh sách có `unavailableCountries` cho trường hợp một shard lỗi.

D10 thêm ba hành vi (lấy từ D07 §8, ✅ PQ-61 2026-11-28):

1. Gửi lại duyệt hoặc hủy cho booking **đã ở trạng thái đích** trả trạng thái hiện tại với `200`, không tạo hiệu ứng lần hai.
2. `409 VERSION_CONFLICT` chỉ khi `If-Match` lệch `version` **và** booking chưa ở trạng thái đích; phản hồi kèm trạng thái mới.
3. Ghi mà hết thời gian chờ thì Gateway trả `504 OUTCOME_UNKNOWN`; frontend đọc lại bằng `GET /bookings/{bookingId}` trước khi cho bấm tiếp.

```json
{
  "bookingId": "3f1c2a90-0c5e-4c86-9d43-5a0e2d6b7c11",
  "version": 4,
  "status": "PENDING_APPROVAL",
  "source": "CP",
  "branchName": "Example Hotel Da Nang",
  "roomName": "Deluxe Twin",
  "quantity": 1,
  "checkIn": "2026-12-24",
  "checkOut": "2026-12-26",
  "guest": { "fullName": "Example Guest", "adults": 2, "children": 0 },
  "total": { "currency": "USD", "value": "90.00" },
  "paymentMode": "ESCROW",
  "funds": { "status": "HELD", "failureReason": null },
  "allowedActions": ["APPROVE", "CANCEL"],
  "blockedReason": null
}
```

**B3 - vì sao backend trả `allowedActions`:** luật hủy phụ thuộc trạng thái escrow, ngày check-in theo giờ của branch và nguồn booking (PQ-37, PQ-13). Nếu frontend tự tính, hai nơi sẽ lệch nhau. Frontend chỉ bật nút theo danh sách này; backend **vẫn kiểm lại** khi nhận thao tác.

## 6. Duyệt và hủy từng bước

```mermaid
stateDiagram-v2
    [*] --> READY
    READY --> CONFIRMING: bấm Duyệt hoặc Hủy
    CONFIRMING --> READY: đóng hộp thoại
    CONFIRMING --> SUBMITTING: xác nhận
    SUBMITTING --> DONE: 200
    SUBMITTING --> STALE: 409
    SUBMITTING --> FAILED: 4xx khác, 503
    SUBMITTING --> RECHECKING: 504 hoặc mất mạng
    STALE --> READY: tải lại và báo đã thay đổi
    FAILED --> READY: người dùng thử lại
    RECHECKING --> DONE: trạng thái đã đổi
    RECHECKING --> READY: trạng thái chưa đổi
    RECHECKING --> UNKNOWN: vẫn không đọc được
    UNKNOWN --> RECHECKING: nút Kiểm tra lại
    DONE --> [*]
```

| Tình huống | Màn hình làm gì |
|---|---|
| Bấm hai lần | `useActionButton` chặn lần hai khi đang chờ |
| `409` | Tải lại booking, báo "booking vừa được cập nhật", không tự làm lại |
| `503 BOOKING_UNAVAILABLE` | Báo thử lại sau; thao tác chắc chắn chưa chạy khi Gateway báo hết instance |
| `504 OUTCOME_UNKNOWN`, mất mạng giữa chừng | **B4:** đọc lại trạng thái tối đa 3 lần, cách 2 s; **không** gửi lại thao tác |
| `FUNDS_RELEASED` | Nút Hủy bị khóa, hiện lý do (PQ-37) |

```mermaid
sequenceDiagram
    autonumber
    actor L as Lễ tân
    participant D as Decision Panel
    participant H as useBookingDecision
    participant A as Booking API
    participant G as API Gateway
    participant B as Booking Service
    L->>D: Duyệt
    D->>H: confirm rồi approve
    H->>A: approve(id, version)
    A->>G: POST /bookings/{id}/approval
    G->>B: chuyển tới instance khỏe
    alt 200
        B-->>H: CONFIRMED, tiền vẫn HELD
        H-->>D: cập nhật, thông báo
    else 504
        G-->>H: OUTCOME_UNKNOWN
        H->>A: get(id)
        A-->>H: trạng thái thật
        H-->>D: CONFIRMED hoặc còn PENDING_APPROVAL
    end
```

## 7. Hiển thị tiền và booking đối tác

| Trường hợp | Hiển thị |
|---|---|
| Đã duyệt, escrow `HELD` | "Tiền giữ tới ngày check-in" (D04 R13) |
| Tiền `PENDING` | "Đang chuyển" - booking vẫn giữ trạng thái của nó (PP-MONEY-M03) |
| Tiền `FAILED` | Lý do từ PayPal và nút Thử lại |
| Booking đã hủy, tiền đang hoàn | Tách hai dòng: "Đã hủy" và "Đang hoàn tiền" |
| `OWNER_COLLECTED` | "Provider Portal thu tiền"; không có nút tiền |
| `SIMULATED` | Không hiện escrow |

**Ngôn ngữ (F11):** mọi chữ trên các màn hình này lấy qua `useT` ở tầng UI; mã lỗi của API dịch bằng khóa `errors.<code>`; tiền và ngày định dạng theo ngôn ngữ nhưng ngày ở vẫn theo múi giờ của branch. Không đổi component, API hay luồng duyệt. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design|D09 i18n]].

## 8. Độ phủ requirement và thay đổi truy vết

| ID | Đáp ứng ở |
|---|---|
| ARCH-D03 → D06 | Sơ đồ [[technical-documents/c4/06-component-booking-components\|06-component-booking-components]] |
| FE-L01 → L05 | §3 |
| FE-M02, FE-M03 | §3, cấu trúc gói ở D09 §4 |
| FE-U01, FE-U02 | Dùng headless table (D13); component nghiệp vụ thứ nhất |
| PP-BOOK-S02 | §4 |
| PP-ROOM-M02 | §4 |
| PP-MONEY-S01, M03, U01 🎁 | §5 → §7 |
| PP-BOOK-U01 (phía frontend) | §6: `503`, `504`, không đổi cấu hình client |

### Thay đổi truy vết để dán vào PR

| Hạng mục D01 | Đề xuất cập nhật |
|---|---|
| ARCH-D03 (component 1) | Trỏ `technical-documents/c4/06-component-booking-components` |
| PP-ROOM-M02, PP-MONEY-M03 | Thêm D12 §4, §7 (phía frontend) |
| PP-BOOK-U01 | Thêm D12 §6 |

Câu hỏi còn mở: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] (PQ-59 đã chốt 2026-11-28; PQ-60 đã chốt ở D10).

## 9. Tác động tới các design sau

| Design | Phải làm |
|---|---|
| D10 | ✅ Đã xác nhận §5 (PQ-60, 2026-11-26); không đổi đường dẫn, thêm ba hành vi ở cuối §5 |
| D13 | Headless table cho §3; không biết `booking` |
| D14 | Luồng duyệt booking dùng §6 |
| D17 | §10 |
| S2-07 | Sơ đồ v1 là đầu ra; còn review |
| ~~S1-23c (#29)~~ | ~~Wireframe dùng §4, §7~~ - task wireframe bỏ 2026-12-02 |

## 10. Chuẩn bị vấn đáp

| Question | Answer |
|---|---|
| Why is this component a good example? | *"It touches the primary resource and has a list, decisions, confirmation and hard failures. It also shares its table behaviour with the room list, so the headless idea is visible."* |
| Why does the backend send allowed actions? | *"The cancel rule depends on escrow state, the branch's check-in date and the booking source. One place should decide. The screen shows the buttons, and the backend still checks every action."* |
| The gateway times out after approving. What does the user see? | *"The screen does not send the approval again. It reads the booking and shows its real state. If it cannot read it, it says so and offers to check again."* |
| Is archiving the same as cancelling? | *"No. Archiving hides a booking from the active lists and can be undone. It does not change the status and does not release rooms."* |
| One country's database is down. | *"The list still shows the other country, with a warning that names the one we could not load."* |
| Where is the business logic, in the UI or the hook? | *"The hook decides what happens, the service knows the URL, and the UI only renders. The real business rules stay in Booking Service."* |

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/06-component-booking-components|C4 L3 - Booking Components]]
- [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough|D13 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]
