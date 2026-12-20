---
tags: [documents, branding, design-guideline, pps]
aliases: [RoomScanner Design Guideline, Brand Guideline, Design Guideline]
---
# RoomScanner Design Guideline (Brand v2)

> [!abstract] Tóm tắt
> Design guideline bắt buộc cho mọi việc có trang trí: soạn tài liệu (slide, report, sơ đồ, HTML) và code frontend. Nguồn gốc là bộ **RoomScanner Brand v2** trong `media-assets/roomscanner-ui-v2/`. Provider Portal (PP) dùng họ màu **Navy / Cobalt**, Customer Portal (CP) dùng **Booking Blue / Bright Blue**. Note này ghi lại token đọc từ các file SVG (dark mode đã chỉnh lại theo nguyên lý tương phản ở §3, 2026-12-12); khi note và SVG khác nhau thì theo SVG, rồi sửa note.

**Điều hướng:** ⬆ [[documents/system-branding/00-index|System Branding]] · [[documents/00-index|Documents]] · [[AGENTS|Project Rules]]

## 1. Phạm vi áp dụng

Áp dụng theo AGENTS.md §3l cho:

| Loại việc | Ví dụ | Dùng phần nào |
|---|---|---|
| Tài liệu có trình bày | Slide, report LaTeX, HTML, poster, artifact, `.docx`, `.pptx` | Màu (§3), font (§4), logo (§6) |
| Sơ đồ | Excalidraw, Mermaid, chart | Màu (§3), tương phản ≥ 4.5:1 |
| Code frontend | Theme, CSS token, component | Toàn bộ §3 → §8 |

Sơ đồ C4 vẫn theo `c4-rules/` về ký hiệu; chỉ lấy màu ở đây khi rule C4 không quy định màu.

Phong cách flat ở Brand v2 khớp với đề xuất trong [[design-rationales/frontend-design-rationales/01-ui-styles-rationale|UI Styles Rationale]] (trạng thái `proposed`). Rationale đó có vài mã màu minh hoạ khác bộ này (ví dụ nền `#F8FAFC`, viền `#E2E8F0`); về token hình ảnh thì **theo guideline này**.

## 2. Bộ file nguồn

| File | Nội dung |
|---|---|
| `media-assets/roomscanner-ui-v2/pp-01-logo.svg` | Logo PP: lockup, app icon, màu logo, quy tắc dùng |
| `media-assets/roomscanner-ui-v2/pp-02-tokens.svg` | Token PP: màu light/dark, blue scale, typography, spacing, radius, elevation |
| `media-assets/roomscanner-ui-v2/pp-03-components-light.svg` | Component PP, theme light |
| `media-assets/roomscanner-ui-v2/pp-03-components-dark.svg` | Component PP, theme dark |
| `media-assets/roomscanner-ui-v2/pp-04-typography-thai.svg` | Mock chữ Thái: font stack, type scale Latin + Thái, component light/dark, kiểm dấu không bị cắt (thêm 2026-12-12, PQ-806; không thuộc bộ gốc Brand v2) |
| `media-assets/roomscanner-ui-v2/cp-01-logo.svg` → `cp-03-*` | Bộ tương ứng cho Customer Portal |
| `media-assets/roomscanner-ui-v2/logo-assets/` | Logo rời: `pp-` / `cp-` × `mark` / `lockup` × `light` / `dark` |

Khi chép từ bản gốc, mọi em-dash trong SVG đã được thay bằng `-` (AGENTS.md §3).

## 3. Màu

Nguyên tắc chung: **1 màu chính + 1 màu nhấn, cùng họ xanh**. Không dùng vàng/amber cho mảng màu brand.

> [!important] Nguyên lý tương phản (cả light và dark)
> **Khối màu đậm + chữ, icon trắng.** Không dùng khối pastel với chữ tối, kể cả ở dark mode (người dùng chốt 2026-12-12 vì kiểu pastel nhìn nhờ nhờ). Hai điều kiện cùng phải đạt:
> 1. Chữ trắng trên khối màu **≥ 4.5:1** (WCAG 2.1, 1.4.3).
> 2. Khối màu so với Surface của theme **≥ 3:1** (WCAG 2.1, 1.4.11), để khối nổi khỏi nền.
>
> Ở dark mode (Surface `#101828`), hai điều kiện này ép độ sáng tương đối của khối vào khoảng 0.13 → 0.18: đủ sáng để nổi khỏi nền, đủ đậm để chữ trắng rõ. Màu pastel chỉ còn dùng cho **chữ, link, viền** trên nền tối, không dùng làm khối.

