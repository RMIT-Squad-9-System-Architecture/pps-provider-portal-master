---
tags: [design-rationale, architecture, data-model, erd, pps]
aliases: [Data Model per Service Rationale, D04 Rationale]
status: Proposed
created: 2026-11-24
---
# 🧭 Data Model per Service Rationale (D04)

> [!abstract] Tóm tắt
> Ghi lại các lựa chọn khi thiết kế data model Provider Portal v0.1: ký hiệu crow's foot dùng chung với CP, tham chiếu liên service bằng stub + nét đứt, enum ghi `ENUM(...)` đủ giá trị, và các mẫu soft delete, archive table, object key, outbox/inbox, directory cho shard, local replica. Trạng thái: **Proposed - chưa duyệt** (chờ team PP review và CP đồng ý ký hiệu, S1-14).

**Điều hướng:** ⬆ [[design-rationales/architecture-design-rationales/00-index|Architecture Design Rationales]] · ← Prev [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|D02/D03 Rationale]]

## 1. Bối cảnh

| Nguồn | Yêu cầu |
|---|---|
| M1-D01, M1-P01 | Data model hoàn chỉnh, hỗ trợ mọi tính năng |
| BE-U03, Forum D01 Q2 | Database per service, ERD chia boundary theo service |
| Forum D01 Q1, Q3 | Một ký hiệu thống nhất với CP; tham chiếu liên service nhất quán |
| Người dùng (2026-11-24) | Crow's foot; enum ghi `ENUM(VALUE1, VALUE2...)`; dùng mẫu nâng cao như soft delete, chỉ lưu ID/key còn lấy object từ object storage; có state machine |

## 2. Quyết định đề xuất

| # | Quyết định | Phương án thay thế | Vì sao chọn |
|---|---|---|---|
| R1 | Crow's foot, PostgreSQL types, 3 cột key / name / type | Chen, UML class | Thể hiện được bảng, kiểu, khóa, cardinality; CP K39 đã chọn crow's foot |
| R2 | Tham chiếu liên service = cột `RF` + nét đứt tới **stub** đặt **ngoài** boundary, gom vào **một khung đại diện cho mỗi service được tham chiếu**; mỗi service một file ERD | (a) Kéo nét đứt tới bảng thật trong một sơ đồ chung; (b) stub nằm trong boundary (v0.1 cũ) | (a) ~20 tham chiếu chồng chéo, khó đọc; (b) đặt stub trong boundary làm người đọc tưởng bảng đó thuộc service đang vẽ. Stub ngoài boundary giữ đúng ranh giới sở hữu, mỗi file tự đứng được, bản gộp D16 chỉ cần thay stub |
| R3 | Enum ghi đủ giá trị trong kiểu dữ liệu, tên khớp contract | Bảng lookup cho mỗi enum | Requirement dùng "phân loại cố định của domain" (PP-ROOM-M01); một nguồn tên với contract |
| R4 | Soft delete cho branch, ảnh, tài khoản; archive table cho phòng | Soft delete cho phòng | PP-ROOM-S04 bắt chuyển sang bảng riêng; các bảng khác cần giữ tham chiếu nhưng không có yêu cầu bảng riêng |
| R5 | Chỉ lưu object key, URL có chữ ký sinh khi đọc | Lưu URL công khai; lưu ảnh trong DB | Không lộ bucket, đổi CDN không sửa dữ liệu, DB nhỏ (D03 R9) |
| R6 | Outbox + processed_message trong mọi DB | Publish trực tiếp sau commit | Không mất event khi Kafka sập (D03 R13); idempotent consumer |
| R7 | Directory global + Redis cache cho account, booking, room, provider | Hàm băm ID → shard; nhét mã nước vào ID | Contract đã chốt UUID; directory cho phép đổi shard (PP-PROFILE-U02) và email duy nhất (G08) |
| R8 | Booking giữ `room_replica`, `provider_replica`, tồn kho theo đêm | Hỏi Catalogue qua Kafka mỗi lần giữ phòng | Giữ phòng là transaction cục bộ (D03 R5, T1) |
| R9 | JSONB snapshot cho giá trị tại thời điểm quyết định | Join lại bảng gốc | G06: đổi chính sách không ảnh hưởng booking cũ |
| R10 | Mỗi cột `status` có state machine dạng bảng | Chỉ mô tả trong code | Giải trình được trong phỏng vấn; khớp contract lifecycle |

## 3. Tác động thuộc tính chất lượng

| Thuộc tính | Tác động |
|---|---|
| Reliability | Outbox, idempotency key, optimistic lock → không mất event, không chuyển tiền hai lần |
| Scalability | Shard theo country + directory → truy vấn chỉ một shard |
| Maintainability | Quy ước chung với CP, state machine rõ ràng |
| Security | Không lưu URL công khai; token chỉ lưu hash; dữ liệu riêng tư không vào read model search |
| Performance | Read model riêng cho search (FTS), cache Redis |
| Trade-off chung | Nhiều bảng hơn, eventual consistency giữa replica và nguồn, cần job dọn outbox/directory |

## 4. Trạng thái phê duyệt

| Mục | Trạng thái |
|---|---|
| Team PP review (S1-17 → S1-19) | ⏳ Chờ |
| CP đồng ý ký hiệu (S1-14) | ⏳ Chờ |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d04-service-data-model/02-data-model-walkthrough|D04 Walkthrough]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/00-index|HO-M1-03]]
- [[assignment-requirements/forum-qna/discussion-01/03-interpretation|Forum D01 Interpretation]]
