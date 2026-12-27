---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, code-review, pps]
domain: I06
status: Draft
created: 2026-12-26
updated: 2026-12-27
---
# 📝 PLAN-M2-16 - I06 Comment pps-event-notification-service#5

> [!abstract] TL;DR
> 2 góp ý. Cả 2 đã đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-event-notification-service#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5), commit `1faefda`, đối chiếu lại 2026-12-27 ở `afbeeeb` và `9fa7aa4` (chia nhóm `domain`) |
| Task | S5-51, 52 |
| Đã đọc | Toàn bộ code chính, migration, cấu hình. Test chỉ đọc tên |
| Điểm ổn | Đúng SM-13: mốc 60 ngày, tối đa 3 lần hỏi Search, đổi ngày thì tính lại lịch, mỗi favorite một gợi ý. Trả lời cho lịch cũ bị bỏ. Phần gợi ý đang tắt trên server là đúng kế hoạch (M2-09.3) |
| Chưa kiểm | Không tự chạy test; dựa vào CI xanh. Chưa chạy trên server |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Dinh Hai | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `OutboxRelay.java:44-57` | K7 | ⚪ Góp ý | Relay dừng ở tin lỗi đầu tiên, bất kể topic nào. Khi bật gợi ý, `rs.event.notification` lỗi sẽ chặn luôn câu hỏi gửi Search. Hiện chưa ảnh hưởng | Tách theo topic trước khi bật M2-09.3, dùng cùng cách sửa với RC-01 của Booking#5 | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5#discussion_r5060638484) | **Đã sửa** ([`afbeeeb`](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/commit/afbeeeb)), tên trên PR là I06-RC05 | Anh sửa rồi: topic nào lỗi thì chỉ topic đó dừng. Có test.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5#discussion_r5064961659), 2026-12-27) | ✅ Đạt. Relay gửi riêng theo từng topic, vẫn ghi đúng lúc câu hỏi gửi sang Search, đã có test. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5#discussion_r5065333295), 2026-12-27) |
| ✅ RC-02 | Thư mục `service/` | K2 | ⚪ Góp ý | Nhận xét về module architecture: 10 file trong `service`, chỉ 2 file là Service. Các file gọi nhau đúng tầng | Tách `worker`, `helper` ngang hàng với `service` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5#issuecomment-8093676911) | **Đã sửa** ([`afbeeeb`](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/commit/afbeeeb)), tên trên PR là I06-RC04 | Anh chia `service`, `worker`, `helper` như em đề xuất.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5#issuecomment-8114226230), 2026-12-27) | ✅ Đạt. Folder đã chia giống các service khác. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/5#issuecomment-8116064255), 2026-12-27) |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Nợ kỹ thuật I06]]
