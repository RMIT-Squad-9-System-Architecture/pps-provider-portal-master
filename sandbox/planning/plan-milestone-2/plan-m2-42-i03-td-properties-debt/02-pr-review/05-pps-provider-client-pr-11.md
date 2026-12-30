---
id: PLAN-M2-42
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-30
updated: 2026-12-30
---
# 📝 I03-TD - Comment pps-provider-client#11

> [!abstract] TL;DR
> 1 comment ⚪, chưa sửa, không chặn merge. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/04-pps-search-service-pr-10|pps-search-service-pr-10]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/02-pr-review/06-pps-deploy-pr-33|pps-deploy-pr-33]]

| Mục | Nội dung |
|---|---|
| PR | [pps-provider-client#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/11), commit `731400e` |
| Domain | I03 Properties |
| Trọng tâm | K1 chờ tối đa 30 giây, K5 mã lỗi mới, K8 test màn hình |
| Điểm ổn | Web không bao giờ báo "đã lưu trữ" khi chưa có câu trả lời. Mất mạng một lần thì web vẫn hỏi tiếp. Đủ câu chữ cho mã lỗi mới |
| Chưa kiểm | Chưa mở trình duyệt với backend thật |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái |
|---|---|---|---|---|---|---|---|
| I03-RC-10 | `useRoomDetail.ts`, hàm `archive` | K7 | ⚪ | Nếu provider chuyển thẳng từ phòng này sang phòng khác khi đang chờ, câu trả lời của phòng cũ có thể hiện ở phòng mới. Trong code hiện nay chỉ thấy lối vào phòng từ màn danh sách, nên lỗi này chưa xảy ra | So `roomId` trước khi hiện kết quả, khi nào web có lối đi thẳng giữa hai phòng | Chưa đăng | Để lại, không chặn merge |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design|Design của PLAN-M2-42]]
