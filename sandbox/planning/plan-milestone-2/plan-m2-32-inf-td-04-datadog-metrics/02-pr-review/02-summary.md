---
id: PLAN-M2-32
tags: [summary, planning, milestone-2, sprint-6, code-review, pps]
status: Done
created: 2027-01-02
updated: 2027-01-02
---
# 📋 INF-TD-04 - Tóm tắt review

> [!abstract] TL;DR
> Có 7 comment: 1 🔴 (test đỏ trên CI), 2 🟡, 4 ⚪. Cả 7 đã sửa và push ngày 02/01, CI hai PR đã xanh. Luong Chi Bach quyết định 02/01 không chờ người thứ hai duyệt; #38 và #11 đã merge. pps-deploy#39 (chỉ sửa file biểu đồ) merge sau, không có review. **Bảng ở mục 1 là nơi duy nhất ghi trạng thái review.**

> [!warning] Ai viết ở folder này
> Theo AGENTS §3m chỉ reviewer được viết ở đây. Bản nháp này do Claude ghi ngày 02/01 **theo yêu cầu của Luong Chi Bach**. Luong Chi Bach quyết định 02/01 không cần người thứ hai approve. Chưa comment nào được đăng lên GitHub.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/01-pr-list-and-merge-order|Danh sách PR]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-32-inf-td-04-datadog-metrics/02-pr-review/03-pps-deploy-pr-38|pps-deploy-pr-38]]

## 1. Bảng tóm tắt

Trạng thái: ⚪ Chưa review · 🟡 Đang review · 🔴 Yêu cầu sửa · 🟢 Approved · 🔵 Đã merge. Cột Đạt là số comment đã xử lý trên tổng số.

| # | PR | Trọng tâm | 🔴 | 🟡 | ⚪ | Đạt | Trạng thái |
|---|---|---|---|---|---|---|---|
| 1 | [pps-deploy#38](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/38) | K1 đủ ba số đo, K4 quyền chỉ xem và không lộ IP, K10 bật từng máy | 0 | 2 | 3 | 5/5 | 🔵 |
| 2 | [pps-search-service#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/11) | K2 đúng kiến trúc module, K5 câu trả lời cho CP không đổi, K8 test | 1 | 0 | 1 | 2/2 | 🔵 |

## 2. Quy trình của đợt này

1. Một agent chỉ đọc code, đối chiếu Design, kiến trúc module của Search và AGENTS, rồi báo lỗi.
2. Claude kiểm lại từng lỗi và ghi vào bảng comment.
3. Một agent khác sửa các lỗi đã xác nhận trên nhánh của PR và chạy test.
4. Claude kiểm bản sửa, cập nhật bảng ở mục 1.
5. Luong Chi Bach merge, không chờ người thứ hai approve (quyết định 02/01).

## 3. Kết quả chính ngày 02/01

- Câu trả lời cho CP, cách thử lại và xử lý lỗi của Search không đổi. Code đúng kiến trúc module đã chốt ở PLAN-M2-36.
- Tên 12 group Kafka, 12 database, bảng và cột khớp với `access.txt`, Compose Máy 6 và migration.
- Lỗi trong note Rollback đã sửa: bỏ folder rồi `docker restart` không tắt được số đo, phải tạo lại container của agent.
- Mật khẩu `pp_readonly` hiện trong lịch sử phiên Claude khi review. Luong Chi Bach quyết định 02/01: không đổi, bỏ qua.
- Test của Search được thử ngược: cố ý bỏ bộ lọc hoặc đổi kiểu số đo thì test đỏ, trả lại thì xanh.
- Cấu hình đọc database đã chạy đúng trên Máy 6 ngày 02/01. Cấu hình Kafka đã chạy đúng trên Máy 4 cùng ngày.

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-32-inf-td-04-datadog-metrics/01-pr-review-qna/01-qna-log|QnA Log]]
