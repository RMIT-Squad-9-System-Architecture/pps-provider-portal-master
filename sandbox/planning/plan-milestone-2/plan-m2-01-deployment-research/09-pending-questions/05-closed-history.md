---
id: PLAN-M2-01
tags: [planning, milestone-2, deployment, pending-questions, decision-log, pps]
aliases: [PLAN-M2-01 Closed Questions, Đã chốt PLAN-M2-01]
status: Active
created: 2026-11-24
updated: 2026-11-28
---
# ✅ Đã chốt

> [!abstract] Tóm tắt
> Lịch sử các PQ của PLAN-M2-01 đã đóng, kèm kết quả và nguồn chốt. Hiện có 5 mục đóng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/00-index|Pending Questions]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/04-partner-squad|Squad đối tác]]

| PQ | Nội dung | Kết quả | Nguồn chốt | Ngày | Tài liệu đã sửa |
|---|---|---|---|---|---|
| PQ-120 | Môi trường `dev` (nhánh `develop`, domain riêng) chạy ở đâu khi 10 VM đã sát RAM? | ✅ **H2**: 1 VM `dev` 2 vCPU, 16 GB ở tài khoản C, stack PP tự chứa, chỉ bật giờ làm; lùi: 10 VM chạy `develop` tới G3. Tạo VM vẫn cần người dùng bấm đồng ý lúc làm (AGENTS §3f.5) và chủ tài khoản C | Người dùng duyệt đề xuất PLAN-M2-06 | 2026-12-12 | [[technical-documents/git-flow/02-environments-and-promotion\|Git Flow Environments]], PLAN-M2-06 |
| PQ-104 | Chọn phương án A hay B | ✅ **A** - thuần GCP, 3 tài khoản Free Trial, 10 VM; B không chọn. Phần CP xác nhận tách sang PQ-111 | Dòng "Quyết định" của tài liệu nguồn (bản 25/11/2026); người dùng yêu cầu cập nhật plan 2026-11-25. Tài liệu không ghi tên người duyệt | 2026-11-25 | Toàn bộ PLAN-M2-01, Rationale Hosting, AGENTS §1, §3f, Status Tracking |
| PQ-101 | Kubernetes chỉ điều phối một phần có được điểm cộng không | ⚫ Không cần hỏi nữa: câu này chỉ phát sinh khi chọn phương án B; A chạy cả 10 máy trong một cluster | Hệ quả của PQ-104 | 2026-11-25 | Kubernetes Bonus, Hỏi thầy |
| PQ-119 | 13 PostgreSQL (PQ-22, PQ-27) đặt ở đâu? (a) theo rationale 04: `vn` Máy 1, `th` Máy 2, standby chéo; (b) bản chính Máy 6, standby Booking Máy 1, 2 (khuyến nghị cũ của plan); (c) theo rationale 04 và bỏ Máy 6 | ✅ **(d)**, phương án mới từ D05: **15 PostgreSQL** (tách `global`), 4 Redis, 1 Elasticsearch đều ở **Máy 6**, không standby. Lý do: một kiểu vận hành, tắt Máy 1 / 2 không mất DB, không split-brain. Cái giá: Máy 6 là điểm lỗi đơn, hai shard chung một VM, không còn bản sao để promote | Tran Nhat Minh đề xuất, Tran Dinh Hai xác nhận 2026-11-25 (trực tiếp) (Minh: phương án A, D05; Hải: rationale 04, D15) | 2026-11-25 | [[design-rationales/architecture-design-rationales/04-physical-shard-and-booking-standby-rationale\|Rationale 04]], Rationale 05, [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale\|Rationale 06]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough\|D05]], PLAN-M2-01 note 01, 02, 03, 04, 05, 07, 08, AGENTS §3f |
| PQ-117 | Search chạy trên cả Máy 1 và 2? (DR-01) | ✅ **Có**: search-1 ở Máy 1, search-2 ở Máy 2. Service chỉ có một instance (Catalogue, Rating, Event Notification, PMS Integration) được circuit breaker theo instance ở Gateway bảo vệ | Tran Nhat Minh đồng ý (2026-11-27), team PP chốt ở V6 của D15 (Rationale 11, [PR #89](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/89), chưa vào `main` khi ghi) | 2026-11-28 | PLAN-M2-01 note 01, 02, 03, 04, 07, Rationale Hosting, D05, D08, C4 02, AGENTS §3f, Status Tracking |
| PQ-110 | Trên Máy 4: hai Gateway + Eureka riêng mỗi team, hay dùng chung? Chia 443 thế nào? | ✅ **Gateway riêng** mỗi team, **Eureka chung** 2 peer, **Edge Proxy** chia 443 theo hostname (`api-pp`, `api-cp` theo SNI). Compose Máy 4 phần chung ở repo chung của squad | CP (Lam Dao Duc) K76, K77, K80 ngày 2026-11-28, ghi ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-11-d15-deployment-view/01-d15-deployment-view-handoff#4. Phần gửi CP (CP trả lời 2026-11-28)\|HO-M1-11 §4]] | 2026-11-29 (ghi sổ) | Sổ PQ, Roadmap, Overview, Option A, Placement, Network, Source Review, Rationale 05, AGENTS §1, §3f, Status Tracking |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#5. Nhật ký giai đoạn|Roadmap - Nhật ký]]