### 3.1. Provider Portal

| Token | Light | Dark | Dùng cho |
|---|---|---|---|
| Primary | `#00224F` (Navy) | `#2F6BC9` (Blue 500; trắng 5.2:1, nền 3.4:1) | Nút chính, khối đặc (không dùng cho trạng thái đang chọn, xem Selected) |
| Primary hover | `#001433` | `#3570D4` (trắng 4.8:1) | Hover, pressed |
| Accent fill | `#0047AB` (Cobalt) | `#1A73E8` (trắng 4.5:1) | Checkbox, toggle, chip, nút phụ có nền |
| Link, focus | `#0047AB` | `#6E9EF0` (Cobalt Light; 7.1:1 trên nền) | Chữ link, focus ring; không làm khối |
| Selected nền | `#0047AB` 10% (`rgb(0 71 171 / 10%)`) | `#6E9EF0` 15% (`rgb(110 158 240 / 15%)`) | Nền mục sidebar active, tab/filter đang chọn |
| Selected chữ | `#00224F` (12.3:1) | `#9DBDF5` (6.7:1 trên sidebar, 8.1:1 trên nền) | Chữ của mục đang chọn |
| Selected vạch | `#0047AB` | `#6E9EF0` | Viền 1px của tab/filter đang chọn |
| Pending | `#8A5300` | `#9A5A00` | Badge chờ duyệt |
| Confirmed | `#12693A` | `#1E7D45` | Badge thành công |
| Cancelled | `#B3261E` | `#C2352B` | Badge huỷ, lỗi |
| Neutral badge | `#46526A` | `#5B6780` | Archived, Refunded |

Chữ, icon trên mọi khối ở bảng này là `#FFFFFF`, cả hai theme, trừ ba dòng Selected (chữ theo token Selected chữ).

> [!important] Đổi 2026-12-20: trạng thái đang chọn không tô khối đặc
> Bản gốc tô sidebar active bằng khối Primary đặc. Trên nền tối, xanh `#2F6BC9` bão hoà cao gây chói và tách khỏi nền navy; sidebar và tab filter cùng tô đặc thì tranh nhau thu hút mắt; chữ trắng trên xanh trung bình chỉ đạt mức vừa. Từ nay mục đang chọn dùng **nền tint nhạt + chữ xanh**, tab có thêm viền 1px (ba token Selected); sidebar không có vạch trái. Khối đặc Primary chỉ còn cho nút hành động chính. Token code: `--rs-selected-bg`, `--rs-selected-text`, `--rs-selected-indicator`. Viền lỗi và chữ báo lỗi trên nền tối vẫn dùng `#FFB4AB`.

### 3.2. Customer Portal

| Token | Light | Dark |
|---|---|---|
| Primary | `#003B95` (Booking Blue) | `#006CE4` (Bright Blue; trắng 4.9:1, nền 3.6:1) |
| Primary hover | `#002B70` | `#1A73E8` |
| Accent fill | `#006CE4` (Bright Blue) | `#0B5FCF` |
| Link, focus | `#006CE4` | `#5C9BFF` |
| Pending / Confirmed / Cancelled / Neutral badge | Giống PP | Giống PP |

### 3.3. Neutrals (chung PP và CP)

| Token | Light | Dark |
|---|---|---|
| Background | `#FFFFFF` | `#0A0F1A` |
| Surface | `#FFFFFF` | `#101828` |
| Surface 2 | `#F5F7FA` | `#162033` |
| Surface 3 | `#E9EDF3` | `#1E2A40` |
| Text / Primary | `#0B1220` | `#EEF2F8` |
| Text / Muted | `#46526A` | `#B2BCCD` |
| Text / Subtle, placeholder | `#5B6780` | `#929DB2` |
| Border (divider, card; chỉ trang trí) | `#D5DBE5` | `#2B3852` |
| Border strong (input, chip; ≥ 3:1) | `#7D889C` | `#66758F` |

### 3.4. Blue scale PP

| 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 950 |
|---|---|---|---|---|---|---|---|---|---|---|
| `#EEF2F8` | `#D3E0F5` | `#B9CCEB` | `#8FAEE0` | `#6E9EF0` | `#2F6BC9` | `#0047AB` | `#003580` | `#002C66` | `#00224F` | `#001433` |

