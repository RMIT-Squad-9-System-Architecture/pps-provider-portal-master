---
id: PLAN-M1-02
design: D13
tags: [planning, milestone-1, design-walkthrough, frontend, headless-component, pps]
aliases: [D13 Walkthrough, Headless Components Walkthrough]
status: proposed
created: 2026-11-25
---
# 🧠 D13 - Walkthrough Headless Components

> [!abstract] Tóm tắt
> Headless component **của D12**: hành vi dùng lại, không markup, không service, không nghiệp vụ. Trọng tâm là `useHeadlessTable`, dùng cho danh sách booking và danh sách phòng. **H1 → H7 team duyệt 2026-11-28** (PQ-59). Sơ đồ ở đây là **bản làm việc**; sơ đồ chính thức là [[technical-documents/c4/07-component-headless|C4 07]] (S2-08, #37), vẽ 2026-11-30, chờ review.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/00-index|D13 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 Booking Components]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/00-index|D14 Feature Flow Traces]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào và phạm vi]] |
| 2 | [[#2. Các component]] |
| 3 | [[#3. Hợp đồng của headless table]] |
| 4 | [[#4. Hành vi khó]] |
| 5 | [[#5. Một hành vi, hai giao diện]] |
| 6 | [[#6. Bằng chứng FE-U01, FE-U02]] |
| 7 | [[#7. Kiểm thử]] |
| 8 | [[#8. Độ phủ requirement và thay đổi truy vết]] |
| 9 | [[#9. Tác động tới các design sau]] |
| 10 | [[#10. Chuẩn bị vấn đáp]] |

## 1. Đầu vào và phạm vi

| Nguồn | Dùng gì | Trạng thái |
|---|---|---|
| ARCH-D03 | Một component nghiệp vụ và **headless của chính nó** | Requirement |
| FE-U01, FE-U02 | ≥ 2 phần tử UI chung + 2 component nghiệp vụ; tách hành vi khỏi render | Requirement |
| D09 F7, F8 | Bốn headless, không import service | ✅ PQ-58 (2026-11-28) |
| D12 | Loader, hành động trên dòng, template | ✅ PQ-59 (2026-11-28) |
| [[knowledge/w3/03-headless-component\|W3 Headless]], [[knowledge/w3/06-interactive-c4-labs\|W3 Labs]] | Định nghĩa và quy tắc phụ thuộc | Kiến thức khóa học |

**Sở hữu:** issue #78 giao Hải **design note** D13; issue #37 (S2-08) giao **Minh** vẽ sơ đồ chính thức, Hải review. Note này không thay sơ đồ đó. Ngày 2026-11-30 Tran Dinh Hai quyết định tự vẽ sơ đồ này ([[technical-documents/c4/07-component-headless|C4 07]]).

## 2. Các component

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/02-headless-components-view.excalidraw]]

| Component | Giữ gì | Không biết gì |
|---|---|---|
| Headless Table + `useHeadlessTable` | Hàng, trạng thái tải, lỗi, chọn dòng, làm mới | Dòng là booking hay phòng |
| `usePagedLoader` | Con trỏ trang, hủy request cũ | URL, API |
| `useSelection` | Tập ID đang chọn | Ý nghĩa của việc chọn |
| `usePolling` | Chu kỳ, tab đang hiện hay ẩn | Dữ liệu được làm mới |
| Headless Action Button + `useActionButton` | Đang chờ, lỗi, chặn bấm hai lần | Hành động là gì |
| Headless Confirm + `useConfirm` | Mở, đóng, focus, chờ trả lời | Câu hỏi là gì |
| Headless Form Field + `useFormField` | Giá trị, đã chạm, lỗi, nối nhãn với ô | Luật kiểm (được truyền vào) |

| Mã | Quy tắc |
|---|---|
| H1 | Giữ hành vi và state, không có markup |
| H2 | Không import service, State Management, HttpUtil hay gói nghiệp vụ |
| H3 | Dữ liệu vào qua hàm tải; kết quả ra qua callback và template |
| H4 | Tên và kiểu không chứa từ nghiệp vụ |
| H5 | Trả lời đến muộn không được đè trả lời mới hơn |
| H6 | Làm mới giữ lựa chọn theo ID dòng |
| H7 | Phím tắt và thuộc tính `aria` nằm trong hook |

Mũi tên nét đứt trên hình là **gọi ngược qua hàm được truyền vào**, không phải import. Headless không có mũi tên tới HttpUtil, State Management hay Gateway.

Trên [[technical-documents/c4/07-component-headless|C4 07]], Booking Components và Property Components còn có mũi tên tới Reusable Components (quan hệ đã có ở D09): nút, ô nhập và hộp thoại của hai gói dùng hành vi headless qua đó.

## 3. Hợp đồng của headless table

```ts
interface Page<T> { items: T[]; nextCursor: string | null; total?: number }

interface HeadlessTableOptions<T, Q> {
  query: Q;
  loadPage(query: Q, page: { cursor?: string; signal: AbortSignal }): Promise<Page<T>>;
  getRowId(row: T): string;
  rowActions?: (row: T) => RowAction[];
  refreshEveryMs?: number;
}

interface HeadlessTableResult<T> {
  rows: T[];
  status: "loading" | "ready" | "refreshing" | "empty" | "error";
  error: unknown;
  total: number | null;   // bổ sung 2026-12-20 (PQ-1901): "10 trên 48"
  hasMore: boolean;
  loadingMore: boolean;
  loadMore(): void;
  reload(): void;
  selectedIds: ReadonlySet<string>;
  toggle(id: string): void;
  getTableProps(): Record<string, unknown>;
  getRowProps(row: T): Record<string, unknown>;
}
```

Kiểu `T`, `Q` do bên gọi quyết định nên trong mã không có chữ "booking". Sắp xếp nằm trong `Q` (bên gọi gửi `sort` lên service), nên headless không biết cột nào.

**Code (2026-12-20, PQ-1901):** danh sách booking và danh sách phòng dùng `useHeadlessTable`, vẽ qua `DataTable` (Reusable), giao diện có nút "Xem thêm". Discount và comment rating dùng `usePagedList` (có số trang) vì chỉ đọc một bảng nhỏ của một provider.

## 4. Hành vi khó

```mermaid
sequenceDiagram
    autonumber
    participant W as Booking Workflow
    participant T as useHeadlessTable
    participant L as usePagedLoader
    W->>T: query A, loadBookings
    T->>L: tải trang đầu của A
    W->>T: đổi sang query B
    T->>L: hủy A, tải trang đầu của B
    L-->>T: B về trước, hiện B
    L--xT: A về muộn, bỏ qua (H5)
```

| Tình huống | Hành vi |
|---|---|
| Đổi bộ lọc khi đang tải | Hủy request cũ; trả lời muộn bị bỏ |
| Làm mới định kỳ | Chỉ tải lại **trang đầu**; trạng thái `refreshing`, không nháy bảng; nội dung cũ vẫn hiện nếu làm mới lỗi |
| Có dòng mới khi người dùng đã cuộn xuống | Không chèn làm nhảy trang; báo "có mục mới", bấm thì về đầu |
| Dòng đang chọn biến mất sau khi làm mới | Bỏ khỏi lựa chọn và báo |
| Tab ẩn | Dừng; hiện lại thì làm mới một lần rồi tiếp tục |
| Tải thêm lỗi | Giữ các trang đã có, nút thử lại ở cuối |
| Rời trang | Hủy request và hẹn giờ |

## 5. Một hành vi, hai giao diện

| | Booking Components | Property Components |
|---|---|---|
| Hàm tải | `loadBookings(list, branch)` | `loadRooms(branch, trạng thái)` |
| Template | `BookingRow`: dòng có huy hiệu | `RoomCard`: thẻ có ảnh |
| Hành động trên dòng | Xem, archive | Sửa, archive phòng |
| Làm mới | 15 s | Không |
| Dùng thêm | - | Kết quả provider tìm phòng (CL-04, 2026-12-01): cùng `useHeadlessTable` và `RoomCard`, thêm rating; không thêm hook |
| Giống nhau | Phân trang keyset, hủy, chọn dòng, trạng thái rỗng / lỗi, phím, `aria` | |

Hai hành động archive dùng chung `useActionButton` và `useConfirm`, nhưng nghĩa khác nhau: archive **quy trình** booking khác archive **phòng**. Headless không biết sự khác nhau đó, đúng ý H4.

**Ngôn ngữ (F11, 2026-12-01):** headless không chứa chữ nào. Nhãn, thông báo và `aria-label` do UI của từng gói dịch bằng `useT` rồi truyền vào qua props, nên đổi ngôn ngữ không đụng tới hook (đúng ý Forum D08: trang tự tùy biến). Chi tiết: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design|D09 i18n]].

## 6. Bằng chứng FE-U01, FE-U02

| Yêu cầu | Bằng chứng |
|---|---|
| ≥ 2 phần tử UI chung (FE-M01) | **Button** (`useActionButton`), **Label + TextField** (`useFormField`) |
| ≥ 2 component nghiệp vụ (FE-M02) chung template hoặc hành động | **Danh sách booking**, **danh sách phòng** (`useHeadlessTable`, `useConfirm`) |
| Tùy biến trình bày theo trang | Dòng và thẻ ở §5; nút đỏ cho hủy, nút chính cho duyệt |
| Tách hành vi khỏi render (FE-U02) | H1, H7; hook test được mà không cần giao diện |
| Giữ ranh giới UI, hook, service, state | H2; service và store chỉ ở gói nghiệp vụ |

## 7. Kiểm thử

| Loại | Kiểm gì |
|---|---|
| Test hook với loader giả | Trả lời muộn, tải thêm lỗi, làm mới giữ lựa chọn, tab ẩn |
| Component mẫu tối giản | Phím, focus, `aria` |
| Quy tắc lint | Chặn `headless/` import `components/`, `state/`, `http/` (giữ H2) |

Chưa có code; làm ở M2.

## 8. Độ phủ requirement và thay đổi truy vết

| ID | Đáp ứng ở |
|---|---|
| ARCH-D03 (component 2) | Bản làm việc §2; chính thức ở [[technical-documents/c4/07-component-headless\|C4 07]] (S2-08) |
| FE-U01, FE-U02 | §5, §6 |
| FE-M01, FE-M02, FE-M03 | §6 |
| FE-L03, FE-L04 | Headless không có service; hook của gói nghiệp vụ gọi service |

### Thay đổi truy vết để dán vào PR

| Hạng mục D01 | Đề xuất cập nhật |
|---|---|
| FE-U01, FE-U02 | Thêm D13 §6 |
| ARCH-D03 (component 2) | Trỏ [[technical-documents/c4/07-component-headless\|C4 07]] |

Câu hỏi còn mở: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] (PQ-59 đã chốt 2026-11-28).

## 9. Tác động tới các design sau

| Design | Phải làm |
|---|---|
| S2-08 (#37) | Đã vẽ ở [[technical-documents/c4/07-component-headless\|C4 07]] từ §2, chờ review: giữ tên component và mũi tên gọi ngược nét đứt |
| S2-10 | Đối chiếu tên với frontend container |
| D14 | Không cần vẽ headless trong sequence, trừ khi giải thích danh sách |
| D17 | Ví dụ maintainability, extensibility: §5, §10 |

## 10. Chuẩn bị vấn đáp

| Question | Answer |
|---|---|
| How is it "its" headless component? | *"Booking Workflow passes its loader, its row actions and its row template to this table. The booking screen cannot render its lists without it."* |
| The slides pass the service to the headless hook. You pass a function. | *"It is the same idea with less coupling. The headless hook calls a function and never knows there is a service behind it."* |
| What would break if a third screen used it? | *"Nothing. It gives a loader and a template. Discounts could reuse it without changing one line here."* |
| Where do accessibility rules live? | *"In the hook, as props the template spreads. Every look gets the same keyboard and aria behaviour."* |
| What is the cost of going headless? | *"More indirection. A reader must follow the callback to see what happens. We accept that because two screens share the hard parts, such as late answers and refresh."* |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 Walkthrough]]
- [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]]
- [[technical-documents/c4/03-container-frontend|C4 L2 - Frontend Container]]
- [[knowledge/w3/03-headless-component|W3 Headless Component]]
- [[knowledge/w3/06-interactive-c4-labs|W3 Interactive C4 Labs]]
