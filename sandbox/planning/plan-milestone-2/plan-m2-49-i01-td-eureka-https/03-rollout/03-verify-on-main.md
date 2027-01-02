---
id: PLAN-M2-49
tags: [planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
domain: I01
status: Draft
created: 2027-01-01
updated: 2027-01-01
---
# 🔎 PLAN-M2-49 - Kiểm trên main

> [!abstract] TL;DR
> 5 mục, làm sau R6. Mục 3 và 4 cần trình duyệt: Claude nhắc Luong Chi Bach mở quyền trước.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/00-index|Rollout]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/02-deploy|Deploy]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/04-rollback|Rollback]]

| # | Làm | Phải thấy | Kết quả | Bằng chứng |
|---|---|---|---|---|
| 1 | `scripts/check-eureka.sh m1` | HTTPS `OK`, HTTP `closed`, đủ 10 bản ở mỗi Eureka | ⬜ | - |
| 2 | Gọi Eureka bằng HTTP từ Máy 1 | Không kết nối được | ⬜ | - |
| 3 | Đăng nhập web PP, mở đủ các màn | Không có lỗi mới | ⬜ | - |
| 4 | Tìm phòng trên web CP | Vẫn ra kết quả | ⬜ | - |
| 5 | Xem lại sau 24 giờ | Eureka không tự khởi động lại, RAM không tăng dần | ⬜ | - |
