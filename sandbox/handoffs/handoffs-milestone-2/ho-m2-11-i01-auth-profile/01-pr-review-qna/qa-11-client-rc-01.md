---
id: HO-M2-11
tags: [handoffs, milestone-2, code-review, qna, pps]
domain: I01
created: 2026-12-24
updated: 2026-12-24
---
# 💬 QA-11 - RC-01 của Client: vì sao mở hai tab hai tài khoản lại gửi nhầm?

> [!abstract] TL;DR
> Các tab dùng chung một cookie đăng nhập. Tab cũ refresh bằng cookie của tài khoản mới, nhận token của người khác mà không kiểm lại, rồi gửi tiếp thao tác đang dở. Sửa bằng cách so `providerId` trước khi nhận token.

**Điều hướng:** ⬆ [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/00-index|PR Review QnA]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/01-qna-log|QnA Log]] · ← Prev [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-10-account-rc-02|QA-10]]

**PR:** [pps-provider-client#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8) · **Người hỏi:** Luong Chi Bach · **Người trả lời:** Claude

## 1. Sơ đồ

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-11-client-rc-01.excalidraw]]

> [!tip] Cách nhớ
> Access token là **thẻ từng tab cầm**, 15 phút hết hạn. Cookie là **chìa khóa để chung ở quầy**, cả trình duyệt chỉ có một. Tab 2 đăng nhập B là đổi chìa ở quầy. Tab 1 hết thẻ, ra quầy lấy chìa mới mà không để ý đó là chìa của B.

## 2. Hai thứ cần phân biệt

| | Access token | Refresh cookie |
|---|---|---|
| Nằm ở đâu | Bộ nhớ của từng tab | Trình duyệt, **mọi tab dùng chung** |
| Sống bao lâu | 15 phút | Tối đa 7 ngày |
| Dùng để | Gọi API | Xin access token mới |

## 3. Luồng từng bước

### 3.1. Lúc bình thường (chỉ một tài khoản)

Người dùng bấm đổi logo khi token đã hết hạn. Mọi thứ dưới đây chạy tự động, người dùng không thấy gì.

| Bước | Chuyện gì xảy ra | Code |
|---|---|---|
| 1 | Web gửi file logo kèm token A1 | `http/HttpUtil.ts:83`, `:86` |
| 2 | Gateway thấy A1 hết hạn, trả `401 TOKEN_EXPIRED` | Repo Gateway |
| 3 | Web nhận ra mã lỗi này và đi xin token mới | `http/HttpUtil.ts:93` |
| 4 | Web gọi `POST /auth/refresh`, trình duyệt tự kèm cookie A | `security/sessionService.ts:48` |
| 5 | Account trả token A2, `providerId = A` và cookie A mới | Repo Account, `SessionService.refresh()` |
| 6 | Web cất A2 thay cho A1 | `security/useSessionBootstrap.ts:21` |
| 7 | Web gửi lại đúng request ở bước 1, lần này kèm A2 | `http/HttpUtil.ts:94` |
| 8 | Account đọc token, thấy là A, lưu logo cho A | Repo Account, `ProviderController.java:32` |

### 3.2. Lúc bị lỗi (hai tab, hai tài khoản)

![[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-11-client-rc-01-steps.excalidraw]]

Các bước giống hệt 3.1, chỉ khác **cookie lúc này là của B**:

| Bước | Lúc bình thường | Lúc bị lỗi |
|---|---|---|
| 4 | Gửi kèm cookie A | Gửi kèm **cookie B**, vì tab 2 đã đăng nhập B |
| 5 | Nhận token A2, `providerId = A` | Nhận **token B2, `providerId = B`** |
| 6 | Cất A2, đúng người | Cất B2 vào tab của A. **Code có `providerId = B` trong tay nhưng không so** |
| 7 | Gửi lại kèm A2 | Gửi lại kèm **B2** |
| 8 | Lưu logo cho A | Lưu logo của A **vào tài khoản B** |

### 3.3. Vì sao server không chặn được

Request đổi logo là `PUT /providers/me/logo`. Chữ `me` nghĩa là "chủ của token này", trong request không ghi tên tài khoản. Server nhận token B2 hợp lệ nên hiểu là B muốn đổi logo của B. Chỉ tab 1 biết người dùng đang nhìn màn hình của A, nên phải kiểm ở phía web, ngay bước 6.

## 4. Cách đọc luồng theo module

Đường dẫn tính từ `src/`. Đọc theo thứ tự này:

