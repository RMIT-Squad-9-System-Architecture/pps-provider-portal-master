---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, code-review, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-24
---
# 📋 PLAN-M2-11 - I01 Tóm tắt review

> [!abstract] TL;DR
> Quy trình review và bảng kết quả của 12 PR I01. **Bảng ở mục 2 là nơi duy nhất ghi trạng thái review.** Comment ghi theo mẫu ở mục 3, hỏi đáp ghi ở HO-M2-11.

> [!warning] Chỉ reviewer viết ở folder này
> Đây là nơi Luong Chi Bach lên kế hoạch review và tự audit. PIC (Tran Nhat Minh) sửa code và trả lời comment **trên PR**, không viết vào đây (AGENTS §3m).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/01-pr-list-and-merge-order|Danh sách PR]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|💬 PR Review QnA (HO-M2-11)]]

## 1. Quy trình review

```mermaid
flowchart LR
    A["1. Đọc spec<br/>và mô tả PR"] --> B["2. Xem diff<br/>theo K1 → K10"] --> C["3. Ghi nháp vào bảng,<br/>duyệt rồi đưa lên PR"] --> D{"Có 🔴?"}
    D -->|"Có"| E["4. PIC sửa và trả lời<br/>trên PR"] --> B
    D -->|"Không"| F["5. Approve"] --> G["6. Merge<br/>đúng thứ tự"] --> H["7. Kiểm<br/>trên main"]
    style D fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style G fill:#1F618D,stroke:#154360,color:#ffffff
    style H fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

| Bước | Làm gì | Kết quả |
|---|---|---|
| 1 | Đọc task ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile\|PLAN-M2-08 I01]] và mô tả PR | Biết AC cần đối chiếu |
| 2 | Xem diff với `main` (`git diff origin/main...HEAD`) theo [[technical-documents/codestyles/01-pr-review-checklist\|checklist K1 → K10]] | Danh sách vấn đề |
| 3 | Ghi nháp từng vấn đề vào bảng comment (mục 3), duyệt lại rồi đưa lên PR; câu hỏi ghi vào [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log\|QnA]] | Mỗi comment có mã, mức, khía cạnh |
| 4 | Còn 🔴 thì request changes. Tran Nhat Minh sửa code và trả lời trên PR; reviewer xem lại rồi cập nhật bảng | Mọi 🔴 đã đóng |
| 5 | Approve trên GitHub, cập nhật mục 2 | PR sẵn sàng merge |
| 6 | Tác giả merge theo [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/01-pr-list-and-merge-order\|thứ tự]], bằng merge commit | Tự deploy |
| 7 | Kiểm trên `main` theo mục "Kiểm" của task và SEC1 → SEC10 | Bằng chứng để đóng issue |

## 2. Bảng tóm tắt

Trạng thái: ⚪ Chưa review · 🟡 Đang review · 🔴 Yêu cầu sửa · 🟢 Approved · 🔵 Đã merge. Cột Trọng tâm lấy từ spec, chưa phải nhận xét về code.

| #   | PR                                                                                                                            | Task                                          | Trọng tâm                                          | 🔴  | 🟡  | ⚪   | Trạng thái |
| --- | ----------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | -------------------------------------------------- | --- | --- | --- | ---------- |
| 1   | [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27)                                       | S5-25                                         | K4 secret, K10 thứ tự deploy và quay lui           | 0   | 1   | 1   | 🟡          |
| 2   | [pps-discovery-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4)                   | S5-06                                         | K7 loại instance chết                              | 0   | 0   | 1   | 🟡          |
| 3   | [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4)                       | S5-09, S5-12 → S5-22 (đối chiếu với mô tả PR) | K1, K3 shard và outbox, K4 token và mật khẩu       | 2   | 8   | 2   | 🔴          |
| 4   | [pps-gateway-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5)                       | S5-06, 07, 08, 10, 11                         | K4 JWE, CORS, partner key; K7 Redis chết thì `503` | 0   | 3   | 0   | 🟡          |
| 5   | [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8)                       | Phần màn của I01                              | K4 nơi giữ token, K5 khớp API, K6                  | 1   | 1   | 0   | 🔴          |
| 6   | [pps-catalogue-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/5)                   | S5-09                                         | K4 chặn request bỏ qua Gateway                     | 0   | 1   | 0   | 🟡          |
| 7   | [pps-booking-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/4)                       | S5-09                                         | Như dòng 6                                         | 0   | 1   | 0   | 🟡          |
| 8   | [pps-search-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/4)                         | S5-09                                         | Như dòng 6                                         | 0   | 1   | 0   | 🟡          |
| 9   | [pps-rating-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/5)                         | S5-09                                         | Như dòng 6                                         | 0   | 1   | 0   | 🟡          |
| 10  | [pps-event-notification-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/4) | S5-09                                         | Như dòng 6                                         | 0   | 1   | 0   | 🟡          |
| 11  | [pps-pms-integration-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/4)       | S5-09                                         | Như dòng 6                                         | 0   | 1   | 0   | 🟡          |
| 12  | [pps-security-lib#2](https://github.com/RMIT-Squad-9-System-Architecture/pps-security-lib/pull/2)                             | S5-09 (README)                                | K4 hướng dẫn không lộ token                        | 0   | 0   | 0   | 🟡          |
| 13  | [pps-provider-portal-master#305](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/305)     | Tài liệu I01                                  | K1 khớp code, K4 không lộ secret, K10 runbook      | 0   | 3   | 0   | 🟡          |

Số thứ tự 6 → 13 chỉ để tra cứu, không phải thứ tự merge.

## 3. Mẫu bảng comment

Mỗi PR có comment thì tạo một note `NN-<repo>-pr-<số>.md` trong folder này (NN tiếp theo từ 03), thêm vào mục lục. Mọi comment nằm trong bảng dưới, theo AGENTS §3m.

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|

- **Mã:** `RC-01`, `RC-02`, đánh số riêng trong từng PR, không dùng lại.
- **Khía cạnh:** K1 → K10. **Mức:** 🔴 Chặn, 🟡 Nên sửa, ⚪ Góp ý.
- **Link PR:** link comment trên GitHub, để trống khi còn nháp.
- **Trạng thái:** Nháp, Đã đăng, Đã sửa (kèm commit), Không sửa (kèm lý do).
- **Dấu trước mã**, đặt sau khi đối chiếu code mới của PIC: ✅ đã sửa, 🔧 sửa một phần, ❌ chưa sửa. Chưa có dấu là chưa đối chiếu.

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/00-index|HO-M2-11]]
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|Definition of Done]]
