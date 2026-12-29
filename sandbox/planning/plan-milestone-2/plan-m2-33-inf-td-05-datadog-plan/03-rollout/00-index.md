---
id: PLAN-M2-33
tags: [rollout, planning, milestone-2, sprint-6, technical-debt, infrastructure, pps]
aliases: [INF-TD-05 Rollout]
status: Done
created: 2026-12-29
updated: 2026-12-29
---
# 🚀 PLAN-M2-33 - Rollout

> [!abstract] TL;DR
> Làm trên web Datadog ngày 29/12, khoảng 01:45 → 01:50. Không deploy, không khởi động lại máy hay service nào.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/00-index|PLAN-M2-33]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-33-inf-td-05-datadog-plan/01-design|Design]]

## 1. Đã làm

| # | Mở ở đâu | Làm gì | Kết quả |
|---|---|---|---|
| 1 | **Plan & Usage → Trial Management** | Xem bản dùng thử | "No trials available at this time" |
| 2 | **Infrastructure → Hosts** | Đếm máy | 10 máy đang gửi |
| 3 | **Logs → Configuration → Indexes → main** | Tick **Set Daily Quota**, điền `1` Million logs, cảnh báo `80` %, bấm **Save** | "Index saved successfully" |
| 4 | Mở lại index `main` | Kiểm giá trị đã lưu | Vẫn là 1 triệu dòng, giữ log 15 ngày |
| 5 | **Logs → Live Tail**, gõ `service:pps-booking-service` | Kiểm log của service | Có log của cả Máy 1 và Máy 2 |

Agent trên cả 6 máy đều `healthy` khi kiểm bằng `docker ps`.

## 2. Tự kiểm lại

1. Vào **Logs → Configuration → Indexes**, bấm bút ở dòng `main`.
2. Kéo xuống **Set Index Daily Quota**: thấy `1` Million logs và `80` %.
3. Biểu đồ bên dưới có đường đỏ ở 1M; cột mỗi ngày phải thấp hơn đường đó.

## 3. Quay lại như cũ

Ở đúng màn trên, bỏ tick **Set Daily Quota** rồi bấm **Save**. Log lại không giới hạn như trước 29/12.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/04-rollout/09-guide-s7-datadog|Guide S7 Datadog]]
