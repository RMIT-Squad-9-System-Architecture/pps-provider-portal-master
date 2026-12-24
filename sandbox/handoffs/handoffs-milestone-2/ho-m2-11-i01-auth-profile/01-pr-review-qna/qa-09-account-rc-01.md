---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-09 - RC-01 của Account: vì sao đăng xuất có thể sót phiên?

> [!abstract] TL;DR
> Đăng xuất và refresh chạy trùng lúc thì lệnh đăng xuất không thấy token vừa tạo, nên không hủy nó. Sửa bằng cách đổi `lockForChildren` thành `lockForUpdate` ở một dòng, để đăng xuất chờ refresh xong.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-08-discovery-module-flow|QA-08]]

**PR:** [pps-account-service#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-09-account-rc-01.excalidraw]]

T1 là refresh token cũ, T2 là token mới mà refresh vừa tạo. Hai token thuộc cùng một phiên (`family_id`).

## 2. Luồng code

Đường dẫn tính từ `src/main/java/com/roomscanner/pps/account/`.

| | Tab A: refresh | Tab B: đăng xuất |
|---|---|---|
| API | `POST /refresh`, `auth/AuthController.java:59` | `POST /logout`, `auth/AuthController.java:64` |
| Service | `refresh()`, `auth/SessionService.java:217` | `logout()`, dòng 283, gọi `revokeInShard()`, dòng 339 |
| Khóa dòng tài khoản | `lockForChildren()`, dòng 262 | `lockForChildren()`, dòng 341 |
| Ghi database | `insertRefresh()` tạo T2, dòng 263; `markReplaced()` đánh dấu T1 đã thay, dòng 265 | `revokeFamily()` hủy mọi token của phiên, dòng 342 |

Lỗi xảy ra khi `revokeFamily()` chạy sau `markReplaced()` nhưng trước khi refresh commit. PostgreSQL chỉ cho một câu lệnh thấy dữ liệu đã commit lúc câu lệnh bắt đầu, nên `revokeFamily()` không thấy T2.

## 3. So sánh hai method

Cả hai nằm ở `repository/AccountRepository.java` và chỉ khác nhau loại khóa:

```java
public int lockForUpdate(String shard, UUID id) {      // dòng 86
    return lock(shard, id, "FOR NO KEY UPDATE");
}

public int lockForChildren(String shard, UUID id) {    // dòng 91
    return lock(shard, id, "FOR SHARE");
}
```

| | `lockForChildren()` | `lockForUpdate()` |
|---|---|---|
| Loại khóa | `FOR SHARE`, nhiều bên giữ cùng lúc | `FOR NO KEY UPDATE`, mỗi lúc một bên |
| Ví như | Phòng đọc chung: ai cũng vào được | Phòng một chỗ: người sau đứng chờ |
| Gặp refresh đang giữ `FOR SHARE` | Vào luôn | Chờ refresh commit |
| Khi hủy token | Có thể sót T2 | Thấy đủ T1 và T2 |

## 4. Cách sửa

Sửa một dòng trong `revokeInShard()`, `auth/SessionService.java:341`:

```java
// Trước
this.accounts.lockForChildren(shard, providerId);
// Sau
this.accounts.lockForUpdate(shard, providerId);
```

| Câu hỏi | Trả lời |
|---|---|
| Có phải sửa `refresh()` không? | Không. Chỉ cần một bên dùng khóa riêng là hai bên phải chờ nhau |
| Nếu đăng xuất vào trước thì sao? | Refresh chờ. Sau đó `markReplaced()` thấy T1 đã bị hủy nên báo lỗi, và T2 không được lưu |
| Có làm chậm không? | Chỉ request cùng một tài khoản chờ nhau, thường rất ngắn |
| Cần test gì? | Chạy refresh và đăng xuất song song, rồi kiểm không còn token nào của phiên dùng được |

## 5. Hậu quả nếu không sửa

- **Vài chục phút đầu vẫn an toàn:** Redis giữ dấu `revoked:sid` và Gateway chặn access token của phiên. Dấu sống 16 phút và được ghi lại trong 16 phút đầu, nên còn tối đa khoảng 32 phút.
- **Sau đó phiên có thể mở lại:** T2 vẫn hợp lệ trong database tới khi hết hạn (tối đa 7 ngày). Ai giữ T2 thì dùng tiếp được.
- **Trình duyệt có còn giữ T2 không** tùy phản hồi nào về sau. Nếu phản hồi đăng xuất về sau thì cookie bị xóa, nếu phản hồi refresh về sau thì cookie T2 còn lại.
- **Trường hợp token bị đánh cắp** cũng dùng `revokeInShard()`. Kẻ trộm refresh đúng lúc hệ thống hủy phiên thì có thể giữ được phiên.

> [!warning] Chưa tái hiện
> Kết luận này suy ra từ việc đọc code và cách PostgreSQL khóa dòng, chưa chạy thử. Hai việc phải trùng nhau trong tích tắc nên lỗi hiếm. Mức 🔴 vì đây là lỗi bảo mật.

Comment gốc: RC-01 trong [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/05-pps-account-service-pr-4|review Account#4]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-12-token-states|QA-12 Trạng thái của token]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge, Security và Resilience]]
