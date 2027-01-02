---
id: HO-M2-12
tags: [handoffs, milestone-2, qna, pps]
aliases: [QA-01 Số trên chuông]
domain: I02
status: In Progress
created: 2026-12-31
updated: 2026-12-31
---
# 💬 QA-01 - PQ-1201: số trên chuông đếm gì?

> [!abstract] TL;DR
> Số trên chấm đỏ cho provider biết **có mấy loại việc cần xem**, không phải tổng số việc. Số này luôn bằng số dòng trong bảng thông báo, nhiều nhất là 3. **Đã chốt:** giữ như code hiện nay, không phải sửa code.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/00-index|Decision QnA]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/01-qna-log|QnA Log]]

**Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude · **Trạng thái:** PQ-1201 **đã chốt** (Luong Chi Bach 31/12). Kết luận dựa trên đọc code trên `main`, chưa thử trên web.

> [!tip] Đọc phần nào
> Mục 1 đến 5 giải thích bằng hình, không cần biết code. Mục 6 đi từng bước trong code.

## 1. Chuông của anh Nam

Anh Nam là chủ một khách sạn (nhân vật ví dụ). Sáng nay anh mở web Provider Portal. Khách sạn của anh có 2 booking chờ duyệt, gói PMS còn 12 ngày, và 3 đánh giá mới trong tuần.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-1-bell-mock.excalidraw.png]]

*Chuông và bảng thông báo mà anh Nam thấy. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-1-bell-mock.excalidraw|mở bản Excalidraw]]*

Bảng gom việc theo **loại**. Hai booking nằm chung một dòng, ba đánh giá nằm chung một dòng.

## 2. PQ-1201 hỏi gì?

> [!question] PQ-1201 chỉ hỏi một câu
> Chấm đỏ hiện số **loại** việc, hay hiện **tổng** số việc?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-2-two-ways.excalidraw.png]]

*Cùng dữ liệu, hai cách đếm cho hai con số. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-2-two-ways.excalidraw|mở bản Excalidraw]]*

## 3. Khi anh Nam duyệt booking thì số đổi thế nào?

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-3-approve-steps.excalidraw.png]]

*Dòng trong bảng đổi sau mỗi lần duyệt; chấm đỏ chỉ đổi khi hết booking chờ. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-3-approve-steps.excalidraw|mở bản Excalidraw]]*

> [!important] Chấm đỏ đứng yên không có nghĩa là lỗi
> Anh Nam duyệt cái thứ nhất thì chấm vẫn là 3, vì anh vẫn còn booking chờ duyệt. Muốn biết còn bao nhiêu booking, anh Nam mở chuông và đọc số trong dòng.

## 4. Vì sao giữ cách đếm theo loại?

| | Đếm số loại việc (đã chốt) | Đếm tổng số việc |
|---|---|---|
| Chấm đỏ cho provider biết | Provider cần xem mấy mục | Provider có tất cả bao nhiêu việc |
| So với bảng thông báo | Khớp với số dòng | Provider phải tự cộng các dòng mới ra |
| Đánh giá mới | Chỉ góp 1, dù có nhiều đánh giá | Mỗi đánh giá góp 1 trong suốt 7 ngày. Provider đọc rồi số vẫn không giảm |
| Duyệt một trong nhiều booking | Chấm đỏ đứng yên, số trong dòng giảm | Chấm đỏ giảm ngay |
| Phải sửa code | Không | Có |

**Lý do nặng nhất là dòng đánh giá.** Chuông không lưu "đã đọc" ([[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/05-pending-questions/02-closed-history|PQ-1905]]), nên provider không có cách nào xóa dòng đánh giá trước 7 ngày. Nếu đếm tổng, một khách sạn có 15 đánh giá trong tuần sẽ thấy số 15 trở lên suốt tuần, và số booking chờ duyệt bị lẫn vào trong đó.

**Cái giá phải trả:** provider duyệt bớt booking mà không thấy chấm đỏ giảm ngay.

> [!note] Đề xuất ban đầu khác với quyết định
> Trong sổ câu hỏi, Claude từng đề xuất đếm tổng để khớp câu chữ của issue #316. Luong Chi Bach chốt đếm theo loại. Vì vậy phần phải sửa là câu chữ của bước kiểm, không phải code.

## 5. Quyết định này đổi gì?

