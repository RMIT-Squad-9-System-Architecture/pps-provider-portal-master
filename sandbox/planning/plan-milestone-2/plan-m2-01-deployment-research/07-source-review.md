---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, review, pps]
aliases: [Deployment Source Review, Đối chiếu tài liệu VM]
status: Draft
created: 2026-11-24
updated: 2026-11-28
---
# 🔍 Đối chiếu tài liệu nguồn với design và requirement

> [!abstract] Tóm tắt
> Rà "RoomScanner - Kế hoạch phân bổ và sử dụng VM (Ultimo)" với requirement, forum, D03, API contract và tài liệu chính thức của GCP, AWS, Google, k3s. Phân bổ máy **khớp DEP-U01 → U05**. Có **24 điểm** cần sửa, bổ sung hoặc kiểm tra: 5 🔴 phải có quyết định **hoặc** giả định được ghi trước GĐ1, 14 🟡 xử lý trước giai đoạn chúng ảnh hưởng, 4 🟢 ghi nhận, 1 ⚫ hết áp dụng. DR-19 → DR-23 thêm khi đối chiếu bản chốt 25/11/2026 (phương án A); DR-24 thêm khi pull `main` cùng ngày.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|🏠 PLAN-M2-01]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/06-kubernetes-bonus|Kubernetes]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/08-risks-and-drills|Risks & Drills]]

## 1. Danh sách điểm đối chiếu

