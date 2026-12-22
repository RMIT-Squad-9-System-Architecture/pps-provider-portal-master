---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# ✅ PLAN-M2-13 - I03 Lịch sử đã chốt

> [!abstract] TL;DR
> 7 câu đã chốt. Cách chung: theo contract và design, UI chỉ là mock nên sửa UI.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/02-pending-questions/00-index|02-pending-questions]]

## Đã chốt

| Mã | Câu hỏi | Chốt | Ngày | Nguồn |
|---|---|---|---|---|
| PQ-1301 | Form phòng có thêm ô loại giường không? | Có, bắt buộc chọn. API không còn mặc định `DOUBLE_BED` | 2026-12-22 | Luong Chi Bach, chat |
| PQ-1302 | Hội An xử lý thế nào? | Bỏ khỏi UI và seed, chỉ dùng 12 thành phố của PP-API-01. Chi nhánh mẫu đổi thành "Da Nang Beach" | 2026-12-22 | Luong Chi Bach, chat |
| PQ-1303 | Số phòng trống provider tự đặt có chặn CP không? | Bỏ ô nhập số trống. Số trống là `quantity` trừ số đã đặt. Muốn khóa phòng thì giảm `quantity`, không được thấp hơn số đã đặt | 2026-12-22 | Luong Chi Bach, chat |
| PQ-1305 | Route ở Gateway theo UI hay theo SDD? | Theo SDD 01 §2: `/rooms/**`, `/locations/**` | 2026-12-22 | Luong Chi Bach, chat |
| PQ-1306 | Form phòng ghi VND, THB trong khi contract với CP dùng USD | Giữ USD, chỉ sửa nhãn trên UI, không sửa backend | 2026-12-21 | Luong Chi Bach, chat |

## Đã chốt theo spec M1

Luong Chi Bach giao Tran Dinh Hai tự chốt ngày 2026-12-22 (chat), với điều kiện theo contract và **không đổi spec đã chốt ở Milestone 1**.

| Mã | Câu hỏi | Chốt | Ngày | Người chốt | Code |
|---|---|---|---|---|---|
| PQ-1304 | Địa chỉ chi nhánh có tách phường, quận không? | Tách ô theo ERD: phường, xã cho VN; quận và phường cho TH | 2026-12-22 | Tran Dinh Hai | Đã sửa |
| PQ-1307 | Mỗi ảnh phòng tối đa 5 MB hay 10 MB? | 5 MB | 2026-12-22 | Tran Dinh Hai | Đã đúng |

### PQ-1304 Địa chỉ một ô

ERD tách phường, quận thành cột riêng và bắt buộc có. Event và contract chỉ dùng một chuỗi `address`.

| Cách | Được | Mất |
|---|---|---|
| A. Giữ một ô, cho cột trống | Form gọn; CP không thiếu gì | Cột ERD chưa dùng tới |
| B. Tách ô nhập | Đúng ERD | Thêm 1 ô cho VN, 2 ô cho TH |

**Chốt: B.** D04 đã chốt `subdivision_name` là cột bắt buộc, `subdivision_level2_name` chỉ trống với VN. Cách A bỏ ràng buộc này nên là đổi ERD. `address` trong event và contract vẫn là một chuỗi, ghép từ các ô.

### PQ-1307 Dung lượng ảnh

**Chốt: 5 MB.** SDD 01 §2 và D19 §8 ghi 5 MB mỗi file, 6 MB mỗi request; Gateway cũng chặn ở mức này. Issue #277 ghi 10 MB là lệch spec M1.

## Vì sao chốt 5 câu đầu như vậy

- **PQ-1301:** D04 bắt buộc `room_type`, không có giá trị mặc định. Contract với CP lọc theo `roomTypes`; contract PMS part 3 cũng bắt buộc `roomType`.
- **PQ-1303:** contract và D05 §7 chỉ có một số là `quantity`. Thêm số thứ hai thì phải sửa event, D05 và câu định nghĩa trong contract.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/03-design/05-frontend|Frontend]]
