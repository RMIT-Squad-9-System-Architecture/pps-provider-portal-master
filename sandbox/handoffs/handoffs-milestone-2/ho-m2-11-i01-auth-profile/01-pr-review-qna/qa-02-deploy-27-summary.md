---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-02 - PR pps-deploy#27 làm gì?

> [!abstract] TL;DR
> PR chuẩn bị hạ tầng để code I01 chạy được trên server, chưa thêm tính năng. Phải merge đúng thứ tự và chưa thử trên VM.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]]

**PR:** [pps-deploy#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-02-deploy-27-summary.excalidraw]]

## Chi tiết

| Thay đổi | Để làm gì |
|---|---|
| `GATEWAY_SERVICE_SECRET_*` cho Account, Rating, Search, PMS Integration | Service biết request thật sự đi qua Gateway |
| User database của `account_vn`, `account_th` | Account kết nối hai shard VN, TH |
| Mỗi service một user Eureka | Service chỉ đăng ký được tên của chính nó |
| Mỗi service một user Redis, tắt `default` | Mỗi service chỉ có quyền trên dữ liệu nó cần |
| `appendfsync always` ở Redis thu hồi token | Redis sập không quên token đã đăng xuất |
| `PP_FE_ORIGIN`, khóa HMAC, biến Google | Cấu hình Account; `PP_FE_ORIGIN` điền tay, trống thì deploy dừng |
| URL API, Google client ID, hai URL ảnh R2 | Web đọc lúc khởi động |
| Đóng cổng 8080 của Gateway trên Máy 4 | Bên ngoài chỉ vào qua `api-pp` |
| `create-topics.sh`, `topics.txt` | Tạo topic Kafka |
| `deploy-manual.sh` | Deploy tay khi CI hỏng; không có `--go` thì chỉ in lệnh |

**Xung đột với #26 (Hải):** giữ user Redis riêng và `EUREKA_URLS` riêng từng service của #27, giữ dòng topic của cả hai.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
