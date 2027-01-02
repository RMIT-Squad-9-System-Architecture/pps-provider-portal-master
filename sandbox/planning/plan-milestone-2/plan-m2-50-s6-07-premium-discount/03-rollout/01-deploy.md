---
id: PLAN-M2-50
tags: [planning, milestone-2, sprint-6, booking, pps]
domain: I05
status: Draft
created: 2027-01-02
updated: 2027-01-02
---
# 🚢 PLAN-M2-50 - S6-07 - Deploy

> [!abstract] TL;DR
> Deploy Booking và web, không cần theo thứ tự. Code mới và cũ chạy cạnh nhau được, vì báo giá nào cũng lưu sẵn số tiền.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/00-index|Rollout]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/02-verify-on-main|Kiểm trên main]]

## R1. Code và thử trên laptop

- [ ] Nhánh `feature/bach/s6-07-premium-discount` từ `main` mới nhất của `pps-booking-service` và của `pps-provider-client`
- [ ] Code theo mục 4, test theo mục 5 của Design
- [ ] Build và test sạch trên bản clone mới theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]] mục 5

## R2. Mở PR

- [ ] Luong Chi Bach đồng ý push, rồi mở hai PR và chờ CI xanh
- [ ] Tran Dinh Hai hoặc Tran Nhat Minh duyệt

## R3. Merge và deploy

- [ ] Ghi lại tag Booking và web đang chạy trên server
- [ ] Luong Chi Bach merge. Hai bản Booking đều `healthy`, log không có lỗi mới. Web mở được màn Discounts

## R4. Kiểm và đóng

- [ ] Làm [[sandbox/planning/plan-milestone-2/plan-m2-50-s6-07-premium-discount/03-rollout/02-verify-on-main|Kiểm trên main]], đóng TD-I05-03, TD-I04-01 và [#203](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/203)

> [!note] Cùng sửa Booking với S6-08 và S6-10
> S6-07 và S6-08 là hai PR riêng, merge lần lượt được. S6-10 ([[sandbox/planning/plan-milestone-2/plan-m2-47-s6-10-escrow-release/00-index|PLAN-M2-47]]) bắt đầu sau khi cả hai lên `main`.
