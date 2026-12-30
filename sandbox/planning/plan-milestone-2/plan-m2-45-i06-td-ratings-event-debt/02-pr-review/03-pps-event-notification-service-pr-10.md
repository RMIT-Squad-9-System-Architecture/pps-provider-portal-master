---
id: PLAN-M2-45
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📝 I06-TD - Comment pps-event-notification-service#10

> [!abstract] TL;DR
> Cả 3 comment đã sửa. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/02-summary|Tóm tắt review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/02-pr-review/04-pps-deploy-pr-33|pps-deploy-pr-33]]

| Mục | Nội dung |
|---|---|
| PR | [pps-event-notification-service#10](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/10), commit `bb81aac` |
| Domain | I06 Event |
| Trọng tâm | K1 mẫu `DeadLetter`, K5 giữ nguyên `rs.event.favorite.dlt` của contract |
| Điểm ổn | Tin lỗi của CP giữ đúng mẫu contract. Tin lỗi nội bộ không chứa nội dung tin gốc. Database tắt thì service thử lại tới khi database chạy lại, đúng từ trước |
| Chưa kiểm | Chưa chạy trên server |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| I06-RC-01 | `EventFlowTests.java:233` | K8 | 🟡 | Chưa có test cho cả vòng: Search hỏng, chạy lại, Search vẫn hỏng, chạy lại lần nữa, rồi CP nhận gợi ý. Script và service nằm ở hai repo nên mỗi bên chỉ test phần của mình | Thêm test làm đúng thay đổi của script trên database: CP nhận đúng một gợi ý, câu trả lời cũ của Search bị bỏ qua | Chưa đăng | Đã sửa ở `331607a` |
| I06-RC-02 | `messaging/DeadLetters.java:58` | K7 | ⚪ | Log khi một tin vào `.dlt` thiếu `correlationId`, trong khi D06 §5.5 yêu cầu ghi. Người trực khó tìm lại đơn liên quan | Ghi thêm `correlationId`, không ghi nội dung tin | Chưa đăng | Đã sửa ở `331607a` |
| I06-RC-03 | `config/KafkaConsumerConfig.java:65` | K7 | ⚪ | Service thử lại **mãi** với `DataAccessException`, kể cả lỗi không tự hết, ví dụ câu SQL sai. Riêng dữ liệu trái ràng buộc của bảng thì Event đã bỏ ra ngay sau 1 lần. Một tin như vậy chặn mọi tin sau nó trong cùng partition. D06 §5.1 chỉ cho thử lại mãi với lỗi hạ tầng tạm thời. Hành vi này có từ trước PR | Tách hai loại lỗi bằng `Failures.willPass`: chỉ lỗi tạm thời thử lại mãi, lỗi khác thử 3 lần rồi bỏ ra. Lỗi không có mã được coi là tạm thời, vì khi kết nối đứt giữa giao dịch thì bước rollback làm mất mã gốc | Chưa đăng | Đã sửa ở `bb81aac`, Rating ở `aa16e99`, xem [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/02-pr-review-qna/qa-01-retry-forever\|QA-01]] |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-45-i06-td-ratings-event-debt/01-design|Design của PLAN-M2-45]]
