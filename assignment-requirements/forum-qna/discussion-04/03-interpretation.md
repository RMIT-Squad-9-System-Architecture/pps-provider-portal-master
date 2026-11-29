---
tags: [forum-qna, security, data-storage, interpretation, pps]
aliases: [Discussion 04 Interpretation]
---
# 🧭 Discussion 04 — Cách hiểu đã chốt và tác động

> [!abstract] Tóm tắt
> Giảng viên đã trả lời nên đây là **requirement** (AGENTS §3e). Cả hai giả định của nhóm đúng: JWE do ứng dụng phát hành sau SSO cũng phải thu hồi qua Redis riêng (PQ-02), và BE-M07, BE-M08 vẫn bắt buộc ở microservices (PQ-04). Thiết kế D05, D07 không đổi. Câu "You shall not decrypt a token if you know it is already logged out" có một cách hiểu do nhóm chọn, ghi ở §2.

**Điều hướng:** [[assignment-requirements/forum-qna/discussion-04/00-index|🏠 Discussion 04]] · ← Prev [[assignment-requirements/forum-qna/discussion-04/02-answer|Answer]]

## 1. Cách hiểu đã chốt

| # | Chủ đề | Cách hiểu | Căn cứ (nguyên văn) | Requirement |
|---|---|---|---|---|
| 1 | Thu hồi JWE sau SSO | Mọi token mà backend của nhóm cấp cho frontend, sau đăng nhập local hay SSO, đều phải bị đưa vào danh sách thu hồi khi logout, kiểm qua Redis riêng | *"Regardless of the account type, your Backend will issue a token to your frontend. That token must be blacklisted when the user logs out."* | PP-LOGIN-M04, PP-LOGIN-U01 |
| 2 | Medium và Ultimo | Medium không đòi SSO nên chỉ có tài khoản local; làm Ultimo thì có cả hai loại. Câu ở phần mở đầu mục 2.2 không mâu thuẫn với PP-LOGIN-M04 | *"has no contradiction"* | PP-LOGIN-M04, PP-LOGIN-U01 |
| 3 | Token đã logout | Không dùng token đã logout. Cách nhóm đọc câu về giải mã: xem §2 | *"You shall not decrypt a token if you know it is already logged out."* | PP-LOGIN-M03 |
| 4 | BE-M07, BE-M08 | Vẫn bắt buộc ở microservices. Đây là yêu cầu về sharding và caching, không phải yêu cầu về kiến trúc module | *"They are still required, as you understood. BE-M07 and BE-M08 are NOT module's architecture requirements. They are sharding and caching requirements."* | BE-M07, BE-M08, BE-U01 |

## 2. Câu về giải mã token đã logout

Phần này là **cách hiểu của nhóm**, không phải lời giảng viên. Tran Dinh Hai chốt ngày 2026-11-29.

**Thiết kế hiện tại (D07, giữ nguyên).** Gateway xác thực JWE trước (SDD Edge §3, filter 5) rồi mới tra thu hồi (filter 6), vì `jti` và `sid` dùng để tra nằm trong phần đã mã hóa. Trước khi giải mã, Gateway chưa biết token đã logout.

**Cách hiểu.** "Biết token đã logout" xảy ra ở bước tra thu hồi. Từ lúc biết, Gateway từ chối ngay bằng `401 TOKEN_REVOKED`: không dùng claim nào ngoài việc tra thu hồi, không tính rate limit theo provider, không chuyển request tới service.

**Giới hạn của cách hiểu này.** Nếu đọc câu của giảng viên theo nghĩa đen là phải kiểm thu hồi trước khi giải mã, thiết kế hiện tại chưa đáp ứng. Giảng viên làm rõ theo nghĩa đó thì mở lại.

| Phương án không chọn | Cách làm | Được và mất |
|---|---|---|
| Chép `jti`, `sid` ra protected header của JWE (RFC 7519 §5.3 cho phép lặp claim ở header) | Gateway đọc header, tra Redis, đã thu hồi thì không giải mã | Đúng nghĩa đen, giữ nguyên key Redis, vẫn thu hồi được cả phiên; header bị sửa thì giải mã `A256GCM` thất bại. Mất: lộ hai UUID, token rác cũng gây một lần tra Redis, phải sửa E3 đã được team duyệt (PQ-61) |
| Tra theo SHA-256 của cả chuỗi token | Redis lưu hash, tra trước khi giải mã | Token không lộ thêm gì. Mất: thu hồi cả phiên không có chuỗi token trong tay, phải lưu hash của mọi token đã cấp |

## 3. Tác động

| Tài liệu (owner) | Tác động | Trạng thái |
|---|---|---|
| D07 walkthrough, Rationale 07 (Tran Dinh Hai) | Không đổi thiết kế; bỏ nhãn "chờ thầy" ở PQ-02, ghi cách hiểu §2 và câu vấn đáp | 🔁 Đã áp dụng 2026-11-29 |
| Sổ PQ, dependency matrix, status-tracking, AGENTS §3e.5 | PQ-02, PQ-04 chuyển sang đã trả lời | 🔁 Đã áp dụng 2026-11-29 |
| D05 walkthrough (Tran Nhat Minh) | Thiết kế đã có sharding và Redis cache; dòng PQ-04 còn ghi "Giả định" | Đề nghị ở [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index\|HO-M1-06]] |
| D01: anomalies A08, A10, ma trận truy vết, lecturer messages (Luong Chi Bach) | Còn ghi "chờ thầy" | Đề nghị ở HO-M1-06 |
| Report M1, chương 02 Assumptions (Luong Chi Bach) | Hai điểm này viết như requirement đã làm rõ (Forum D04), không viết "assumption, awaiting lecturer confirmation" | Đề nghị ở HO-M1-06 |

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-04/00-index|Discussion 04]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]]
