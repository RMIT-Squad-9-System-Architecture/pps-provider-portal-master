---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, pending-questions, data-model, decision, pps]
aliases: [D04 Pending Decisions, D04 Decision Analysis, D04 Quyết định chờ xác nhận]
status: Decided
created: 2026-11-24
---
# ⚖️ Phân tích quyết định D04 (D1 → D4)

> [!abstract] TL;DR
> Khi vẽ data model v0.1 (D04), agent phải tự chọn 4 điểm mà requirement và contract chưa nói rõ. Các lựa chọn này **đã vẽ vào ERD và state machine**. **2026-11-24: cả 4 điểm đã chốt** (D3 chốt qua PQ-13). Chuyển từ `d04-service-data-model/03-pending-decisions` về sổ câu hỏi ngày 2026-11-24; việc còn treo kèm theo (PQ-07, PQ-08) đã đóng sau phản hồi CP. **Cập nhật 2026-11-24 theo [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|CP Alignment]]: D2 đổi sang phương án A** (release vào ngày check-in, CP C4) và **D4 đổi thành cả squad dùng Excalidraw** (CP C3). Note này liệt kê từng điểm: bối cảnh, các phương án, đề xuất, chỗ bị ảnh hưởng và ai phải chốt. Trạng thái các việc còn treo chỉ cập nhật ở note nhóm tương ứng của sổ câu hỏi.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24|Phản hồi CP]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index|D04 Index]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 0 | [[#0. Tổng hợp]] |
| 1 | [[#1. Thời gian khóa tài khoản]] |
| 2 | [[#2. Khách hủy sau khi escrow đã release]] |
| 3 | [[#3. Thanh toán booking từ squad đối tác qua PMS]] |
| 4 | [[#4. Công cụ vẽ ERD khác nhau giữa CP và PP]] |
| 5 | [[#5. Cách ghi nhận khi đã chốt]] |

## 0. Tổng hợp

Việc kèm đã xong: PQ-08 ⚫ bỏ (phương án A không cần lỗi mới), PQ-07 ✅ (CP nhận ký hiệu). D3 đã chốt ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|PQ-13]]. Phát sinh từ D2 và đã chốt: luật lễ tân hủy sau release ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|PQ-37]]).

| #   | Quyết định                                               | Câu hỏi mở | Đề xuất hiện tại                                                               | Ai chốt                          | Trạng thái                                                                                                                                                                                                     |
| --- | -------------------------------------------------------- | ---------- | ------------------------------------------------------------------------------ | -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| D1  | Khóa tài khoản sau 5 lần login sai                       | Q-D04-2    | Khóa **15 phút**, tự mở khi hết hạn hoặc khi reset mật khẩu                    | Người dùng                       | ✅ Chốt đề xuất 2026-11-24 ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2b. R12 - R14: quyết định chốt từ D04 Pending Decisions\|R12]])                              |
| D2  | Khách hủy booking khi tiền escrow đã chuyển cho provider | Q-D04-3    | **Phương án A**: giữ escrow tới ngày check-in, job release đầu ngày check-in (đổi từ B) | Người dùng + CP | ✅ Chốt lại 2026-11-24 theo CP C4 ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13 - Luật hủy booking dùng escrow\|R13]]); ✅ lễ tân hủy sau release: PQ-37 |
| D3  | Booking từ squad đối tác qua PMS thanh toán thế nào      | Q-D04-4    | Thêm `payment_mode = PARTNER_COLLECTED`                                        | Người dùng (PP + CP tự chốt)     | ✅ Chốt 2026-11-24 (PQ-13): squad đối tác tự thu tiền, PP chỉ ghi nhận, không escrow |
| D4  | CP vẽ draw.io, PP vẽ Excalidraw                          | Q-D04-1    | **Cả squad dùng Excalidraw**, cùng ký hiệu HO-M1-03                            | Người dùng + CP                  | ✅ Chốt 2026-11-24 ([[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#2b. R12 - R14: quyết định chốt từ D04 Pending Decisions\|R14]]); CP nhận ký hiệu (K45) và đổi sang Excalidraw (K46) |

Nguồn chốt: người dùng trả lời trong phiên làm việc 2026-11-24 - "D1 → chốt đề xuất; D2 → chọn cái nào cũng được nhưng phải document lại flow và update design; D4 → chốt như đề xuất; D3 để đấy tôi suy nghĩ". D3 chốt sau cùng ngày (PP + CP tự chốt, PQ-13). Cuối ngày, sau phản hồi CP, người dùng chọn "Theo CP: phương án A" cho D2; D4 theo CP C3.

```mermaid
flowchart LR
    D1["D1 Khóa 15 phút"] --> OK["Đã chốt 2026-11-24"]
    D2["D2 Release ngày check-in"] --> OK
    D4["D4 Cả squad Excalidraw"] --> OK
    D3["D3 PARTNER_COLLECTED"] --> OK
    OK --> CP["CP đã nhận 2026-11-24<br/>PQ-37 đã chốt"]
    OK --> U["Đã cập nhật rationale,<br/>state machine, field guide"]
    style OK fill:#1E8449,stroke:#145A32,color:#ffffff
    style U fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style CP fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
```

## 1. Thời gian khóa tài khoản

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | PP-LOGIN-M02 yêu cầu khóa tài khoản sau 5 lần đăng nhập sai trong 60 giây (email và số điện thoại dùng chung một bộ đếm) và phải **ghi lại chính sách khôi phục**. Requirement không nói khóa bao lâu, mở bằng cách nào |
| Đề xuất | `locked_until = now + 15 phút`. Tài khoản tự trở về `ACTIVE` khi hết hạn, hoặc mở ngay khi provider reset mật khẩu thành công |
| Lý do | 15 phút đủ làm chậm dò mật khẩu nhưng không bắt provider phải liên hệ hỗ trợ; reset mật khẩu chứng minh quyền sở hữu email nên mở khóa ngay là hợp lý |
| Ảnh hưởng | ERD [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-erd-v02.excalidraw\|02 Account]] (`account_lock.locked_until`); [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-01 Provider account status\|SM-01]] T5/T6 và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-02 Account lock\|SM-02]] T1-T3 |
| Kết quả | ✅ **Chốt đề xuất** (người dùng, 2026-11-24): 15 phút + reset mật khẩu. Đã sửa SM-02 T1 và field guide Account (`account_lock.locked_until`); ERD không đổi |

