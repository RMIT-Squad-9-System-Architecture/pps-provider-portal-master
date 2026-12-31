---
id: PLAN-M2-44
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I05
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🚢 I05-TD - Deploy

> [!abstract] TL;DR
> Booking là service nghiệp vụ đầu tiên của đợt: phải lên trước Catalogue.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/00-index|Rollout]] · [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]]

## 1. Thay đổi database

| Database | Thêm gì |
|---|---|
| `booking_vn`, `booking_th`, sau V7 | Index phục vụ việc dọn, không thêm cột |

## 2. Checklist

- [ ] Đã qua [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]]: đúng tên nhánh, agent đã kiểm và review, build và test sạch trước khi push
- [ ] PR Booking có CI xanh và được duyệt
- [ ] Booking vẫn đăng nhập Kafka bằng `pp` ở bước này; đổi sang `pp-booking` khi merge PR phân quyền, sau đợt merge này ([[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/01-config-and-secrets|PLAN-M2-30 Cấu hình]])
- [ ] Merge Booking. CI deploy Máy 1, ổn rồi mới tới Máy 2
- [ ] Xem log cả hai máy: không có lỗi đăng nhập hay lỗi quyền Kafka
- [ ] Kiểm bước 1 đến 3 ở [[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/02-verify-on-main|Kiểm trên main]] rồi mới merge Catalogue. Vì sao Booking lên trước: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-6-deploy-order.excalidraw|hình thứ tự deploy]]
