---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, testing, pps]
aliases: [T03 Properties & Search, Testing Properties & Search]
domain: I03
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# 🧪 T03 Test Properties & Search

> [!abstract] TL;DR
> 9 bước thử trên web thật.
> **3 h · PIC Luong Chi Bach · 06/01**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/00-index|🧪 Testing Tasks]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t02-dashboard-notifications|T02]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t04-discounts|T04]]

## 1. Bắt đầu khi

- [ ] Đã trả hết nợ của Sprint 6, gồm INF-TD-11 (chốt 29/12)
- [ ] I03 và I03-TD xong

## 2. Setup

- [ ] `owner.vn` (2 chi nhánh, 12 phòng mẫu), `owner.th`
- [ ] Vài ảnh, trong đó một file không phải ảnh nhưng đổi đuôi `.jpg`
- [ ] Một phòng đang có booking
- [ ] Lấy script `pps-smoke.sh`, báo CP trước khi gửi tin

## 3. Thử

| # | Làm | Phải thấy |
|---|---|---|
| 1 | Tạo chi nhánh Hà Nội, phòng số lượng 5, tải lại trang | Dữ liệu vẫn còn |
| 2 | Tải ảnh, đổi thứ tự, xóa; tải file giả ảnh | Ảnh đúng thứ tự; ảnh cuối không xóa được; file giả bị từ chối |
| 3 | Xóa chi nhánh còn phòng, rồi xóa chi nhánh trống | Còn phòng thì bị chặn; trống thì xóa được, không còn trong danh sách |
| 4 | Lưu trữ phòng đang có booking | Bị chặn, có thông báo |
| 5 | `owner.th` mở link phòng của `owner.vn` | Bị chặn `403` |
| 6 | Đóng vai CP tìm Đà Nẵng: `smoke search VN-DAD` ([[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/06-kafka-smoke-test\|Kiểm Kafka]]) | Có provider mẫu trong kết quả |
| 7 | Tìm `Single Bed Free WiFi Homestay` kiểu ANY | Ra đúng phòng; tắt Elasticsearch vẫn có kết quả |
| 8 | Tìm hai lần liên tiếp, đổi giá phòng, tìm lại | Lần hai lấy từ cache; đổi giá thì kết quả mới |
| 9 | Nhờ CP lấy hết các trang kết quả | Không trùng, không sót phòng |

Ghi kết quả ở [[sandbox/planning/plan-milestone-2/plan-m2-24-t03-test-properties/04-test-run|Kết quả chạy]], lỗi ở [[sandbox/planning/plan-milestone-2/plan-m2-24-t03-test-properties/05-defects|Lỗi và bản fix]].

## 4. Done khi

- [ ] Mọi bước ✅, có ảnh hoặc log
- [ ] Mọi lỗi đã sửa, merge, deploy; thử lại không còn defect

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/03-properties|I03 ở Sprint 6]] · [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/06-rollout/03-verify-on-main|Kiểm trên main của I03]]
