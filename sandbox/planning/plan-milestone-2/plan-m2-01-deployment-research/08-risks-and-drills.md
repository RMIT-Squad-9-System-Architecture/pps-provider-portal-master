---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, risk, testing, pps]
aliases: [Deployment Risks and Drills, Rủi ro và kịch bản failover]
status: Draft
created: 2026-11-24
updated: 2026-11-25
---
# 🛡️ Rủi ro và drill

> [!abstract] Tóm tắt
> Rủi ro lớn nhất là một tài khoản cloud bị khóa ngay trước ngày demo, nên toàn bộ cấu hình phải nằm trên GitHub để dựng lại được. Note này gộp rủi ro của phương án A (đã chốt 2026-11-25) và **12 drill** (T01 → T12) làm bằng chứng cho requirement và phần vấn đáp.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|🏠 PLAN-M2-01]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/07-source-review|Source Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]]

> [!warning] Hạ tầng đã đổi sang Oracle (2026-12-13)
> Rủi ro riêng của GCP (credit, quota trial) không còn; rủi ro mới ở §10 mục 7. Drill T01 → T12 vẫn dùng. Xem [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/10-oracle-infrastructure|§10 Hạ tầng Oracle]].

## 1. Rủi ro

Rủi ro riêng của phương án B đã chuyển sang [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/02-option-b-aws-gcp#6. Rủi ro và mạng riêng của B|Option B §6]].

| Rủi ro | Ảnh hưởng | Giảm thiểu |
|---|---|---|
| Tài khoản GCP bị khóa (thẻ hết hạn, nghi gian lận) | Mất mọi máy trên tài khoản đó; mất C là mất Kafka, Gateway và PMS của cả squad | Đúng danh tính, thẻ còn hạn; Compose, script, seed data trên GitHub; drill T10; nơi dựng lại chờ PQ-116 (DR-20) |
| Không đủ 3 người đủ điều kiện Free Trial | Không mở đủ 3 tài khoản | Kiểm tra điều kiện trước khi chọn người (DR-23, PQ-105, PQ-111) |
| Thiếu quota 8 vCPU, trial không xin tăng được | Không tạo đủ máy | Kiểm tra Quotas ngay sau khi đăng ký (GĐ1); chuyển FE hoặc DB sang C trong ngân sách 4 vCPU (DR-19) |
| Hết credit hoặc hết 90 ngày trước/trong lúc phỏng vấn | VM dừng, dữ liệu bị đánh dấu xóa | Cảnh báo $150/$240/$300, bật/tắt theo lịch, không đăng ký sớm, cột đệm ở Comparison §2 |
| Máy 6 là điểm lỗi đơn | Hai backend của team cùng dừng | Chấp nhận có chủ đích, giải thích khi vấn đáp; snapshot trước demo, `pg_dump` ra ngoài Máy 6. Không có standby (PQ-44); khôi phục theo D05 §9.2 |
| Máy 4 là điểm lỗi đơn | Cả squad mất REST và Kafka | Do DEP-U04; outbox, Docker volume, `restart: always` (D03 R13) |
| IP public đổi sau stop/start | FE gọi sai Gateway | Domain + IP tĩnh cho Máy 3, 4 |
| Mở nhầm port DB, Redis, Kafka | Bị dò quét | Firewall theo ma trận luồng; drill T08 |
| Image build trên Arm | `exec format error` | `docker buildx --platform linux/amd64` |
| Trial không cho peering | Không gọi được IP nội bộ | Thử ở GĐ1; Tailscale |
| Squad đối tác chậm hoặc chưa nhận host Máy 5 | PMS chưa sẵn sàng | Chốt PQ-113 và contract sớm; mock app được phép (Forum D02 §1b) |
| FE và Gateway khác domain | CORS, mixed content | Chung domain gốc, HTTPS hai đầu, CORS ở Gateway hoặc nginx proxy (PQ-118) |
| k3s làm hỏng bản Compose sát hạn | Mất phần bắt buộc vì điểm cộng | Chỉ làm ở GĐ6 sau go/no-go; quay lại Compose một lệnh |
| Mạng RMIT chặn port khi demo | Demo không chạy | Chỉ dùng 443; drill T12; chuẩn bị mạng di động |
| Secret nằm trong lịch sử Git khi public repo | Lộ secret | Quét toàn bộ lịch sử trước khi public (T11), xoay khóa nếu thấy |

## 2. Drill làm bằng chứng

Mỗi drill ghi: ngày, người chạy, lệnh, kết quả mong đợi, kết quả thật, ảnh/log/clip, link issue. "Bắt buộc" = phải đạt để qua GĐ5.

| ID | Drill | Kết quả mong đợi | Requirement | Bắt buộc |
|---|---|---|---|---|
| T01 | Dừng account-1 | Login tiếp tục qua account-2 | PP-LOGIN-U06, BE-U08 | ✅ |
| T02 | Dừng cả hai account, thử login đúng và sai mật khẩu | Trả `503` có kiểm soát, phân biệt với sai thông tin; tự phục hồi khi bật lại | BE-U07, BE-U08, PP-LOGIN-U06 | ✅ |
| T03 | Service lạ đăng ký Eureka không có credential | Bị từ chối | BE-U06 | ✅ |
| T04 | Dừng booking-1 khi đặt từ FE PP **và** từ CP qua Kafka | booking-2 tiếp tục, không mất và không trùng booking | PP-BOOK-U01, INT-U01 | ✅ |
| T05 | Dừng Kafka rồi bật lại trong lúc có outcome | Outbox gửi lại, requester gửi lại, không mất message | INT-U03, D03 R13 | ✅ |
| T06 | Tắt cả VM Máy 1 | Account, Booking, Search sống; Catalogue, Rating trả `503` có kiểm soát (DB ở Máy 6 - PQ-119 (d), 2026-11-25) | BE-U07, DEP-U02 | ✅ |
| T07 | Gọi vượt ngưỡng | Gateway từ chối đúng phản hồi đã định nghĩa | BE-U04 | ✅ |
| T08 | Quét port từ ngoài internet | Chỉ thấy 80/443 của Máy 3 và 443 của Máy 4 | Bảo mật | ✅ |
| T09 | SSO Google, email kích hoạt, PayPal sandbox, ảnh R2 trên môi trường deploy | Chạy hết | PP-REG-U01, PP-REG-S03, PP-MONEY-U01 🎁, PP-ROOM-S05 | ✅ |
| T10 | Dựng lại một máy từ GitHub, gồm seed data | Xong trong thời gian đặt ra (mục tiêu: vài giờ, theo tài liệu nguồn) | M2-P04 | ✅ |
| T11 | Quét secret toàn bộ lịch sử Git | Không có secret | TW-E02 | ✅ |
| T12 | Diễn tập demo trên mạng RMIT và mạng dự phòng | Không có bug bất ngờ | M2-P04, Forum D02 §4 | GĐ7 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#3. Chi tiết từng giai đoạn|Roadmap GĐ5, GĐ7]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security|Network & Security]]
- [[assignment-requirements/clarifications/01-2026-11-24-bonus-feature-announcement|CL-01]]