500 là primary dark, 400 là link dark, 600 là accent light, 900 là primary light. Blue scale CP xem `cp-02-tokens.svg` (600 vừa là accent light vừa là primary dark).

## 4. Typography

Font: **Inter**. Dùng tabular numbers cho giá, điểm, số lượng. Tối đa **3 weight** trên một màn hình hoặc một slide.

> [!important] Đổi 2026-12-20 (người dùng: chữ quá nhỏ, cần dễ nhìn hơn)
> Thang chữ web app PP nâng hai lần trong ngày: lần 1 lên một bậc, lần 2 phóng toàn bộ khoảng 1.25x (chữ, spacing, chiều cao control, icon). Bản gốc trong `pp-02-tokens.svg` giữ làm tham chiếu; code và tài liệu mới dùng bảng dưới.

| Style | Size / line-height | Weight | Bản gốc SVG |
|---|---|---|---|
| Display | 48/56 | 700 | 36/44 |
| Heading 1 | 40/48 | 700 | 28/36 |
| Heading 2 | 30/40 | 600 | 22/30 |
| Heading 3 | 24/32 | 600 | 18/26 |
| Body L | 22/32 | 400 | 16/24 |
| Body | 20/28 | 400 | 14/20 |
| Label | 18/24 | 600 | 13/16 |
| Caption | 16/24 | 400 | 12/16 |

### 4.1. Font chữ Thái (fallback)

> [!success] Đã chốt 2026-12-12 (PQ-806, PLAN-M2-07)
> Inter không có chữ Thái, nên dùng **Noto Sans Thai** làm font dự phòng. Trình duyệt tự lấy glyph Thái từ Noto Sans Thai, chữ Latin và số vẫn là Inter. Đáp ứng yêu cầu hiển thị tên chữ Thái của D12 (PQ-51, S1-25).

| Mục | Quy tắc |
|---|---|
| Font stack | `"Inter", "Noto Sans Thai", system-ui, sans-serif` |
| Weight | Dùng đúng 3 weight của bảng §4: 400, 600, 700 (Noto Sans Thai có đủ) |
| Nạp font (frontend) | Tự host qua `@fontsource/inter` và `@fontsource/noto-sans-thai`; Noto Sans Thai khai báo `unicode-range: U+0E01-0E5B, U+200C-200D, U+25CC` để chỉ tải khi trang có chữ Thái |
| Line-height | Giữ thang §4; chữ Thái có dấu trên và dưới, kiểm không bị cắt ở Body 20/28, Label 18/24, Caption 16/24 và trong input, badge (chiều cao cố định) |
| Tabular numbers | Số vẫn hiển thị bằng Inter (`font-variant-numeric: tabular-nums`) |
| Tài liệu, slide | Cùng stack; file xuất (`.pdf`, `.pptx`) có chữ Thái phải nhúng Noto Sans Thai |
| Logo | Không đổi: chữ trong logo đã outline, không phụ thuộc font |

Mock trực quan: ![[documents/system-branding/media-assets/roomscanner-ui-v2/pp-04-typography-thai.svg]]

Mẫu kiểm khi code: tên phòng `Deluxe ห้องดีลักซ์ วิวทะเล` và tên provider `โรงแรมกรุงเทพ Riverside` phải hiển thị đủ dấu, cùng baseline với chữ Latin.

## 5. Spacing, radius, elevation

- **Spacing:** web app PP (từ 2026-12-20, x1.25): `4, 10, 16, 20, 32, 40, 60` px. Bản gốc lưới 4pt: `4, 8, 12, 16, 24, 32, 48` px.
- **Radius:** `xs 4` (checkbox), `sm 8` (button, input), `md 12` (card), `lg 16` (panel), `full` (chip, badge).
- **Elevation:** chỉ cho lớp nổi. Level 0: card dùng viền 1px, không bóng. Level 1: dropdown, sticky. Level 2: modal, toast.

## 6. Logo

