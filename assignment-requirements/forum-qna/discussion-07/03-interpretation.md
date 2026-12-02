---
tags: [forum-qna, component-diagram, report, interpretation, pps]
aliases: [Discussion 07 Interpretation]
---
# 🧭 Discussion 07 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS §3e), dù người hỏi là nhóm khác. Với ARCH-D02 ở Ultimo, cả ba điều kiện phải là **giao tiếp trực tiếp**; partner subsystem là **Customer Portal**, còn **PMS** và **object storage ngoài on-premise** là **hệ thống ngoài**. Report M1 phải bao mọi thiết kế sẽ làm ở M2. Tác động lớn nhất: D11 (PMS Integration Service) đang lấy Shared PMS làm "đối tác", nên **không còn thỏa điều kiện 2**.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-07/00-index|🏠 Discussion 07]] · ← Prev [[assignment-requirements/forum-qna/discussion-07/02-answers|Answers]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | Trực tiếp hay gián tiếp | Ở Ultimo, service được chọn phải **tự** giao tiếp với partner và với hệ thống ngoài. Đi vòng qua một service khác trên Kafka không được tính | *"we require direct communication"*; *"the Payment Service indeed does not directly talk to the partner system, so that should not be selected"* | ARCH-D02 |
| 2 | Partner subsystem là ai | Người hỏi định nghĩa partner = Customer Portal và giảng viên không sửa; đồng thời xếp PMS vào nhóm hệ thống ngoài. Vậy với PP, **partner chỉ là CP** | *"PMS and ... are considered external services"* | ARCH-D02 |
| 3 | Thế nào là hệ thống ngoài | PMS và storage nằm ngoài hạ tầng on-premise (với PP là Cloudflare R2) đều tính là hệ thống ngoài, ngang PayPal | *"Storage Service outside of your on-premise infrastructure are considered external services"* | ARCH-D02 |
| 4 | Cấp độ | Simplex chỉ cần 2/3 điều kiện; PP nhắm Ultimo (AGENTS §3b) nên phải đủ 3/3 | *"for Simplex requirements, I would expect 2 out of 3 conditions"* | ARCH-D02 |
| 5 | Phạm vi report | Report M1 trình bày **thiết kế đề xuất**, phải bao **mọi tính năng sẽ code ở M2**. Không có khái niệm "để M2 thiết kế sau" | *"your designs in Milestone 1 must cover all features you will develop in Milestone 2"* | M1-D01 |

> [!success] Giả định đã được giảng viên xác nhận (2026-12-02)
> Lời gọi REST của CP đi qua **API Gateway của PP** rồi tới service (ví dụ PP-API-01 → Catalogue) là **giao tiếp trực tiếp** với CP, vì Gateway chỉ forward request. Nguồn: [[assignment-requirements/forum-qna/discussion-10/03-interpretation|Forum D10]] (a). Gateway vẫn không được thêm service nghiệp vụ trung gian.

## 2. Đối chiếu ARCH-D02 với thiết kế PP

Nguồn: cạnh của [[technical-documents/c4/02-container-provider-portal|C4 L2 Container]] và bảng topic `rs.*` ở D06.

| Service | (1) Nội bộ | (2) Trực tiếp với CP | (3) Trực tiếp với hệ thống ngoài | Kết quả |
|---|---|---|---|---|
| **Booking** (D10, đang chọn) | ✅ | ✅ `rs.booking.*` qua Kafka | ✅ PayPal | ✅ **3/3** |
| **PMS Integration** (D11, đang chọn) | ✅ | ❌ chỉ `pms.*` với Shared PMS, `pp.pms.*` với Booking | ✅ PayPal, Shared PMS | ❌ **2/3** |
| Catalogue | ✅ | ✅ REST PP-API-01 qua Gateway (giảng viên xác nhận, [[assignment-requirements/forum-qna/discussion-10/03-interpretation\|Forum D10]]) | ✅ Cloudflare R2 | ✅ 3/3 |
| Account | ✅ | ❌ | ✅ Google, Email, R2 | ❌ 2/3 |
| Search | ✅ | ✅ `rs.search.*` | ❌ Elasticsearch là container nội bộ | ❌ 2/3 |
| Rating | ✅ | ✅ `rs.rating.*` | ❌ | ❌ 2/3 |
| Event Notification | ✅ | ✅ `rs.event.*` | ❌ | ❌ 2/3 |

## 3. Tác động

| Tài liệu / việc | Tác động | Mức |
|---|---|---|
| D11 PMS Integration, [[technical-documents/c4/05-component-pms-integration-service\|C4 05]] §6, [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale\|rationale 12]] §1, PQ-15 | Ghi rõ "Đối tác của ARCH-D02 là Shared PMS, không phải Customer Portal" → trái Forum D07. PQ-15 loại Catalogue vì "không gọi hệ thống ngoài" → sai, vì R2 được tính là hệ thống ngoài. Cần **chọn lại** service thứ hai hoặc thêm luồng CP ↔ PMS Integration trực tiếp | ✅ Đã xử lý 2026-12-02: người dùng duyệt [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d20-be-component-catalogue/00-index\|D20]] (Catalogue) thay D11; PQ-15 sửa |
| D10 Booking, [[technical-documents/c4/04-component-booking-service\|C4 04]] | Vẫn đạt. Nên ghi rõ trong report: CP qua `rs.booking.*`, PayPal là hệ thống ngoài | 🟢 Không đổi |
| Report M1 chương 5 (`05-backend-architecture.tex`) | Hình F06-0 → F06-3 và đoạn giải thích D11 phụ thuộc quyết định trên | 🔴 Cao |
| Report M1 chương 1 và toàn report | Không viết "để M2"; mọi tính năng M2 phải có trong thiết kế M1 | 🟡 Trung bình |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Discussion 02 Interpretation]] — PMS và giao tiếp liên squad
- [[assignment-requirements/clarifications/03-2026-11-30-c4-diagram-views|CL-03]] — chia view cho component diagram
