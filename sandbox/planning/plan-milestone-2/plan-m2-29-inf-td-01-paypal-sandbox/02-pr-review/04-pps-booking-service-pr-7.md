---
id: PLAN-M2-29
tags: [planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-27
updated: 2026-12-28
---
# 📝 INF-TD-01 - Comment pps-booking-service#7

> [!abstract] TL;DR
> **Kiểm lại ngày 28/12: cả 5 comment đạt, approve được.** Claude kiểm giúp Luong Chi Bach; Luong Chi Bach là người approve. Cột Vấn đề và số dòng dưới đây tả code cũ `647d4db`. RC-06 là phát hiện mới, đã sửa ở Booking#10.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/02-summary|Tóm tắt review]]

| Mục          | Nội dung                                                                                                                                                                                                                |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PR           | [pps-booking-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7), commit `d0fb779` (review lần đầu ở `647d4db`)                                                                                               |
| Đã đọc       | Toàn bộ thay đổi, và luồng hoàn tiền xung quanh: `EscrowService`, `EscrowRepository`, `PayPalGateway`, migration V3                                                                                                     |
| Điểm ổn      | Gửi lại luôn dùng cùng một khóa nên không hoàn tiền hai lần. PayPal không trả lời thì hỏi lại mỗi phút, PayPal từ chối thì lễ tân thấy lý do. Booking mẫu không gọi PayPal thật. Tiền là USD, 2 số lẻ. Log không có key |
| Chưa kiểm    | Lúc review chưa ai hoàn thử một giao dịch thật. Ngày 28/12 đã hoàn thử trên Sandbox với code của Booking#10                                                          |
| Ngoài PR này | Chuyển tiền cho provider ngày nhận phòng chưa làm, thuộc S6-10                                                                                                                                                          |

## Comment

| Mã    | File:dòng                                             | Khía cạnh | Mức        | Vấn đề                                                                                                                                                                                                               | Đề xuất sửa                                                                                                                                                                                                                                | Link PR   | Trạng thái |
| ----- | ----------------------------------------------------- | --------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------- | ---------- |
| RC-01 | `PayPalConfig.java:24`, `HttpPayPalClient.java:80-88` | K7        | 🟡 Nên sửa | Key sai thì lúc khởi động log vẫn báo `Refunds go to ...` như bình thường. Mọi khoản hoàn nằm ở trạng thái chờ mãi, chỉ có dòng cảnh báo trong log                                                                   | PayPal từ chối đăng nhập (401) thì ghi log lỗi nói rõ là sai key. Trước mắt: thử key trước khi đưa lên, xem [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/03-rollout/01-config-and-secrets\|Cấu hình và secret]] | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7#discussion_r5067294786) | ✅ Đạt (kiểm lại 28/12 ở `d0fb779`). [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-06-rc-01-wrong-key\|QA-06]] |
| RC-02 | `HttpPayPalClient.java:57-64, 74`                     | K7        | ⚪ Góp ý    | Trả lời `PENDING`, `401`, `409` bị circuit breaker tính là PayPal hỏng. Rationale R13a chỉ tính timeout, mất kết nối, `5xx`, `429`. Vài khoản đang chờ có thể làm các khoản mới bị chậm thêm khoảng 30 giây          | Không tính ba trường hợp này là lỗi của breaker, vẫn hỏi lại như cũ                                                                                                                                                                        | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7#discussion_r5067322175) | ✅ Đạt (kiểm lại 28/12 ở `d0fb779`). [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-07-rc-02-circuit-breaker\|QA-07]] |
| RC-03 | `HttpPayPalClient.java:57`                            | K7        | ⚪ Góp ý    | Tiền đã được hoàn từ trước (ví dụ có người hoàn tay trên PayPal) thì PayPal trả `CAPTURE_FULLY_REFUNDED`, code ghi là thất bại và báo CP. Bấm hoàn lại bao nhiêu lần cũng thất bại                                   | Coi mã này là đã hoàn xong, hoặc ghi vào nợ kỹ thuật của I05                                                                                                                                                                               | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7#discussion_r5067322178) | ✅ Đạt (kiểm lại 28/12 ở `d0fb779`). [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-08-rc-03-already-refunded\|QA-08]] |
| RC-04 | `HttpPayPalClient.java:35`, `EscrowService.java:62`   | K3, K9    | ⚪ Góp ý    | Trong lúc chờ PayPal, code vẫn giữ một kết nối database, lâu nhất khoảng 24 giây. Trước đây không sao vì PayPal là giả lập. Tối đa 2 trong 5 kết nối của mỗi shard. R13a và C4 04 ghi timeout 5 giây, C4 01 ghi 10 giây | Hạ timeout đọc xuống 5 giây, và thống nhất lại các tài liệu                                                                                                                                                                                | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7#discussion_r5067322182) | ✅ Đạt (kiểm lại 28/12 ở `d0fb779`); C4 01 đã sửa thành 5 giây. [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-09-rc-04-timeout\|QA-09]] |
| RC-05 | `PayPalConfig.java:23-26`, `SimulatedPayPalClient.java` | K1, K3 | 🔴 Chặn | Server thiếu key thì Booking dùng bản giả lập: đơn escrow bị hủy được ghi là đã hoàn tiền và báo `SUCCEEDED` cho Customer Portal, nhưng khách không nhận được tiền. Khoản hoàn đã bị đóng, nên thêm key sau này cũng không trả lại. Trái SRS PP-MONEY-M03 và U01 (báo đúng kết quả thật) | Bỏ bản giả lập khỏi code chạy trên server, chỉ giữ trong `src/test`. Thiếu key thì ghi log lỗi và để khoản hoàn ở trạng thái đang chờ; có key thì hoàn tiếp. Booking mẫu loại `ESCROW` đổi sang `SIMULATED` để không cần PayPal | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/7#discussion_r5067294782) | ✅ Đạt (kiểm lại 28/12 ở `d0fb779`). [[sandbox/handoffs/handoffs-milestone-2/ho-m2-29-inf-td-01-paypal-sandbox/01-pr-review-qna/qa-05-rc-05-missing-key\|QA-05]] |
| RC-06 | `BookingSeeder.java:95` | K3 | 🟡 Nên sửa | Booking mẫu 2, 5, 8, 11, 14 đã nạp trên server từ trước vẫn ở dạng `ESCROW` với mã thanh toán giả `SEED-...`; bản sửa RC-05 chỉ đổi dữ liệu cho lần nạp mới. Có key rồi mà hủy một booking này thì PayPal từ chối và màn hình báo "Hoàn tiền thất bại" | Dọn dữ liệu mẫu cũ trên server trước khi demo, hoặc tránh dùng 5 booking này. Không ảnh hưởng tiền của khách, không cần chặn merge | - | Chưa đăng. Đã sửa ở [Booking#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/10): migration V7 đổi các booking mẫu này sang `SIMULATED` |

## Kiểm lại các chỗ sửa (28/12, commit `d0fb779`)

| Mã | Code giờ làm gì | Test báo đỏ khi bỏ chỗ sửa | PayPal Sandbox thật |
|---|---|---|---|
| RC-01 | Key sai thì log ERROR nói rõ tên hai biến, khoản hoàn vẫn chờ | ✅ Có | ✅ Key sai: không chuyển tiền, có log |
| RC-02 | `PENDING`, 401, 409 không làm cầu dao ngắt | ✅ Có | Sandbox không trả các mã này nên chưa thử |
| RC-03 | `CAPTURE_FULLY_REFUNDED` được coi là đã hoàn | ✅ Có | ✅ Hoàn lần hai bằng khóa mới: báo đã hoàn |
| RC-04 | Đọc tối đa 5 giây mỗi lần gọi | ❌ Không có test | Không thử |
| RC-05 | Thiếu key thì không gửi gì, khoản hoàn giữ `REQUESTED`; có key thì tự hoàn | ✅ Có | ✅ Thiếu key: tiền vẫn nằm nguyên |

Hai điểm nhỏ, không chặn merge: RC-04 chỉ là một con số trong code và chưa có test giữ nó; booking mẫu cũ trên server (RC-06) chỉ được sửa khi merge Booking#10.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-29-inf-td-01-paypal-sandbox/02-pr-review/05-spec-check|Đối chiếu spec]]
- [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale R13a]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
