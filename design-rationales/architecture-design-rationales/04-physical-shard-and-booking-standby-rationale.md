---
tags: [design-rationale, architecture, data-storage, sharding, resilience, milestone-1, pps]
aliases: [Physical Shard and Booking Standby Rationale, Rationale PQ-22 PQ-27]
status: approved
created: 2026-11-25
updated: 2026-11-25
---
# 🗄️ Shard vật lý và standby của Booking DB - Design Rationale

> [!abstract] Tóm tắt
> Chốt hai điểm mở của D05. **PQ-22:** mỗi shard là một instance PostgreSQL riêng, phần `global` của mỗi service **cũng là instance riêng** → **15 PostgreSQL**, tất cả ở Máy 6. **PQ-27:** **không** hot standby; dùng volume + WAL, tự khởi động lại, backup ngoài Máy 6. Đây là **bản sửa ngày 2026-11-25** (PQ-44): Tran Nhat Minh đề xuất, Tran Dinh Hai xác nhận cùng ngày (trực tiếp). Bản đầu (13 PostgreSQL ở Máy 1 và 2, Booking có standby, do Hải chốt theo quyết định #5 của Stand-up 24/11) giữ nguyên văn ở [[#7. Lịch sử]].

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/architecture-design-rationales/00-index|Architecture Rationale Index]] · ← Prev [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Data Model per Service]] · Next → [[design-rationales/architecture-design-rationales/05-deployment-hosting-rationale|Deployment Hosting]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Quyết định]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái và việc còn mở]] |
| 7 | [[#7. Lịch sử]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | BE-M07 (shard Primary Resource), BE-U03 (mỗi service một hoặc nhiều DB, connection string riêng), PP-REG-U03, PP-LOGIN-U03, PP-PROFILE-U02, PP-SEARCH-U01, PP-BOOK-U01, DEP-U02 |
| Đã có | Shard **logic** `vn`, `th` + phần `global` cho 4 service: Account, Catalogue, Search, Booking ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/04-sharding-strategy-explained\|Sharding Explained]]); Booking Service 2 instance |
| Đề bài không nói | Shard phải tách server hay không; PP-BOOK-U01 chỉ bắt dự phòng **service**, không bắt dự phòng database |
| Vì sao sửa | Phương án A (PQ-104) đặt DB ở Máy 6, lệch bản đầu (DR-24, PQ-119); `global` chung instance `vn` làm `vn` chết kéo theo `th` không tạo mới được; standby cần promote thủ công và có rủi ro split-brain |
| Nguồn quyết định | Trao đổi từng câu ngày 2026-11-25; [[meeting-minutes/sprint-1-22-11-2026/02-2026-11-24-daily-stand-up\|Stand-up 24/11]] quyết định #5; PQ-44 |

## 2. Quyết định

| # | Quyết định | PQ |
|---|---|---|
| PS1 | Mỗi service có shard dùng **3 instance PostgreSQL**: `<service>_vn`, `<service>_th`, `<service>_global`. Mỗi instance một connection string, một credential. Tất cả đặt ở **Máy 6** | PQ-22, sửa ở PQ-44; PQ-119 (d) |
| PS2 | **Không hot standby** cho service nào. Bền dữ liệu bằng Docker volume + WAL, `restart: always` + healthcheck, `pg_dump` và snapshot lưu **ngoài Máy 6** | PQ-27, sửa ở PQ-44 |

Tổng: 4 service x 3 + 3 service không shard = **15** PostgreSQL.

