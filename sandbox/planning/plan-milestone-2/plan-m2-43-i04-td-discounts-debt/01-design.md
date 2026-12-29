---
id: PLAN-M2-43
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I04
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🧩 PLAN-M2-43 - I04-TD - Design

> [!abstract] TL;DR
> Bản web đang chạy không phải bản mock. Việc còn lại là thử màn Discounts bằng tài khoản thật rồi đóng nợ.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/00-index|PLAN-M2-43]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-43-i04-td-discounts-debt/03-rollout/00-index|Rollout]]

## 1. Bằng chứng web không còn mock (kiểm 30/12)

| Kiểm ở đâu | Thấy gì |
|---|---|
| `Dockerfile` của client | `VITE_USE_MOCK` mặc định là `false`, và CI không truyền giá trị khác |
| `discountService.ts` | Khi mock tắt, mọi hàm gọi `/discounts` qua Gateway |
| Header của `https://app-pp.roomscanner.me` | Phần `img-src` không có `data:`. Image chỉ thêm `data:` khi được build ở chế độ mock |

## 2. Các nợ khác của I04

| Mã | Xử lý |
|---|---|
| TD-I04-01 | Trả ở S6-07, không thuộc đợt này |
| TD-I04-03, TD-I04-04 | Giữ lại, đã chấp nhận ở Sprint 6 Planning |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/08-technical-debt|Sổ nợ I04]]
