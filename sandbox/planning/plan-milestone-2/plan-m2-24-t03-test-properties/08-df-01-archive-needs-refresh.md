---
id: PLAN-M2-24
tags: [planning, milestone-2, sprint-6, testing, defect, pps]
aliases: [DF-01]
domain: I03
status: Done
created: 2026-12-31
updated: 2026-12-31
---
# 🐞 DF-01 - Lưu trữ phòng xong phải tải lại trang

> [!abstract] TL;DR
> Trước đây lưu trữ phòng xong, provider phải tự tải lại trang mới thấy phòng đã lưu trữ. Đã hết sau khi web có client#11; Luong Chi Bach thử lại ngày 31/12 và đạt.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-24-t03-test-properties/00-index|PLAN-M2-24]] · [[sandbox/planning/plan-milestone-2/plan-m2-24-t03-test-properties/05-defects|Lỗi và bản fix]]

| Mục | Nội dung |
|---|---|
| Trạng thái | ✅ Đã đóng 31/12/2026, sửa bằng client#11 |
| Issue | [#348](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/348) |
| Người phát hiện | Luong Chi Bach, 31/12/2026, trên web thật |
| Người xử lý | Luong Chi Bach |
| Màn hình | Chi tiết phòng (Properties) |

## Hiện tượng

1. Đăng nhập bằng tài khoản provider thử, mở một phòng không có booking.
2. Bấm lưu trữ phòng.
3. Trang không tự chuyển sang trạng thái cuối.
4. Tải lại trang thì phòng mới hiện là đã lưu trữ.

## Mong đợi

Trang tự hiện "đang lưu trữ", rồi tự chuyển sang "đã lưu trữ". Provider không phải tải lại trang.

## Ảnh

Phòng "Beach Villa" sau khi lưu trữ, các ô đã khóa:

![[sandbox/planning/plan-milestone-2/plan-m2-24-t03-test-properties/df-01-room-after-refresh.png]]

## Kết quả thử lại

31/12/2026, Luong Chi Bach thử trên web thật với phòng "Test Archiving Room" (chi nhánh Bangkok Riverside): trang tự báo "Room archived." và khóa các ô, không phải tải lại trang. **Đạt.**

## Ghi chú

- Lúc phát hiện, Catalogue đã là bản mới (`sha-757d400`) còn web vẫn là bản cũ.
- PR [client#11](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/11) đã merge và deploy ngày 31/12 (`b33ec66`). Bản đó tự đọc lại phòng 2 giây một lần, tối đa 30 giây. Không phải sửa thêm.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/01-design|Design của I03-TD]]
- [[sandbox/planning/plan-milestone-2/plan-m2-42-i03-td-properties-debt/03-rollout/02-verify-on-main|Kiểm trên main của I03-TD]]
