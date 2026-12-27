---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, domain, pps]
aliases: [I03 Sprint 6, Sprint 6 Properties & Search]
domain: I03
status: Draft
created: 2026-12-27
updated: 2026-12-27
---
# 🏨 I03 Properties & Search - Sprint 6

> [!abstract] TL;DR
> Code đã lên `main`. Sprint 6 thêm tìm ANY, cache cho Search và trả 6 nợ.
> **19.5 h · PIC đề xuất Tran Dinh Hai · Deadline 30/12 23:59**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/02-dashboard-notifications|I02]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/04-discounts|I04]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## 1. Từ Sprint 5

| Trạng thái (27/12) | Task |
|---|---|
| ✅ Đã lên `main` | S5-28, S5-29, S5-30, S5-31, S5-32, S5-33, S5-34, S5-35, S5-36, S5-37, S5-38 |

## 2. Việc Sprint 6

| ID | Việc | US | Mức | PIC đề xuất | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S6-04 | Search `matchMode=ANY` đọc Elasticsearch, dự phòng PostgreSQL 🎁 (trả TD-I03-07) | M2-06.4 [#194](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/194) | 🟡 | Tran Dinh Hai | 30/12 23:59 | 4 h |
| S6-06 | Cache Redis theo thành phố cho Search (trả TD-I03-09; phần chọn shard đã có trong Search #5) | M2-06.6 [#196](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/196) | 🟡 | Tran Dinh Hai | 30/12 23:59 | 4 h |

| ID | Cần trước | Xong khi |
|---|---|---|
| S6-04 | Search #5 lên `main` | `Single Bed Free WiFi Homestay` ra đúng phòng; tắt Elasticsearch vẫn có kết quả |
| S6-06 | Search #5 lên `main` | Gọi lần hai lấy từ cache; phòng đổi thì cache mới; Redis tắt vẫn trả lời |

## 3. Khối nợ I03-TD

🟡 · PIC đề xuất Tran Dinh Hai · hạn 29/12 23:59 · 11.5 h · nguồn: [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/08-technical-debt|Technical Debt]]

**Trả ở Sprint 6**

| Mã | Nợ | Cách trả, xong khi |
|---|---|---|
| TD-I03-02 | Chưa dọn dòng thừa ở bảng tra | Job dọn theo D05 §5.4 |
| TD-I03-03 | Lưu trữ phòng dựa trên số booking trễ vài giây | Booking chặn giữ phòng trước rồi mới lưu trữ (PQ-52); **làm cùng TD-I05-10** |
| TD-I03-05 | Tin lỗi vào `.dlt` ở dạng thô | Theo schema `DeadLetter` |
| TD-I03-06 | DevOps registry thiếu biến mới | deploy #26 đã merge: ghi ngay |
| TD-I03-10 | Chưa đổi được thứ tự ảnh, chưa dọn ảnh thừa | API đổi thứ tự ảnh (D19) và job dọn R2 |
| TD-I03-12 | Số lần thử lại Kafka nằm trong bộ nhớ | Lưu bền theo D06 §5.3; **làm mẫu ở đây, I05 và I06 chép lại** |
| TD-I03-11 | Chưa xóa được chi nhánh: tạo nhầm thì chỉ sửa, không bỏ đi được | Thêm API và nút xóa trên web. Chỉ xóa được khi không còn phòng đang hoạt động; đánh dấu đã xóa, không xóa dòng (D20 §2, SM-05 T3) |

**Trả bằng task riêng:** TD-I03-07 `matchMode=ANY` chưa chạy (S6-04) · TD-I03-09 search chưa có cache (S6-06)

**Đã trả:** TD-I03-01 token giả ở local (Xong 26/12, trong Catalogue #4) · TD-I03-04 `transactional.id` cho relay (Xong 27/12) · TD-I03-08 `pg_trgm` trong script Máy 6 (Xong 27/12, trong deploy #26) · TD-I03-13 relay đọc lại trạng thái chính chủ (Xong 27/12) · TD-I03-14 dạng lỗi trả về giống I01 (Xong 27/12)

## 4. Phụ thuộc

- ✅ **Đã có trên `main`:** deploy #26, Catalogue #4, Search #5
- ➡ **Cho I05, I06:** cách lưu số lần thử lại (TD-I03-12)
- ⬌ **I05:** TD-I03-03 làm cùng TD-I05-10
- ➡ **Cho I07:** event chi nhánh, phòng (S5-28, S5-29)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties|I03 ở Sprint 5]] (chi tiết task S5)
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/05-definition-of-done|DoD]]
