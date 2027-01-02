---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, domain, pps]
aliases: [I01 Sprint 6, Sprint 6 Auth & Profile]
domain: I01
status: In Progress
created: 2026-12-27
updated: 2026-12-27
---
# 🔐 I01 Auth & Profile - Sprint 6

> [!abstract] TL;DR
> Code đã lên `main` ngày 25/12. Còn trả 4 nợ bảo mật, hạ tầng.
> **9 h · PIC Tran Nhat Minh · Deadline 01/01 23:59**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/02-dashboard-notifications|I02]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/00-index|PLAN-M2-11]]

## 1. Từ Sprint 5

| Trạng thái (27/12) | Task |
|---|---|
| ✅ Đã lên `main` | S5-06, S5-07, S5-08, S5-09, S5-10, S5-11, S5-12, S5-13, S5-14, S5-15, S5-16, S5-17, S5-18, S5-19, S5-20, S5-21, S5-22, S5-25 |
| ⬜ Chưa làm | S5-23, S5-24 |

## 2. Khối nợ I01-TD

🔴 · PIC Tran Nhat Minh · hạn 01/01 23:59 · 9 h · nguồn: [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|Technical Debt]]

**Trả ở Sprint 6**

| Mã | Nợ | Cách trả, xong khi |
|---|---|---|
| TD-M2-I1-02 | Chưa kiểm tay Eureka, lỗi trên form, stack local | Kiểm tay từng mục, ghi kết quả |
| TD-M2-I1-09 | Eureka chưa có TLS (31/12: chuyển sang Luong Chi Bach, [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/00-index\|PLAN-M2-49]]) | Review, merge deploy #29 và Discovery #6; cấp chứng chỉ; bật lần lượt 3 công tắc |
| TD-M2-I1-10 | Gateway không có timeout khi client gửi dở body | Đặt timeout đọc request; client treo bị ngắt |

**Chuyển đi:** TD-M2-I1-07 tài khoản Kafka riêng cho từng service, do Luong Chi Bach làm cùng INF-TD-02 từ 30/12 ([[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/04-pending-questions/02-closed-history|PQ-3001]])

**Đã trả:** TD-M2-I1-01 circuit breaker, health check từng instance (Gateway #5 merge 25/12; phần diễn tập nằm ở T01) · TD-M2-I1-04 hạn thời gian khi đổi quốc gia (Account #4 merge 25/12)

**Giữ lại:** TD-M2-I1-03 `build-env.sh` ghi đè file env (Quy tắc: chỉ người đủ `.secrets/` chạy) · TD-M2-I1-05 đổi payload `ProviderChanged` có thể dừng phát (Trả trước lần đổi payload kế tiếp) · TD-M2-I1-06 khôi phục DB giữa lúc chuyển shard (Chờ quy tắc ở D05) · TD-M2-I1-08 gateway gọi service bằng HTTP (Chuyển thành INF-TD-11) · TD-M2-I1-11 chỉ số điện thoại đổi khi shard nguồn hỏng (Đã chấp nhận 2026-12-25)

## 3. Phụ thuộc

- ➡ **Cho mọi domain:** route, security filter, `ProviderChanged` đã có trên `main`
- ⬌ **INF-TD-02 của hạ tầng:** tài khoản riêng (TD-M2-I1-07) nay nằm trong INF-TD-02; topic của I07 (S5-57) phải có trước khi viết ACL

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile|I01 ở Sprint 5]] (chi tiết task S5)
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]