| Phương án | Ưu | Nhược |
|---|---|---|
| ✅ Tự mở sau 15 phút + reset mật khẩu (đề xuất) | Provider tự xử lý được, ít ticket hỗ trợ | Kẻ tấn công thử lại được mỗi 15 phút |
| Chỉ mở bằng reset mật khẩu | An toàn hơn | Provider thật bị khóa lâu nếu email chậm |
| Thời gian khóa tăng dần (15 → 30 → 60 phút) | Cân bằng hai phía | Thêm cột đếm số lần bị khóa, phức tạp hơn |

## 2. Khách hủy sau khi escrow đã release

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Luồng Ultimo (PP-MONEY-U01): tiền khách giữ trong escrow, provider duyệt booking thì escrow chuyển tiền cho provider. Nếu khách hủy booking `CONFIRMED` **sau khi tiền đã chuyển**, hiện **chưa có luật** ai hoàn tiền |
| Hiện trạng trong thiết kế | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-09 Escrow transaction\|SM-09]] T4 chỉ cho hoàn tiền khi escrow còn `HELD` hoặc `RELEASE_PENDING`; trạng thái `RELEASED` không có đường đi tiếp khi khách hủy |
| Kết quả | ✅ **Phương án A** (chốt lại 2026-11-24 theo CP C4, người dùng chọn "Theo CP"; bản đầu ngày là B). Lý do đổi: contract đã có luật "customer cancels before check-in" → refund, B mâu thuẫn và buộc thêm lỗi 409 mới; A giữ nguyên contract, khách luôn hủy được trước check-in, từ check-in đã có `CHECK_IN_REACHED`; demo trong ngày bằng booking check-in hôm nay. Vẫn khớp PP-MONEY-U01 (giữ tiền tới khi duyệt, release không thu tiền lần hai, hủy thì trả khoản đang giữ). Luật đầy đủ + flow: [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13 - Luật hủy booking dùng escrow\|Rationale R13]] |
| Đã cập nhật | (Theo A, 2026-11-24) SM-08 T2 (duyệt không release), T4, T6 (`CHECK_IN_REACHED`), T7 mới (lễ tân, PQ-37); SM-09 T2 (job ngày check-in), T4, T8 + sơ đồ trạng thái; SM-11; SM-10 T6 (circuit breaker PayPal, [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale#R13a - Circuit breaker cho lời gọi PayPal (release / refund)\|R13a]] theo [[knowledge/w8/04-circuit-breaker/00-index\|W8 Circuit Breaker]]); field guide Booking; term Escrow vs Direct Payment. ERD **không** đổi (guard đọc `escrow_transaction.status` có sẵn) |
| Còn phải làm | Sửa contract theo CP X1 → X4 trong PR #3 (PQ-09); ✅ luật lễ tân hủy từ ngày check-in đã chốt (PQ-37); PP FE hiển thị "tiền giữ tới ngày check-in" (D12). Không còn lỗi 409 mới (PQ-08 bỏ) |
| Ảnh hưởng | ERD [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw\|06 Booking]] (`escrow_transaction`, `payment_operation`); [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-08 Reservation status\|SM-08]], SM-09, [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-11 Funds status gửi CP\|SM-11]]; API contract (lỗi khi hủy, trạng thái tiền gửi CP) |