| Thứ tự | File | Tầng | Việc | Dòng cần xem |
|---|---|---|---|---|
| 1 | `components/profile/ui/ProfileHome.tsx` | UI | Nút đổi logo | 85 |
| 2 | `components/profile/hook/useProfile.ts` | Hook | Gọi service, hiện thông báo | 49 |
| 3 | `components/profile/service/profileService.ts` | Service | Gửi `PUT /providers/me/logo` | 32 |
| 4 | `http/HttpUtil.ts` | Dùng chung | Gắn token (77), gặp `TOKEN_EXPIRED` thì refresh rồi gửi lại (93) | 75 đến 104 |
| 5 | `security/useSessionBootstrap.ts` | Dùng chung | Nhận token mới. **Lỗi ở đây** | 18 đến 26 |
| 6 | `security/sessionService.ts` | Dùng chung | Gọi `/auth/refresh` kèm cookie | 29, 48 |
| 7 | `state/sessionSlice.ts` | State | Cất token, `providerId`, email | 26 và 32 |

Quy tắc chung của repo: mỗi tính năng có `ui` → `hook` → `service`, rồi tất cả đi qua `http/HttpUtil.ts`. Muốn hiểu một nút bấm thì lần theo đúng chuỗi đó.

## 5. Dòng gây lỗi

```ts
// security/useSessionBootstrap.ts
httpClient.setRefreshHandler(async () => {
  const result = await refreshSession();
  if (result.kind === 'ok') {
    // result.tokens có cả providerId, nhưng code chỉ lấy accessToken
    store.dispatch(accessTokenRenewed(result.tokens.accessToken));
    return true;   // HttpUtil hiểu là "gửi lại request đi"
  }
```

`accessTokenRenewed` chỉ thay token. `providerId` và email trong tab vẫn là của A, nên màn hình không đổi.

## 6. Thao tác nào bị ảnh hưởng

| Thao tác ở tab 1 | Kết quả |
|---|---|
| Đổi hoặc xóa logo | ❌ Áp vào tài khoản B |
| Tạo mới (chi nhánh, phòng, gói giảm giá), bật tự gia hạn PMS | ❌ Có thể áp vào B, vì request không mang mã tài khoản. Chưa thử |
| Xem dữ liệu | ❌ Tải dữ liệu của B trong khi tab vẫn mang tên A |
| Lưu hồ sơ | 🟡 Thường bị chặn: form gửi kèm số điện thoại của A, server trả `PHONE_TAKEN` |
| Sửa chi nhánh, phòng của A | Đáng lẽ bị từ chối vì không thuộc B. Chưa kiểm |

Đây không phải lỗ hổng để người lạ vào tài khoản: người dùng đã đăng nhập cả hai. Đây là lỗi **ghi nhầm dữ liệu**.

## 7. Cách sửa

```ts
if (result.kind === 'ok') {
  if (result.tokens.providerId !== store.getState().session.providerId) {
    store.dispatch(sessionClosed());   // tab này đang là tài khoản khác
    return false;                      // không gửi lại request
  }
  store.dispatch(accessTokenRenewed(result.tokens.accessToken));
  return true;
}
```

- **Không gọi `tellSignedOut()`** ở nhánh này, vì nó đóng luôn phiên ở tab 2 đang dùng đúng.
- Nên hiện thông báo để người dùng biết vì sao bị đưa về màn đăng nhập.
- Thêm test cho trường hợp refresh trả về `providerId` khác.

## 8. Đã kiểm thế nào

Viết một test tạm chạy trên code của PR (`d915fde`) với server giả, rồi xóa:

| Trường hợp | Kết quả |
|---|---|
| Code hiện tại | `PUT /providers/me/logo` được gửi lại bằng **token của B**, trong khi phiên của tab vẫn ghi A |
| Thêm phép so `providerId` | Không request nào được gửi bằng token của B |

Chưa thử trên trình duyệt thật với hai tab.

## 9. Các comment khác của PR này

| Mã | Mức | Nội dung ngắn |
|---|---|---|
| RC-02 | 🟡 | Web bỏ cuộc sau 15 giây, trong khi Gateway cho upload logo tới 30 giây |
| RC-03 | ⚪ | Đăng xuất không chờ refresh ở tab khác, dễ gây ra [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-09-account-rc-01\|QA-09]] |

Comment gốc: [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/07-pps-provider-client-pr-8|review Client#8]].

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-11-i01-auth-profile/01-pr-review-qna/qa-12-token-states|QA-12 Trạng thái của token]]
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge, Security và Resilience]]
