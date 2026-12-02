---
id: PLAN-M1-02
tags: [planning, milestone-1, design-walkthrough, pending-questions, lecturer-questions, pps]
aliases: [Pending Questions - Lecturer, Câu hỏi gửi giảng viên, Hỏi thầy]
status: Active
created: 2026-11-24
---
# 🎓 Hỏi thầy (PQ-01 → PQ-04)

> [!abstract] Tóm tắt
> Bốn câu về các điểm bất thường của PP SRS. **Design đã chốt theo giả định (✅ 2026-11-24)**, không câu nào chặn design; gửi cho thầy chỉ để xác nhận. Thầy trả lời khác giả định thì mở lại và sửa design. Cả bốn câu đã đăng Canvas (PQ-05 đóng): **PQ-01, PQ-03 thầy đã trả lời** ([[assignment-requirements/forum-qna/discussion-03/03-interpretation|Forum D03]]), trước đó đóng theo quyết định của CP; **PQ-02, PQ-04 thầy đã trả lời, đúng giả định** (ghi nhận 2026-11-29, [[assignment-requirements/forum-qna/discussion-04/03-interpretation|Forum D04]]).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|Pending Questions]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team|Team PP]]

## 1. Danh sách

| PQ    | Mã gốc                 | Câu hỏi                                                                           | Giả định đã chốt cho design                                                             | Gửi thầy                                                                                  |
| ----- | ---------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| PQ-01 | Q-01 · A04 · CP O2     | "premium membership" trong PP-PMS-S02 có phải gói PMS 200 USD/năm của provider    | ✅ Đúng: điều kiện là `pms_subscription` của provider, không phụ thuộc Premium của khách | ✅ Thầy đã trả lời, khớp giả định (ghi nhận 2026-11-29, [[assignment-requirements/forum-qna/discussion-03/03-interpretation\|Forum D03]]); trước đó đóng theo CP ngày 2026-11-25 |
| PQ-02 | Q-02 · A08             | JWE phát hành sau SSO có phải thu hồi qua Redis riêng                             | ✅ Thu hồi **mọi** JWE do ứng dụng phát hành, kể cả sau SSO                              | ✅ Thầy đã trả lời, đúng giả định (ghi nhận 2026-11-29, [[assignment-requirements/forum-qna/discussion-04/03-interpretation\|Forum D04]]) |
| PQ-03 | Q-03 · A09 · CP O1, C9 | Làm escrow thì có cần demo thêm direct payment + payout riêng (PP-MONEY-M01, M02) | ✅ Không, chỉ escrow (CL-01: escrow là bonus; CP cũng chỉ làm escrow)                    | ✅ Thầy đã trả lời, khớp giả định (ghi nhận 2026-11-29, [[assignment-requirements/forum-qna/discussion-03/03-interpretation\|Forum D03]]); trước đó đóng theo CP ngày 2026-11-25 |
| PQ-04 | Q-04 · A10             | BE-M07 (shard), BE-M08 (Redis cache) còn bắt buộc ở microservices                 | ✅ Còn - không bị thay thế (AGENTS §3b.1)                                                | ✅ Thầy đã trả lời, đúng giả định (ghi nhận 2026-11-29, [[assignment-requirements/forum-qna/discussion-04/03-interpretation\|Forum D04]]) |

Bản đã đăng: PQ-01, PQ-03 ở [[assignment-requirements/forum-qna/discussion-03/01-questions|Forum D03]] · PQ-02, PQ-04 ở [[assignment-requirements/forum-qna/discussion-04/01-questions|Forum D04]].

Phân tích từng điểm: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/02-srs-anomalies-handling#2. Phân tích từng điểm|D01 Anomalies §2]]. Khi có trả lời: ghi nguyên văn vào `clarifications/` hoặc `forum-qna/` (AGENTS §3d.4, §3e.3) rồi mới cập nhật bảng này.

### PQ-67 - Chia view cho Container diagram

| Hạng mục | Nội dung |
|---|---|
| Câu hỏi | CL-03 cho phép chia một sơ đồ phức tạp thành view. Có áp dụng được cho backend Container diagram không, khi ARCH-D01 yêu cầu đúng một sơ đồ |
| Giả định đang dùng | Chưa được áp dụng: sơ đồ nộp vẫn là bản đầy đủ của D08 |
| Ảnh hưởng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d08-backend-container/00-index\|D08]] (năm view đã duyệt 2026-11-30, ở `technical-documents/c4/`), report M1 |
| Gửi thầy | ⚪ Chưa gửi |

Bản nháp gửi thầy:

> Dear Dr Dat Trinh, following your answer about splitting diagrams into views: may we apply the same approach to our backend Container diagram (one overview first, then a few views by functional area, with the same names and links)? Or must the container diagram stay as a single picture? Thank you.

### PQ-70 - Provider tìm phòng: rating theo branch hay provider, tìm phòng của ai (CL-04)

| Hạng mục | Nội dung |
|---|---|
| Câu hỏi | [[assignment-requirements/clarifications/04-2026-11-30-room-search-requirement\|CL-04]] ghi "ratings of the **Provider Branch**" rồi "rating and comments of the **Provider**". Rating hiển thị theo provider hay theo branch? Provider tìm thấy phòng của **mọi** provider, hay chỉ của mình? |
| Giả định đang dùng | Rating theo **provider** (như contract với CP và D18-2); provider tìm thấy phòng của mọi provider, chỉ các trường công khai (Tran Dinh Hai 2026-12-01) |
| Ảnh hưởng | Theo branch thì phải đổi ERD Search, Rating và contract với CP. Chỉ phòng của mình thì trang tìm phòng thành bộ lọc trong Property |
| Gửi thầy | ⚪ Hỏi trong buổi gặp thứ Tư 2026-12-02 |
| Kết quả | ✅ Tran Dinh Hai chốt 2026-12-02: giữ cả hai giả định. Rating theo **provider**; provider tìm thấy phòng của **mọi** provider, chỉ các trường công khai. Không đổi ERD, Rating hay contract với CP. Xem Đã chốt |

Bản nháp hỏi thầy:

> In the new PP-SEARCH-S02, should the rating that an Accommodation Provider sees be per provider or per branch? And when a provider searches for rooms, should they see the rooms of all providers (as the CP does) or only their own?

## 2. Câu hỏi rút gọn (EN)

| Mã | Câu hỏi |
|---|---|
| Q-01 | PP-PMS-S02 is listed under Ultimo but has an "S" suffix and mentions "premium membership". Should we treat it as an Ultimo requirement where the condition is the provider's active annual PMS subscription (200 USD/year)? |
| Q-02 | PP-LOGIN-M04 mentions "non-SSO JWE revocation", while section 2.2 says Redis revocation applies to both local and SSO accounts. At Ultimo, should the application-issued JWE after SSO login also be revoked through the dedicated Redis instance? |
| Q-03 | Escrow is now a bonus feature. If we implement escrow, do we only need to demonstrate escrow and not the Medium direct payment and separate payout (PP-MONEY-M01, M02)? |
| Q-04 | BE-U01 references BE-M01 to BE-M06 only. Are BE-M07 (sharding the Primary Resource) and BE-M08 (Redis caching) still required for a microservices backend? |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d01-requirements-traceability/04-lecturer-messages/01-srs-clarification-message|SRS Clarification Message]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
