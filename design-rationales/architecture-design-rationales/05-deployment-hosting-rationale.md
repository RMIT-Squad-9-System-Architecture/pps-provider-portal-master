---
tags: [design-rationale, architecture, deployment, hosting, milestone-2, pps]
aliases: [Deployment Hosting Rationale, Rationale hosting M2, S1-03 Rationale]
status: approved
created: 2026-11-24
approved: 2026-11-25
---
# 🚢 Hosting và phân bổ máy Milestone 2 - Design Rationale

> [!abstract] Tóm tắt
> **Đã chốt 2026-11-25:** deploy squad lên **10 VM trên 3 tài khoản GCP Free Trial** (phương án A), Docker Compose trước, k3s là điểm cộng sau. Phương án B (AWS + GCP) không chọn. `status: approved` chỉ áp dụng cho **phần hosting**; phần Search của H3 chốt 2026-11-28 (PQ-117); H5 (domain) và điều kiện go/no-go của H6 còn là đề xuất, CP xác nhận còn chờ PQ-111.

**Điều hướng:** [[design-rationales/architecture-design-rationales/00-index|🏠 Architecture Rationales]] · ← Prev [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale|Physical Shard and Booking Standby]] · Next → [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Data Storage Strategy]] · [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01]]

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Nguồn | Tài liệu "RoomScanner - Kế hoạch phân bổ và sử dụng VM (Ultimo)" (`@Neko`, 23/11/2026, bản chốt 25/11/2026); yêu cầu người dùng 2026-11-24 và 2026-11-25; S1-03 |
| Requirement | DEP-U01 → U06, DEP-M02, rubric Deployment M2 (2 điểm), M2-D01, M2-P04 |
| Forum | D02 §4: không tài trợ; laptop + ngrok (có thể lỗi trong mạng RMIT) hoặc free-tier; 5 máy là điều kiện HD |
| Ràng buộc đã chốt | Ultimo (AGENTS §3b); Kafka 1 broker dùng chung (D03 R13); kho ảnh R2 (D03 R9) |

## 2. Quyết định

| # | Nội dung | Lý do | Trạng thái |
|---|---|---|---|
| H1 | Phương án A: 3 tài khoản GCP Free Trial, 10 VM, region Singapore, loại máy từng VM; không nâng lên tài khoản trả phí | Một cloud; tài khoản C dư 4 vCPU; 8 vCPU/tài khoản nằm trong giới hạn trial; không bị tính tiền thật | ✅ Chốt 2026-11-25 |
| H2 | Máy 6 riêng cho DB/cache mỗi team | Tắt một máy backend không mất dữ liệu; DEP-U02 cho phép (tùy chọn) | ✅ Chốt cùng H1 (PQ-103 hỏi thầy, không chặn). ✅ **Mọi DB, Redis, Elasticsearch của PP trên Máy 6** (PQ-119 (d), 2026-11-25; PS1, PS2 của [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]] đã sửa) |
| H3 | Account, Booking, **Search** chạy trên cả Máy 1 và 2 | PP-LOGIN-U06, PP-BOOK-U01; Search: contract ≥ 2 instance mỗi request topic | ✅ Account, Booking (2026-11-25) · ✅ Search (2026-11-28, PQ-117) |
| H4 | VPC custom mode, peering hình sao A-C, B-C, dải 10.10 / 10.20 / 10.30, IP nội bộ | A và B chỉ gặp nhau qua Kafka và Gateway | ✅ Chốt 2026-11-25 |
| H5 | Một domain chung + HTTPS | Google SSO không nhận IP thô; R2 cần domain; cookie cùng site. Tài liệu nguồn chỉ ghi "IP tĩnh hoặc domain" | 📝 Đề xuất (PQ-106) |
| H6 | Docker Compose trước, k3s sau | Phần bắt buộc không phụ thuộc điểm cộng | ✅ Nguyên tắc · 📝 điều kiện go/no-go (PQ-109) |
| H7 | Mọi cấu hình, script, seed data trên GitHub | Dựng lại được khi tài khoản bị khóa | ✅ Chốt 2026-11-25; nơi dựng lại chờ PQ-116 |

## 3. Lựa chọn thay thế

| Phương án | Lý do không chọn |
|---|---|
| B: AWS + 2 GCP | GCP đầy 8/8 vCPU, k3s xuyên cloud experimental, đệm credit ngắn hơn, thêm một nền tảng; tài liệu nguồn bản chốt đã bỏ |
| C: Laptop + Tailscale/ngrok | Không chạy 24/7, mạng RMIT; có giữ làm cứu hộ không chờ PQ-116 |
| D: Oracle Always Free | Hạn mức Arm bị báo cáo giảm, nguồn mâu thuẫn, máy rảnh có thể bị thu hồi |
| 2 máy (Sufficient) | Điểm Deployment thấp hơn, trái quyết định Ultimo |

So sánh đầy đủ: [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/03-vm-options/03-comparison-and-cost|Comparison & Cost]].

## 4. Trade-off và tác động quality attributes

| Thuộc tính | Lợi | Hại |
|---|---|---|
| Resilience | Mất một máy backend vẫn login, booking, search | Máy 4 và Máy 6 là điểm lỗi đơn |
| Scalability | Thêm instance = thêm container ở Máy 1/2 | Trần 8 vCPU mỗi tài khoản trial, không xin tăng quota được; cả squad chỉ dư 4 vCPU ở C; 3 partition mỗi topic |
| Security | DB, Redis, Kafka không mở internet; secret ngoài Git | Nhiều tài khoản, phải đồng bộ firewall hai phía peering |
| Performance | Cùng region, IP nội bộ | DB cách một chặng mạng so với đặt trên máy backend |
| Maintainability | Cùng Compose cho mọi máy, dựng lại được | 3 project GCP, 10 VM phải bật/tắt theo lịch |
| Extensibility | k3s thêm sau mà không đổi phân bổ | Phải thêm peering A-B và nhiều khả năng nâng Máy 4 (dùng 2 trong 4 vCPU dư) |

## 5. Trạng thái và việc còn mở

| Hạng mục | Nội dung |
|---|---|
| Trạng thái | **Đã duyệt phần hosting** 2026-11-25 (H1, H2, H4, H7; H3 phần Account + Booking; H6 phần nguyên tắc). Phần Search của H3 chốt 2026-11-28 (PQ-117) |
| Nguồn duyệt | Dòng "Quyết định: chọn phương án A (thuần GCP, 3 tài khoản), chốt ngày 25/11/2026" của tài liệu nguồn; người dùng yêu cầu cập nhật plan 2026-11-25. Tài liệu không ghi tên người duyệt; CP xác nhận: PQ-111 |
| Phạm vi | Chốt phương án **không** cho phép tự tạo tài nguyên cloud (AGENTS §3f.5) |
| Việc còn mở | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index\|14 PQ]]; chặn GĐ1: PQ-105, PQ-106, PQ-111 (PQ-110 đóng 2026-11-29) |
| Lịch sử | 2026-11-24 đề xuất A chính, B dự phòng → 2026-11-25 chốt A, bỏ B → 2026-11-28 chốt Search trên cả Máy 1 và 2 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/01-overview|PLAN-M2-01 Overview]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-02-ultimo-target-tier/00-index|HO-M1-02 Ultimo Target Tier]]
- [[design-rationales/architecture-design-rationales/01-ultimo-target-tier-rationale|Ultimo Target Tier Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index|D15 Deployment View]]
