---
id: PLAN-M2-42
tags: [planning, milestone-2, sprint-6, technical-debt, pps]
domain: I03
status: Draft
created: 2026-12-30
updated: 2026-12-30
---
# 🚢 I03-TD - Deploy

> [!abstract] TL;DR
> Booking phải lên trước Catalogue. Ngày giờ và thứ tự cả đợt nằm ở PLAN-M2-30.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/00-index|Rollout]] · [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/03-rollout/02-deploy|Rollout chung của cả đợt]]

## 1. Thay đổi database

Không có. Đợt này không thêm bảng hay cột (PQ-4202).

## 2. Lưu trữ phòng trong lúc deploy

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-6-deploy-order.excalidraw.png]]

*Booking phải lên trước để có người trả lời Catalogue. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-6-deploy-order.excalidraw|mở bản Excalidraw]]*

Từ lúc Catalogue lên tới lúc client lên, web cũ báo "đã lưu trữ" dù Booking chưa trả lời. Merge client ngay trong buổi đó và chưa lưu trữ phòng thật nào trong khoảng này.

Năm điểm sửa của cách D ([[sandbox/handoffs/handoffs-milestone-2/ho-m2-42-i03-td-properties-debt/01-decision-qna/qa-05-review-way-d|QA-05]]) đi cùng các bản sau:

| Điểm | Nằm ở bản | Biết là đúng nhờ |
|---|---|---|
| 1. Gửi được tin `ARCHIVED` | Catalogue | Bước 2 ở Kiểm trên main: phòng thử lưu trữ được |
| 2. Giữ dấu chờ khi sửa gói giảm giá | Catalogue | Test trong CI |
| 3. Thứ tự đọc | Booking, Catalogue | Test trong CI |
| 4. Bấm lại để hỏi lại | Booking, Catalogue, client | Test trong CI |
| 5. Báo "đang lưu trữ" | Catalogue, client | Bước 2 ở Kiểm trên main |

## 3. Công tắc

| Công tắc | Lúc mới deploy | Khi nào đổi |
|---|---|---|
| Xóa thật ở job dọn R2 | Tắt, chỉ ghi log danh sách | Sau khi Luong Chi Bach xem danh sách |

## 4. Checklist

- [x] PQ-4201, PQ-4202 đã chốt 30/12
- [ ] D19, D20 và SM-05 đã viết rõ
- [ ] PR Catalogue, Search, client có CI xanh và được duyệt
- [ ] Booking bản mới đã chạy ổn ở **cả hai máy** ([[sandbox/planning/plan-milestone-2/plan-m2-44-i05-td-bookings-debt/03-rollout/01-deploy|I05-TD Deploy]])
- [ ] Merge Catalogue, chờ deploy xong ở Máy 1
- [ ] Lưu trữ một phòng thử: vào được bảng lưu trữ thì mới merge tiếp
- [ ] Merge Search, chờ deploy xong ở Máy 1 rồi Máy 2
- [ ] Merge client sau cùng
- [ ] Kiểm theo [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main|Kiểm trên main]]
