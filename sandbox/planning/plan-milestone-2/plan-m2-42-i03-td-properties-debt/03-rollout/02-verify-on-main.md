---
id: PLAN-M2-42
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I03
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🔎 I03-TD - Kiểm trên main

> [!abstract] TL;DR
> Chín bước, mỗi nợ có một bằng chứng riêng (DoD N1).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/00-index|Rollout]]

| # | Nợ | Làm | Phải thấy |
|---|---|---|---|
| 1 | TD-I03-11 | Tạo chi nhánh thử, thêm một phòng, bấm xóa chi nhánh | Web báo còn phòng nên không xóa được |
| 2 | TD-I03-03 | Lưu trữ phòng thử đó | Web hiện "đang lưu trữ" rồi chuyển sang đã lưu trữ |
| 3 | TD-I03-11 | Xóa lại chi nhánh | Chi nhánh biến mất; phòng đã lưu trữ vẫn mở xem được |
| 4 | TD-I03-03 | Lưu trữ một phòng đang có booking chờ duyệt | Bị từ chối, phòng vẫn hiện trong kết quả tìm |
| 5 | TD-I03-10 | Kéo ảnh thứ hai lên đầu | Ảnh bìa đổi trên web và trong kết quả Search |
| 6 | TD-I03-10, TD-I03-02 | Xem log hai job dọn | Job ảnh chỉ liệt kê, chưa xóa; job bảng tra không báo lỗi |
| 7 | TD-I03-05 | Lấy kết quả test trong CI của Catalogue và Search | Test mẫu `DeadLetter` xanh. Không gửi tin hỏng vào topic thật |
| 8 | TD-I03-03 | Lấy kết quả test trong CI của Catalogue và Booking cho điểm 1 đến 5 | Các test ở Design mục 7 đều xanh. Điểm 2, 3, 4 chỉ kiểm bằng test, vì trên `main` không canh đúng lúc được |
| 9 | TD-I03-03 | Tìm trong log Catalogue cảnh báo phòng đã lưu trữ mà còn booking | Không có dòng nào |

Hình giải thích từng điểm: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05]].

## Bằng chứng

Chưa chạy. Ghi ảnh, log và giờ kiểm ở đây, rồi đổi trạng thái trong sổ nợ I03 cùng ngày.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Sổ nợ I03]]
