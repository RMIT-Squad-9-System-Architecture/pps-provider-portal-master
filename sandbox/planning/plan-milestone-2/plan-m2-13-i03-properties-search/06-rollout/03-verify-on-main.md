---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-26
---
# 🔎 PLAN-M2-13 - I03 Kiểm trên main

> [!abstract] TL;DR
> Chưa chạy. Code I01 đã lên `main`; cần xong runbook I01.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/00-index|06-rollout]]

## Smoke test

- [ ] Container `catalogue` (Máy 1), `search` (Máy 1, Máy 2) healthy
- [ ] Gọi `/api/v1/branches` qua `api-pp` không có token trả `401`
- [ ] Đăng nhập `owner.vn`: thấy 2 chi nhánh, 12 phòng mẫu
- [ ] Tạo chi nhánh Hà Nội, phòng số lượng 5; tải lại vẫn còn
- [ ] `owner.th` mở phòng của `owner.vn` bị `403`
- [ ] CP gọi `/partner/locations/cities` nhận 12 thành phố
- [ ] Tải một ảnh lên phòng: ảnh hiện sau khi tải lại; xóa được khi phòng còn ảnh khác, ảnh cuối bị `409`
- [ ] Phòng còn booking bị chặn lưu trữ
- [ ] Search trả lời: lệnh 1 của [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test|Kiểm Kafka]]. Trước S5-22 kết quả rỗng là đúng

## Log và Datadog

Lọc `service:pps-catalogue-service`, `service:pps-search-service`. Tìm `Seed checked` (seed đã chạy) và `Outbox message ... not sent` (Kafka hoặc topic có vấn đề). Log không có dữ liệu cá nhân.

## Bằng chứng

Chưa có. Ghi link lượt deploy, ảnh màn và kết quả từng mục vào issue của task.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/02-datadog-logs|Onboarding 02 Datadog]]