| Chỗ | Trước | Sau |
|---|---|---|
| Code của chuông | Đếm theo loại | Giữ nguyên |
| Bước 3 của [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t02-dashboard-notifications\|T02]] | Duyệt một booking thì dòng mất, chấm giảm 1 | Tách hai trường hợp: còn booking chờ, và duyệt cái cuối cùng |
| Điều kiện xong ở [[sandbox/planning/plan-milestone-2/plan-m2-12-i02-dashboard-notifications/01-scope-and-trace\|PLAN-M2-12]] | Chờ PQ-1201 | Ghi theo quyết định |
| Issue [#316](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/316) | "Approving a booking removes its line from the bell and lowers the count" | Chưa sửa. Câu này chỉ đúng khi duyệt booking chờ **cuối cùng** |

## 6. Đi sâu vào luồng code

> [!note] Cách đọc
> Code trên `main` của `pps-provider-client`, commit `b33ec66` ngày 31/12, có rút gọn.

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-5-code-flow.excalidraw.png]]

*Ba câu hỏi độc lập, cộng lại thành danh sách dòng. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-5-code-flow.excalidraw|mở bản Excalidraw]]*

### Bước 1: lấy dữ liệu từ ba nơi

| Hook | Hỏi service nào | Khi nào có dòng | Hỏi lại lúc nào |
|---|---|---|---|
| [`usePendingBookings`](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/blob/b33ec66/src/components/booking/hook/usePendingBookings.ts) | Booking | Có ít nhất 1 booking chờ duyệt | Mỗi 30 giây khi tab đang mở |
| [`usePmsAlert`](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/blob/b33ec66/src/components/pms/hook/usePmsAlert.ts) | PMS Integration | Gói không hoạt động, hoặc còn 30 ngày trở xuống | Chỉ khi tải lại trang |
| [`useRecentRatings`](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/blob/b33ec66/src/components/rating/hook/useRecentRatings.ts) | Rating | Có đánh giá trong 7 ngày, xét 20 bình luận mới nhất | Chỉ khi tải lại trang |

### Bước 2: mỗi loại thêm nhiều nhất một dòng

[`NotificationBell.tsx`, dòng 30-34](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/blob/b33ec66/src/layout/NotificationBell.tsx#L30-L34)

```tsx
const items: BellItem[] = [];
if (pending) items.push({ id: 'bookings', text: t('notification.pendingBookings', { n: pending }) });
if (pms?.kind === 'expiring') items.push({ id: 'pms', text: t('notification.pmsExpiring', { n: pms.days }) });
if (recent) items.push({ id: 'ratings', text: t('notification.recentRatings', { n: recent }) });
```

Số lượng `n` chỉ nằm trong **câu chữ** của dòng. Có 2 hay 20 booking chờ thì vẫn là một lần `push`. Dòng PMS còn một nhánh nữa cho gói không hoạt động; hai nhánh không bao giờ chạy cùng lúc.

### Bước 3: chấm đỏ là số dòng

```tsx
{items.length > 0 && <span className="notif-bell__dot">{items.length}</span>}
```

Không có dòng nào thì chấm đỏ không hiện. Nhãn cho trình đọc màn hình dùng cùng con số: "Thông báo, 3 mục cần xem".

### Bước 4: vì sao phải chờ tới 30 giây

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-4-refresh.excalidraw.png]]

*Màn Bookings và chuông không báo cho nhau; chuông tự hỏi lại. Sửa hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-4-refresh.excalidraw|mở bản Excalidraw]]*

## 7. Khi kiểm cần nhớ

- Sau khi duyệt, chờ tối đa 30 giây rồi mới kết luận là sai.
- Muốn thấy chấm đỏ giảm, phải duyệt **hết** booking đang chờ.
- Dòng PMS chưa hiện được trên web thật, vì API gói PMS của I07 chưa vào `main`. Tới lúc đó chấm đỏ nhiều nhất là 2.
- Chưa có test tự động nào cho chuông. Nên thêm một test giữ quy tắc này khi làm I02.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-12-i02-dashboard-notifications/02-pending-questions/02-closed-history|PQ-1201]] · [[sandbox/planning/plan-milestone-2/plan-m2-12-i02-dashboard-notifications/01-scope-and-trace|Phạm vi và truy vết]]
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t02-dashboard-notifications|T02 Test Tổng quan & chuông]]
- [[design-rationales/frontend-design-rationales/04-provider-dashboard-rationale|Rationale FE 04]]
