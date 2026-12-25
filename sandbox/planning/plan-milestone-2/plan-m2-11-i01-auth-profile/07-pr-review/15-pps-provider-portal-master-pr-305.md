---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-25
---
# 📝 PLAN-M2-11 - I01 Comment pps-provider-portal-master#305

> [!abstract] TL;DR
> 3/3 comment đạt. Cột Approve là kết quả đối chiếu code, chưa phải approve trên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-provider-portal-master#305](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/305), commit `45dc2b4` |
| Task | Tài liệu I01 |
| Đã đọc | Phần của Tran Nhat Minh (tới `caf0d62`): runbook, theo dõi, technical debt, DevOps |
| Điểm ổn | SHA trong runbook khớp 5 PR; không có IP hay secret; mỗi bước có cách kiểm và quay lại |
| Chưa kiểm | Chưa chạy runbook. Phần do reviewer thêm (`45dc2b4`) không tự review |
| Đối chiếu lại | Commit `a7a4dd2` (2026-12-25). PR tài liệu, không có CI |

## Comment

✅ đã sửa · 🔧 sửa một phần · ❌ chưa sửa

Đường dẫn tính từ `sandbox/planning/plan-milestone-2/`; `06-rollout/` thuộc PLAN-M2-11.

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Nhat Minh | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `plan-m2-07-repo-and-infra-rollout/05-plan-status-tracking.md:227` | K1 | 🟡 Nên sửa | S12-4 ghi redirect URI Google là `api-pp` và `localhost:8080`. Runbook và code dùng `app-pp`, `localhost:3000`, `localhost:5173` | Sửa theo URI mới |  | **Đã sửa** trên branch của PR | Không có, vì comment chưa đăng lên PR | ✅ Đạt. S12-4 ghi `app-pp`, `localhost:3000`, `localhost:5173`, khớp code |
| ✅ RC-02 | `plan-m2-07-repo-and-infra-rollout/06-technical-debt.md:27` | K10 | 🟡 Nên sửa | TD-M2-I1-07 còn `[CẦN ĐIỀN]` ở cột người làm | Điền người làm sau khi reviewer quyết định hoãn S5-23 hay không |  | **Đã sửa** trên branch của PR | Không có, vì comment chưa đăng lên PR | ✅ Đạt. TD-M2-I1-07 đã có người làm: Tran Nhat Minh, Sprint 6 |
| ✅ RC-03 | `06-rollout/03-verify-on-main.md:25` | K1 | 🟡 Nên sửa | Nguy cơ lệch spec: ghi Eureka loại instance chết trong khoảng 20 giây, còn SDD Edge §10 ghi có thể lâu hơn hạn lease và phải đo. Tính theo code thư viện thì lâu nhất khoảng 35 giây (15 + 15 + 5), chưa đo thật | Sửa thành khoảng 35 giây. Muốn giữ 20 giây thì PIC phải đo: `docker kill` ít nhất 5 lần, gắn kết quả vào PR | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/305#discussion_r5047344630) | **Đã sửa** ([`43d262d`](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/commit/43d262d)) | Đã sửa ở 43d262d theo số đo: Gateway thôi thấy bản chết sau khoảng 33 đến 43 giây. Bảng đo nằm cùng file.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/305#discussion_r5053483506), 2026-12-25) | ✅ Đạt. Runbook ghi 33 đến 43 giây ở Gateway, kèm bảng đo 10 lần. Chưa đo trên hai peer thật |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-status-tracking|Status Tracking I01]]