| ID | Mức | Tài liệu nguồn | Đối chiếu | Cách xử lý trong plan |
|---|---|---|---|---|
| DR-01 | 🔴 | Chỉ login và booking chạy trên cả hai máy; service còn lại mỗi service một máy (bản chốt 25/11 giữ nguyên) | Contract `02-kafka-topics.md`: mỗi request topic có ≥ 2 instance đọc; D03: **Search x 2** | ✅ Thêm Search vào cả Máy 1 và 2 (Placement §1); chốt 2026-11-28 (PQ-117) |
| DR-02 | 🟡 | 2 nhóm Redis (thu hồi JWE; cache + định tuyến) | D03 có **4 Redis**; PP-LOGIN-M04 cần Redis riêng cho thu hồi; D04 R11 thêm bộ đếm login sai | 4 Redis trên Máy 6; kho đếm rate limit chờ D07 |
| DR-03 | 🔴 | "API Gateway, Service Discovery" dùng chung | Contract có `PP_GATEWAY_URL` và `CP_GATEWAY_URL` riêng; D03 có Gateway PP và 2 Eureka | PQ-110 ✅ |
| DR-04 | 🔴 | "Squad đối tác chỉ truy cập máy 5" | BE-U09 bắt PMS liên squad đi qua message broker, trong khi Kafka ở Máy 4 | PQ-114; PP đề xuất PMS nối broker của từng squad ([[design-rationales/integration-design-rationales/02-pms-shared-design-rationale\|Rationale PMS]] PM4, PLAN-M1-02 PQ-32), chờ CP + Squad 10 |
| DR-05 | 🔴 | Máy 5 ở tài khoản C của squad | DEP-U05 bắt dùng chung với squad đối tác; lúc rà 24/11 chưa squad nào nhận host (`pms-master` điểm 8) | PQ-113; PP đề xuất Squad 9 host (PM1, PLAN-M1-02 PQ-31, 2026-11-25), chờ CP + Squad 10 |
| DR-06 | 🟡 | Máy 1, 2, 6 "không mở ra internet" | Vẫn cần chiều **ra** cho PayPal, Google, R2, SMTP, pull image | Network §3, PQ-107 |
| DR-07 | 🟡 | Không nhắc SMTP | GCP chặn port 25, cho 465/587 | Network §3; áp dụng PP-REG-S03 |
| DR-08 | 🟡 | Domain chỉ là cách giảm rủi ro | Google SSO không nhận IP thô, bắt buộc HTTPS + domain | Domain bắt buộc, PQ-106 |
| DR-09 | 🟡 | (bản 23/11) GCP B 24/7 khoảng $275; chưa tính ổ đĩa, IP; mốc "tới M2" | 700 giờ chỉ là $232; lịch phỏng vấn chưa công bố | Comparison §2 tính lại (các số khác lệch tối đa $2), có cột đệm sau 13/01 và chặn theo hạn 90 ngày. Phần GCP B hết áp dụng từ 2026-11-25 |
| DR-10 | ⚫ | (bản 23/11) t3.small dùng được ở Free plan | Danh sách loại máy đó chỉ áp dụng tài khoản tạo từ **15/07/2025**; Free plan hết sau 6 tháng hoặc khi hết credit | Hết áp dụng từ 2026-11-25 (không chọn B) |
| DR-11 | 🟡 | A, B dùng đúng 8 vCPU | Điều khoản: tối đa 8 core cùng lúc; trial **không được xin tăng quota** ([Free Trial docs](https://docs.cloud.google.com/free/docs/free-cloud-features)); điều khoản ghi "core", chưa rõ e2-small, e2-medium (mỗi máy lộ 2 vCPU) tính mấy | Kiểm tra trang Quotas ở GĐ1; thiếu thì chuyển máy sang C (DR-19) |
| DR-12 | 🟢 | Máy 6 riêng cho DB | DEP-U02 cho đặt DB trên máy backend là **tùy chọn**; tách ra vẫn đủ 5 máy | ✅ Chốt cùng phương án A 2026-11-25; Máy 6 là điểm lỗi đơn chấp nhận có chủ đích (PQ-103 hỏi thầy, không chặn) |
| DR-13 | 🟡 | "Các shard tài khoản" | D03/D04: 4 service có shard (`vn`, `th`) + bảng directory không shard | PLAN-M1-02 PQ-22 chốt 2026-11-25: 2 instance mỗi service có shard → 11 PostgreSQL, thêm 2 standby = 13; **sửa cùng ngày ở PQ-44: 15, không standby**; nơi đặt ở DR-24 |
| DR-14 | 🟡 | Không nhắc mạng RMIT | Forum D02 §4: ngrok có thể không chạy do proxy RMIT | Cloud HTTPS 443; thử T12 trong mạng RMIT, không dựa vào Tailscale/port lạ lúc demo |
| DR-15 | 🟡 | k3s server đặt trên Máy 4 (8 GB) | Gateway + Eureka hai team + Kafka + k3s ~6.9 GB (đề xuất PQ-110) tới ~7.9 GB (riêng hết) | Chia sẻ Gateway/Eureka hoặc nâng e2-standard-4 bằng 2 vCPU dư của C (DR-19) |
| DR-16 | 🟢 | (bản 23/11) Image trên GHCR; bản 25/11 không nêu nơi lưu image | TW-E02: repository chỉ public ≤ 24 giờ trước nộp → image cũng để private, VM cần token pull chỉ đọc | GĐ4 |
| DR-17 | 🟢 | Chưa ghi dung lượng ổ đĩa | Forum D02 §4 nhắc dành dung lượng cho Kafka | Placement §3, chốt ở GĐ3 |
| DR-18 | 🟢 | Firewall chỉ nói FE và Gateway | Gateway (Máy 4) đọc Redis revocation trên Máy 6 qua peering (D03 R7) | Luồng N7 trong Network §2 |
| DR-19 | 🟡 | C còn dư khoảng 4 vCPU để nhận máy khi A hoặc B thiếu quota | Cùng 4 vCPU đó là chỗ nâng Máy 4 cho k3s (DR-15); chỉ đủ hai lượt 2 vCPU | Ngân sách ở Option A §3; điều kiện go số 3 của Kubernetes |
| DR-20 | 🟡 | Tài khoản bị khóa thì dựng lại từ GitHub trong vài giờ | Dựng lại **ở đâu**: A hoặc B cần 8 vCPU, C chỉ dư 4; bản chốt không còn phương án B | PQ-116 |
| DR-21 | 🟡 | "Frontend và backend gọi vào máy 4 qua VPC peering" | React SPA chạy trong trình duyệt, không đi qua peering trừ khi nginx làm proxy | Network §4, PQ-118 |
| DR-22 | 🟡 | Kafka dạng StatefulSet, ví dụ dùng operator Strimzi | Strimzi quản pod bằng `StrimziPodSet`, không phải StatefulSet ([glossary](https://github.com/strimzi/strimzi-kafka-operator/blob/main/documentation/modules/glossary/s.adoc)); thêm pod operator vào Máy 4 đang sát RAM | Kubernetes §2: đề xuất StatefulSet thuần 1 broker |
| DR-23 | 🟡 | Mỗi tài khoản thuộc một người thật, thẻ riêng | Điều kiện Free Trial còn: chưa từng trả tiền Google Cloud, Maps Platform, Firebase và chưa từng đăng ký trial; hết trial thì dữ liệu bị đánh dấu xóa ([Free Trial docs](https://docs.cloud.google.com/free/docs/free-cloud-features)) | Kiểm tra trước khi chọn người ở PQ-105, PQ-111 |
| DR-24 | 🔴 | Mọi DB nằm trên Máy 6 (phương án A, chốt 25/11) | [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]] (PQ-22, PQ-27, Tran Dinh Hai chốt cùng ngày): shard `vn` ở Máy 1, `th` ở Máy 2, standby Booking chéo máy; không nhắc Máy 6 | ✅ **Đã xử lý 2026-11-25:** PQ-119 (d) - mọi DB ở Máy 6, 15 PostgreSQL, không standby; rationale 04 sửa theo |

## 2. Những điểm đã kiểm chứng đúng

| Khẳng định của tài liệu nguồn | Kết quả | Nguồn |
|---|---|---|
| Free Trial tối đa 8 core cùng lúc, $300, 90 ngày, không bị tính tiền nếu không nâng cấp | ✅ | [Điều khoản](https://cloud.google.com/terms/free-trial), [Free program](https://docs.cloud.google.com/free/docs/free-cloud-features) |
| Peering không bắc cầu, không trao đổi firewall, không dùng được DNS nội bộ, auto mode không peer được | ✅ | [VPC Network Peering](https://docs.cloud.google.com/vpc/docs/vpc-peering) |
| k3s tích hợp Tailscale còn experimental; port 6443, 10250, 8472; tắt được Traefik | ✅ | [k3s requirements](https://docs.k3s.io/installation/requirements), [multicloud](https://docs.k3s.io/networking/distributed-multicloud) |
| Máy 4 chung Kafka + Gateway + Discovery là đủ | ✅ | Forum D02 §4, DEP-U04 |
| Phân bổ tối thiểu 8 máy cho squad | ✅ | Common Req. §6.3 |
| Lịch 24/7 từ 15/12 (~700 giờ) dưới $300; 24/7 từ 25/11 thì vượt; credit tới khoảng 05/03/2027 | ✅ tính lại khớp | Option A §4, Comparison §2 |
| Đơn giá VM, chi phí A | ✅ khớp phép tính; **đơn giá chưa đối chiếu bảng giá chính thức** (e2-medium là trung bình region) | Comparison §2 |
| Tài khoản AWS "bị đóng" khi hết credit (bản 23/11, hết áp dụng) | ⚠ Chưa xác nhận: tài liệu AWS tìm được chỉ nói Free plan **hết hạn** | [EC2 Free Tier](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html) |

## 3. Nguyên tắc dùng

Khi một DR được xử lý: sửa note liên quan, ghi vào cột "Cách xử lý" kết quả và nguồn, cập nhật [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#5. Nhật ký giai đoạn|nhật ký]]. Không xóa dòng DR.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d03-service-decomposition/01-service-decomposition-walkthrough|D03 Service Decomposition]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 Interpretation]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]]
