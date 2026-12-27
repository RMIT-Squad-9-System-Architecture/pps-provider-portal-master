---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, code-review, pps]
domain: I03
status: Draft
created: 2026-12-26
updated: 2026-12-27
---
# 📋 PLAN-M2-13 - I03 Tóm tắt review

> [!abstract] TL;DR
> Đã đọc 5 PR: 4 comment nên sửa, 9 góp ý. Đã đăng I03-RC01 và I03-RC02 lên #304, I03-RC03 lên deploy#26, I03-RC04 đến I03-RC08 và I03-RC13 lên Catalogue#4, I03-RC09 đến I03-RC11 lên Search#5, I03-RC12 lên Client#9. Không còn nháp. Comment của I04, gồm comment chặn merge ở Catalogue#4, ghi ở [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/02-summary|tóm tắt I04]]. **Bảng ở mục 2 là nơi duy nhất ghi trạng thái review** của 5 PR ở folder này, trừ phần I04.

> [!warning] Chỉ reviewer viết ở folder này
> Đây là nơi Luong Chi Bach lên kế hoạch review và tự audit. PIC (Tran Dinh Hai) sửa code và trả lời comment **trên PR**, không viết vào đây (AGENTS §3m).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/01-pr-list-and-merge-order|Danh sách PR]]

## 1. Quy trình review

Áp dụng cho cả I03 đến I06.

| Bước | Làm gì | Kết quả |
|---|---|---|
| 1 | Đọc task ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index\|PLAN-M2-08]], design của domain và mô tả PR | Biết AC cần đối chiếu |
| 2 | Xem diff với `main` (`git diff origin/main...HEAD`) theo [[technical-documents/codestyles/01-pr-review-checklist\|checklist K1 → K10]] | Danh sách vấn đề |
| 3 | Ghi nháp từng vấn đề vào bảng comment (mục 3), duyệt lại rồi đưa lên PR | Mỗi comment có mã, mức, khía cạnh |
| 4 | Còn 🔴 thì request changes. Tran Dinh Hai sửa code và trả lời trên PR; reviewer xem lại rồi cập nhật bảng | Mọi 🔴 đã đóng |
| 5 | Approve trên GitHub, cập nhật bảng trạng thái | PR sẵn sàng merge |
| 6 | Merge theo [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/01-pr-list-and-merge-order\|thứ tự]], bằng merge commit | Tự deploy |
| 7 | Kiểm trên `main` theo note `03-verify-on-main` của từng domain | Bằng chứng để đóng issue |

## 2. Bảng tóm tắt

Trạng thái: ⚪ Chưa review · 🟡 Đang review · 🔴 Yêu cầu sửa · 🟢 Approved · 🔵 Đã merge. Cột Trọng tâm lấy từ spec và mô tả PR, chưa phải nhận xét về code. Cột Đạt là số comment đã đối chiếu và thỏa mãn trên tổng số.

| # | PR | Task | Trọng tâm | 🔴 | 🟡 | ⚪ | Đạt | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| 1 | [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304) | Tài liệu I03 đến I06 | K1 khớp code và contract, K4 không lộ secret, K10 runbook | 0 | 0 | 2 | 2/2 | 🟡 |
| 2 | [pps-deploy#26](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/26) | S5-34, 38, 45, 46, 51, 52, 53 | K4 secret, K5 topic khớp catalog, K10 thứ tự deploy và quay lui | 0 | 1 | 0 | 1/1 | 🟡 |
| 3 | [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4) | I03: S5-28 đến 31, 33, 43. I04: S5-39, 40 | K3 shard và outbox, K4 chủ sở hữu và file ảnh, K5 sự kiện | 0 | 1 | 5 | 6/6 | 🟡 |
| 4 | [pps-search-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/5) | S5-34 đến 37, 52 | K3 thứ tự sự kiện, K4 không trả email và điện thoại, K9 truy vấn | 0 | 1 | 2 | 3/3 | 🟡 |
| 5 | [pps-provider-client#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/9) | S5-28, 29, 30, 39, 40, 45, 49 (phần màn) | K1 khớp SDD, K5 khớp API, K6 | 0 | 1 | 0 | 1/1 | 🟡 |

Đã đối chiếu: Catalogue#4 có đủ phần ảnh phòng (S5-32), chỉ thiếu trong tiêu đề (RC-04).

Đối chiếu 2026-12-27: mọi comment đều đạt. I03-RC02 đạt sau khi CP merge contract PR #17. Trạng thái PR giữ 🟡 tới khi approve trên GitHub.

## 3. Mẫu bảng comment

Mỗi PR một note `NN-<repo>-pr-<số>.md`, NN tiếp theo từ 03 trong folder của PR đó. Mọi comment nằm trong bảng dưới, theo AGENTS §3m.

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của PIC | Approve |
|---|---|---|---|---|---|---|---|---|---|

- **Mã:** `RC-01`, `RC-02`, đánh số riêng trong từng PR, không dùng lại.
- **Khía cạnh:** K1 → K10. **Mức:** 🔴 Chặn, 🟡 Nên sửa, ⚪ Góp ý.
- **Link PR:** link comment trên GitHub, để trống khi còn nháp.
- **Trạng thái:** Nháp, Đã đăng, Đã sửa (kèm commit), Không sửa (kèm lý do).
- **Reply của PIC:** nguyên văn trả lời trên PR, kèm link và ngày.
- **Approve:** kết quả đối chiếu code mới, gồm ✅ Đạt hoặc ❌ Chưa đạt, kèm bằng chứng. Không thay cho approve trên GitHub.
- **Dấu trước mã**, đặt sau khi đối chiếu code mới của PIC: ✅ đã sửa, 🔧 sửa một phần, ❌ chưa sửa. Chưa có dấu là chưa đối chiếu.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-13-i03-properties-search/01-pr-review-qna/00-index|PR Review QnA (HO-M2-13)]]
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|Definition of Done]]