| Phương án | Thay đổi | Ưu | Nhược |
|---|---|---|---|
| ✅ A. Release khi tới ngày `check_in` (**đã chọn**, theo CP C4) | SM-09: duyệt booking giữ `HELD`; job tới ngày check-in mới tạo `ESCROW_RELEASE` | Khách hủy trước check-in luôn hoàn được tiền; khớp luật hủy của contract; không thêm lỗi | Provider nhận tiền muộn hơn; cần job theo lịch |
| B. Cấm hủy sau khi đã release (chọn đầu ngày, đã bỏ) | SM-08: guard "escrow chưa `RELEASED`" cho chuyển sang `CANCELLED`; CP nhận lỗi khi khách bấm hủy | Không cần job, tiền về provider ngay; khớp câu chữ PP-MONEY-U01 | Trải nghiệm khách kém hơn; CP phải hiển thị luật này |

Sau khi chốt A (không có cạnh `RELEASE_PENDING → REFUND_PENDING`, vì release chỉ chạy từ ngày check-in, lúc khách đã không hủy được):

```mermaid
stateDiagram-v2
    [*] --> HELD
    HELD --> RELEASE_PENDING: Đã duyệt + đầu ngày check-in
    RELEASE_PENDING --> RELEASED: PayPal thành công
    RELEASE_PENDING --> FAILED: PayPal lỗi
    FAILED --> RELEASE_PENDING: Thử lại
    HELD --> REFUND_PENDING: Hủy trước ngày check-in
    FAILED --> REFUND_PENDING: Lễ tân hủy khi release lỗi (PQ-37)
    REFUND_PENDING --> REFUNDED
    RELEASED --> [*]: Tiền đã về provider
```

## 3. Thanh toán booking từ squad đối tác qua PMS

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Booking từ squad đối tác đi vào qua PMS ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-17 PMS forwarded booking\|SM-17]] → SM-08 với `source = PMS_PARTNER`). Chưa biết khách của squad đối tác đã trả tiền ở đâu |
| Hiện trạng trong thiết kế | `reservation.payment_mode` là `ENUM(SIMULATED, DIRECT, ESCROW)`; chưa gán giá trị nào cho booking từ PMS |
| Cần quyết | Squad đối tác thu tiền và PP chỉ ghi nhận (`DIRECT`), hay tiền cũng đi qua escrow của PP (`ESCROW`), hay cần giá trị enum mới |
| Kết quả | ✅ **Chốt 2026-11-24 (PQ-13)**: thêm giá trị `PARTNER_COLLECTED` vào `payment_mode` - squad đối tác tự thu tiền, PP chỉ ghi nhận booking, không escrow (escrow chỉ chạy với tài khoản PayPal platform của squad mình). Luật hủy theo bên đã thu tiền. PP + CP tự chốt, không chờ squad đối tác |
| Ghi vào | PMS contract phía squad mình (S1-16) và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index\|D18 PMS Shared Design]] (câu P3, nay là PQ-13) |
| Ảnh hưởng | ERD [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw\|06 Booking]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-erd-v02.excalidraw\|05 PMS Integration]]; SM-08, SM-17 |

## 4. Công cụ vẽ ERD khác nhau giữa CP và PP

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Forum D01 Q1 yêu cầu hai team dùng **một ký hiệu thống nhất** cho data model chung. CP nói sẽ vẽ bằng draw.io (K39); PP vẽ bằng Excalidraw |
| Kết quả | ✅ Chốt đầu ngày 2026-11-24: khác công cụ, cùng ký hiệu. **Cập nhật cùng ngày (CP C1, C3):** CP nhận toàn bộ ký hiệu (K45) và **cả squad dùng Excalidraw** (K46); B10 trong [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions#7. Bố cục trên Excalidraw\|ERD Conventions §7]] đã sửa |
| Ảnh hưởng | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]], task S1-14 (#18), bản gộp D16 |

| Phương án | Ưu | Nhược |
|---|---|---|
| Khác công cụ, cùng ký hiệu theo [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]] (đề xuất) | Mỗi team giữ công cụ quen; không phải vẽ lại | Bản gộp phải chỉnh tay cho giống nét, màu, font |
| ✅ Cả hai dùng Excalidraw (**đã chọn**, CP C3) | Gộp trực tiếp, nhìn đồng nhất | CP phải vẽ lại phần đã làm (CP tự nhận, đã vẽ lại review-service, PR #74) |
| Cả hai dùng draw.io | CP không đổi gì | PP phải vẽ lại; mất kiểm tra tự động của generator |

## 5. Cách ghi nhận khi đã chốt

| Bước | Việc |
|---|---|
| 1 | Đổi **Trạng thái** ở [[#0. Tổng hợp]] sang ✅, ghi nguồn (biên bản họp / issue / tin nhắn CP) và chuyển PQ tương ứng sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Đã đóng]] |
| 2 | Sửa các file trong dòng **Ảnh hưởng** của mục tương ứng; sinh lại ERD sang **tên file mới** (xem [[obsidian-skills/05-excalidraw\|Excalidraw rules]]) |
| 3 | Cập nhật [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Dashboard]] và [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|Rationale]] |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions Index]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/01-d04-data-model-handoff|Handoff D04]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
