---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-24
---
# 📝 PLAN-M2-11 - I01 Comment pps-provider-portal-master#305

> [!abstract] TL;DR
> Không có lỗi chặn merge. 3 comment: 0 🔴, 3 🟡, 0 ⚪. RC-03 đã đăng lên PR (2026-12-24); còn lại là nháp.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-provider-portal-master#305](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/305), commit `45dc2b4` |
| Task | Tài liệu I01 |
| Đã đọc | Phần của Tran Nhat Minh (tới `caf0d62`): runbook, theo dõi, technical debt, DevOps |
| Điểm ổn | SHA trong runbook khớp 5 PR; không có IP hay secret; mỗi bước có cách kiểm và quay lại |
| Chưa kiểm | Chưa chạy runbook. Phần do reviewer thêm (`45dc2b4`) không tự review |

## Comment

Đường dẫn tính từ `sandbox/planning/plan-milestone-2/`; `06-rollout/` thuộc PLAN-M2-11.

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| RC-01 | `plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking.md:227` | K1 | 🟡 Nên sửa | S12-4 ghi redirect URI Google là `api-pp` và `localhost:8080`. Runbook và code dùng `app-pp`, `localhost:3000`, `localhost:5173` | Sửa theo URI mới | | Nháp |
| RC-02 | `plan-m2-07-repo-and-infra-rollout/06-technical-debt.md:27` | K10 | 🟡 Nên sửa | TD-M2-I1-07 còn `[CẦN ĐIỀN]` ở cột người làm | Điền người làm sau khi reviewer quyết định hoãn S5-23 hay không | | **Đã sửa** trên máy reviewer 2026-12-24, chưa commit |
| RC-03 | `06-rollout/03-verify-on-main.md:25` | K1 | 🟡 Nên sửa | Nguy cơ lệch spec: ghi Eureka loại instance chết trong khoảng 20 giây, còn SDD Edge §10 ghi có thể lâu hơn hạn lease và phải đo. Tính theo code thư viện thì lâu nhất khoảng 35 giây (15 + 15 + 5), chưa đo thật | Sửa thành khoảng 35 giây. Muốn giữ 20 giây thì PIC phải đo: `docker kill` ít nhất 5 lần, gắn kết quả vào PR | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/305#discussion_r5047344630) | Đã đăng |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
