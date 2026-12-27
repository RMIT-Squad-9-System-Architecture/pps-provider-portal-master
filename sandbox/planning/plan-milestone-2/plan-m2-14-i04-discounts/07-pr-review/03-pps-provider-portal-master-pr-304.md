---
id: PLAN-M2-14
tags: [planning, milestone-2, domain, code-review, pps]
domain: I04
status: Draft
created: 2026-12-26
updated: 2026-12-27
---
# 📝 PLAN-M2-14 - I04 Comment pps-provider-portal-master#304

> [!abstract] TL;DR
> 1 comment nên sửa, đã đăng lên PR.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/00-index|PR Review]] · [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/07-pr-review/02-summary|Tóm tắt review]]

| Mục | Nội dung |
|---|---|
| PR | [pps-provider-portal-master#304](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304), commit `bd814a8`, đối chiếu lại 2026-12-27 ở `c384878` |
| Phạm vi | Phần tài liệu I04. Các comment khác của PR ở [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/07-pr-review/03-pps-provider-portal-master-pr-304\|note I03]] |

## Comment

| Mã | File:dòng | Khía cạnh | Mức | Vấn đề | Đề xuất sửa | Link PR | Trạng thái | Reply của Tran Dinh Hai | Approve |
|---|---|---|---|---|---|---|---|---|---|
| ✅ RC-01 | `plan-m2-14-i04-discounts/03-design/02-api-and-events.md:42` | K1 | 🟡 Nên sửa | Note I04 ghi `discountPolicy` gồm `policyId`, `name`, `percentOff`. Kafka catalog quy định `packageId`, `name`, `percent`. `policyId`, `percentOff` là tên trong contract trả lời CP, không phải tên trong event nội bộ. Code Catalogue cũng đang lệch giống vậy | Sửa note theo [[technical-documents/external-systems/01-pp-kafka-message-catalog#ListingChanged\|Kafka catalog, ListingChanged]]. Thêm vào phần kiểm trên `main` một bước: tìm phòng có gói giảm giá qua Kafka và thấy đúng phần trăm | [Comment](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304#discussion_r5060053014) | **Đã sửa** ([`c384878`](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/commit/c384878)), tên trên PR là I04-RC01 | Anh sửa theo D06 rồi: `packageId`, `name`, `percent`. Phần kiểm trên `main` có thêm bước 5, chạy `smoke room` để thấy đúng phần trăm.<br>([Reply](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304#discussion_r5064931729), 2026-12-27) | ✅ Đạt. Note đã ghi `packageId`, `name`, `percent` đúng Kafka catalog, bước kiểm sau merge cũng đã có thêm phần giảm giá. ([Approve](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/304#discussion_r5065329909), 2026-12-27) |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|Các khía cạnh cần kiểm tra trong một PR]]
- [[sandbox/planning/plan-milestone-2/plan-m2-14-i04-discounts/08-technical-debt|Nợ kỹ thuật I04]]
