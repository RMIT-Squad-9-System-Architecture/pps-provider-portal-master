---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-04 - Phần Kafka trong các file compose lưu thông tin gì?

> [!abstract] TL;DR
> Chỉ là thông tin kết nối, không lưu dữ liệu. Các dòng này có từ trước, #27 không thêm hay sửa.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-04-kafka-in-compose.excalidraw]]

## Chi tiết

| Biến | Ý nghĩa |
|---|---|
| `PP_KAFKA_BOOTSTRAP_SERVERS` | Địa chỉ broker: Máy 4, cổng 9093 |
| `PP_KAFKA_<SERVICE>_SASL_USERNAME` | User đăng nhập, hiện service nào cũng là `pp` |
| `PP_KAFKA_<SERVICE>_SASL_PASSWORD` | Mật khẩu, lấy từ file env |

| File compose | Kafka |
|---|---|
| Máy 1, Máy 2 | Chỉ biến kết nối |
| `m4-shared` | Broker thật, dùng chung PP và CP; message ở volume `kafka-data` |
| Local | Broker riêng để chạy thử, không mật khẩu |
| Máy 3, `m4`, Máy 5, Máy 6 | Không có |

**Cần để ý:** dùng chung user `pp` nên service nào cũng có thể ghi vào topic của service khác. Đây là S5-23, đã dời sang Sprint 6, mã TD-M2-I1-07 ([[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/08-technical-debt|Technical Debt]]).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
