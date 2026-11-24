---
id: PLAN-M1-02
design: D04
tags: [planning, milestone-1, design-walkthrough, data-model, decision, pps]
aliases: [D04 Pending Decisions, D04 Quyết định chờ xác nhận]
status: Pending
created: 2026-11-24
---
# ⚖️ D04 - Quyết định chờ team PP / CP xác nhận

> [!abstract] TL;DR
> Khi vẽ data model v0.1 (D04), agent phải tự chọn 4 điểm mà requirement và contract chưa nói rõ. Các lựa chọn này **đã vẽ vào ERD và state machine** nhưng mới là đề xuất. Note này liệt kê từng điểm: bối cảnh, các phương án, đề xuất, chỗ bị ảnh hưởng và ai phải chốt. Khi một điểm được chốt, cập nhật cột **Trạng thái** và sửa các file trong cột **Ảnh hưởng**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index|D04 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]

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

| # | Quyết định | Câu hỏi mở | Đề xuất hiện tại | Ai chốt | Trạng thái |
|---|---|---|---|---|---|
| D1 | Khóa tài khoản sau 5 lần login sai | Q-D04-2 | Khóa **15 phút**, tự mở khi hết hạn hoặc khi reset mật khẩu | Team PP | ⏳ Chờ |
| D2 | Khách hủy booking khi tiền escrow đã chuyển cho provider | Q-D04-3 | Chưa có luật. Chọn một: release lúc check-in, hoặc cấm hủy sau release | Team PP + CP | ⏳ Chờ |
| D3 | Booking từ squad đối tác qua PMS thanh toán thế nào | Q-D04-4 | Để mở, phụ thuộc PMS contract | Team PP + squad đối tác | ⏳ Chờ |
| D4 | CP vẽ draw.io, PP vẽ Excalidraw | Q-D04-1 | Cho phép khác công cụ nếu **giống ký hiệu**; hoặc chọn một công cụ cho bản gộp | Team PP + CP | ⏳ Chờ |

```mermaid
flowchart LR
    D1["D1 Khóa 15 phút"] --> PP["Team PP chốt"]
    D2["D2 Hủy sau release"] --> BOTH["PP + CP chốt<br/>ghi vào contract"]
    D3["D3 Thanh toán PMS"] --> PMS["PP + squad đối tác<br/>PMS contract S1-16"]
    D4["D4 Công cụ vẽ"] --> BOTH
    PP --> U["Cập nhật ERD + state machine"]
    BOTH --> U
    PMS --> U
    style PP fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style BOTH fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style PMS fill:#f4ecf7,stroke:#8e44ad,color:#1a1a1a
    style U fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 1. Thời gian khóa tài khoản

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | PP-LOGIN-M02 yêu cầu khóa tài khoản sau 5 lần đăng nhập sai trong 60 giây (email và số điện thoại dùng chung một bộ đếm) và phải **ghi lại chính sách khôi phục**. Requirement không nói khóa bao lâu, mở bằng cách nào |
| Đề xuất | `locked_until = now + 15 phút`. Tài khoản tự trở về `ACTIVE` khi hết hạn, hoặc mở ngay khi provider reset mật khẩu thành công |
| Lý do | 15 phút đủ làm chậm dò mật khẩu nhưng không bắt provider phải liên hệ hỗ trợ; reset mật khẩu chứng minh quyền sở hữu email nên mở khóa ngay là hợp lý |
| Ảnh hưởng | ERD [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/02-account-service-erd-v02.excalidraw\|02 Account]] (`account_lock.locked_until`); [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-01 Provider account status\|SM-01]] T5/T6 và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-02 Account lock\|SM-02]] T1-T3 |
| Cần quyết | Giữ 15 phút, hay đổi thời gian, hay chỉ mở bằng reset mật khẩu |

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
| Cần quyết | Chọn một trong hai phương án dưới, rồi ghi vào API contract với CP |
| Ảnh hưởng | ERD [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw\|06 Booking]] (`escrow_transaction`, `payment_operation`); [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-08 Reservation status\|SM-08]], SM-09, [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-11 Funds status gửi CP\|SM-11]]; API contract (lỗi khi hủy, trạng thái tiền gửi CP) |

| Phương án | Thay đổi | Ưu | Nhược |
|---|---|---|---|
| A. Release khi tới ngày `check_in` | SM-09: duyệt booking giữ `HELD`; job tới ngày check-in mới tạo `ESCROW_RELEASE` | Khách hủy trước check-in luôn hoàn được tiền | Provider nhận tiền muộn hơn; cần job theo lịch |
| B. Cấm hủy sau khi đã release | SM-08: guard "escrow chưa `RELEASED`" cho chuyển sang `CANCELLED`; CP nhận lỗi khi khách bấm hủy | Không cần job, tiền về provider ngay | Trải nghiệm khách kém hơn; CP phải hiển thị luật này |

```mermaid
stateDiagram-v2
    [*] --> HELD
    HELD --> RELEASE_PENDING: hiện tại khi provider duyệt, phương án A khi tới check_in
    RELEASE_PENDING --> RELEASED
    HELD --> REFUND_PENDING: khách hủy
    RELEASE_PENDING --> REFUND_PENDING: khách hủy
    REFUND_PENDING --> REFUNDED
    RELEASED --> [*]: phương án B cấm hủy từ đây
