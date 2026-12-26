---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-03 - create-topics.sh và hai topic của Account là gì?

> [!abstract] TL;DR
> Script dùng chung, tạo mọi topic liệt kê trong `topics.txt`. PR này khai hai topic của Account.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-03-account-kafka-topics.excalidraw]]

## Chi tiết

| Topic | Dùng để | Cấu hình |
|---|---|---|
| `pp.account.provider-changed` | Account phát khi hồ sơ provider được tạo hoặc thay đổi | 3 partition, giữ bản mới nhất của mỗi provider |
| `pp.account.provider-changed.dlt` | Chứa message bên nhận xử lý lỗi | 1 partition, giữ 7 ngày |

- **Một chiều:** Account chỉ phát. Search, Booking, Event Notification và PMS Integration nghe để cập nhật bản sao của mình ([[technical-documents/external-systems/01-pp-kafka-message-catalog|Kafka Catalog]]).
- **Khi nào chạy:** bước 4b của runbook, trước khi merge Account, vì broker không tự tạo topic. Quên thì Account vẫn chạy, sự kiện nằm chờ trong outbox.
- **Chạy lại được:** script không xóa topic nào.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
