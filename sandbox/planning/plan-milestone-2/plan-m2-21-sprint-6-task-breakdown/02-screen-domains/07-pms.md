---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, domain, pps]
aliases: [I07 Sprint 6, Sprint 6 PMS]
domain: I07
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 🔌 I07 PMS - Sprint 6

> [!abstract] TL;DR
> Chưa có code trên GitHub. Làm hết 4 task Sprint 5, rồi nối Shared PMS và trả nợ PayPal.
> **35.5 h, gồm 8 h nợ PayPal · PIC Tran Nhat Minh · Deadline 06/01 23:59**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/06-ratings|I06]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/00-index|PLAN-M2-17]]

## 1. Từ Sprint 5

| Trạng thái (27/12) | Task |
|---|---|
| ⬜ Chưa làm | S5-54, S5-55, S5-56, S5-57 |

## 2. Việc Sprint 6

| ID | Việc | US | Mức | PIC | Deadline | Giờ |
|---|---|---|---|---|---|---|
| [S5-57](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302) | Infra: topic, biến môi trường | M2-12.1 | 🔴 | Tran Nhat Minh | 28/12 23:59 | 0.5 h |
| [S5-54](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) | Mua, gia hạn, tự động gia hạn, lịch sử thanh toán (gọi `PayPalGateway` có sẵn ở PMS Integration#7) | M2-04.1 | 🔴 | Tran Nhat Minh | 30/12 23:59 | 5 h |
| [S5-55](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/300) | Gói hết hạn thì chặn thao tác PMS | M2-04.5 | 🟡 | Tran Nhat Minh | 03/01 23:59 | 2 h |
| [S5-56](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/301) | Bản sao provider, chi nhánh, phòng từ event | M2-04.2 | 🔴 | Tran Nhat Minh | 03/01 23:59 | 4 h |
| S6-13 | Chia phòng lên Shared PMS, gỡ phòng | M2-04.3 [#180](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/180) | 🔴 | Tran Nhat Minh | 04/01 23:59 | 4 h |
| S6-14 | Chuyển booking của partner sang Booking, trả kết quả | M2-04.4 [#181](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/181) | 🔴 | Tran Nhat Minh | 06/01 23:59 | 5 h |
| S6-15 | API và nút bật chia sẻ phòng lên PMS (Catalogue, web) | M2-04.3 [#180](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/180) | 🔴 | Tran Nhat Minh | 04/01 23:59 | 2 h |
| S6-16 | Booking nhận quote, create, cancel từ PMS, phát `pp.booking.status-changed` | M2-04.4 [#181](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/181) | 🔴 | Tran Nhat Minh | 05/01 23:59 | 5 h |

| ID | Cần trước | Xong khi |
|---|---|---|
| S5-57 | - | Service nhận đủ biến, topic có trên broker |
| S5-54 | S5-57 | `owner.th` mua thì còn 365 ngày; `owner.vn` gia hạn thì cộng 1 năm |
| S5-55 | S5-54 | Sửa hạn về hôm qua: màn báo hết hạn, request bị từ chối |
| S5-56 | S5-57; S5-28, S5-29 lên `main` | Tạo phòng trên app thì thấy trong `pms_integration` |
| S6-13 | S5-54, S5-56, S6-15; Shared PMS hoặc mock (Minh tự xử lý) | Chia thì phòng có trên Shared PMS; hết gói thì bị gỡ |
| S6-14 | S6-13, S6-16 | Quote, create, cancel của partner chạy trọn vòng; đọc `pp.booking.payment-outcome` và gửi `pms.reservation.payment.outcome` |
| S6-15 | S5-54 | Bật chia sẻ thì event phòng có `sharedToPms` = true; gói hết hạn thì không bật được |
| S6-16 | S5-57; Booking #5, #10 lên `main`; đặt `PP_PMS_RETURN_ORIGINS_SQUAD_10` = `https://roomscanner.itsb1n.id.vn` ([[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/06-rollout/01-config-and-secrets\|cấu hình]]) | Gọi `OwnerPaymentService` cho phần tiền ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-10-owner-payments\|QA-10]]). Gửi lại cùng `pmsBookingId` không tạo booking thứ hai; lễ tân duyệt thì có event trạng thái. Web đổi `PARTNER_COLLECTED` "Đối tác thu" thành `OWNER_COLLECTED` "Provider Portal thu tiền" (D12 §7) |

## 3. Nợ kỹ thuật PayPal

🟡 · PIC Tran Nhat Minh · 02/01 → 05/01 23:59 · 8 h · nguồn: [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/04-technical-debt|nợ PayPal của PLAN-M2-29]], Luong Chi Bach chuyển sang ngày 29/12

**Trả ở Sprint 6**

| Mã | Việc | Plan | Issue | Deadline | Giờ |
|---|---|---|---|---|---|
| TD-2901 | Test khi PayPal trả lời quá 5 giây | [[sandbox/planning/plan-milestone-2/plan-m2-37-td-2901-paypal-timeout-test/00-index\|PLAN-M2-37]] | [#339](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/339) | 05/01 23:59 | 1 h |
| TD-2903 | API nội bộ ghi nhận đã trả tay cho khách squad khác | [[sandbox/planning/plan-milestone-2/plan-m2-38-td-2903-manual-refund/00-index\|PLAN-M2-38]] | [#340](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/340) | 05/01 23:59 | 3 h |
| TD-2905 | Sửa ba hình còn tên `PARTNER_COLLECTED` | [[sandbox/planning/plan-milestone-2/plan-m2-40-td-2905-owner-collected-drawings/00-index\|PLAN-M2-40]] | [#342](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/342) | 05/01 23:59 | 2 h |
| TD-2906 | Đọc lại code thu tiền khách squad khác | [[sandbox/planning/plan-milestone-2/plan-m2-41-td-2906-second-review/00-index\|PLAN-M2-41]] | [#343](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/343) | 03/01 23:59 | 2 h |

Đọc TD-2906 trước, vì S6-16 và S6-14 gọi tới code đó.

**Giữ lại:** TD-2904 nhận webhook PayPal ([[sandbox/planning/plan-milestone-2/plan-m2-39-td-2904-paypal-webhook/00-index|PLAN-M2-39]], [#341](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/341)). Chỉ làm khi cần biết kết quả nhanh hơn; contract PMS phần 4 cho phép cách hiện tại.

Nợ mới của domain thì ghi vào [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/08-technical-debt|Technical Debt]].

## 4. Phụ thuộc

- ⬅ **Cần I03:** event chi nhánh, phòng cho S5-56; nút bật chia sẻ phòng (S6-15, Minh làm trong Catalogue)
- ⬅ **Cần I05:** nhận quote, create, cancel từ PMS, phát `pp.booking.status-changed` cho S6-14 (S6-16, Minh làm trong Booking)
- ⬅ **Từ I03 (PQ-4201):** phòng có thể nhận `ARCHIVED` rồi lại `ACTIVE` khi việc lưu trữ bị từ chối; PMS phải đăng lại phòng ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05 mục 7]])
- ⬅ **Cần Shared PMS** có nghiệp vụ cho S6-13, S6-14 (PQ-2101)
- ⬅ **TD-2906** đọc xong trước S6-16; TD-2901, TD-2903, TD-2905 xong trước T07
- ➡ **Cho I02:** trạng thái gói

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms|I07 ở Sprint 5]] (chi tiết task S5)
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]
