---
id: HO-M1-03
tags: [handoff, milestone-1, data-model, erd, pps]
aliases: [Handoff D04 Data Model, HO-M1-03 Handoff]
status: Draft
created: 2026-11-24
---
# 🤝 Handoff - D04 Data Model per Service + ERD Conventions

> [!abstract] Tóm tắt
> Bàn giao bản nháp **v0.1** của data model Provider Portal (D04, task S1-17 → S1-19): ERD crow's foot vẽ bằng Excalidraw cho 7 microservice, bộ quy ước ERD để **team CP vẽ giống** (S1-14, Forum D01), và 18 state machine dạng bảng. Mọi thứ là **đề xuất, chờ team PP review và CP đồng ý ký hiệu**; chưa chuyển sang `technical-documents/sdd/`.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]] · [[sandbox/status-tracking|Status Tracking]] · [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale|Rationale]] · Next → [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions|ERD Conventions]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#Đã làm]] |
| 2 | [[#Gửi team CP]] |
| 3 | [[#Việc tiếp theo]] |

## Đã làm

| Sản phẩm | File | Ghi chú |
|---|---|---|
| ERD PP theo service | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/01-provider-portal-erd-all-services-v02.excalidraw\|01-provider-portal-erd-all-services]] + [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/erd-per-service/00-index\|ERD per service]] | Mỗi service một file (draft v0.2); stub nằm ngoài boundary, mỗi service được tham chiếu có đúng một khung đại diện chứa mọi stub của nó. Bản tổng chỉ đặt 7 service cạnh nhau. Kiểm tra: 0 đường cắt bảng, id text 8 ký tự, không emoji |
| Walkthrough D04 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough\|02-data-model-walkthrough]] | Danh mục bảng, trace tới ID `PP-*`, pattern đã dùng, câu hỏi mở |
| Quy ước ERD | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|02-erd-design-conventions]] + [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/03-erd-conventions-sample.excalidraw\|sơ đồ mẫu]] | Để gửi CP |
| State machines | [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines\|04-state-machines]] | SM-01 → SM-18, liên kết chéo theo mã bước |
| Rationale | [[design-rationales/architecture-design-rationales/03-data-model-per-service-rationale\|Data Model per Service Rationale]] | Lựa chọn, phương án thay thế, trade-off |

## Gửi team CP

| # | Nội dung cần CP xác nhận | Vì sao |
|---|---|---|
| 1 | Ký hiệu crow's foot + nét đứt cho reference by ID + **stub** cho bảng của service khác | Forum D01 Q1, Q3; CP K39 đã chọn crow's foot + nét đứt, stub là phần PP thêm: đặt ngoài boundary, trong khung mang tên service sở hữu |
| 2 | Cột khóa `PK FK UK SK RF` và cách ghi kiểu `ENUM(...)` đủ giá trị | Hai team cùng một data model (Forum D01 Q1) |
| 3 | Tên enum giữ đúng `01-shared-types.md` | Tránh lệch giữa ERD và contract |
| 4 | CP vẽ bằng draw.io (K39) còn PP vẽ Excalidraw: chấp nhận khác công cụ nhưng **giống ký hiệu**, hoặc thống nhất một công cụ cho bản gộp D16 | Bản gộp phải đọc như một sơ đồ |

## Việc tiếp theo

| # | Việc | Owner |
|---|---|---|
| 1 | Team PP review ERD theo cụm: A (Account) - S1-17, B (Catalogue, Search, PMS Integration) - S1-18, C (Booking, Rating, Event) - S1-19 | Theo phân công PLAN-M1-01 (#21, #22, #23) |
| 2 | Gửi [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/02-erd-design-conventions\|ERD Conventions]] cho CP, ghi bằng chứng đồng ý (biên bản / issue) | S1-14 (#18) |
| 3 | Chốt các câu hỏi mở trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough#8. Câu hỏi mở\|D04 §8]] (khóa 15 phút, khách hủy sau khi đã release escrow, PMS payment...); chi tiết tại [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/03-pending-decisions\|D04 Pending Decisions]] | Team PP + CP |
| 4 | D05: số shard, engine, index, TTL Redis dựa trên ERD này | S1-06 |
| 5 | Cập nhật cột Entity trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/03-traceability-matrix\|D01 Traceability]] theo tên bảng mới | S1-22 |
| 6 | Sau khi duyệt: chuyển ERD sang `technical-documents/sdd/`, xuất ảnh cho report (S2-17) và gộp với CP (D16, S2-04) | Team PP |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/00-index|D04 Index]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]
