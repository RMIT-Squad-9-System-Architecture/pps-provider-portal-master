---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, code-review, pps]
domain: I06
status: Draft
created: 2026-12-26
updated: 2026-12-27
---
# 📝 PLAN-M2-16 - I06 Comment pps-rating-service#6

> [!abstract] TL;DR
> 1 comment nên sửa, 2 góp ý. Cả 3 đã đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-rating-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6), commit `4506ef9`, đối chiếu lại 2026-12-27 ở `1bb3712` và `eb5e0e9` (chia nhóm `domain`) |
| Task | S5-47 đến 50, 53 |
| Đã đọc | Toàn bộ code chính, migration, seed, cấu hình. Test chỉ đọc tên và các đoạn liên quan |
| Điểm ổn | Đúng contract: chờ 10 giây, gửi lại sau 2, 4, 8 giây, giữ `correlationId`, đổi `messageId`. Lịch gửi nằm trong database nên khởi động lại không mất. Trả lời trùng, muộn, sai ID bị bỏ. Điểm và phần trăm lấy nguyên của CP |
| Chưa kiểm | Không tự chạy test; dựa vào CI xanh. Chưa chạy trên server |

## Comment

| Mã    | File:dòng                                                              | Khía cạnh | Mức        | Vấn đề                                                                                                                                                                                                        | Đề xuất sửa                                                                                                                                | Link PR                                                                                                          | Trạng thái                                  | Reply của Tran Dinh Hai | Approve |
| ----- | ---------------------------------------------------------------------- | --------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------- | ----------------------- | ------- |
| ✅ RC-01 | `RatingService.java:65-71` | K1 | 🟡 Nên sửa | Khi yêu cầu đã `FAILED` mà có bản lưu cũ, API trả `200` giống hệt lúc CP vừa trả lời. Web không biết để báo lỗi. SM-12 T4 yêu cầu màn báo lỗi và có nút yêu cầu lại; PQ-1603 chỉ chốt cách hiện trong lúc chờ | Thêm dấu hiệu trong câu trả lời cho biết lần hỏi vừa rồi thất bại, vẫn kèm bản lưu. Làm cùng RC-01 của Client#9, cập nhật note API của I06 | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#discussion_r5060432666) | **Đã sửa** ([`1bb3712`](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/commit/1bb3712)), tên trên PR là I06-RC01 | Anh thêm `stale` vào `GET /ratings/me`: `true` khi lượt hỏi mới nhất kết thúc ở `FAILED`. Có test, và đã ghi vào note API của I06.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#discussion_r5064957824), 2026-12-27) | ✅ Đạt. API đã trả thêm `stale` khi lượt hỏi CP gần nhất thất bại, đã có test cả lúc CP trả lời lại. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#discussion_r5065333400), [Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#discussion_r5065333529), 2026-12-27) |
| ✅ RC-02 | `V1__rating.sql`, bảng `rating_request` | K9 | ⚪ Góp ý | Yêu cầu thống kê và bình luận đã xong không được dọn, mỗi lần mở màn thêm ít nhất hai dòng. Chưa có trong danh sách nợ của I06 | Dọn các yêu cầu cũ không còn bản lưu nào trỏ tới, hoặc ghi vào nợ kỹ thuật | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#discussion_r5060575416) | **Đã sửa** ([`1bb3712`](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/commit/1bb3712)), tên trên PR là I06-RC03 | Anh dọn cả `STATISTICS`, `REVIEWS` sau 7 ngày, giữ các dòng mà bản lưu còn trỏ tới. Có thêm index để xóa nhanh.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#discussion_r5064959820), 2026-12-27) | ✅ Đạt. Yêu cầu đã xong quá 7 ngày được dọn, vẫn giữ yêu cầu mà kết quả đang lưu cần tới, đã có test. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#discussion_r5065333770), 2026-12-27) |
| ✅ RC-03 | Thư mục `service/`, `MessageQuarantine.java`, `SummaryService.java:49` | K2 | ⚪ Góp ý | Nhận xét về module architecture: 13 file trong `service`, chỉ 4 file là Service. `MessageQuarantine` tự viết SQL, `SummaryService` tự đặt lịch chạy | Tách `worker`, `helper`, `dto` ngang hàng với `service`; chuyển SQL sang `repository`; thêm `RatingScheduler` | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#issuecomment-8093370580) | **Đã sửa** ([`1bb3712`](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/commit/1bb3712)), tên trên PR là I06-RC02 | Anh chia folder như em đề xuất, thêm `RatingScheduler` và bỏ lịch cũ. `@Transactional` giữ ở Service.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#issuecomment-8114217345), 2026-12-27) | ✅ Đạt. Folder đã chia giống các service khác, hẹn giờ đã chuyển sang `RatingScheduler`. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6#issuecomment-8116066421), 2026-12-27) |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/08-technical-debt|Nợ kỹ thuật I06]]
