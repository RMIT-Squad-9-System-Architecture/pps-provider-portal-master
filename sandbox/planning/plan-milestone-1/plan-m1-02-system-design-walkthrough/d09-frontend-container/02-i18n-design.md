---
id: PLAN-M1-02
design: D09
tags: [planning, milestone-1, design-walkthrough, frontend, i18n, pps]
aliases: [D09 i18n, Frontend i18n Design, Đa ngôn ngữ frontend]
status: Draft
created: 2026-12-01
---
# 🌐 D09 - Đa ngôn ngữ (i18n) ở frontend

> [!abstract] Tóm tắt
> Provider Web App hiện chữ bằng **tiếng Anh, tiếng Việt và tiếng Thái**. Ngôn ngữ nằm ở **đầu URL** (`/th/bookings`), nhãn nằm trong ba file TypeScript `en.ts`, `vi.ts`, `th.ts` (container **Locale Messages** trên [[technical-documents/c4/03-container-frontend|C4 03]] v2.1). Chỉ làm ở client: backend không đổi vì đã trả **mã lỗi** chứ không trả câu chữ. Quyết định F11, Tran Dinh Hai đề xuất 2026-12-01 theo yêu cầu của Luong Chi Bach, chờ team review.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index|D09 Index]] · ← [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Walkthrough]] · [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Vì sao làm i18n]] |
| 2 | [[#2. Quyết định F11]] |
| 3 | [[#3. Một lượt mở trang]] |
| 4 | [[#4. Ví dụ]] |
| 5 | [[#5. Không dịch]] |
| 6 | [[#6. Tác động tới các phần khác]] |
| 7 | [[#7. Lựa chọn đã loại]] |
| 8 | [[#8. Trạng thái]] |

## 1. Vì sao làm i18n

| Câu hỏi | Trả lời |
|---|---|
| Có requirement không? | **Không có ID nào** trong SRS PP, Common Requirements, CL-01 → CL-04, Forum D01 → D08 nói về đa ngôn ngữ. Đây là phần mở rộng của team, report ghi là mở rộng, không gắn mã requirement |
| Vì sao vẫn làm | Provider ở Việt Nam và Thái Lan (shard `vn`, `th`); tên phòng đã được viết bằng chữ Thái (PQ-51). Lễ tân đọc giao diện bằng tiếng của mình thì thao tác nhanh và ít nhầm hơn |
| Lợi cho bài | Ví dụ cụ thể cho **extensibility**: thêm một ngôn ngữ chỉ là thêm một file, không đụng component (D17) |
| Người yêu cầu | Luong Chi Bach, 2026-12-01: "file tổng hợp label như `vi.ts`, `th.ts`; chỉ xử lý ở client, đặt thông tin trong URL (`/th/...`)" |

## 2. Quyết định F11

| Điểm | Quyết định | Vì sao |
|---|---|---|
| Ngôn ngữ | `en` (mặc định), `vi`, `th` | Demo và report bằng tiếng Anh; provider ở VN và TH |
| Ngôn ngữ nằm ở đâu | Đoạn đầu của URL: `/en/rooms`, `/vi/bookings`, `/th/discounts`. Browser Router đọc đoạn này trước khi chọn trang | Gửi hay lưu link vẫn giữ đúng ngôn ngữ; không cần state riêng |
| Vào `/` hoặc mã lạ | Chuyển tới ngôn ngữ đã chọn lần trước (lưu ở `localStorage`, chỉ là tiện ích của trình duyệt đó), nếu không có thì theo ngôn ngữ trình duyệt (`vi`, `th`), còn lại `en`. Mã không có trong danh sách (`/fr/...`) chuyển sang `/en/...` cùng đường dẫn | Không bao giờ hiện trang trắng |
| Đổi ngôn ngữ | Nút chọn ở Layout (header), đổi đoạn đầu URL và giữ phần còn lại | Không mất trang đang xem |
| File nhãn | `en.ts` là bản gốc; `vi.ts`, `th.ts` khai báo kiểu `Messages = typeof en`, nên **thiếu hay thừa khóa là lỗi lúc build**. Mỗi file tách thành một chunk, chỉ tải ngôn ngữ đang dùng | Không có nhãn thiếu lúc chạy; không tải cả ba ngôn ngữ |
| Cách dùng | Hook `useT()` ở tầng UI của từng gói trả hàm `t('booking.approve')`. Headless và Reusable **không** đọc Locale Messages: nhận chữ đã dịch qua props | Giữ luật tầng của D09 §3; headless vẫn không biết nghiệp vụ (F8, Forum D08) |
| Mã lỗi từ backend | `HttpUtil` giữ `ApiError.code` (F6). UI dịch bằng khóa `errors.<code>`, ví dụ `errors.VERSION_CONFLICT` | Backend không phải đổi; một mã lỗi một câu ở mỗi ngôn ngữ |
| Ngày, số, tiền | Utility dùng `Intl.DateTimeFormat` và `Intl.NumberFormat` theo ngôn ngữ. Ngày ở vẫn theo **múi giờ của branch**; tiền vẫn là USD, chỉ đổi cách viết. Tiếng Thái dùng `th-TH-u-ca-gregory` để năm vẫn là Dương lịch | `th-TH` mặc định ghi năm Phật lịch (2569), dễ làm lễ tân nhầm ngày ở so với CP |
| Font | Font có chữ Thái và dấu tiếng Việt, đặt ở Assets (D05 §7.1, S1-25) | Không vỡ chữ |

## 3. Một lượt mở trang

```mermaid
sequenceDiagram
    autonumber
    actor L as Lễ tân
    participant R as Browser Router
    participant P as Page
    participant U as Booking UI (useT)
    participant M as Locale Messages
    participant T as Utility (Intl)
    L->>R: mở /th/bookings
    R->>R: đọc "th", kiểm có trong danh sách
    R->>P: hiện trang Bookings
    P->>U: render danh sách
    U->>M: tải th.ts (một lần)
    M-->>U: nhãn tiếng Thái
    U->>T: định dạng ngày, USD theo th
    T-->>U: chuỗi đã định dạng
    U-->>L: danh sách bằng tiếng Thái
```

## 4. Ví dụ

```ts
// en.ts — bản gốc, mọi khóa phải có ở đây
export const en = {
  booking: { approve: 'Approve', cancel: 'Cancel booking', fundsHeld: 'Funds held until check-in' },
  errors: { VERSION_CONFLICT: 'This booking was just updated. Showing the latest.' },
};
export type Messages = typeof en;

// th.ts — thiếu khóa nào thì TypeScript báo lỗi khi build
import type { Messages } from './en';
export const th: Messages = {
  booking: { approve: 'อนุมัติ', cancel: 'ยกเลิกการจอง', fundsHeld: 'ถือเงินไว้จนถึงวันเช็กอิน' },
  errors: { VERSION_CONFLICT: 'การจองนี้เพิ่งถูกอัปเดต กำลังแสดงข้อมูลล่าสุด' },
};
```

```tsx
// Decision Panel (UI của Booking Components)
const t = useT();
<ActionButton label={t('booking.approve')} onAction={approve} />   // headless nhận chữ đã dịch qua props
```

Bản dịch trong ví dụ là mẫu để minh họa; câu chữ thật chốt ở M2.

## 5. Không dịch

| Nội dung | Vì sao |
|---|---|
| Tên, mô tả branch và phòng do provider nhập | Dữ liệu nghiệp vụ, hiện đúng như người nhập (chữ Latin hoặc Thái, PQ-51) |
| Comment và review của khách | Dữ liệu của CP |
| Email kích hoạt, đặt lại mật khẩu | Backend gửi, vẫn bằng tiếng Anh. Đây là giới hạn của cách "chỉ làm ở client" |
| Mã tiền tệ, mã phòng, mã booking | Phải giống hệt ở mọi ngôn ngữ để đối chiếu với CP và PMS |

## 6. Tác động tới các phần khác

| Phần | Thay đổi |
|---|---|
| [[technical-documents/c4/03-container-frontend\|C4 03]] | v2.1: thêm container **Locale Messages** và mũi tên Business Components → Locale Messages "Reads labels [import]"; mô tả Browser Router thêm việc đọc ngôn ngữ từ URL. Ảnh cho report làm lại, cùng kích thước |
| [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale\|Rationale FE 02]] | Thêm F11, lựa chọn đã loại, rủi ro |
| D12 Booking Components | Chữ trên màn hình qua `useT`; tiền, ngày theo §2. Không đổi component, API hay luồng duyệt |
| D13, [[technical-documents/c4/07-component-headless\|C4 07]] | Không đổi: headless không chứa chữ, nhãn và `aria-label` đến qua props |
| Backend, contract CP, PMS | Không đổi |
| D15 (nginx) | nginx trả `index.html` cho mọi đường dẫn của SPA, kể cả `/th/...`; ghi khi cấu hình ở M2 |
| Report chương 6 | Một đoạn ngắn về i18n như phần mở rộng (người viết chương 6) |

## 7. Lựa chọn đã loại

| Lựa chọn | Vì sao không chọn |
|---|---|
| Dịch ở backend (header `Accept-Language`, câu lỗi đã dịch) | Phải sửa mọi service và contract; backend đã trả mã lỗi nên không cần |
| Chỉ lưu ngôn ngữ trong `localStorage` hoặc cookie, URL không có ngôn ngữ | Gửi link cho người khác thì mất ngôn ngữ; khó test từng ngôn ngữ |
| Ngôn ngữ theo tên miền con (`th.pp...`) | Thêm DNS, chứng chỉ, cấu hình CORS và cookie (D07 E2) |
| File JSON với thư viện `react-i18next` | Dùng được, nhưng khóa JSON không được TypeScript kiểm; file `.ts` có kiểu bắt thiếu bản dịch lúc build. Có thể đổi sang thư viện ở M2 nếu cần số nhiều phức tạp |
| Lưu ngôn ngữ vào hồ sơ provider ở backend | Thêm cột và API cho một tiện ích; một tài khoản dùng chung cho nhiều lễ tân có thể mỗi người một ngôn ngữ |

## 8. Trạng thái

| Mục | Trạng thái |
|---|---|
| F11 (toàn bộ §2) | 📝 Tran Dinh Hai đề xuất 2026-12-01 theo yêu cầu của Luong Chi Bach; chờ team review |
| C4 03 v2.1 | 📝 Chờ review |

## 🔗 Liên kết kiến thức

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Walkthrough]] — luật tầng §3, lỗi §8
- [[technical-documents/c4/03-container-frontend|C4 03 Frontend Container]]
- [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]] — F11
- [[assignment-requirements/forum-qna/discussion-08/03-interpretation|Forum D08]] — headless để trang tự tùy biến