- Mark: ô vuông màu brand + chữ **R** (Inter Black, đã outline) + dấu chấm. Wordmark: Inter Bold, tracking −2%. Chữ đã outline thành path nên không phụ thuộc font máy.
- Màu logo PP: tile `#00224F`, chữ R `#FFFFFF`, chấm `#6E9EF0`, **giống nhau ở light và dark**. CP: tile `#003B95`, chữ R và chấm `#FFFFFF`.
- Bản dark (`*-dark.svg`) chỉ khác ở hai điểm: thêm viền trong 1px trắng 24% quanh tile để tách khỏi nền tối; wordmark "RoomScanner" màu `#FFFFFF` và descriptor "for Providers" màu `#EEF2F8` (17:1), không dùng xám muted. Không dùng tile pastel với chữ R tối.
- Phân biệt: CP dùng Booking Blue, chấm trắng, không descriptor; PP dùng Navy, chấm Cobalt, có descriptor "for Providers".
- Clear space quanh logo ≥ ½ cạnh ô vuông. Lockup rộng ≥ 120px, mark ≥ 16px.
- **Không** bo góc ô, đổ bóng, đổi màu chấm hay xoay logo. Dùng file trong `logo-assets/`, không vẽ lại.

> [!important] Đổi 2026-12-20: web app PP dùng logo nền trong suốt
> Theo yêu cầu người dùng, header và màn đăng nhập của web app PP dùng bản **không có tile** (file trong `pps-provider-client/src/assets/brand/`). Để không bị chìm vào nền, màu đổi theo theme:
>
> | Phần | Light | Dark |
> |---|---|---|
> | Chữ R | `#00224F` | `#FFFFFF` |
> | Chấm của R | `#0047AB` | `#6E9EF0` |
> | Wordmark "RoomScanner." | `#00224F`, chấm `#0047AB` | `#FFFFFF`, chấm `#6E9EF0` |
> | "for Providers" | `#46526A` | `#EEF2F8` |
>
> Mark phóng 1.3x quanh góc dưới trái của chữ R và đặt gần wordmark hơn để cân với chữ khi không còn tile. Clear space còn ¼ chiều cao logo. Bản có tile ở trên vẫn dùng cho favicon, slide, tài liệu và CP.

## 7. Component

Phong cách: **flat, viền 1px, Material states, icon một màu, không có accent bar**.

- **Button:** web app PP `sm 40`, `md 48`, `lg 56` px chiều cao (từ 2026-12-20; bản gốc `32/40/48`); icon 24px trong nút; radius 8; Inter 600; icon nét 2px cùng màu chữ.
- **Text field:** label nổi trên viền. Focus: viền 2px màu accent. Error: viền đỏ + icon + thông báo cụ thể (ví dụ "Email must contain exactly one “@”."). Disabled ghi rõ lý do (ví dụ "Managed by Google").
- **Trạng thái đang chọn:** sidebar active = nền Selected + chữ Selected, không vạch trái, không viền. Tab/filter đang chọn = nền Selected + chữ Selected + viền 1px Selected vạch, kèm `aria-pressed`. Tab chưa chọn là nút outline. Không tô khối đặc.
- **Badge, chip:** badge đặc (solid), nền đậm chữ trắng ở cả hai theme (token §3.1). **Luôn có chữ**, không chỉ dựa vào màu.
- **Icon:** một màu (theo màu chữ hoặc màu brand), nét 2px, ô 24px, đầu nét tròn, không fill, không gradient.
- **Pattern riêng PP:** sidebar quản trị (active là nền tint, xem trên), thẻ KPI, bảng booking (pending mới nhất lên đầu, nút hành động chỉ hiện ở Pending), dòng room listing (archive là chuyển sang bảng lưu trữ, không xoá cứng), thẻ discount, thẻ PMS subscription (khối đặc primary), thống kê rating. Chi tiết xem `pp-03-components-*.svg`.

## 8. Cách dùng theo loại việc

1. **Slide, HTML, artifact:** nền và chữ theo §3.3, màu nhấn theo §3.1 (PP) hoặc §3.2 (CP); font Inter; logo lấy từ `logo-assets/`.
2. **Report LaTeX, `.docx`:** heading dùng Primary light, link dùng Accent light; bảng và hình theo §3.3.
3. **Mermaid, chart, Excalidraw:** lấy màu từ blue scale và màu trạng thái; kiểm tương phản chữ/nền ≥ 4.5:1 cùng lúc với `obsidian-skills/03-mermaid-guidelines.md`.
4. **Code frontend:** khai báo token ở §3 → §5 thành biến theme (light và dark) trong repo ứng dụng ở `codebase/`, không hard-code mã màu trong component.

## 🔗 Liên kết kiến thức
- [[documents/system-branding/00-index|System Branding]]
- [[documents/00-index|Documents]]
- [[AGENTS|Project Rules]] (§3l)
- [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Booking & Headless Components Rationale (D12, D13)]]
- [[obsidian-skills/obsidian-skills/03-mermaid-guidelines|Mermaid Guidelines]]
