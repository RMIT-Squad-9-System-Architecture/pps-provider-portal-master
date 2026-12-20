---
id: PLAN-M2-01
tags: [moc, planning, milestone-2, deployment, pending-questions, pps]
aliases: [PLAN-M2-01 Pending Questions, Câu hỏi chờ chốt PLAN-M2-01]
---
# 📋 PLAN-M2-01 - Sổ câu hỏi - Mục lục

> [!abstract] Phạm vi
> Nơi duy nhất chứa câu hỏi mở của PLAN-M2-01, chia theo người chốt. Mã bắt đầu từ **PQ-101** để không trùng PQ-01 → PQ-43 của PLAN-M1-02; tăng dần, không tái sử dụng, **mã kế tiếp PQ-126** (PQ-120 dùng ở nhánh `feature/bach/sprint-3`). Chốt một mục = chuyển dòng sang note Đã chốt kèm nguồn, sửa tài liệu liên quan cùng đợt (AGENTS §3c.8).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/00-index|PLAN-M2-01]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| # | Note | Ai chốt | Nội dung | Còn mở |
|---|---|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/01-lecturer-questions\|Hỏi thầy]] | Thầy | Mạng/lịch phỏng vấn, Máy 6 | 2 (không chặn) |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/02-pp-team\|Team PP / người dùng]] | Team PP, người dùng | Tài khoản, domain, đường ra, registry, go/no-go k3s, cách lùi, FE → Gateway | 4 |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/03-cp-team\|Team CP]] | Team CP | Xác nhận Final Plan (PQ-111 cũ), dung lượng CP | 1 (PQ-112) |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/04-partner-squad\|Squad đối tác]] | Hai squad | Host Máy 5, đường Kafka, cách truy cập | 3 (không chặn GĐ1, chặn GĐ3) |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/09-pending-questions/05-closed-history\|Đã chốt]] | - | Lịch sử | 11 mục |

**Dashboard (2026-12-14):** 11 mở · 10 đóng (PQ-101, PQ-104, PQ-106, PQ-110, PQ-117, PQ-119, PQ-121, PQ-122, PQ-123, PQ-125) · 3 không còn áp dụng, đánh dấu tại chỗ (PQ-105, PQ-107, PQ-111) · PQ-125 (chặn GĐ3) chốt Tailscale 2026-12-14. **2026-12-17:** GĐ1 🟢 (2026-12-16), GĐ2 🟢, GĐ3 🟡 phần PP đạt ([[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/02-roadmap#1. Con trỏ hiện tại\|Roadmap §1]]); không PQ nào chặn phần PP. PQ-113 → PQ-115 (squad đối tác) còn mở, chặn phần đối tác của GĐ3; thực tế hiện tại: Shared PMS chạy trên Máy 5, PP gọi qua HTTPS `pms.roomscanner.me`.

```mermaid
flowchart LR
    L["Hỏi thầy<br/>2"] --> H["Đã chốt<br/>10"]
    PP["Team PP<br/>5"] --> H
    CP["Team CP<br/>1"] --> H
    SQ["Squad đối tác<br/>3"] --> H
    style PP fill:#1F618D,stroke:#154360,color:#ffffff
    style CP fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style SQ fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style H fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 🔎 Câu hỏi của plan khác có ảnh hưởng

| Mã | Nội dung | Ảnh hưởng ở đây |
|---|---|---|
| PLAN-M1-02 PQ-22 (✅ 2026-11-25, sửa ở PQ-44) | 3 instance PostgreSQL mỗi service có shard, tổng 15, ở Máy 6 | Hết lệch; PQ-119 đóng |
| PLAN-M1-02 PQ-27 (✅ 2026-11-25, sửa ở PQ-44) | Không standby | Không cần luồng replication giữa Máy 1 và 2 |
| PLAN-M1-02 PQ-50 | ✅ Đóng ở D15 (2026-11-26): backup R2, biến devops, `lc_ctype` cho chữ Thái | GĐ2, GĐ3 |
| PLAN-M1-02 PQ-62 (✅ team PP duyệt 2026-11-30, số đo ở GĐ2) | Ngân sách CPU Máy 6, ngưỡng ES → B1, ngưỡng vận hành và người gỡ cờ `MANUAL` | GĐ2, GĐ5 |
| PLAN-M1-02 PQ-31, PQ-32 (PP đề xuất 2026-11-25, chờ CP + Squad 10 qua PQ-42) | Squad 9 host Máy 5; PMS nối broker của từng squad | PQ-113, PQ-114 |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|PLAN-M1-02 Pending Questions]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
