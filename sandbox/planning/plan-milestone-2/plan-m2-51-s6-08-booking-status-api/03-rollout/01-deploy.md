---
id: PLAN-M2-51
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🚢 PLAN-M2-51 - S6-08 - Deploy

> [!abstract] TL;DR
> Chỉ deploy Booking. API mới chỉ đọc nên không ảnh hưởng tính năng đang chạy.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/02-verify-on-main|Kiểm trên main]]

## R1. Code và thử trên laptop

- [ ] Nhánh `feature/bach/s6-08-booking-status-api` từ `main` mới nhất của `pps-booking-service`
- [ ] Code theo mục 3, test theo mục 4 của Design
- [ ] Build và test sạch trên bản clone mới theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]] mục 5

## R2. Mở PR

- [ ] Luong Chi Bach đồng ý push, rồi mở PR và chờ CI xanh
- [ ] Tran Dinh Hai hoặc Tran Nhat Minh duyệt

## R3. Merge và deploy

- [ ] Ghi lại tag Booking đang chạy trên server
- [ ] Luong Chi Bach merge. Hai bản Booking đều `healthy`, log không có lỗi mới

## R4. Kiểm và đóng

- [ ] Làm [[sandbox/planning/plan-milestone-2/plan-m2-51-s6-08-booking-status-api/03-rollout/02-verify-on-main|Kiểm trên main]], đóng [#205](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/205); đóng [#318](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/318) khi S6-07 và S6-10 cũng xong
