---
id: HO-M1-06
tags: [handoffs, milestone-1, security, resilience, pps]
aliases: [D07 Handoff]
status: in-progress
created: 2026-11-25
---
# 🤝 Bàn giao D07 cho review và design kế tiếp

> [!abstract] Tóm tắt
> D07 có walkthrough, rationale 07 và SDD Edge. E1, E2 đã chốt; E3 → E13 team duyệt 2026-11-28 (PQ-61, §5). Phần cần CP: CP đồng ý quota Kafka (K75) và mã lỗi PP-API-01 (K74) ngày 2026-11-28; contract sửa ở PR #3, PP review trước 01/12.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]] · [[AGENTS|Quy trình tuyến tính]]

## 1. Review nên đọc theo thứ tự

| # | Đọc | Để quyết |
|---|---|---|
| 0 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/02-edge-security-view.excalidraw\|Edge Security View]] | Nhìn tổng thể trước khi đọc chữ |
| 1 | [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale#2. Quyết định và đề xuất\|Rationale 07 §2]] | Duyệt hay không từng điểm E3 → E13 |
| 2 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#9. Khi từng thành phần hỏng\|Walkthrough §9]] | Hành vi lỗi có chấp nhận được không |
| 3 | [[technical-documents/sdd/01-edge-security-resilience\|SDD Edge]] | Con số; mọi số chưa có ✅ là ước tính |

Điểm đáng phản biện nhất: E3 (hai lớp token), E4 (`revoked:ready`), E7 (breaker tự viết theo instance), E9 (tắt self-preservation).

## 2. Design nào dùng gì

| Design | Phần |
|---|---|
| D08 | Edge Security View, Walkthrough §2, §12 |
| D09, D12, D13 | Walkthrough §6; SDD §6, §9 |
| D10, D11 | Walkthrough §4.3, §7.2, §8 |
| D14 | Walkthrough §6 → §8 (Mermaid là nháp, vẽ lại bằng Excalidraw) |
| D15 | Walkthrough §4, §9; SDD §7, §10; PLAN-M2-01 PQ-118 theo (a) |
| D17 | Walkthrough §13, Rationale §4, §5 |

## 3. Nội dung soạn cho PR #3, chờ gửi

- **Quota:** PP đề xuất chia 5 MiB/s của contract cho 7 principal (SDD §8). Quota theo principal tính cả `pp.*`, còn contract ước tính theo luồng search. CP giữ trần 5 MiB/s cho tổng, hay tách phần `rs.*`?
- **Chiều CP → PP:** PP đề xuất 1 MiB/s cho lưu lượng `rs.*` của CP. CP có tách principal cho `rs.*` không?
- **PP-API-01:** contract chưa có mã `503` riêng. PP đề xuất `LOCATIONS_UNAVAILABLE`, `retryable = true`.

## 4. Kiểm thiết kế

| Kiểm | Kết quả |
|---|---|
| Contract `05b3393` so với bản D06 ghim `5e71144` | Phần D07 dùng không đổi; chỉ đổi `README.md` và `04-cross-ecosystem-pms.md` |
| Số PostgreSQL, Redis, instance | Không đổi so với D03, D05 |
| Đo timeout, quota, failover | **Chưa đo**, thuộc GĐ2 và drill T01 → T04, T07 |
| Prompt Bách xem trước (DoD #78) | [CẦN ĐIỀN] |

## 5. Kết quả review (2026-11-28, PQ-61)

| Điểm | Kết quả |
|---|---|
| E3, E6 → E10, E12, E13, con số mặc định, index `refresh_token (revoked_at)` | ✅ Theo đề xuất (Bách, Minh giao Tran Dinh Hai chốt; con số đo ở GĐ2; index ghi ở field guide Account, hình ERD v0.2.1 không vẽ index) |
| E4 | ✅ Giữ đề xuất. Bách, Minh đề nghị chỉ xóa token ở client; Tran Dinh Hai giữ E4 vì PP-LOGIN-M03, M04 (Medium) bắt thu hồi JWE bằng một Redis riêng khi logout. Frontend vẫn bỏ token khỏi bộ nhớ khi logout (E2) |
| E5 | ✅ Theo đề xuất: xoay vòng refresh token và phát hiện dùng lại, đúng thực hành tốt của OAuth 2.0 Security BCP (RFC 9700). Cấu hình ở SDD Edge §6 |
| E11 | ✅ CP đồng ý 2026-11-28 (K75) |

Việc còn lại cho người khác: Minh bỏ nhãn "đề xuất D07 (PQ-61)" ở D08, D10, D11, D14 khi cập nhật lần tới (AGENTS §6.6).

## 6. Đề nghị cập nhật sau Forum D04 (2026-11-29)

Giảng viên đã trả lời PQ-02, PQ-04, đúng giả định ([[assignment-requirements/forum-qna/discussion-04/03-interpretation|Forum D04]]). Không đổi thiết kế. Các chỗ sau còn ghi "chờ thầy" hoặc "giả định", đề nghị owner cập nhật:

| Tài liệu (owner) | Đề nghị |
|---|---|
| D05 walkthrough, dòng PQ-04 (Tran Nhat Minh) | Đổi "Giả định, ⏳ không chặn" thành ✅ giảng viên xác nhận (Forum D04) |
| D01 anomalies A08, A10 và §2 (Luong Chi Bach) | "Đã hỏi, chờ thầy" thành ✅ giảng viên xác nhận (Forum D04) |
| D01 index, ma trận truy vết (dòng BE-M07, BE-M08), lecturer messages (Luong Chi Bach) | Bỏ "chờ Q-04", "chờ thầy" |
| Report M1, chương 02 Assumptions (Luong Chi Bach) | PQ-02, PQ-04 viết như requirement đã làm rõ, trích Forum D04; không viết "assumption, awaiting lecturer confirmation" |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Walkthrough]]
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-05-d06-messaging-integration/00-index|HO-M1-05 D06]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-01-api-contract-pp-side/00-index|HO-M1-01 API Contract]]
