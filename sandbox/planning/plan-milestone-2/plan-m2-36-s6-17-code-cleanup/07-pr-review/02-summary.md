---
id: PLAN-M2-36
tags: [summary, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-29
---
# 📋 S6-17 - Tóm tắt review

> [!abstract] TL;DR
> 11 PR đã đọc, **không có 🔴**: 5 🟡 và 6 ⚪, tính cả comment chung. Cả 11 PR đã merge (28/12 và 29/12) khi chưa có approve trên GitHub; chưa comment nào đăng lên GitHub. **Bảng ở mục 1 là nơi duy nhất ghi trạng thái review.**

> [!warning] Ai viết ở folder này
> Theo AGENTS §3m chỉ reviewer được viết ở đây. Bản nháp này do Claude đọc PR và ghi ngày 28/12 **theo yêu cầu của Luong Chi Bach**. Luong Chi Bach là PIC nên không tự approve được: Tran Nhat Minh duyệt lại nháp rồi mới đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/01-pr-list-and-merge-order|Danh sách PR]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/14-common-findings|Comment chung và phương án]]

## 1. Bảng tóm tắt

Trạng thái: ⚪ Chưa review · 🟡 Đang review · 🔴 Yêu cầu sửa · 🟢 Approved · 🔵 Đã merge. Cột Đạt là số comment đã xử lý trên tổng số.

| # | PR | Đợt | Trọng tâm | 🔴 | 🟡 | ⚪ | Đạt | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| 1 | [pps-event-notification-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/7) | 1 | K2 đúng tầng, K5 tin Kafka | 0 | 0 | 0 | - | 🔵 |
| 2 | [pps-rating-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/8) | 1 | K2 đúng tầng, K5 JSON | 0 | 0 | 0 | - | 🔵 |
| 3 | [pps-search-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/7) | 1 | K2 đúng tầng, K5 tin Kafka | 0 | 0 | 0 | - | 🔵 |
| 4 | [pps-catalogue-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/7) | 1 | K2 đúng tầng, K5 JSON | 0 | 1 | 0 | 0/1 | 🔵 |
| 5 | [pps-booking-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/8) | 1 | K2 đúng tầng, K5 JSON | 0 | 0 | 1 | 0/1 | 🔵 |
| 6 | [pps-event-notification-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/8) | 2 | K2 `messaging` không gọi `service`, K5 tên topic | 0 | 0 | 1 | 0/1 | 🔵 |
| 7 | [pps-rating-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/9) | 2 | K2 relay không gọi `service`, K3 outbox cùng transaction, K4 cột sắp xếp | 0 | 0 | 1 | 0/1 | 🔵 |
| 8 | [pps-search-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/8) | 2 | K2 listener chỉ gọi `service`, K3 ghi theo shard | 0 | 0 | 1 | 0/1 | 🔵 |
| 9 | [pps-catalogue-service#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/8) | 2 | K2 đúng tầng, K5 JSON | 0 | 0 | 0 | - | 🔵 |
| 10 | [pps-booking-service#9](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/9) | 2 | K2 lịch chỉ gọi `service`, K10 thứ tự merge | 0 | 1 | 1 | 0/2 | 🔵 |
| 11 | [pps-pms-integration-service#6](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/6) | 2 | K1 khớp D11, K2 đúng tầng | 0 | 0 | 0 | - | 🔵 |
| - | [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/14-common-findings\|Comment chung]] | 1, 2 | K2, K6, K7, K8, K10 | 0 | 3 | 1 | 2/4 | 🟡 |

## 2. Kết quả theo K1 → K10

| Khía cạnh | Kết quả |
|---|---|
| K1 Khớp spec | ✅ Đủ "Xong khi" của S6-17. Khớp D10, D11, D20, luật L1 |
| K2 Kiến trúc | ✅ Sau đợt 2, không điểm vào nào gọi `repository`, `messaging` không gọi `service` |
| K3 Dữ liệu | ✅ Transaction, khóa, outbox giữ nguyên. Không có migration |
| K4 Bảo mật | ✅ Provider vẫn lấy từ token. Không có secret |
| K5 API và sự kiện | ✅ JSON, tên topic, nội dung tin giữ nguyên |
| K6 Clean code | 🟡 C-02 và vài góp ý nhỏ |
| K7 Độ bền | ✅ C-01 đã sửa ở Booking#9, Catalogue#8, Rating#9 |
| K8 Test | ✅ Test cũ giữ nguyên. C-03 đã sửa: thêm test kiểm luật tầng ở 5 repo |
| K9 Hiệu năng | Không áp dụng: câu SQL giữ nguyên |
| K10 Vận hành | 🟡 Thứ tự merge của Booking; ⚪ C-04 |

## 3. Đã kiểm thế nào

- So mọi dòng code trong `src/main` với nhánh gốc, bỏ qua `import`, `package`, comment và từ khóa `public`, `private`, `protected`. Mọi dòng khác đều được đọc. Cách so này không xét thứ tự dòng.
- `src/main/resources`, `Dockerfile` và CI không đổi ở cả 11 PR. `pom.xml` của 5 PR đợt 2 chỉ thêm ArchUnit, phạm vi test.
- Hai lượt sửa C-01 và C-03 (28/12) làm sau lần so này. Phần code chạy thật chỉ đổi `FencedSender`.
- Tìm mọi `import` đi sai chiều giữa các thư mục: đợt 2 không còn chỗ nào.
- Test chỉ kiểm qua kết quả CI, không chạy ở máy.
- **6 PR đợt 2 do chính Claude viết**, nên phần nháp này là tự kiểm. Reviewer cần đọc kỹ các PR đó, nhất là commit sửa lệch L1.

## 4. Bước tiếp theo

1. Luong Chi Bach chọn phương án ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/14-common-findings|note 14]].
2. PIC sửa các góp ý đã chọn trên nhánh của PR.
3. Tran Nhat Minh duyệt nháp, đăng comment và approve trên GitHub. Hỏi đáp ghi ở [[sandbox/handoffs/handoffs-milestone-2/ho-m2-36-s6-17-code-cleanup/01-pr-review-qna/01-qna-log|QnA Log]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-36-s6-17-code-cleanup/01-pr-review-qna/00-index|PR Review QnA (HO-M2-36)]]
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
