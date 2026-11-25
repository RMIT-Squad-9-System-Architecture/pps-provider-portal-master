---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, pending-questions, pps]
aliases: [PLAN-M2-01 PP Team Questions]
status: Active
created: 2026-11-24
updated: 2026-11-25
---
# 🟦 Team PP và người dùng

> [!abstract] Tóm tắt
> Chín quyết định thuộc về team PP và người dùng; PQ-105, PQ-106 chặn GĐ1; **PQ-119 cần chốt gấp** vì D05, D15. PQ-104 (phương án) đã chốt A ngày 2026-11-25. Đề xuất chỉ là khuyến nghị của plan, chưa có hiệu lực tới khi được xác nhận.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/01-lecturer-questions|Hỏi thầy]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/03-cp-team|Team CP]]

| PQ | Câu hỏi | Đề xuất | Chặn |
|---|---|---|---|
| PQ-105 | Ai là chủ tài khoản GCP B (PP) và C (chung)? | `[CẦN ĐIỀN]`; hai người khác nhau, khác chủ tài khoản A, chưa từng trả tiền Google Cloud / Maps / Firebase và chưa từng đăng ký Free Trial (DR-23) | GĐ1 |
| PQ-106 | Dùng domain nào, ai mua/quản lý, đặt ở Cloudflare không? | Một domain ở Cloudflare dùng chung FE, Gateway, R2 | GĐ1 |
| PQ-107 | Đường ra internet: Cloud NAT hay IP ngoài + chặn chiều vào? | Cloud NAT nếu giá ở GĐ1 chấp nhận được | GĐ3 |
| PQ-108 | Registry image và CI/CD: GHCR private + GitHub Actions? | Có; VM dùng token chỉ đọc | GĐ4 |
| PQ-109 | Kubernetes: đồng ý điều kiện go/no-go ở note 06 không? | Đồng ý, quyết cuối GĐ5 (nguyên tắc "Compose ổn trước, không kịp thì bỏ" đã chốt 2026-11-25) | GĐ6 |
| PQ-116 | Khi A không khả thi (không đủ 3 người đủ điều kiện) hoặc một tài khoản bị khóa sát demo thì lùi về đâu? C chỉ dư 4 vCPU, không chứa nổi 8 vCPU của A hay B (DR-20) | Người thứ tư đủ điều kiện sẵn sàng đăng ký tài khoản thay thế khi cần; cứu hộ cuối là chạy Compose trên laptop nối Tailscale. Không mở lại B | GĐ5 (T10) |
| PQ-117 | Search chạy trên cả Máy 1 và 2? Tài liệu nguồn chỉ ghi login và booking, service khác mỗi service một máy (DR-01) | Có: contract `02-kafka-topics.md` đòi ≥ 2 instance mỗi request topic, D03 ghi Search x 2 | GĐ4 |
| PQ-118 | FE gọi Gateway: (a) trình duyệt gọi thẳng HTTPS public hay (b) nginx Máy 3 proxy qua peering? (DR-21) | (a); chốt cùng D07 và cách chia 443 của PQ-110 | GĐ3 |
| PQ-119 | 13 PostgreSQL (PQ-22, PQ-27) đặt ở đâu? Phương án A: mọi DB trên Máy 6. [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]]: `vn` Máy 1, `th` Máy 2, standby Booking chéo máy. Người chốt: Hải (rationale 04, D15) và Minh (phương án A, D05). (a) theo rationale 04, Máy 6 chỉ còn Redis và DB không shard; (b) bản chính ở Máy 6, standby Booking ở Máy 1, 2; (c) theo rationale 04 và bỏ Máy 6 | **(b)**: tắt Máy 1 vẫn còn mọi DB (T06), mất Máy 6 vẫn promote được Booking, vẫn 2 instance mỗi service; đổi lại hai shard chung một máy nên phải sửa PS1 và phần scalability của rationale 04. **Chưa chốt** | D05 (25/11), D15 (26/11), GĐ2 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/03-comparison-and-cost|Comparison & Cost]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]]
