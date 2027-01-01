---
id: PLAN-M1-02
design: D09
tags: [planning, milestone-1, design-walkthrough, frontend, headless-component, pps]
aliases: [D09 Walkthrough, Frontend Architecture Walkthrough]
status: proposed
created: 2026-11-25
---
# 🖥️ D09 - Walkthrough Frontend Architecture & Container

> [!abstract] Tóm tắt
> Frontend là một **React SPA kiểu headless**: 7 gói tính năng (mỗi gói có UI, hook, service), một lớp **headless** dùng chung không biết nghiệp vụ, state toàn cục tách riêng, và **một** lối ra backend là `HttpUtil` → API Gateway. Phần ✅ là D07 E2 (nơi giữ token); **F1 → F10 team duyệt 2026-11-28** (PQ-58). Sơ đồ chính thức: [[technical-documents/c4/03-container-frontend|C4 L2 - Frontend Container]]. Lý do: [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index|D09 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge & Security]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/00-index|D12 FE Business Component]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào]] |
| 2 | [[#2. Vẽ frontend ở mức nào]] |
| 3 | [[#3. Các khối và quy tắc phụ thuộc]] |
| 4 | [[#4. Bốn tầng trong một gói]] |
| 5 | [[#5. Headless cho FE-U01, FE-U02]] |
| 6 | [[#6. State nằm ở đâu]] |
| 7 | [[#7. Phiên đăng nhập trên frontend]] |
| 8 | [[#8. HttpUtil và lỗi]] |
| 9 | [[#9. Màn hình, gói và API]] |
| 10 | [[#10. Độ phủ requirement và thay đổi truy vết]] |
| 11 | [[#11. Tác động tới các design sau]] |
| 12 | [[#12. Chuẩn bị vấn đáp]] |

## 1. Đầu vào

| Nguồn | Dùng gì | Trạng thái |
|---|---|---|
| ARCH-D01, ARCH-D05, ARCH-D06 | Đúng **một** frontend container diagram; ghi trách nhiệm, công nghệ, kênh | Requirement |
| FE-L01 → L05, FE-U01, FE-U02; FE-M01 → M03, FE-S02, FE-S03 còn hiệu lực | Tầng, headless, package tách file, utility / config riêng, class HTTP helper | Requirement |
| Common §5 | Frontend và backend deploy riêng; frontend dựa trên React | Requirement |
| D03 | `provider_web_app` là React SPA, chỉ gọi Gateway | ✅ PQ-17 |
| [[technical-documents/sdd/01-edge-security-resilience\|SDD Edge]] (D07) | E2 nơi giữ token ✅; cookie, mã lỗi, rate limit 📝 | ✅ (PQ-61, 2026-11-28) |
| [[design-rationales/geography-design-rationales/03-administrative-division-model\|Geo Model]] | `CountryAddressPolicy` bản TypeScript | Đề xuất S1-02 |
| D05 §7.1, PQ-51 | Tên chữ Latin hoặc Thái | ✅ bộ chữ · ✅ luật chi tiết (PQ-48) |
| [[design-rationales/frontend-design-rationales/01-ui-styles-rationale\|UI Styles]] | Flat Design, Bento Grid | Đề xuất |
| [[knowledge/w3/04-frontend-architecture-styles\|W3]] | Cách thầy vẽ C4 frontend headless | Kiến thức khóa học |

CL-01, Forum D01 → D04 không có điểm nào riêng cho frontend của PP.

## 2. Vẽ frontend ở mức nào

Theo C4 chuẩn, SPA là **một** container: mọi module chạy chung một tiến trình trình duyệt. Vẽ như vậy thì container diagram chỉ có một hộp và không thể hiện được kiến trúc mà ARCH-D01 đòi.

**F1 (đề xuất): mỗi nhóm module React là một container**, theo slide W3 (slide 11, 16) và cùng cách với team CP (`c4-rules/02-c4-level-rules` §2.3 trong repo CP). [[c4-rules/01-c4-modeling-rules#2. Định nghĩa và rule mô hình hóa|C4 Rules]] đã dùng đúng ngoại lệ này cho modular monolith ("every module as its own Container, even when modules share one process ... the course's diagram boundary"). Rule "một container diagram chung FE + BE" trong cùng note nhường ARCH-D01, vì đề bài đòi **một** BE và **một** FE. Cả hai điểm ghi rõ trên hình và trong note C4 (c4-rules/01 §7).

## 3. Các khối và quy tắc phụ thuộc

![[technical-documents/c4/03-container-frontend.excalidraw]]

| Khối                               | Được gọi                                                                                                                 | Không được                                                |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------- |
| Main, Browser Router, Page, Layout | Dựng cây giao diện                                                                                                       | Gọi service, gọi backend                                  |
| Security                           | Chặn trang, mở phiên, refresh, logout                                                                                    | Chứa nghiệp vụ                                            |
| 7 gói Business Components          | Headless, Reusable, Utility, State (qua hook), HttpUtil (qua service), Assets                                            | Import gói khác                                           |
| Headless Components                | Không gọi gì ngoài hàm và template **được truyền vào**                                                                   | Import service, State, gói nghiệp vụ, Reusable            |
| Reusable Components                | Headless (hành vi của nút, ô nhập, hộp thoại; truyền qua props, [[technical-documents/c4/07-component-headless\|C4 07]]) | Biết nghiệp vụ, gọi service                               |
| State Management                   | Không gọi gì                                                                                                             | Gọi backend, lưu xuống đĩa                                |
| HttpUtil                           | URL Config, API Gateway                                                                                                  | Import Security hay State; nhận hàm lấy token qua tham số |
| Utility                            | Không gọi gì                                                                                                             | Giữ state                                                 |
| Locale Messages                    | Không gọi gì; chỉ UI của gói đọc qua hook `useT`                                                                         | Chứa logic; bị Headless hay Reusable import               |

Hai gói không import nhau. Cần dữ liệu chung thì qua State; cần ghép màn hình thì **Page** ghép. **Bổ sung 2026-12-20 ([[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/05-pending-questions/02-closed-history|PQ-1905]]):** Layout cũng ghép được, chỉ cho chuông thông báo: chuông cộng số booking chờ duyệt (Booking), nhắc gói PMS (PMS), đánh giá 7 ngày qua (Rating) từ API sẵn có; không có API `/notifications`. Hook không đọc Locale Messages: thông báo mang mã khóa, Layout dịch (PQ-1903). Lint chặn import chéo gói và Page, Layout gọi service (PQ-1906).

**Bổ sung 2026-12-30 (S5-54, chờ review):** Layout cũng chạy hook xác nhận thanh toán của PMS (`usePaymentConfirmation`), vì việc hỏi kết quả phải tiếp tục khi provider rời trang PMS và dừng khi hết phiên. Cùng hook đó làm mọi nơi hiện gói đọc lại mỗi 15 s khi có thanh toán đang chờ, nên chuông không giữ bộ hẹn giờ. Layout chỉ gọi hook qua mặt công khai của gói PMS, không gọi service.

**Đa ngôn ngữ (F11, 2026-12-01, chờ review):** ngôn ngữ ở đầu URL (`/th/bookings`), Browser Router đọc nó; nhãn `en`, `vi`, `th` nằm ở Locale Messages; headless nhận chữ đã dịch qua props. Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design|D09 i18n]].

```mermaid
flowchart TB
    PG["Page"] --> BIZ["Business Components<br/>UI, hook, service"]
    BIZ --> HL["Headless Components"]
    BIZ --> RE["Reusable Components"]
    RE --> HL
    BIZ --> ST["State Management"]
    BIZ --> HT["HttpUtil"]
    HT --> GW["API Gateway"]
    HL -. "chỉ gọi hàm được truyền vào" .-> BIZ
    style HL fill:#1F618D,stroke:#154360,color:#ffffff
    style BIZ fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style ST fill:#6C3483,stroke:#4A235A,color:#ffffff
    style HT fill:#935116,stroke:#6E2C00,color:#ffffff
    style GW fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 4. Bốn tầng trong một gói

```text
src/
├── main/  router/  security/  layout/  pages/  state/  http/  config/  util/  assets/
├── headless/    action-button/  form-field/  table/  confirm/
├── reusable/    button/  text-field/  data-table/  dialog/
└── components/
    └── booking/
        ├── ui/        BookingWorkflow.tsx  BookingRow.tsx  booking.css
        ├── hook/      useBookingWorkflow.ts
        ├── service/   bookingService.ts
        └── model/     booking.types.ts
```

| Tầng | Làm | Không làm | Requirement |
|---|---|---|---|
| UI | Render, nhận thao tác | Gọi service, gọi backend | FE-L02 |
| Hook | Điều phối, đọc / ghi State, gọi service | Render | FE-L03 |
| Service | Gọi `HttpUtil`, đổi DTO sang model | Giữ state, render | FE-L04 |
| State | Store, kiểu dữ liệu chung, cách cập nhật | Gọi backend | FE-L05 |

Mỗi gói tách file UI, hook, service, CSS (FE-M02, FE-M03).

## 5. Headless cho FE-U01, FE-U02

FE-U01 đòi headless cho ít nhất **2 phần tử UI chung** và **2 component nghiệp vụ** có chung template hoặc hành động.

| Headless | Hành vi dùng lại | Phần tử UI chung (FE-M01) | Component nghiệp vụ dùng (FE-M02) |
|---|---|---|---|
| `useActionButton` | Chặn bấm hai lần khi đang chờ, trạng thái lỗi, `aria-busy` | **Button** | Duyệt booking, archive phòng, lưu hồ sơ |
| `useFormField` | Giá trị, lỗi, nhãn gắn với ô, `aria-invalid` | **Label + TextField** | Form đăng ký, form branch |
| `useHeadlessTable` | Tải trang, sắp xếp, chọn dòng, phân trang keyset, tải lại, trạng thái rỗng / lỗi | DataTable | **Danh sách booking** và **danh sách phòng** (hai component tính vào FE-U01) |
| `useConfirm` | Mở, đóng, giữ focus, chờ kết quả | Dialog | Hủy booking, archive phòng |

Tùy biến theo ngữ cảnh: component nghiệp vụ truyền **hàm tải dữ liệu**, **hành động trên dòng** và **template hiển thị**. Danh sách booking vẽ dòng có huy hiệu trạng thái và tiền; danh sách phòng vẽ thẻ có ảnh; cùng một `useHeadlessTable`. Chi tiết ở D12, D13.

**F8:** headless **không** import service. Nó nhận `loadPage(query, signal)` qua tham số. Nhờ vậy test không cần backend, và đổi API không chạm headless.

## 6. State nằm ở đâu

| Loại dữ liệu | Nơi giữ | Vì sao |
|---|---|---|
| Phiên: access token, `providerId`, trạng thái | State `session`, **chỉ trong bộ nhớ** | E2; Layout, Security cần |
| Tóm tắt provider, danh sách city | State `provider`, `reference` | Nhiều màn hình dùng, ít đổi |
| Thông báo chung | State `notices` | Layout hiện, gói nào cũng phát |
| Đơn PayPal đang chờ kết quả, có thanh toán đang được xác nhận hay không, và số lần gói PMS đổi (2026-12-30, S5-54) | State `pms`, chỉ bộ nhớ, đơn bị bỏ khi hết phiên | Layout chạy việc xác nhận; chuông và trang PMS cùng đọc lại gói |
| Danh sách booking, phòng, rating, form đang nhập | Hook của gói đó | Chỉ một màn hình dùng; tránh dữ liệu cũ trong store |
| Bộ lọc, trang đang xem | URL | Chia sẻ link, nút Back đúng |
| `code_verifier`, `state` của SSO | `sessionStorage`, xóa ngay khi dùng | Phải sống qua lần chuyển sang Google; không phải token |

Không dùng thư viện lưu store xuống đĩa. Redux DevTools tắt ở bản production.

## 7. Phiên đăng nhập trên frontend

### 7.1. Mở trang

```mermaid
sequenceDiagram
    autonumber
    participant B as Trình duyệt
    participant S as Security
    participant H as HttpUtil
    participant G as API Gateway
    B->>S: Mở trang cần đăng nhập
    S->>H: refresh() vì bộ nhớ chưa có token
    H->>G: POST /auth/refresh kèm cookie HttpOnly
    alt 200
        G-->>H: access JWE, cookie mới
        S->>S: lưu session, hiện trang
    else 401
        S->>B: về trang đăng nhập, nhớ URL cũ
    else 503
        S->>B: báo tạm gián đoạn, nút thử lại
    end
```

`503` **không** đưa về trang đăng nhập: cookie vẫn còn, người dùng chưa bị đăng xuất.

### 7.2. Nhiều tab (F5)

Các tab dùng chung cookie nhưng mỗi tab có access token riêng. Hai tab refresh cùng lúc sẽ gửi cùng một refresh token.

| Lớp bảo vệ | Cách làm |
|---|---|
| Trong một tab | Một promise refresh dùng chung cho mọi request đang chờ |
| Giữa các tab | `navigator.locks` để chỉ một tab refresh tại một thời điểm; tab sau gửi cookie mới nhất |
| Vẫn lọt | Backend trả `409 REFRESH_IN_PROGRESS` (E5), FE chờ ngắn rồi thử lại, tối đa 3 lần |
| Logout | `BroadcastChannel` `pps.auth` gửi `signed-out`, các tab khác xóa phiên |
| Đổi tài khoản (Tran Nhat Minh 2026-12-25) | Tab mở phiên gửi trên cùng kênh `{ type: 'session-opened', providerId }` (không có token hay email). Tab đang đăng nhập bằng provider khác tự đóng phiên tại chỗ và báo `accountChanged`: không gọi logout, không gửi `signed-out`, nên tài khoản mới vẫn đăng nhập. Tab đó không nhớ trang đang mở cho lần đăng nhập sau, xóa tên và logo đã tải, và thông báo chỉ tự tắt khi tab đang hiện. Một request chỉ được gửi lại (sau refresh, hay `GET` gặp `503`) khi người đang đăng nhập vẫn là người lúc gửi lần đầu |
| Refresh trả `providerId` khác | Lớp dự phòng khi tin không tới: tab tự đóng như trên và **không** gửi lại request đang chờ, để request đó không ghi vào tài khoản kia |

### 7.3. Đăng nhập Google

FE tạo PKCE và `state`, chuyển sang Google; khi quay về, FE kiểm `state` rồi gửi `code` cho `/auth/sso/google`. FE **không** giữ token của Google. Tài khoản chưa có thì Account yêu cầu bổ sung trường (PP-REG-U02), FE hiện form không có ô mật khẩu.

## 8. HttpUtil và lỗi

`HttpUtil` là **class** REST dùng chung: `get`, `post`, `put`, `patch`, `delete`, có header và body (FE-S03).

| Việc | Cách làm |
|---|---|
| Gắn token | Nhận hàm `getAccessToken` khi khởi tạo, không import Security |
| `X-Request-Id`, `X-PP-Client` | Gắn mọi request (SDD Edge §3, §6) |
| `401 TOKEN_EXPIRED` | Refresh một lần rồi gọi lại đúng một lần; an toàn vì Gateway từ chối trước khi tới service |
| `429` | Tôn trọng `Retry-After`; chỉ tự thử lại với `GET` |
| `503`, mất mạng | `GET` thử lại một lần; thao tác ghi thì không |
| `504 OUTCOME_UNKNOWN` | Không gửi lại; hook đọc lại trạng thái |
| Hủy | Rời trang thì hủy request đang chờ |
| Kết quả | Mọi lỗi thành một `ApiError { code, status, retryable, retryAfter, details, requestId }` |

Bảng mã lỗi và cách hiển thị: [[technical-documents/sdd/01-edge-security-resilience#9. Mã lỗi|SDD Edge §9]]. **Không bao giờ** hiện "sai mật khẩu" cho mã `503` (PP-LOGIN-U06).

**Cập nhật danh sách booking (F9):** hỏi lại mỗi 15 s khi tab đang hiện, dừng khi tab ẩn, tải lại ngay sau khi duyệt hoặc hủy. Không có requirement nào đòi thời gian thực cho phía provider; 4 request mỗi phút rất xa ngưỡng RL-6.

## 9. Màn hình, gói và API

| Gói | Màn hình | API qua Gateway | Service | Requirement |
|---|---|---|---|---|
| Auth | Đăng ký, kích hoạt, đăng nhập email / phone, Google, quên mật khẩu | `/auth/**` | Account | PP-REG-*, PP-LOGIN-* |
| Profile | Hồ sơ, logo, trạng thái gói PMS (Page ghép từ gói PMS) | `/providers/**` | Account | PP-PROFILE-*, PP-PMS-S01 |
| Property | Branch, phòng, ảnh, tiện nghi, archive phòng; tìm phòng của mọi provider, xem rating và comment (CL-04) | `/branches/**`, `/rooms/**`, `/locations/**`; `/search/**`; `/ratings/**` | Catalogue; Search; Rating | PP-ROOM-S01 → S06, M01; PP-SEARCH-S02 |
| Discount | Gói giảm giá, chính sách từng phòng | `/discounts/**` | Catalogue | PP-DISCOUNT-S01 |
| Booking | Danh sách quy trình, duyệt, hủy, archive quy trình, trạng thái tiền | `/bookings/**` | Booking | PP-BOOK-S02, PP-ROOM-M02, PP-MONEY-S01, M03, U01 🎁 |
| Rating | Thống kê, review | `/ratings/**` | Rating | PP-RATING-* |
| PMS | Mua gói, trạng thái, chia sẻ phòng, rating đối tác | `/pms/**` | PMS Integration | PP-PMS-S01, S02 |

Không có màn hình cho PP-EVENT-* (chỉ Kafka, UI ở phía CP).

**Provider tìm phòng ([[assignment-requirements/clarifications/04-2026-11-30-room-search-requirement|CL-04]], 2026-12-01).** PP-SEARCH-S02 nay phục vụ hai client. Với provider, trang tìm phòng nằm trong gói Property (không thêm gói, nên C4 03 không thêm box): tìm theo city và bộ lọc như CP, ra danh sách provider kèm rating tổng, chọn một provider thì ra phòng của provider đó (cách hai bước của Forum D05). Comment là dữ liệu của CP nên chỉ tải khi mở một provider, qua `/ratings/**` (Rating hỏi CP bằng `rs.rating.reviews.*`). Danh sách dùng lại `useHeadlessTable` với template `RoomCard`. Không hiện dữ liệu riêng của tài khoản khác: chỉ các trường công khai mà Search đã trả cho CP. Rating tính theo provider, provider thấy phòng của mọi provider (PQ-70, chốt 2026-12-02).

**Trace một luồng (M1-P02), lễ tân duyệt booking:** Page → Booking UI → hook → `bookingService.approve` → HttpUtil → API Gateway → Booking Service → Booking DB. Lỗi `504` → hook gọi lại `GET` để đọc trạng thái thật.

**Kiểm ở cả hai phía** (bằng chứng PP-REG-M01 → M03): luật mật khẩu, email, phone, tên Latin / Thái, địa chỉ theo nước nằm ở Utility; backend kiểm lại toàn bộ.

## 10. Độ phủ requirement và thay đổi truy vết

| ID | Đáp ứng ở |
|---|---|
| ARCH-D01, D05, D06 | Sơ đồ [[technical-documents/c4/03-container-frontend\|03-container-frontend]]; §2, §3 |
| FE-L01 → L04 | §4 |
| FE-L05 | §6 |
| FE-S02, FE-S03 | Utility, URL Config tách riêng; `HttpUtil` §8 |
| FE-M01 → M03 | §4, §5, Reusable Components |
| FE-U01, FE-U02 | §5; chi tiết D12, D13 |
| FE-S01 (N-Tier) | Bị kiểu headless thay thế; các tầng vẫn giữ trong từng gói |
| PP-LOGIN-U01, U02, U06 | §7, §8 |
| PP-REG-M01 → M03 (bằng chứng FE + BE) | §9 |
| M1-P02 | §9 |

### Thay đổi truy vết để dán vào PR

| Hạng mục D01 | Đề xuất cập nhật |
|---|---|
| ARCH-D01 (phần FE) | Trỏ `technical-documents/c4/03-container-frontend` |
| FE-L01 → L05, FE-U01, FE-U02, FE-M01 → M03 | Thêm D09 §4 → §6 |
| FE-S02, FE-S03 | Thêm dòng nếu ma trận chưa có, trỏ D09 §8 |
| PP-LOGIN-U02, U06 | Thêm D09 §7, §8 (phía frontend) |

Câu hỏi còn mở: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] (PQ-58 đã chốt 2026-11-28).

## 11. Tác động tới các design sau

| Design | Phải làm |
|---|---|
| D12 | Phóng to **Booking Components**: UI, hook, service; hàng xóm giữ tên như sơ đồ này |
| D13 | Phóng to **Headless Components**, trọng tâm `useHeadlessTable`; không có service |
| D14 | Luồng bắt đầu từ Page → gói → HttpUtil → Gateway; mở trang, refresh, duyệt booking |
| D15 | nginx x 1 phục vụ file tĩnh ở Máy 3; file cấu hình URL lúc chạy; CSP |
| D16 | Frontend không có dữ liệu riêng để gộp |
| D17 | §12 và Rationale FE 02 §4, §5 |
| S2-10 | Đối chiếu tên với D12, D13 và BE container (D08) |

## 12. Chuẩn bị vấn đáp

| Question | Answer |
|---|---|
| A single-page app is one container in C4. Why do you draw many? | *"We follow the course convention, where each module group of the React app is drawn as a container. It is the same exception the course uses for a modular monolith. We state it on the diagram. At runtime they are one SPA."* |
| What makes it headless rather than just reusable? | *"A headless component owns behaviour and state but no markup and no business terms. The booking list and the room list share one table hook, and each passes its own loader, actions and template."* |
| Why does the headless table not call the API itself? | *"Then it would know about bookings. It receives a load function. Only the feature's service knows the URL, so changing an API never touches shared behaviour."* |
| Why not put all server data in Redux? | *"Most of it is used by one screen. Keeping it in the feature hook avoids stale copies. Redux holds only what several modules share."* |
| What happens when the user reloads the page? | *"The access token is lost because it is in memory. Security calls refresh with the HttpOnly cookie before showing the page. If refresh returns 503, we keep the user signed in and offer a retry."* |
| Two tabs refresh at once? | *"A browser lock lets one tab refresh at a time. If one still slips through, the backend answers 409 and the tab retries with the new cookie."* |
| Does the frontend talk to anything except the gateway? | *"Only page redirects to Google and PayPal, and public images from R2. All data goes through the gateway."* |
| Why polling for new bookings? | *"No requirement asks for real time on the provider side. Fifteen seconds is enough for a receptionist, and it needs no extra channel through the gateway."* |

## 🔗 Liên kết kiến thức
- [[technical-documents/c4/03-container-frontend|C4 L2 - Frontend Container]]
- [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]]
- [[knowledge/w3/04-frontend-architecture-styles|W3 Frontend Architecture Styles]]
- [[knowledge/w3/03-headless-component|W3 Headless Component]]
- [[knowledge/w3/06-interactive-c4-labs|W3 Interactive C4 Labs]]
