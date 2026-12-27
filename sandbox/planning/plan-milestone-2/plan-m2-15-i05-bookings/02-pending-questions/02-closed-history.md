---
id: PLAN-M2-15
tags: [planning, milestone-2, domain, pps]
domain: I05
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# ✅ PLAN-M2-15 - I05 Lịch sử đã chốt

> [!abstract] TL;DR
> 4 câu đã chốt theo spec M1 và contract.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-15-i05-bookings/02-pending-questions/00-index|02-pending-questions]]

## Đã chốt

Luong Chi Bach giao Tran Dinh Hai tự chốt ngày 2026-12-22 (chat), với điều kiện theo contract và **không đổi spec đã chốt ở Milestone 1**.

| Mã | Câu hỏi | Chốt | Ngày | Người chốt | Code |
|---|---|---|---|---|---|
| PQ-1501 | Tin sai của CP lưu ở đâu? | Lưu trong database của PP, không dùng topic `rs.*.dlt` | 2026-12-22 | Tran Dinh Hai | Đã sửa |
| PQ-1502 | Khách tự hủy từ CP (PP-API-08) làm ở sprint nào? | Làm cùng S5-45 | 2026-12-22 | Tran Dinh Hai | Đã làm |
| PQ-1503 | UI hiện gì khi tiền đang chờ hoàn? | Thêm nhãn "Đang hoàn tiền" | 2026-12-22 | Tran Dinh Hai | Đã sửa UI |
| PQ-1504 | Bấm duyệt lần hai trên booking đã duyệt trả gì? | Trả `200` với trạng thái hiện tại; `409` chỉ khi lệch version và chưa đạt đích | 2026-12-22 | Tran Dinh Hai | Đã sửa |

Quyết định chung đã áp dụng: PQ-905, tài khoản provider tự duyệt booking trong Sprint 5.

## Chi tiết từng câu

### PQ-1501 Tin sai của CP lưu ở đâu

Task S5-44 ghi "bad schema goes to the DLT". D06 §5.4 lại nói topic `rs.*` chưa có DLT được cấp quyền thì lưu trong database của PP. Tin đặt phòng có tên, email, điện thoại khách.

| Cách | Được | Mất |
|---|---|---|
| A. Topic `.dlt` (đề xuất lúc đầu) | Đúng yêu cầu của task; xem bằng công cụ Kafka; tự xóa sau 7 ngày | Broker dùng chung với CP và chưa bật ACL (TD-06), nên user Kafka khác đọc được |
| B. Bảng trong `booking_vn`, `booking_th` | Dữ liệu khách không ra ngoài database | Thêm bảng, thêm việc dọn; chưa biết nước nào thì phải chọn đại một database |

**Chốt: B.** D06 §5.4: `rs.*` chưa có DLT được cấp quyền thì lưu quarantine trong database của service, nội dung đã lọc hoặc mã hóa, TTL 7 ngày. PP chọn lọc: chỉ giữ vị trí trong Kafka, mã liên hệ, loại lỗi, kích thước và tên trường, không giữ dữ liệu khách. Contract chỉ cấp đúng một DLT là `rs.event.favorite.dlt`. DoD của S5-44 ghi "DLT" được hiểu là quarantine này. Topic nội bộ `pp.*.dlt` giữ nguyên.

### PQ-1502 Khách tự hủy từ CP

Contract có `rs.booking.cancel.request` (PP-API-08), nhưng không task Sprint 5 nào nhắc tới. CP làm nút hủy thì gửi tin sẽ không có ai trả lời, sau 4 lần gửi báo lỗi cho khách.

| Cách | Được | Mất |
|---|---|---|
| A. Làm cùng S5-45 | Hủy và hoàn tiền là một việc; phần nhả phòng, báo kết quả đã có | Thêm việc cho I05 |
| B. Để Sprint 6 | Kịp hạn 23/12 | Phải báo CP chưa bật nút hủy |

**Chốt: A.** Không đổi spec: D10 §4 và PP-API-08 đã có sẵn luật (hủy trước ngày check-in, `CHECK_IN_REACHED` từ ngày check-in, gửi lại thì trả booking đã lưu). Chỉ chọn thời điểm làm.

### PQ-1503 Nhãn khi đang chờ hoàn tiền

Hủy booking escrow thì API trả `REFUND_PENDING`. UI chưa có nhãn nên hiện dấu gạch ngang ở ô "Trạng thái tiền".

| Cách | Được | Mất |
|---|---|---|
| A. Thêm nhãn "Đang hoàn tiền" | Lễ tân biết tiền đang xử lý | Thêm câu dịch 3 thứ tiếng |
| B. Hiện "Đã hoàn tiền" luôn | Không sửa UI | Sai sự thật khi PayPal lỗi |

**Chốt: A.** `REFUND_PENDING` là trạng thái có trong D04 và SM-09, UI phải hiện đúng.

### PQ-1504 Duyệt lần hai

DoD của S5-42: "Two tabs approving: the second gets 409". D10 §3: duyệt lại booking đã duyệt thì trả trạng thái hiện tại.

| Cách | Được | Mất |
|---|---|---|
| A. `409` (đề xuất lúc đầu) | Đúng DoD; UI đã biết đọc lại booking khi gặp `409` | Khác D10 |
| B. Trả `200` như D10 | Bấm lại không thấy lỗi | Khác DoD; người thứ hai không biết đã có người duyệt trước |

**Chốt: B.** PQ-60 đã chốt ở M1 (D10 §3 bước 3, D12 §5). DoD của S5-42 ("the second gets 409") hiểu theo luật này: tab thứ hai nhận `409` khi hai người chọn hai việc khác nhau, ví dụ một duyệt, một hủy.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-pending-questions/02-closed-history|PLAN-M2-08 Closed History]]
