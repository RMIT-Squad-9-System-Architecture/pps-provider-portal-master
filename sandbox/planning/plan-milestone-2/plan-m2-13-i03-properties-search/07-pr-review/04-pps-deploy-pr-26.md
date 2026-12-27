---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, code-review, pps]
domain: I03
status: Draft
created: 2026-12-26
updated: 2026-12-27
---
# 📝 PLAN-M2-13 - I03 Comment pps-deploy#26

> [!abstract] TL;DR
> 1 comment nên sửa. Đã đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-deploy#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26), commit `93b73f6`, đối chiếu lại 2026-12-27 ở `f0cf8d0` |
| Task | S5-34, 38, 45, 46, 51, 52, 53 |
| Đã đọc | Toàn bộ diff |
| Điểm ổn | 24 topic trong file, khớp số `OK 24/24` ở runbook; số partition và thời gian giữ khớp Kafka catalog. Không có secret. User chạy service và user migration tách riêng. Dữ liệu mẫu chỉ bật ở Máy 1 |
| Chưa kiểm | Chưa chạy trên server. Chưa đo RAM Máy 1 sau khi Catalogue lên 1 GB |

## Comment

| Mã    | File:dòng                                               | Khía cạnh | Mức        | Vấn đề                                                                                                                                                                                             | Đề xuất sửa                                                                                            | Link PR | Trạng thái | Reply của Tran Dinh Hai | Approve |
| ----- | ------------------------------------------------------- | --------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ------- | ---------- | ----------------------- | ------- |
| ✅ RC-01 | `machines/m6/init/20-app-users.sh` (chưa có trong diff) | K10 | 🟡 Nên sửa | Search cần extension `pg_trgm`, thiếu thì không khởi động. Runbook bước 3 bảo sửa tay script này rồi chép lên Máy 6, nhưng không PR nào chứa phần sửa. Dựng lại Máy 6 từ `main` sẽ thiếu extension | Đưa đoạn tạo `pg_trgm` của runbook vào PR này, rồi đóng TD-I03-08. Bước chạy script trên Máy 6 vẫn giữ | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26#issuecomment-8091075816) | **Đã sửa** ([`f0cf8d0`](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/commit/f0cf8d0)), tên trên PR là I03-RC03 | Anh thêm đoạn `pg_trgm` vào cuối `20-app-users.sh`, bỏ phần sửa tay ở runbook bước 3 và đóng TD-I03-08. Em chỉ cần chép script lên Máy 6 rồi chạy `create-db-users.sh m6` trước khi merge [Search #5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5).<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26#issuecomment-8114130625), 2026-12-27) | ✅ Đạt. Script `20-app-users.sh` đã tự tạo `pg_trgm` cho database của Search, runbook không còn bước sửa tay. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26#issuecomment-8116053359), 2026-12-27) |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Nợ kỹ thuật I03]]
