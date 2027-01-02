---
id: PLAN-M2-25
tags: [planning, milestone-2, sprint-6, testing, pps]
domain: I04
status: Draft
created: 2026-12-27
updated: 2027-01-02
---
# 🧪 PLAN-M2-25 - Các ca thử

> [!abstract] TL;DR
> 11 ca: 6 ca chính theo 6 bước của [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t04-discounts|T04 trong PLAN-M2-21]], và 5 ca thêm cho biên, hai tab và phân quyền. Chạy theo thứ tự, vì ca sau dùng gói của ca trước.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/03-test-design/00-index|Thiết kế test]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/03-test-design/01-setup-and-data|Setup và dữ liệu]]

## 1. Ca chính

| Mã | Bước | Thử gì | Làm | Phải thấy |
|---|---|---|---|---|
| **T04-01** | 1 | Tạo gói 10% | Bấm Thêm gói. Tên `TEST T04 A`, giảm `10`. Lưu, rồi tải lại trang | Báo "Đã lưu gói." Tải lại vẫn còn gói, ghi −10%, Đang bật, dùng cho 0 phòng |
| **T04-02** | 2 | Từ chối 0%, 12.5% và 100% | Thêm gói `TEST T04 X`, giảm `0`, Lưu. Đổi thành `12.5`, Lưu. Đổi thành `100`, Lưu | Cả ba lần hiện "Nhập số nguyên từ 1 đến 99." Không có gói mới |
| **T04-03** | 3 | Gán cho phòng VN và TH | Ở Chính sách theo phòng, chọn `TEST T04 A` cho `Single Bed Economy` và `TEST T04 Room` | Báo đã cập nhật cho từng phòng. Tải lại vẫn còn. Thẻ gói ghi đang dùng cho 2 phòng. Vài giây sau web CP hiện "Premium 10% off" ở cả hai phòng |
| **T04-04** | 4 | Đổi thành 20% | Sửa `TEST T04 A`, giảm `20`, Lưu. Chờ vài giây, tải lại trang phòng trên web CP | Thẻ gói ghi −20%. Web CP hiện "Premium 20% off" ở cả hai phòng, không phải gán lại |
| **T04-05** | 5 | Hủy gói | **Mở sẵn tab thứ hai** ở màn Giảm giá và để yên cho T04-06. Ở tab một, bấm Hủy gói, xác nhận | Hộp xác nhận ghi 2 phòng trở về giá thường. Hai phòng về "Không giảm giá". Vài giây sau web CP hết nhãn giảm giá |
| **T04-06** | 6 | Gán lại gói đã hủy | Ở tab hai, **không tải lại**, chọn `TEST T04 A` cho `Single Bed Economy` | Báo "Gói giảm giá này đã hủy." Phòng vẫn "Không giảm giá". Tab một không còn `TEST T04 A` trong danh sách chọn |

> [!info] Vì sao T04-06 cần hai tab
> Danh sách chọn chỉ hiện gói đang bật, nên bình thường không thể bấm vào gói đã hủy. Tab mở từ trước vẫn còn gói cũ, nên gửi được yêu cầu thật và kiểm được server có chặn không.

## 2. Ca thêm

| Mã | Thử gì | Làm | Phải thấy |
|---|---|---|---|
| **T04-07** | Giá trị ở biên | Tạo gói `1` và gói `99`, rồi hủy ngay, không gán phòng | Cả hai được lưu |
| **T04-08** | Chữ trong ô phần trăm, tên trống | Gõ `abc` vào ô phần trăm; tạo gói bỏ trống tên | Đều bị chặn, có báo lỗi cạnh ô |
| **T04-09** | Hai tab sửa cùng một gói | Mở form sửa gói ở hai tab. Tab một lưu 11%, tab hai lưu 12% | Tab hai báo "Dữ liệu vừa được cập nhật. Đang hiện bản mới nhất." Gói giữ 11% |
| **T04-10** | Provider khác | Đăng nhập `owner.th`, mở màn Giảm giá | Không thấy gói `TEST T04` nào của `owner.vn` |
| **T04-11** | Tìm và lọc | Lọc theo chi nhánh `TEST T04 Bangkok`; tìm chữ `Single` | Danh sách chỉ còn phòng đúng điều kiện |

T04-09 cần một gói mới, đặt tên `TEST T04 B`.

## 3. Cách ghi kết quả

- Mỗi ca chụp một ảnh màn PP; T04-03, 04, 05 chụp thêm ảnh web CP.
- Ghi vào [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/04-test-run|Kết quả chạy]]. Sai kết quả thì thêm một dòng `T04-BUG-NN` ở [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/05-defects|Lỗi và bản fix]].
- Web CP chưa đổi sau 1 phút thì mới coi là lỗi, vì thay đổi đi qua Kafka và kết quả tìm được phép cũ tối đa 60 giây.

## 4. Chỗ web chặn trước server

T04-02 và T04-08 bị form chặn, nên yêu cầu không tới server. Server tự kiểm theo quy tắc rộng hơn: lớn hơn 0, tối đa 100, nhiều nhất hai số lẻ (`DiscountPackage.Details` trong Catalogue). Web chặt hơn theo PQ-1402.

> [!warning] Chạy T04 sau khi web mới lên server
> Form đang chạy còn nhận `12.5` và `100`. S6-07 sửa chỗ này, nên T04-02 chỉ đạt sau khi web của S6-07 deploy xong.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-25-t04-test-discounts/01-scope-and-trace|Phạm vi và truy vết]]: ca nào ứng với requirement nào
