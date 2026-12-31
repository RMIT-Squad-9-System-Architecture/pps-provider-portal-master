---
id: PLAN-M2-45
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I06
status: Done
created: 2026-12-30
updated: 2026-12-31
---
# 🔎 I06-TD - Kiểm trên main

> [!abstract] TL;DR
> Ba bước: màn Ratings, mẫu tin lỗi, script chạy lại ở chế độ chỉ xem.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/03-rollout/00-index|Rollout]]

| #   | Làm                                            | Phải thấy                                                     |
| --- | ---------------------------------------------- | ------------------------------------------------------------- |
| 1   | Mở màn Ratings của provider mẫu và bấm tải lại | Có điểm và bình luận như trước                                |
| 2   | Lấy kết quả test trong CI của Event            | Test mẫu `DeadLetter` xanh. Không gửi tin hỏng vào topic thật |
| 3 | Chạy script chạy lại ở chế độ chỉ xem | In danh sách, không đổi dữ liệu. Công tắc còn tắt nên danh sách phải rỗng |

## Bằng chứng

Kiểm ngày 31/12/2026, 17:50 đến 18:10, trên web thật bằng tài khoản mẫu "Sample Resort Phuket". Agent bấm trên trình duyệt của Luong Chi Bach.

| # | Kết quả | Bằng chứng |
|---|---|---|
| 1 | 🟢 Đạt | Điểm 4.1, 8 đánh giá, có bình luận; bấm tải lại thì API trả `200` và số liệu vẫn còn |
| 2 | 🟢 Đạt | [CI Event](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/actions/runs/52892954949): `DeadLettersTests` 17/17, cả bộ 57 test không lỗi |
| 3 | 🟢 Đạt | `scripts/replay-favorites.sh` không có `--confirm` in `no favorites to replay`, không đổi dữ liệu |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Sổ nợ I06]]