```mermaid
flowchart LR
    subgraph M6["Máy 6"]
        AC["account_vn · account_th · account_global"]
        CA["catalogue_vn · catalogue_th · catalogue_global"]
        SE["search_vn · search_th · search_global"]
        BO["booking_vn · booking_th · booking_global"]
        NS["rating · event_notification · pms_integration"]
    end
    BK["Nơi backup private, ngoài Máy 6"]
    M6 -. "pg_dump, bản sao volume" .-> BK
    style M6 fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style BO fill:#1F618D,stroke:#154360,color:#ffffff
    style AC fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style CA fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style SE fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style NS fill:#eaecee,stroke:#5D6D7E,color:#1a1a1a
    style BK fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

Chi tiết datasource, port, dung lượng: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#2. Kiểm kê kho dữ liệu|D05 §2]].

## 3. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án | Ưu | Vì sao không chọn |
|---|---|---|---|
| PS1 | A. 2 schema trong 1 PostgreSQL | 7 PostgreSQL; đăng ký và chuyển shard là một transaction | Chung CPU, RAM, đĩa; một PostgreSQL chết mất cả hai nước; khó chứng minh scalability. SM-04 và luồng bù trừ đã thiết kế sẵn cho trường hợp tách instance |
| PS1 | B. 2 instance, `global` chung instance `vn`, `vn` Máy 1, `th` Máy 2 (**bản đầu**) | 13 PostgreSQL; cô lập **máy thật** giữa hai nước | `vn` chết thì `th` không đăng ký, không tạo booking được; tắt Máy 1 mất luôn `vn` và `global` của Account, Catalogue, Search; lệch phương án A |
| PS2 | B. Standby bất đồng bộ cho Booking, promote thủ công (**bản đầu**) | Mất một máy vẫn cứu được Booking | Promote thủ công, rủi ro split-brain, cần runbook; chỉ cứu một service trong khi Account và Redis cũng mất; cần hai máy cho DB |
| PS2 | C. Failover tự động (Patroni + etcd) | Ngừng ngắn nhất | etcd cần ít nhất 3 node để bầu đa số, mỗi team chỉ có 2 máy backend; phức tạp với 3 người |
| PS2 | Sao chép đồng bộ | Không mất giao dịch đã commit | Standby chết làm treo ghi của bản chính |
| Nơi đặt | Bản chính Máy 6, standby Booking Máy 1 / 2 (PQ-119 (b)) | Cứu được Booking khi mất Máy 6 | như PS2-B |

## 4. Trade-off và rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Đăng ký ghi `account_global` và shard ở hai instance, **cả hai nước** đều không chung transaction | Ghi directory `PENDING` trước, finalize sau, job lease kiểm shard trước khi xóa (D05 §5.1) |
| Chuyển shard tài khoản (PP-PROFILE-U02) **không còn là một transaction** | Theo từng bước SM-04 (`STARTED → COPIED → DIRECTORY_SWITCHED → SOURCE_PURGED → COMPLETED`, có `ROLLED_BACK`) + đóng băng `migrating_to` (D05 §5.2). Lý do gộp IAM + Profile (D03 R1-A, SD5) vẫn đúng ở chỗ một service sở hữu toàn bộ, không có saga giữa hai service |
| `<service>_global` chết thì service đó không tạo mới được ở **cả hai nước** | Redis routing cache cho phần đọc; instance nhỏ, khởi động nhanh |
| **Mất Máy 6 thì toàn bộ PP dừng** | Volume + backup ngoài máy; khôi phục theo D05 §9.2; nói thẳng là trade-off |
| `vn`, `th` chung một VM: tách instance chỉ che lỗi process | Shard là datasource riêng nên tách máy chỉ đổi connection string |
| Mất dữ liệu tới lần backup cuối khi hỏng đĩa | Chu kỳ backup (PQ-50); đối chiếu PayPal; CP gửi lại theo `orderId` (idempotent) |
| 15 PostgreSQL + 4 Redis + Elasticsearch trên 8 GB | Ước tính ~6.6 GB, chưa gồm Ops Agent; đo ở GĐ2 |

**Hạ mức.** So với bản đầu, bỏ standby và bỏ cô lập máy là **hạ mức** (AGENTS §3b.3); Tran Nhat Minh quyết định, Tran Dinh Hai xác nhận (trực tiếp). Không có ID Ultimo nào đòi standby DB hay shard khác máy nên cấp mục tiêu ở AGENTS §1 không đổi. Gộp instance sau này vẫn phải hỏi người dùng và ghi rationale. Forum D02 §3b: thiết kế Ultimo ở M1 không bị ảnh hưởng nếu M2 không đạt.

## 5. Tác động tới quality attributes

| Thuộc tính | Tác động |
|---|---|
| Scalability | Mỗi shard một datasource, chuyển máy chỉ đổi cấu hình; **hiện chưa tách tải máy** vì cùng Máy 6 |
| Resilience | Lỗi process chỉ ảnh hưởng một nước của một service; tắt Máy 1 hoặc 2 không mất DB; mất Máy 6 thì dừng tới khi khôi phục |
| Performance | Truy vấn theo nước chỉ chạm một instance; tranh CPU, RAM, đĩa trên một VM |
| Maintainability | Một kiểu vận hành, không runbook promote; nhiều instance và connection string hơn |

## 6. Trạng thái và việc còn mở

| Hạng mục | Trạng thái |
|---|---|
| PS1, PS2 (bản sửa) | ✅ Tran Nhat Minh đề xuất, Tran Dinh Hai xác nhận 2026-11-25 (PQ-44, trực tiếp) |
| Nơi đặt DB | ✅ Máy 6, PQ-119 phương án (d), cùng nguồn |
| Biến môi trường, chu kỳ và nơi backup | PQ-50; devops registry trước khi deploy |
| Luồng "Máy 6 chết", "Máy 1 chết" | D14 |
| Con số (RAM, thời gian khôi phục, mất dữ liệu) | Ước lượng, phải đo ở M2 |

## 7. Lịch sử

| Ngày | Việc | Nguồn |
|---|---|---|
| 2026-11-25 | Bản đầu: PS1, PS2 dưới đây | Tran Dinh Hai chốt theo Stand-up 24/11 #5 |
| 2026-11-25 | Sửa PS1 (thêm instance `global`, mọi DB ở Máy 6) và PS2 (bỏ standby) | Tran Nhat Minh đề xuất khi làm D05; Tran Dinh Hai xác nhận trực tiếp (PQ-44, PQ-119) |

**Nguyên văn bản đầu, hết hiệu lực:**

> | # | Quyết định | PQ |
> |---|---|---|
> | PS1 | Mỗi service có shard dùng **2 instance PostgreSQL**: `<service>_vn` ở Máy 1, `<service>_th` ở Máy 2. Phần `global` đặt cùng instance `vn`. Mỗi shard một connection string | PQ-22 |
> | PS2 | **Chỉ Booking** có hot standby (streaming replication bất đồng bộ) đặt ở máy kia. Promote **thủ công** theo runbook; JDBC nhiều host với `targetServerType=primary` | PQ-27 |
>
> Tổng: 4 service x 2 shard + 3 service không shard = **11** PostgreSQL, thêm 2 standby = **13**.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|PLAN-M1-02 - Đã chốt]]
- [[design-rationales/architecture-design-rationales/06-data-storage-strategy-rationale|Data Storage Strategy Rationale]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/00-index|D05 Data Storage Strategy]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d15-deployment-view/00-index|D15 Deployment View]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines#SM-04 Shard migration|SM-04 Shard migration]]