```

## 3. Thanh toán booking từ squad đối tác qua PMS

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Booking từ squad đối tác đi vào qua PMS ([[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-17 PMS forwarded booking\|SM-17]] → SM-08 với `source = PMS_PARTNER`). Chưa biết khách của squad đối tác đã trả tiền ở đâu |
| Hiện trạng trong thiết kế | `reservation.payment_mode` là `ENUM(SIMULATED, DIRECT, ESCROW)`; chưa gán giá trị nào cho booking từ PMS |
| Cần quyết | Squad đối tác thu tiền và PP chỉ ghi nhận (`DIRECT`), hay tiền cũng đi qua escrow của PP (`ESCROW`), hay cần giá trị enum mới |
| Phụ thuộc | PMS contract giữa hai squad (S1-16) |
| Ảnh hưởng | ERD [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/06-booking-service-erd-v02.excalidraw\|06 Booking]] và [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/05-pms-integration-service-erd-v02.excalidraw\|05 PMS Integration]]; SM-08, SM-17 |

## 4. Công cụ vẽ ERD khác nhau giữa CP và PP

| Hạng mục | Nội dung |
|---|---|
| Bối cảnh | Forum D01 Q1 yêu cầu hai team dùng **một ký hiệu thống nhất** cho data model chung. CP nói sẽ vẽ bằng draw.io (K39); PP vẽ bằng Excalidraw |
| Cần quyết | Khác công cụ nhưng cùng ký hiệu có chấp nhận được cho bản gộp (D16, S2-04) không |
| Ảnh hưởng | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]], task S1-14 (#18), bản gộp D16 |

| Phương án | Ưu | Nhược |
|---|---|---|
| ✅ Khác công cụ, cùng ký hiệu theo [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]] (đề xuất) | Mỗi team giữ công cụ quen; không phải vẽ lại | Bản gộp phải chỉnh tay cho giống nét, màu, font |
| Cả hai dùng Excalidraw | Gộp trực tiếp, nhìn đồng nhất | CP phải vẽ lại phần đã làm |
| Cả hai dùng draw.io | CP không đổi gì | PP phải vẽ lại; mất kiểm tra tự động của generator |

## 5. Cách ghi nhận khi đã chốt

| Bước | Việc |
|---|---|
| 1 | Đổi **Trạng thái** ở [[#0. Tổng hợp]] sang ✅ và ghi nguồn (biên bản họp / issue / tin nhắn CP) |
| 2 | Sửa các file trong dòng **Ảnh hưởng** của mục tương ứng; sinh lại ERD sang **tên file mới** (xem [[obsidian-skills/05-excalidraw\|Excalidraw rules]]) |
| 3 | Cập nhật [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough#8. Câu hỏi mở\|D04 §8]] và [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|Rationale]] |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index|ERD per Service]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/01-d04-data-model-handoff|Handoff D04]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
