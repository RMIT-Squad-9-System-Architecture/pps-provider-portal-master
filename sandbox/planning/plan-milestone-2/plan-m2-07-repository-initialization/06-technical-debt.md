---
id: PLAN-M2-07-06
tags: [planning, milestone-2, technical-debt, deployment, pps]
aliases: [Technical Debt PLAN-M2-07, Nợ kỹ thuật Rollout]
created: 2026-12-15
updated: 2026-12-15
---
# 🧾 Technical Debt - PLAN-M2-07

> [!abstract] TL;DR
> Những việc **cố ý hoãn** trong lúc Rollout để đi nhanh, kèm lý do, rủi ro nếu để lâu và lúc phải trả. Mã **TD-NN**. Trạng thái chi tiết của việc gốc vẫn ở [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|Plan Status Tracking]]; trả xong thì đổi trạng thái ở cả hai nơi.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/00-index|PLAN-M2-07]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/05-plan-status-tracking|05 Plan Status Tracking]]

## 1. Danh sách

| ID | Nợ | Vì sao hoãn | Rủi ro nếu để lâu | Trả khi | Ai | Việc gốc | Trạng thái |
|---|---|---|---|---|---|---|---|
| TD-01 | Quyền cho Tran Nhat Minh trên Máy 5 (`shared-m5-pms`): user SSH, sudo; laptop của Minh: `.local/`, `ssh_config`, hook | Người dùng 2026-12-15: làm máy và quyền của Luong Chi Bach trước, thành viên khác sau | Minh là owner PMS (Guide S5) nhưng không tự vào Máy 5; mọi việc PMS dồn về Luong Chi Bach; Minh không tự xem log, deploy PMS khi Luong Chi Bach vắng | **Trước S5** (dựng Máy 5, deploy skeleton PMS) | Luong Chi Bach cấp quyền (user `bachluong` có sudo), anh Ngọc nếu cần | S0-2, T8 | ⏸ Hoãn |
| TD-02 | Laptop của Tran Dinh Hai: `.local/` (IP, secrets), `ssh_config` alias `m1` → `m6` (Máy 4, 5, 6 cần user anh Ngọc cấp), bật hook `core.hooksPath .githooks` | Cùng quyết định với TD-01 | Hải sửa tài liệu có thể lọt IP vào commit vì chưa bật hook; không dùng được alias trong cheatsheet | Trước khi Hải sửa tài liệu Rollout hoặc làm việc trên VM theo guide | Tran Dinh Hai, theo [[sandbox/handoffs/handoffs-milestone-2/ho-m2-01-oracle-infrastructure/06-team-runbooks/03-local-secrets-setup\|Thiết lập `.local`]] | - | ⏸ Hoãn |
| TD-03 | Env pool phần CP: thêm dòng `CP_FE_ORIGIN` = `https://app-cp.roomscanner.me`, `CP_API_BASE_URL` = `https://api-cp.roomscanner.me` (hoặc tên biến CP dùng), giao Lam điền vào cấu hình CP | Người dùng 2026-12-15: env pool chưa có mục cho CP; làm sau khi tạo mục env pool cho CP | CP chưa có nơi chung ghi tên miền của mình; Gateway CP thiếu CORS `app-cp` khi CP chuyển sang `roomscanner.me` | Trước khi CP deploy frontend lên `app-cp` hoặc trước giờ chuyển Caddy CP sang `:9443` (S3-0) | Luong Chi Bach tạo mục, Lam điền và xác nhận | SD-7, [[technical-documents/devops/02-domain-strategy\|Domain strategy]] | ⏸ Hoãn |

Trạng thái: ⏸ Hoãn · 🟡 Đang trả · ✅ Đã trả · ⚫ Bỏ (ghi lý do).

## 2. Quy tắc

- Chỉ ghi việc **cố ý hoãn** có người đồng ý; lỗi phát hiện thì ghi vào issue, câu hỏi chưa chốt thì ghi PQ.
- Mỗi nợ phải có cột **Trả khi** là một mốc cụ thể (bước S nào, sự kiện nào), không ghi "sau".
- Trước khi bắt đầu một bước S, xem bảng này có nợ nào phải trả trước bước đó.
- Mỗi buổi sprint planning: đưa các nợ ⏸ có mốc "Trả khi" rơi vào sprint tới vào meeting minutes, tạo task trên board; ghi số task vào cột **Việc gốc** (AGENTS §3h).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/00-index|Rollout]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repository-initialization/04-rollout/06-guide-s5-m5-pms|Guide S5 Máy 5]]
