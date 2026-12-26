---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-12 - Access token và refresh token có những trạng thái nào?

> [!abstract] TL;DR
> Access token có 3 trạng thái: ACTIVE, EXPIRED, REVOKED. Refresh token có thêm ROTATED, vì mỗi lần refresh nó được đổi lấy token mới. Hai lỗi RC-01 đều là token vẫn ACTIVE ở chỗ không nên có.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-11-client-rc-01|QA-11]]

**PR:** [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4), [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-12-token-states.excalidraw]]

## 2. Access token

Không lưu trong database. Gateway suy ra trạng thái mỗi khi nhận request.

| Trạng thái | Nghĩa | Gateway biết bằng cách nào | Trả lời |
|---|---|---|---|
| `ACTIVE` | Dùng được | Chữ ký đúng, chưa quá 15 phút, không có dấu thu hồi | Cho qua |
| `EXPIRED` | Hết 15 phút | Đọc giờ hết hạn ghi trong token | `401 TOKEN_EXPIRED`, web tự refresh |
| `REVOKED` | Bị hủy trước hạn | Redis có dấu `revoked:{jti}` (hủy một token) hoặc `revoked:sid:{familyId}` (hủy cả phiên) | `401 TOKEN_REVOKED` hoặc `SESSION_REVOKED`, phải đăng nhập lại |

## 3. Refresh token

Lưu trong bảng `refresh_token` của Account. Không có cột trạng thái, mà suy ra từ ba cột:

| Trạng thái | Cột cho biết | Đem đi refresh thì sao |
|---|---|---|
| `ACTIVE` | `revoked_at` và `replaced_by_id` đều trống, chưa quá `expires_at` | Được cấp access token mới và refresh token mới |
| `ROTATED` | `replaced_by_id` có giá trị | Trong 10 giây: `409`, thử lại. Sau 10 giây: coi là token bị trộm, hủy cả phiên |
| `REVOKED` | `revoked_at` có giá trị | `401`, phải đăng nhập lại |
| `EXPIRED` | Quá `expires_at`, 7 ngày từ lúc đăng nhập | `401`, phải đăng nhập lại |

Các token sinh ra từ một lần đăng nhập có chung `family_id`, tức là chung một phiên.

## 4. Ví dụ một phiên bình thường

A1, A2 là access token. R1, R2 là refresh token.

| Lúc | Chuyện gì | Access token | Refresh token |
|---|---|---|---|
| 9:00 | Đăng nhập | A1 `ACTIVE` | R1 `ACTIVE` |
| 9:15 | Hết 15 phút | A1 `EXPIRED` | R1 `ACTIVE` |
| 9:16 | Bấm một nút, web tự refresh | A1 `EXPIRED`, A2 `ACTIVE` | R1 `ROTATED`, R2 `ACTIVE` |
| 9:20 | Đăng xuất | A2 `REVOKED` | R1 và R2 `REVOKED` |

Trong một phiên, mỗi lúc chỉ nên có **một refresh token `ACTIVE`**. Đăng xuất xong thì không còn cái nào.

## 5. Hai lỗi RC-01 nhìn theo trạng thái

### 5.1. Account RC-01: đăng xuất trùng lúc refresh

| Bước | R1 | R2 |
|---|---|---|
| Trước khi refresh | `ACTIVE` | Chưa có |
| Refresh ghi xong nhưng chưa commit | `ROTATED` | `ACTIVE`, bên đăng xuất **chưa nhìn thấy** |
| Đăng xuất hủy phiên | `REVOKED` | Bị bỏ sót |
| Kết quả | `REVOKED` | **Vẫn `ACTIVE`**, đáng lẽ `REVOKED` |

Chi tiết: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-09-account-rc-01|QA-09]].

### 5.2. Client RC-01: hai tab, hai tài khoản

| Bước | Tab 1 (màn hình A) | Cookie chung | Tab 2 (màn hình B) |
|---|---|---|---|
| Tab 1 đăng nhập A | A1 `ACTIVE` | RA1 `ACTIVE` | Chưa mở |
| Tab 2 đăng nhập B | A1 `ACTIVE` | RB1 `ACTIVE` (RA1 bị thay khỏi trình duyệt) | B1 `ACTIVE` |
| Tab 1 hết 15 phút | A1 `EXPIRED` | RB1 `ACTIVE` | B1 `ACTIVE` |
| Tab 1 refresh | **B2 `ACTIVE`** | RB1 `ROTATED`, RB2 `ACTIVE` | B1 `ACTIVE` |

Ở lỗi này **mọi trạng thái đều hợp lệ**, nên server không phát hiện được. Cái sai là B2 nằm trong tab đang hiện A. Chi tiết: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-11-client-rc-01|QA-11]].

## 6. Xem trong code

| Việc | File | Repo |
|---|---|---|
| Tạo, đổi, hủy refresh token | `auth/SessionService.java:217`, `:283`; `repository/SessionRepository.java:55`, `:66` | Account |
| Ghi dấu thu hồi vào Redis | `auth/RevocationWriter.java:44`, `:49` | Account |
| Kiểm access token | `edge/EdgeFilter.java:183`, `edge/RevocationStore.java:50` | Gateway |
| Gặp `TOKEN_EXPIRED` thì refresh | `src/http/HttpUtil.ts:93` | Client |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines (SM-03 Refresh token)]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge, Security và Resilience]] mục 5 đến 7
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
