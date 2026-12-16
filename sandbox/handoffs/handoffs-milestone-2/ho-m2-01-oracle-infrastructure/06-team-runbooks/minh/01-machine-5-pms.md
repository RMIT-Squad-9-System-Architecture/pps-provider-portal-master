---
id: HO-M2-01-06-MINH-01
tags: [handoffs, milestone-2, deployment, pms, runbook, pps]
aliases: [Máy 5 runbook, shared-m5-pms runbook]
created: 2026-12-15
updated: 2026-12-15
---
# 🏨 Máy 5 Shared PMS `shared-m5-pms` (Tran Nhat Minh)

> [!abstract] TL;DR
> Máy 5 chạy Shared PMS (2 bản) kèm PostgreSQL và Redis, dùng chung cho PP và các squad đối tác (Squad 10, Squad 4). Chỉ deploy khi ra version (R6). Máy đã vào tailnet; quyền SSH của `minh` chờ Luong Chi Bach cấp. Các bước dưới đây là khung, mục **TBD** do Tran Nhat Minh chốt.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/minh/00-index|minh/]]

## 1. Máy

| Mục | Giá trị |
|---|---|
| Tài khoản | Ngọc B |
| Cấu hình | 1 OCPU ARM, 6 GB; RAM dự kiến 2,6 GB (Final Plan §2) |
| Hệ điều hành | **TBD** (xem khi vào máy) |
| Tailnet | ✅ `tag:shared` (2026-12-14) |
| User | `bach` ✅; `minh` ⏳ Luong Chi Bach cấp (T8); `hai` ⏳ |
| IP | Tailscale: `tailscale status`; public: hỏi Tran Dinh Hai hoặc anh Ngọc |
| Tên miền | `pms.roomscanner.me` (W5, Luong Chi Bach thêm bản ghi) |

## 2. Các bước (khung)

| # | Bước | Ghi chú | Trạng thái |
|---|---|---|---|
| 1 | Nhận quyền SSH và sudo trên `shared-m5-pms` | Gửi khóa `.pub` cho Luong Chi Bach nếu chưa có | ⏳ |
| 2 | Cài Docker và Compose | Theo hệ điều hành của máy | ⏳ |
| 3 | PostgreSQL và Redis cho PMS | Cấu hình, phiên bản, backup: **TBD** | ⏳ |
| 4 | Shared PMS 2 bản | ✅ chốt cách: skeleton `pms-service` deploy bằng CI khi đẩy tag `pms-v*` (2026-12-15); từ 2026-12-17 mã ở repo riêng `pms-service` (PQ-818), làm theo [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/06-guide-s5-m5-pms\|PLAN-M2-07 Guide S5]] | ⏳ |
| 5 | Mở cổng PMS ra ngoài, chỉ cho IP các squad đối tác | Cổng và danh sách IP: **TBD** (T5) | ⏳ |
| 6 | TLS cho PMS | Chứng chỉ công khai cho `pms.roomscanner.me` hay CA nội bộ: **TBD** | ⏳ |
| 7 | Biến của PMS Integration Service phía PP (địa chỉ PMS) | Ghi env pool; tên biến: **TBD** | ⏳ |
| 8 | Kiểm từ `pp-m2-services` (PMS Integration) gọi PMS qua Tailscale | | ⏳ |

## 3. Quy tắc

- Chỉ deploy khi ra version (v1.0, v1.1), báo các squad đang dùng trước (R6).
- Không ghi IP, khóa, mật khẩu vào repo.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index|D18 PMS Shared Design]]
- [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|Rationale PMS D18]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/02-final-plan-ha-tang-m2-squad9|Final Plan §2]]
