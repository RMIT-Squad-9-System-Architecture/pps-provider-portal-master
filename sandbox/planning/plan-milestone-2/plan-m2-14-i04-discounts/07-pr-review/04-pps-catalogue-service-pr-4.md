---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, code-review, pps]
domain: I04
status: Draft
created: 2026-12-26
updated: 2026-12-27
---
# 📝 PLAN-M2-14 - I04 Comment pps-catalogue-service#4

> [!abstract] TL;DR
> 1 comment chặn merge, 1 comment nên sửa. Cả 2 đã đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-catalogue-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4), commit `173d75c`, đối chiếu lại 2026-12-27 ở `a03ac3c` |
| Task | S5-39, 40 |
| Phạm vi | Phần giảm giá. Các comment khác của PR, phạm vi đã đọc và phần chưa kiểm ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/05-pps-catalogue-service-pr-4\|note I03]] |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Dinh Hai | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `CatalogueEvents.java:85-87`, `CatalogueApiTests.java:534` | K1, K5 | 🔴 Chặn | Event `ListingChanged` gửi giảm giá với tên `policyId`, `percentOff`. Kafka catalog quy định `packageId`, `percent`, và Search#5 đọc theo catalog. Khi kết quả tìm có phòng đang giảm giá, Search không đọc được gói và trả lỗi cho CP thay vì danh sách. Dữ liệu mẫu có sẵn 3 gói nên lỗi gặp ngay khi các phòng đó được hiện. CI hai bên vẫn xanh vì test mỗi repo tự dùng tên riêng | Đổi tên trường trong event theo [[technical-documents/external-systems/01-pp-kafka-message-catalog#ListingChanged\|Kafka catalog, ListingChanged]], sửa test theo. Tên trong API cho web giữ nguyên | [Code](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5060052854), [Test](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5060052934) | **Đã sửa** ([`a03ac3c`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/commit/a03ac3c)), tên trên PR là I04-RC01 | code: Anh sửa cả hai chỗ sang `packageId`, `name`, `percent` theo D06.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5064942479), 2026-12-27)<br>test: Anh sửa test theo D06 rồi: dùng `packageId`, `name`, `percent`, cùng lúc với `CatalogueEvents.java`.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5065056493), 2026-12-27) | ✅ Đạt. Event đã gửi `packageId`, `name`, `percent` đúng Kafka catalog (D06). Test đã kiểm theo đúng tên trường `packageId`, `percent`. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5065330831), [Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5065330936), 2026-12-27) |
| ✅ RC-02 | `DiscountApplier.java:46-109` | K2 | 🟡 Nên sửa | Việc chạy theo lịch tự xử lý nghiệp vụ giảm giá. D20 có `Catalogue Scheduler` gọi `Discount Service` | Chuyển nghiệp vụ sang `DiscountService`, `DiscountApplier` chỉ giữ lịch chạy | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5060638672) | **Đã sửa** ([`a03ac3c`](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/commit/a03ac3c)), tên trên PR là I04-RC02 | Anh sửa theo D20: `DiscountApplier` chỉ hẹn giờ, nghiệp vụ nằm ở `DiscountService`. Khóa và phần sửa vẫn chung một transaction. Có thêm 3 test.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5064946773), 2026-12-27) | ✅ Đạt. `DiscountApplier` chỉ còn hẹn giờ, nghiệp vụ nằm ở `DiscountService`. Khóa vẫn nằm trong cùng transaction, một nước lỗi không chặn nước kia và đã có test. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/4#discussion_r5065331401), 2026-12-27) |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/08-technical-debt|Nợ kỹ thuật I04]]
