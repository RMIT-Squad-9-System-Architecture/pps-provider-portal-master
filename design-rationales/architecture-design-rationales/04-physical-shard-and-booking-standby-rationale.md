---
tags: [design-rationale, architecture, data-storage, sharding, resilience, milestone-1, pps]
aliases: [Physical Shard and Booking Standby Rationale, Rationale PQ-22 PQ-27]
status: approved
created: 2026-11-25
---
# 🗄️ Shard vật lý và standby của Booking DB - Design Rationale

> [!abstract] Tóm tắt
> Chốt hai điểm mở của D05: **PQ-22** - mỗi shard là một instance PostgreSQL riêng (`vn` ở Máy 1, `th` ở Máy 2); **PQ-27** - chỉ Booking có hot standby đặt ở máy kia, promote **thủ công**. Đổi lại: ghi directory và shard không còn chung một transaction, và có thể mất vài giao dịch cuối khi promote. Tran Dinh Hai chốt ngày 2026-11-25 theo quyết định #5 của Stand-up 24/11.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · ← Prev [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái và việc còn mở]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | BE-M07 (shard Primary Resource), BE-U03 (mỗi service một hoặc nhiều DB, connection string riêng), PP-REG-U03, PP-LOGIN-U03, PP-PROFILE-U02, PP-SEARCH-U01, PP-BOOK-U01, DEP-U02 |
| Đã có | Shard **logic** `vn`, `th` + phần `global` cho 4 service: Account, Catalogue, Search, Booking ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained\|Sharding Explained]]); Booking Service 2 instance |
| Đề bài không nói | Shard phải tách server hay không; PP-BOOK-U01 chỉ bắt dự phòng **service**, không bắt dự phòng database |
| Nguồn quyết định | Trao đổi từng câu ngày 2026-11-25; [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up\|Stand-up 24/11]] quyết định #5 |

## 2. Quyết định

| # | Quyết định | PQ |
|---|---|---|
| PS1 | Mỗi service có shard dùng **2 instance PostgreSQL**: `<service>_vn` ở Máy 1, `<service>_th` ở Máy 2. Phần `global` đặt cùng instance `vn`. Mỗi shard một connection string | PQ-22 |
| PS2 | **Chỉ Booking** có hot standby (streaming replication bất đồng bộ) đặt ở máy kia. Promote **thủ công** theo runbook; JDBC nhiều host với `targetServerType=primary` | PQ-27 |

Tổng: 4 service x 2 shard + 3 service không shard = **11** PostgreSQL, thêm 2 standby = **13**.

```mermaid
flowchart LR
    subgraph M1["Máy 1"]
        BV["booking_vn - primary<br/>+ global (booking_directory)"]
        BTS["booking_th - standby"]
        OV["account_vn, catalogue_vn, search_vn<br/>+ global của từng service"]
    end
    subgraph M2["Máy 2"]
        BT["booking_th - primary"]
        BVS["booking_vn - standby"]
        OT["account_th, catalogue_th, search_th"]
    end
    BV -. "streaming replication" .-> BVS
    BT -. "streaming replication" .-> BTS
    style M1 fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style M2 fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style BV fill:#1F618D,stroke:#154360,color:#ffffff
    style BT fill:#1F618D,stroke:#154360,color:#ffffff
    style BVS fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a
    style BTS fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a
    style OV fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style OT fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

Ba service không shard (Rating, Event Notification, PMS Integration) đặt ở máy nào do D15 chốt.

## 3. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án | Ưu | Vì sao không chọn |
|---|---|---|---|
| PS1 | A. 2 schema trong 1 PostgreSQL | 7 PostgreSQL; đăng ký và chuyển shard là một transaction | Chung CPU, RAM, đĩa; một PostgreSQL chết mất cả hai nước; khó chứng minh scalability. SM-04 và luồng bù trừ đã thiết kế sẵn cho trường hợp tách instance |
| PS2 | A. Không standby (volume, restart, backup) | Đơn giản nhất; vẫn đạt PP-BOOK-U01 | Máy chết thì booking của nước đó ngừng tới khi sửa xong; hỏng đĩa mất dữ liệu từ lần backup cuối |
| PS2 | C. Failover tự động (Patroni + etcd) | Ngừng ngắn nhất | etcd cần ít nhất 3 node để bầu đa số, mỗi team chỉ có 2 máy backend; phức tạp với 3 người |
| PS2 | Sao chép đồng bộ | Không mất giao dịch đã commit | Standby chết làm treo ghi của bản chính |

## 4. Trade-off và rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Đăng ký ghi `account_directory` (global) và shard `th` ở hai instance | Ghi directory trước để giữ chỗ email/phone, lỗi thì bù trừ (Sharding Explained §8.1) |
| Chuyển shard tài khoản (PP-PROFILE-U02) **không còn là một transaction** | Theo từng bước SM-04 (`STARTED → COPIED → DIRECTORY_SWITCHED → SOURCE_PURGED → COMPLETED`, có `ROLLED_BACK`). Lý do gộp IAM + Profile (D03 R1-A, SD5) vẫn đúng ở chỗ một service sở hữu toàn bộ, không có saga giữa hai service |
| Instance `vn` giữ `global` nên là điểm phụ thuộc chung của cả shard `th` khi cache miss | Redis routing cache phía trước; Booking có standby nên `booking_directory` cũng được sao chép |
| Account, Catalogue, Search không có standby | Chấp nhận. Search dựng lại được từ event; Account, Catalogue dựa vào backup + volume |
| Promote mất vài giây giao dịch cuối | Đối chiếu PayPal; CP gửi lại theo `orderId` (idempotent) |
| Split-brain khi máy cũ sống lại | Runbook: cô lập máy cũ **trước** khi promote, dựng lại nó thành standby |
| Bản chính đầy đĩa vì giữ log cho standby đã tắt | `max_slot_wal_keep_size` |
| Hai máy không cùng mạng | Cần mạng riêng (VPC hoặc VPN); ngrok không hợp cho replication. **Minh xác nhận ở D05/S1-03** |

Nếu M2 quá tải: giữ standby cho `booking_vn` trước; bỏ hẳn hoặc gộp instance là hạ mức, phải hỏi người dùng và ghi rationale (AGENTS §3b.3). Forum D02 §3b: thiết kế Ultimo ở M1 không bị ảnh hưởng nếu M2 không đạt.

## 5. Tác động tới quality attributes

| Thuộc tính | Tác động |
|---|---|
| Scalability | Shard tách máy thật, tải VN và TH không tranh tài nguyên |
| Resilience | Mất một máy thì Booking khôi phục được sau khi promote (ước lượng vài phút, chưa đo) |
| Performance | Truy vấn theo nước chỉ chạm một instance; replication bất đồng bộ không chặn ghi |
| Maintainability | Nhiều instance và connection string hơn; cần runbook |

## 6. Trạng thái và việc còn mở

| Hạng mục | Trạng thái |
|---|---|
| PS1, PS2 | ✅ Tran Dinh Hai chốt 2026-11-25 (PQ-22, PQ-27) |
| Phân bổ máy, biến môi trường | D05 (Minh), D15 (Hải); devops registry trước khi deploy |
| Luồng "Máy 1 chết" | D14 |
| Con số (thời gian ngừng, mất dữ liệu) | Ước lượng, phải đo ở M2 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|PLAN-M1-02 - Đã chốt]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Data Storage Strategy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index|D15 Deployment View]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-04 Shard migration|SM-04 Shard migration]]
