---
id: PLAN-M2-25
tags: [planning, milestone-2, sprint-6, testing, pps]
domain: I04
status: Draft
created: 2026-12-27
updated: 2026-12-31
---
# 🧰 PLAN-M2-25 - Setup và dữ liệu

> [!abstract] TL;DR
> Dùng `owner.vn` trên web thật. Tài khoản này chưa có chi nhánh nào ở Thái Lan, nên phải tạo một chi nhánh và một phòng thử trước. Thử xong thì dọn.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/03-test-design/00-index|Thiết kế test]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/03-test-design/02-test-cases|Các ca thử]]

## 1. Bắt đầu khi

- [x] I04-TD xong, web dùng API thật (31/12)
- [ ] [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/02-pending-questions/01-open-questions|PQ-2501]] đã chốt: có chờ INF-TD-11 không

## 2. Tài khoản và công cụ

| Cần | Dùng để |
|---|---|
| `owner.vn`, mật khẩu ở account pool | Thao tác chính trên `app-pp.roomscanner.me` |
| `owner.th` | Ca T04-10, xem provider khác có thấy gói không |
| Web CP, cửa sổ ẩn danh | Xem khách thấy gì |

> [!warning] Không dùng `smoke room` trên server
> Lệnh này chạy công cụ Kafka ngay trong container Kafka dùng chung với CP. Ngày 31/12 chạy nhiều công cụ như vậy đã làm Kafka khởi động lại. Ca T04-04 xem trực tiếp trên web CP, vì trang phòng của CP lấy dữ liệu từ Search qua đúng đường đó.

## 3. Dữ liệu có sẵn (đọc từ database 31/12)

| Dữ liệu | Hiện trạng |
|---|---|
| Phòng VN dùng để thử | `Single Bed Economy`, chi nhánh Da Nang Riverside, 26 USD, chưa có gói |
| Gói đang dùng, **không đụng tới** | `Premium Early Bird` 10%, `Premium Long Stay` 15% |
| Phòng ở Thái Lan của `owner.vn` | Chưa có |

## 4. Tạo trước khi thử

- [ ] Chi nhánh `TEST T04 Bangkok`, quốc gia Thái Lan, thành phố Bangkok
- [ ] Phòng `TEST T04 Room` trong chi nhánh đó, 100 USD, số lượng 1
- [ ] Mở web CP, tìm Bangkok, thấy phòng `TEST T04 Room` và chưa có nhãn giảm giá

## 5. Dọn sau khi thử

- [ ] Hủy mọi gói tên bắt đầu bằng `TEST T04`
- [ ] Lưu trữ phòng `TEST T04 Room`, rồi xóa chi nhánh `TEST T04 Bangkok` (chi nhánh còn phòng thì không xóa được)
- [ ] `Single Bed Economy` về "Không giảm giá"
- [ ] Web CP không còn phòng thử và không còn nhãn giảm giá thử

Gói đã hủy vẫn nằm trong mục "Hiện gói đã hủy", vì hệ thống không xóa gói (TD-I04-04).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index|Setup chung của mọi màn]] §2
- [[sandbox/planning/plan-milestone-2/plan-m2-30-inf-td-02-kafka-acl/00-index|PLAN-M2-30 Quyền Kafka]]
