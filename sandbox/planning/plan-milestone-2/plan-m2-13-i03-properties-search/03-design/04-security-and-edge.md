---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-21
---
# 🔒 PLAN-M2-13 - I03 Bảo mật và edge

> [!abstract] TL;DR
> Chủ sở hữu luôn lấy từ access token, không lấy từ body hay query. Chờ security filter chung S5-09 của Tran Nhat Minh.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/00-index|03-design]]

## Auth và phân quyền

- `providerId` là `sub` của access token. Code đọc từ security context (DoD B5).
- Mọi thao tác kiểm chi nhánh, phòng có thuộc provider không; sai thì `403`.
- Route partner: Gateway kiểm partner key, service kiểm lại `X-Gateway-Auth`. Chưa cấu hình secret thì từ chối hết.
- Trước khi có S5-09, laptop dùng `PPS_DEV_TOKEN_ENABLED=true` và header `Authorization: Bearer dev-<providerId>`. Cờ này mặc định tắt và không bao giờ bật được với profile `prod`. Xóa khi S5-09 merge.
- Cần S5-09 đặt `providerId` làm tên người dùng trong security context.

## Rate limit và ACL

Rate limit ở Gateway (RL-1 cho PP-API-01, RL-6, RL-7), không làm trong Catalogue. ACL Kafka: nợ TD-06 của PLAN-M2-07.

## Timeout, retry, fail-closed

| Hỏng | Hành vi |
|---|---|
| Kafka | API vẫn ghi được; event chờ trong outbox và gửi lại mỗi giây |
| Một shard | API cần shard đó trả `503`, không trả danh sách thiếu. Danh sách thành phố đọc shard còn lại, hoặc bản nhớ 24 giờ |
| Tin `inventory-changed` sai | Vào `.dlt`, consumer chạy tiếp; lỗi database thì thử lại tới khi được |

## 🔗 Liên kết kiến thức
- [[technical-documents/sdd/01-edge-security-resilience|SDD 01 Edge, Security]]
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]]
