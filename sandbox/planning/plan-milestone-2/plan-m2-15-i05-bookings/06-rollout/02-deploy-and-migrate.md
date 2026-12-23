---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-23
---
# 📦 PLAN-M2-15 - I05 Deploy và migration

> [!abstract] TL;DR
> Hai bản lên lần lượt, Máy 1 trước Máy 2.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/06-rollout/00-index|06-rollout]]

## Migration DB

Flyway chạy cho `booking_global`, rồi `booking_vn`, `booking_th`. Flyway tự khóa, nên hai bản khởi động gần nhau không chạy trùng.

## Deploy service

Bình thường: merge vào `main` → CI build image → `pps-deploy` đưa lên Máy 1 rồi Máy 2. Khi GitHub Actions hết phút: deploy tay, xem [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/05-release-all-domains|Phát hành I03 đến I06]]. Trong lúc đổi, bản còn lại vẫn nhận yêu cầu của CP.

## Thứ tự bật

Catalogue trước, Booking sau. Booking chưa nhận được event của phòng thì báo giá trả `ROOM_NOT_FOUND`.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
