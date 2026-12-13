---
id: PLAN-M2-07
tags: [planning, milestone-2, pending-questions, pps]
aliases: [PLAN-M2-07 Closed History]
---
# ✅ PLAN-M2-07 - Đã chốt

> [!abstract] TL;DR
> 5 câu chốt ngày 2026-12-12 bởi người dùng (PQ-804 chốt cùng ngày rồi mở lại, xem Open Questions). Cùng lúc người dùng yêu cầu thêm OpenFeign khi init backend và giao Claude init frontend theo system-branding.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/02-pending-questions/00-index|Pending Questions]]

| Mã | Câu hỏi | Kết quả | Ai chốt, ngày |
|---|---|---|---|
| PQ-801 | Maven group và gốc package | `com.roomscanner`; package `com.roomscanner.pps.<domain>`; PMS `com.roomscanner.pms` | Người dùng, 2026-12-12 |
| PQ-802 | Tên repo frontend | `pps-provider-client` | Người dùng, 2026-12-12 |
| PQ-803 | Gateway, Discovery trên Máy 4 (máy chung với CP): riêng hay chung với CP | **Mỗi team một Gateway và một Eureka riêng**, để bên nào thiết kế Discovery cũng dễ. PP giữ `pps-gateway-service`, `pps-discovery-service`. Thay phần Eureka chung của D15 V7, V9 và K76; CP tự cập nhật K76; tài liệu thiết kế PP sửa trong task deploy (plan §10) | Người dùng, 2026-12-12 |
| PQ-805 | Bản Spring Boot chung | Bản ổn định mới nhất mà Eureka, Gateway, OpenFeign, Resilience4J không bị xám trên Initializr; mọi repo cùng một bản | Người dùng, 2026-12-12 |
| PQ-806 | Font fallback có chữ Thái | **Noto Sans Thai**, stack `"Inter", "Noto Sans Thai", system-ui, sans-serif`; đã ghi vào [[documents/system-branding/01-roomscanner-design-guideline#4.1. Font chữ Thái (fallback)\|Guideline §4.1]] và AGENTS §3l | Người dùng, 2026-12-12 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|PLAN-M2-07 (mục lục theo task)]]
