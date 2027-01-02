---
id: PLAN-M2-49
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
domain: I01
status: Draft
created: 2027-01-01
updated: 2027-01-02
---
# 🚢 PLAN-M2-49 - Deploy

> [!abstract] TL;DR
> Mỗi công tắc: sửa secret, deploy lại đúng tag đang chạy, kiểm, rồi mới sang công tắc sau.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/01-config-and-secrets|Cấu hình]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/03-verify-on-main|Kiểm trên main]]

## R1. Gộp code và thử trên laptop

- [ ] Mở nhánh mới từ nhánh của Tran Nhat Minh ở hai repo, giữ nguyên commit ([[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/04-pending-questions/02-closed-history|PQ-4901]])
- [ ] Gộp `main`, gỡ xung đột ở `README.md` và `tests/scripts-smoke.sh`: giữ cả hai phần
- [ ] Nâng `mem_limit` của Eureka lên 512 MiB
- [ ] Trên laptop: chạy 2 Eureka, 1 service và Gateway qua đủ 3 công tắc; tắt ngược lại cũng chạy
- [ ] Làm theo [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/05-working-rules|Quy tắc làm code của cả đợt]], mở PR mới, CI xanh; đóng hai PR cũ kèm link

## R2. Chứng chỉ và secret

- [ ] Ký chứng chỉ, kiểm `openssl verify` ra `OK`, đủ IP Máy 4 và hai tên
- [ ] Cập nhật 3 secret và env pool, **cả 3 công tắc để trống**

## R3. Merge

- [ ] Ghi lại tag đang chạy của Discovery, Gateway và 7 service
- [ ] Merge Discovery trước, chờ hai bản Eureka `healthy`, rồi merge `pps-deploy`
- [ ] Vẫn đủ 10 bản đăng ký, web vẫn chạy

## R4. Công tắc 1: `EUREKA_SERVER_TLS`

- [ ] Báo squad và CP: sắp khởi động lại Eureka của PP; Gateway ở R5
- [ ] Bật ở `ENV_M4`, deploy `discovery`
- [ ] `scripts/check-eureka.sh m1`: 28771 và 28772 đều `OK`, HTTP vẫn `open`
- [ ] RAM mỗi bản Eureka dưới 90% của 512 MiB sau 15 phút

## R5. Công tắc 2: `EUREKA_TLS`

- [ ] Bật ở `ENV_M1`, `ENV_M2`. Deploy lại **Rating trước** để thử, vì chỉ có một bản và ít màn dùng
- [ ] Rating vẫn có trong danh bạ thì deploy 6 service còn lại, từng cái một
- [ ] Bật ở `ENV_M4`, deploy `gateway` cuối cùng
- [ ] `check-eureka.sh` đếm đủ 10 bản ở cả hai Eureka; đăng nhập và mở các màn trên web

## R6. Công tắc 3: `EUREKA_PLAIN_OFF`

> [!danger] Chỉ làm khi đủ cả hai
> Đủ 10 bản đăng ký, **và** cả 7 service cùng Gateway đều khởi động lại sau khi bật công tắc 2. Đếm đủ 10 bản chưa đủ, vì bản còn dùng HTTP lúc này vẫn hiện trong danh bạ.

- [ ] Kiểm trong từng container: `EUREKA_URLS` bắt đầu bằng `https`. Chỉ in phần đầu, **không in cả dòng** vì có mật khẩu
- [ ] Bật ở `ENV_M4`, deploy `discovery`
- [ ] Chờ 5 phút, `check-eureka.sh`: hai cổng HTTP `closed`, vẫn đủ 10 bản
- [ ] Làm [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/03-verify-on-main|Kiểm trên main]]
