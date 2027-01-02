---
id: PLAN-M2-47
tags: [planning, milestone-2, sprint-6, payment, pps]
domain: I05
status: Draft
created: 2026-12-31
updated: 2027-01-02
---

# 🧩 PLAN-M2-47 - S6-10 - Design

> [!abstract] TL;DR
> Hoàn tiền cho khách đã chạy trên server. Chuyển tiền cho provider chưa có: tiền đang nằm mãi ở trạng thái giữ. Nơi nhận tiền của provider đã có trong ERD, trên web và trong tin Kafka; chỉ Booking chưa lưu lại.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/00-index|PLAN-M2-47]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/04-pending-questions/00-index|Pending Questions]]

## 1. Tiền của một booking đi đâu

![[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/01-design-1-money-path.excalidraw.png]]

*Tiền đi một trong hai hướng, không bao giờ cả hai. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/01-design-1-money-path.excalidraw|mở bản Excalidraw]]*

| Phần | Hiện trạng (kiểm 31/12) |
|---|---|
| Nối PayPal Sandbox | ✅ Xong 29/12, [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/00-index\|PLAN-M2-29]] |
| Hoàn tiền | ✅ Code trên `main`. Shard `th` có một lần hoàn 98.00 USD ngày 31/12, trạng thái `SUCCEEDED`. ⬜ Chưa đối chiếu với trang PayPal Sandbox |
| Chuyển tiền cho provider | ⬜ Bảng đã có trạng thái `RELEASE_PENDING`, `RELEASED` và loại `ESCROW_RELEASE`, nhưng chưa có code nào gọi |

## 2. Trạng thái của khoản tiền

Theo SM-09. Nhánh đỏ là phần phải làm, nhánh xanh lá đã có.

![[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/01-design-2-money-states.excalidraw.png]]

*Chỉ nhánh đỏ là phần phải làm. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/01-design-2-money-states.excalidraw|mở bản Excalidraw]]*

`RELEASED` là trạng thái cuối. Tiền đã sang provider thì lễ tân không hủy được booking nữa, Booking đã trả lỗi `FUNDS_RELEASED` cho trường hợp này.

## 3. Luồng chuyển tiền

![[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/01-design-3-release-flow.excalidraw.png]]

*Từ lúc Booking biết nơi nhận tiền tới lúc báo cho CP. Sửa hình: [[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/01-design-3-release-flow.excalidraw|mở bản Excalidraw]]*

## 4. Việc phải làm

| # | Việc | Ghi chú |
|---|---|---|
| 1 | Thêm `payee_type`, `payee_value` vào `provider_replica` bằng migration mới | ERD đã có hai cột này; bảng trong code Booking chưa có |
| 2 | Đọc `payee` từ `pp.account.provider-changed` | Booking đã nghe topic này. Provider đã lưu từ trước: Booking đọc lại topic này từ đầu một lần (PQ-4702). Thử trên laptop trước khi chạy trên server |
| 3 | Thêm lệnh chuyển tiền bằng **PayPal Payouts** (PQ-4703) | **Kiểm trước khi code:** ứng dụng sandbox của PP đã được phép dùng Payouts chưa. Dùng chung circuit breaker và khóa chống trùng với hoàn tiền |
| 4 | Job chạy đầu ngày nhận phòng theo giờ của chi nhánh | Booking chạy hai bản, nên phải khóa theo dòng. Provider chưa khai nơi nhận tiền thì bỏ qua, lần chạy sau xét lại |
| 5 | Lễ tân duyệt đúng hoặc sau ngày nhận phòng thì chuyển ngay | SM-09 T2 |
| 6 | Nút "Thử lại" dùng được cho cả chuyển tiền | API `funds-retry` đã có, hiện chỉ phục vụ hoàn tiền |
| 7 | Web nhắc provider khai nơi nhận tiền trong Hồ sơ (PQ-4701) | Chưa kiểm web đã có lời nhắc này chưa |

## 5. Trường hợp biên

| Trường hợp | Phải thấy |
|---|---|
| Job chạy hai lần, hoặc hai bản Booking cùng chạy | Chỉ một lần chuyển tiền |
| PayPal không trả lời | Hỏi lại bằng cùng khóa, không tạo lệnh mới |
| Provider chưa khai nơi nhận tiền | Tiền ở lại `HELD`, không báo lỗi cho CP, web nhắc provider khai. Khai xong thì job lần sau tự chuyển (PQ-4701) |
| Khách hủy đúng lúc job chạy | Chỉ một bên thắng: hoàn hoặc chuyển, không cả hai |
| Booking chưa duyệt mà đã tới ngày nhận phòng | Không chuyển; tiền vẫn giữ |
| Booking của squad khác (khách trả thẳng cho PP) | Không tạo lệnh chuyển |

## 6. Xong khi

- [ ] Giao dịch hoàn 98.00 USD ngày 31/12 thấy được trong PayPal Sandbox
- [ ] Một booking thử tới ngày nhận phòng thì tiền sang tài khoản sandbox của provider, thấy trong PayPal Sandbox
- [ ] Provider chưa khai nơi nhận tiền: tiền ở lại `HELD`; khai xong thì lần chạy sau tiền tự chuyển
- [ ] CP nhận `FUNDS_UPDATED`, booking trên web PP hiện đã chuyển tiền
- [ ] Đủ test cho mục 5; merge, deploy; TD-I05-01 và TD-I05-02 đóng trong sổ nợ
- [ ] Report ghi nhãn điểm cộng ([[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]])

## 🔗 Liên kết kiến thức
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS]] §2.6.3 PP-MONEY-U01
- [[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka catalog]] mục ProviderChanged
