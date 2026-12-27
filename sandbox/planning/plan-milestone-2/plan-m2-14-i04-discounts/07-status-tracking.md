---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, pps]
domain: I04
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 📊 PLAN-M2-14 - I04 Status Tracking

> [!abstract] TL;DR
> Cập nhật 2026-12-27. Backend xong, đã sửa theo review ngày 2026-12-26, chờ review lại.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/00-index|PLAN-M2-14]]

## Trạng thái task

| Task | Issue | Trạng thái | PR |
|---|---|---|---|
| S5-39 | [#284](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/284) | ✅ Done, merge và deploy 27/12 | Catalogue #4, UI #9 |
| S5-40 | [#285](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/285) | ✅ Done, merge và deploy 27/12 | Catalogue #4, UI #9 |

## Chi tiết từng task

### S5-39 Gói giảm giá

| | |
|---|---|
| **Làm được** | Tạo, sửa, hủy gói; ẩn gói đã hủy khỏi danh sách; không có ngày bắt đầu, kết thúc (PQ-1401) |
| **Code** | `DiscountController` → `DiscountService` → `DiscountRepository` |
| **Test** | `aDiscountPackageIsKeptEditedAndChecked` |
| **Còn lại** | Kiểm trên `main` |

### S5-40 Gán gói cho phòng

| | |
|---|---|
| **Làm được** | Gán, gỡ gói cho phòng ở cả hai nước; lọc phòng theo gói; hủy gói thì mọi phòng về giá gốc |
| **Cách chạy** | Đổi gói ghi event ở `catalogue_global`, rồi áp vào từng shard và gửi lại event phòng. Phòng còn sót được quét lại mỗi 10 phút |
| **Code** | `DiscountApplier` hẹn giờ → `DiscountService.applyChanges`, `sweep` → `RoomListingService` |
| **Test** | `DiscountServiceTests`, `roomsFollowTheirPackageInBothCountries`, `aPackageGoesOnlyToAnActiveRoomOfItsProvider`, `aLeftoverOfACancelledPackageIsTakenOff` |
| **Còn lại** | Kiểm trên `main` |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/04-discounts|PLAN-M2-08 I04]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-06 Discount package|SM-06]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/01-catalogue-walkthrough#6. Gói giảm giá|D20 §6]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#5.4. Các luồng khác|D05 §5.4]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/03-catalogue-service-field-guide#3.1. discount_package|ERD 3.1]]
