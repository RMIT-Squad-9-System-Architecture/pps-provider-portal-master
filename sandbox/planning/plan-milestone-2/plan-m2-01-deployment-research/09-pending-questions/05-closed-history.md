---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, pending-questions, decision-log, pps]
aliases: [PLAN-M2-01 Closed Questions, Đã chốt PLAN-M2-01]
status: Active
created: 2026-11-24
updated: 2026-12-14
---
# ✅ Đã chốt

> [!abstract] Tóm tắt
> Lịch sử các PQ của PLAN-M2-01 đã đóng, kèm kết quả và nguồn chốt. Hiện có 10 mục đóng trên `main` (PQ-120 nằm ở nhánh khác, chưa merge).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/04-partner-squad|Squad đối tác]]

| PQ | Nội dung | Kết quả | Nguồn chốt | Ngày | Tài liệu đã sửa |
|---|---|---|---|---|---|
| PQ-124 | Giám sát trên Oracle thay Cloud Monitoring, Cloud Logging, Ops Agent của GCP | ✅ **Datadog** (SaaS, agent container trên từng máy), thay đề xuất OCI Monitoring; không tự dựng Prometheus, Grafana (giữ hướng 2026-11-28). Phạm vi đợt đầu: PLAN-M2-07 PQ-814 | Luong Chi Bach (người dùng tự đăng ký Datadog) | 2026-12-15 | Rationale 09 §0, [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/09-guide-s7-datadog\|PLAN-M2-07 Guide S7]] |
| PQ-125 | Nối 10 VM trên 3 tài khoản: Tailscale hay mở cổng public theo danh sách IP? | ✅ **Tailscale**: tailnet gói Free, Tran Dinh Hai làm admin; máy vào mạng bằng auth key gắn tag (`tag:pp`, `tag:cp`, `tag:shared`); UDP 41641 mở ở security list và `firewalld` để nối thẳng. 4 VM tài khoản PP đã nối 2026-12-14 (ping 1 đến 3 ms, nối thẳng); anh Ngọc (PIC CP) nối 6 VM tài khoản CP. Cổng 22 giữ mở, chỉ nhận khóa, cho team và GitHub Actions | Tran Dinh Hai (người giữ hạ tầng) cùng anh Ngọc (PIC CP) | 2026-12-14 | HO-M2-01 W1, Final Plan, note 10, Roadmap, Rationale 05, 11, C4 08, AGENTS §3f |
| PQ-123 | Cần bao nhiêu tài khoản trả phí, có đóng tiền không? (AGENTS §3f.5 cũ cấm nâng trả phí, yêu cầu 3 tài khoản của 3 người) | ✅ Phía PP **một** tài khoản Pay-As-You-Go (Tran Dinh Hai, để tạo đủ 4 VM), **không đóng tiền** (2 tài khoản CP (anh Ngọc) cũng là Pay-As-You-Go (CP xác nhận 2026-12-14)): chỉ A1.Flex Always Free, quota chặn tài nguyên tốn tiền, budget báo 3 người | Tran Dinh Hai | 2026-12-14 | AGENTS §3f, Rationale 05 H10, HO-M2-01 |
| PQ-122 | Có môi trường dev riêng không? | ✅ **Chỉ một môi trường main**: còn khoảng 4 tuần, tài nguyên ít, rubric chấm bản deploy đúng 5 máy, không chấm số môi trường. Thay H2 của PQ-120. Kèm quy tắc release R1 → R9 | Luong Chi Bach, comment PR #249 | 2026-12-13 | Rationale 05 H9, H11, Final Plan, HO-M2-01 §4.1, S3-18 |
| PQ-106 | Dùng domain nào, ai mua/quản lý? | ✅ **`roomscanner.me`**, Luong Chi Bach mua ở Namecheap; chỉ môi trường main | Luong Chi Bach | 2026-12-13 | HO-M2-01 W5, Final Plan |
| PQ-121 | Đổi hạ tầng từ phương án A (GCP) sang đâu? | ✅ **Oracle Cloud**: 10 VM A1.Flex ARM trên 3 tài khoản (2 của anh Ngọc, 1 của Tran Dinh Hai). Thay PQ-104 | Squad thống nhất qua nhóm chat; Luong Chi Bach duyệt ở review PR #249 | 2026-12-13 | Note 10, Rationale 05 H8, AGENTS §3f, HO-M2-01 |
| PQ-104 | Chọn phương án A hay B | ✅ **A** - thuần GCP, 3 tài khoản Free Trial, 10 VM; B không chọn. Phần CP xác nhận tách sang PQ-111 | Dòng "Quyết định" của tài liệu nguồn (bản 25/11/2026); người dùng yêu cầu cập nhật plan 2026-11-25. Tài liệu không ghi tên người duyệt | 2026-11-25 | Toàn bộ PLAN-M2-01, Rationale Hosting, AGENTS §1, §3f, Status Tracking |
| PQ-101 | Kubernetes chỉ điều phối một phần có được điểm cộng không | ⚫ Không cần hỏi nữa: câu này chỉ phát sinh khi chọn phương án B; A chạy cả 10 máy trong một cluster | Hệ quả của PQ-104 | 2026-11-25 | Kubernetes Bonus, Hỏi thầy |
| PQ-119 | 13 PostgreSQL (PQ-22, PQ-27) đặt ở đâu? (a) theo rationale 04: `vn` Máy 1, `th` Máy 2, standby chéo; (b) bản chính Máy 6, standby Booking Máy 1, 2 (khuyến nghị cũ của plan); (c) theo rationale 04 và bỏ Máy 6 | ✅ **(d)**, phương án mới từ D05: **15 PostgreSQL** (tách `global`), 4 Redis, 1 Elasticsearch đều ở **Máy 6**, không standby. Lý do: một kiểu vận hành, tắt Máy 1 / 2 không mất DB, không split-brain. Cái giá: Máy 6 là điểm lỗi đơn, hai shard chung một VM, không còn bản sao để promote | Tran Nhat Minh đề xuất, Tran Dinh Hai xác nhận 2026-11-25 (trực tiếp) (Minh: phương án A, D05; Hải: rationale 04, D15) | 2026-11-25 | [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]], Rationale 05, [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]], PLAN-M2-01 note 01, 02, 03, 04, 05, 07, 08, AGENTS §3f |
| PQ-117 | Search chạy trên cả Máy 1 và 2? (DR-01) | ✅ **Có**: search-1 ở Máy 1, search-2 ở Máy 2. Service chỉ có một instance (Catalogue, Rating, Event Notification, PMS Integration) được circuit breaker theo instance ở Gateway bảo vệ | Tran Nhat Minh đồng ý (2026-11-27), team PP chốt ở V6 của D15 (Rationale 11, [PR #89](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/89), chưa vào `main` khi ghi) | 2026-11-28 | PLAN-M2-01 note 01, 02, 03, 04, 07, Rationale Hosting, D05, D08, C4 02, AGENTS §3f, Status Tracking |
| PQ-110 | Trên Máy 4: hai Gateway + Eureka riêng mỗi team, hay dùng chung? Chia 443 thế nào? | ✅ **Gateway riêng** mỗi team, **Eureka chung** 2 peer, **Edge Proxy** chia 443 theo hostname (`api-pp`, `api-cp` theo SNI). Compose Máy 4 phần chung ở repo chung của squad | CP (Lam Dao Duc) K76, K77, K80 ngày 2026-11-28, ghi ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/01-d15-deployment-view-handoff#4. Phần gửi CP (CP trả lời 2026-11-28)\|HO-M1-11 §4]] | 2026-11-29 (ghi sổ) | Sổ PQ, Roadmap, Overview, Option A, Placement, Network, Source Review, Rationale 05, AGENTS §1, §3f, Status Tracking |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#5. Nhật ký giai đoạn|Roadmap - Nhật ký]]
