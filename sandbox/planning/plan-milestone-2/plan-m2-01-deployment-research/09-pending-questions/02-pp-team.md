---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, pending-questions, pps]
aliases: [PLAN-M2-01 PP Team Questions]
status: Active
created: 2026-11-24
updated: 2026-11-28
---
# 🟦 Team PP và người dùng

> [!abstract] Tóm tắt
> Bảy quyết định thuộc về team PP và người dùng; PQ-105, PQ-106 chặn GĐ1. **Cập nhật 2026-12-14:** hạ tầng đổi sang Oracle (PQ-121); PQ-105, PQ-107 không còn áp dụng, PQ-106 đã chốt `roomscanner.me`; thêm PQ-124 (giám sát) và PQ-125 (mạng giữa 10 VM, chốt Tailscale 2026-12-14). PQ-104 (phương án) đã chốt A và PQ-119 (nơi đặt DB) đã chốt (d) ngày 2026-11-25; PQ-117 (Search hai máy) đã chốt ngày 2026-11-28. Đề xuất chỉ là khuyến nghị của plan, chưa có hiệu lực tới khi được xác nhận.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/01-lecturer-questions|Hỏi thầy]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/03-cp-team|Team CP]]

| PQ | Câu hỏi | Đề xuất | Chặn |
|---|---|---|---|
| PQ-105 | ⚫ **Không còn áp dụng**: thay bằng Oracle (PQ-121, 2026-12-13). Câu cũ: Ai là chủ tài khoản GCP B (PP) và C (chung)? | `[CẦN ĐIỀN]`; hai người khác nhau, khác chủ tài khoản A, chưa từng trả tiền Google Cloud / Maps / Firebase và chưa từng đăng ký Free Trial (DR-23) | GĐ1 |
| PQ-106 | ✅ **Đã chốt**: `roomscanner.me`, Luong Chi Bach mua ở Namecheap; chỉ môi trường main (PQ-122). Câu cũ: Dùng domain nào, ai mua/quản lý, đặt ở Cloudflare không? | Một domain ở Cloudflare dùng chung FE, Gateway, R2 | GĐ1 |
| PQ-107 | ⚫ **Không còn áp dụng** (Cloud NAT là của GCP); đường ra internet tính trong PQ-125. Câu cũ: Đường ra internet: Cloud NAT hay IP ngoài + chặn chiều vào? | Cloud NAT nếu giá ở GĐ1 chấp nhận được | GĐ3 |
| PQ-108 | Registry image và CI/CD: GHCR private + GitHub Actions? | Có; VM dùng token chỉ đọc | GĐ4 |
| PQ-109 | Kubernetes: đồng ý điều kiện go/no-go ở note 06 không? | Đồng ý, quyết cuối GĐ5 (nguyên tắc "Compose ổn trước, không kịp thì bỏ" đã chốt 2026-11-25) | GĐ6 |
| PQ-116 | Khi A không khả thi (không đủ 3 người đủ điều kiện) hoặc một tài khoản bị khóa sát demo thì lùi về đâu? C chỉ dư 4 vCPU, không chứa nổi 8 vCPU của A hay B (DR-20) | Người thứ tư đủ điều kiện sẵn sàng đăng ký tài khoản thay thế khi cần; cứu hộ cuối là chạy Compose trên laptop nối Tailscale. Không mở lại B | GĐ5 (T10) |
| PQ-118 | FE gọi Gateway: (a) trình duyệt gọi thẳng HTTPS public hay (b) nginx Máy 3 proxy qua peering? (DR-21) | (a); chốt cùng D07 và cách chia 443 của PQ-110. **D07 dùng (a)** theo quyết định E2 2026-11-25 ([[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale\|Rationale 07]]); cách chia 443 đã chốt (PQ-110 đóng, CP K76, K77) | GĐ3 |
| PQ-124 | Giám sát trên Oracle thay Cloud Monitoring, Cloud Logging, Ops Agent của GCP ([[design-rationales/architecture-design-rationales/09-gcp-observability-rationale\|Rationale 09]]) | Giám sát có sẵn của Oracle: số đo VM từ Oracle Cloud Agent, custom metrics qua `PostMetricData`, Alarms gửi email, Logging (agent log bản ARM có sẵn và đang chạy, kiểm 2026-12-14; đẩy log thật kiểm ở GĐ3, không được thì giữ log Docker tại máy); không tự dựng Prometheus, Grafana như nhóm đã chốt 2026-11-28 | GĐ4 |
| PQ-125 | ✅ **Đã chốt (2026-12-14): Tailscale** cho lưu lượng giữa 10 VM (tailnet gói Free, tag `tag:pp`, `tag:cp`, `tag:shared`, UDP 41641 mở để nối thẳng); anh Ngọc là PIC CP. Cổng 22 giữ mở, chỉ nhận khóa, cho team và GitHub Actions SSH qua IP public. Câu cũ: Nối 10 VM trên 3 tài khoản: Tailscale (mạng riêng, đóng cổng 22) hay mở cổng public theo danh sách IP? | Tailscale (S3-20 #250, HO-M2-01 W1) | GĐ3 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/03-comparison-and-cost|Comparison & Cost]]
- [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting Rationale]]
