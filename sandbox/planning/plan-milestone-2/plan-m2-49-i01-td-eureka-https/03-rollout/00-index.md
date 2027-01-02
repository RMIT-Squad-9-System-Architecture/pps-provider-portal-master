---
id: PLAN-M2-49
tags: [moc, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
domain: I01
status: Draft
created: 2027-01-01
updated: 2027-01-01
---
# 🚢 PLAN-M2-49 - Rollout (Mục lục)

> [!abstract] TL;DR
> 6 bước. R1 đến R3 không đổi gì với người dùng. R4 đến R6 mỗi bước bật một công tắc.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/00-index|PLAN-M2-49]]

| # | Bước | Ai làm | Ảnh hưởng tới người dùng |
|---|---|---|---|
| R1 | Gộp code, thử trên laptop, mở PR | Claude | Không |
| R2 | Ký chứng chỉ, cập nhật secret | Claude, trên laptop của Luong Chi Bach | Không |
| R3 | Merge Discovery rồi `pps-deploy` | Luong Chi Bach | Không, công tắc còn tắt |
| R4 | Công tắc 1: Eureka mở thêm HTTPS | Claude | Không, khởi động lại từng bản Eureka |
| R5 | Công tắc 2: service và Gateway chuyển | Claude | Gián đoạn ngắn khi Gateway khởi động lại |
| R6 | Công tắc 3: đóng HTTP | Claude | Không, nếu R5 đủ |

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/01-config-and-secrets\|Cấu hình và secret]] | Biến mới, chứng chỉ |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/02-deploy\|Deploy]] | Từng bước và điều kiện sang bước sau |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/03-verify-on-main\|Kiểm trên main]] | Bảng bằng chứng |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-49-i01-td-eureka-https/03-rollout/04-rollback\|Rollback]] | Tắt công tắc theo chiều ngược |

Xong một bước thì dừng, chờ Luong Chi Bach đồng ý.
