---
tags: [c4, component, frontend, headless-component, architecture, pps]
aliases: [Headless Components Component Diagram, C4 L3 Frontend Headless, C4 07]
status: Draft
created: 2026-11-30
design: D13
---
# 🧠 C4 L3 - Frontend Component: Headless Components

> [!abstract] Tóm tắt
> Frontend component diagram **số 2/2** (ARCH-D03): headless component **của** Booking Components ([[technical-documents/c4/06-component-booking-components|C4 06]]). v1 ngày 2026-11-30, vẽ từ D13 (H1 → H7 team duyệt 2026-11-28, PQ-59); **sơ đồ này chưa được review**. Lý do: [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]].

**Điều hướng:** [[technical-documents/c4/00-index|🏠 C4 Architecture]] · ← Prev [[technical-documents/c4/06-component-booking-components|C4 L3 Booking Components]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough|D13 Walkthrough]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Sơ đồ]] |
| 2 | [[#2. Element]] |
| 3 | [[#3. Quan hệ và traceability]] |
| 4 | [[#4. Spec]] |
| 5 | [[#5. Design discussion]] |
| 6 | [[#6. Checklist C4]] |

## 1. Sơ đồ

![[technical-documents/c4/07-component-headless.excalidraw]]

| Hạng mục | Nội dung |
|---|---|
| File | [[technical-documents/c4/07-component-headless.excalidraw\|07-component-headless.excalidraw]]; SVG do script sinh, Obsidian xuất lại khi lưu |
| Người vẽ | Tran Dinh Hai, 2026-11-30, từ bản làm việc D13. Issue [#37 (S2-08)](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/37) trên board vẫn giao Tran Nhat Minh, chờ thống nhất |
| Màu | Component nền `#1F618D`, chữ trắng, như C4 06 và D10; lệch [[c4-rules/03-excalidraw-c4-drawing#2. Ký hiệu element\|C4 Rules §2]] (nền `#85BBF0`, chữ `#1a1a1a`) |
| Phạm vi | Bên trong Headless Components; Booking, Property, Reusable Components là hộp đóng (ARCH-D04) |
| Convention | Component Group nét đứt cho tầng UI và tầng hook, như C4 06; mũi tên nét đứt = gọi ngược qua hàm hoặc template được truyền vào; không có mũi tên tới HttpUtil, State Management hay Gateway (H2) |
| Tầng service và state | Không có trong headless (H2). Tầng service của cặp sơ đồ nằm ở C4 06 (Booking API); State Management là container ở C4 06 |
| Khác bản làm việc D13 | Thêm khung UI, Hook và Provider Portal; hai nhãn bắt đầu bằng `loadBookings` và `loadRooms` thêm động từ `Passes`; khung ghi chú H1 → H7 bỏ khỏi hình (luật ở [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale\|Rationale FE 03]]); tiêu đề, phụ đề, chú thích và màu component |

## 2. Element

| id | Component | Tầng | Trách nhiệm |
|---|---|---|---|
| `headless_table` | Headless Table | UI | Không có markup riêng; đưa hàng, trạng thái và props cho template nhận được |
| `headless_action_button` | Headless Action Button | UI | Đưa trạng thái cho nút mà nó render |
| `headless_confirm` | Headless Confirm | UI | Đưa trạng thái mở và hàm xử lý cho hộp thoại |
| `headless_form_field` | Headless Form Field | UI | Đưa nhãn, giá trị, lỗi cho ô nhập |
| `use_headless_table` | useHeadlessTable | Hook | Hàng, trạng thái tải, lỗi, chọn dòng, làm mới; phím và `aria` |
| `use_action_button` | useActionButton | Hook | Đang chờ, lỗi, chặn bấm hai lần |
| `use_confirm` | useConfirm | Hook | Mở, đóng, focus, chờ trả lời |
| `use_form_field` | useFormField | Hook | Giá trị, đã chạm, lỗi, nối nhãn với ô |
| `use_paged_loader` | usePagedLoader | Hook | Con trỏ trang, hủy request cũ |
| `use_selection` | useSelection | Hook | Tập ID đang chọn |
| `use_polling` | usePolling | Hook | Chu kỳ, tab đang hiện hay ẩn |

Hàng xóm: `booking_components`, `property_components`, `reusable_components` (cùng tên [[technical-documents/c4/03-container-frontend|frontend container]]).

## 3. Quan hệ và traceability

| Quan hệ | Kênh | Requirement / luật |
|---|---|---|
| Booking Components, Property Components → Headless Table: truyền hàm tải, hành động trên dòng, template riêng của trang | props | FE-U01, FE-M02, H3 |
| Headless Table → Booking Components, Property Components: gọi lại hàm tải, hành động và template | callback | FE-U02, H3 |
| Reusable Components → Headless Action Button, Headless Confirm, Headless Form Field | props | FE-U01, FE-M01 |
| Headless component → hook cùng tên | hook call | FE-U02, H1, H7 |
| useHeadlessTable → usePagedLoader, useSelection, usePolling | hook call | H5, H6; polling theo D09 F9 |

**FE-U01** ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough#6. Bằng chứng FE-U01, FE-U02|D13 §6]]): hai phần tử UI chung là Button (`useActionButton`) và Label + TextField (`useFormField`); hai component nghiệp vụ dùng chung là danh sách booking và danh sách phòng. Trình bày riêng theo trang: `BookingRow` là dòng có huy hiệu, `RoomCard` là thẻ có ảnh. **FE-U02:** hành vi nằm trong hook, không có markup.

## 4. Spec

Sinh từ file sơ đồ; `id` trùng element id trong file Excalidraw. `callback` là mũi tên nét đứt.

```json
{ "title": "[Component Diagram] Headless Components",
  "elements": [
    {"id": "headless_components", "kind": "container_boundary", "name": "Headless Components", "tech": "React hooks"},
    {"id": "booking_components", "kind": "container", "name": "Booking Components", "tech": "React", "desc": "Booking list: rows with status badges"},
    {"id": "headless_action_button", "kind": "component", "name": "Headless Action Button", "tech": "React", "desc": "Passes state to the button it renders", "parent": "headless_components"},
    {"id": "headless_confirm", "kind": "component", "name": "Headless Confirm", "tech": "React", "desc": "Passes open state and handlers to a dialog", "parent": "headless_components"},
    {"id": "headless_form_field", "kind": "component", "name": "Headless Form Field", "tech": "React", "desc": "Passes label, value and error to a field", "parent": "headless_components"},
    {"id": "headless_table", "kind": "component", "name": "Headless Table", "tech": "React", "desc": "No markup of its own; gives rows, states and props to the template it receives", "parent": "headless_components"},
    {"id": "property_components", "kind": "container", "name": "Property Components", "tech": "React", "desc": "Room list: cards with images"},
    {"id": "reusable_components", "kind": "container", "name": "Reusable Components", "tech": "React, CSS", "desc": "Styled Button, Label and TextField, Dialog"},
    {"id": "use_action_button", "kind": "component", "name": "useActionButton", "tech": "React hook", "desc": "Blocks a second click while pending; error state", "parent": "headless_components"},
    {"id": "use_confirm", "kind": "component", "name": "useConfirm", "tech": "React hook", "desc": "Open, close, focus, waits for the answer", "parent": "headless_components"},
    {"id": "use_form_field", "kind": "component", "name": "useFormField", "tech": "React hook", "desc": "Value, touched, error, links label to field", "parent": "headless_components"},
    {"id": "use_headless_table", "kind": "component", "name": "useHeadlessTable", "tech": "React hook", "desc": "Combines loading, selection and refresh; keyboard and aria attributes", "parent": "headless_components"},
    {"id": "use_paged_loader", "kind": "component", "name": "usePagedLoader", "tech": "React hook", "desc": "Keyset pages, cancel, ignores late answers", "parent": "headless_components"},
    {"id": "use_polling", "kind": "component", "name": "usePolling", "tech": "React hook", "desc": "Repeats while the tab is visible", "parent": "headless_components"},
    {"id": "use_selection", "kind": "component", "name": "useSelection", "tech": "React hook", "desc": "Selected row IDs, kept across refresh", "parent": "headless_components"}
  ],
  "rels": [
    {"from": "booking_components", "to": "headless_table", "label": "Passes loadBookings, row actions, BookingRow", "tech": "props"},
    {"from": "headless_table", "to": "booking_components", "label": "Calls loader, action and row template", "tech": "callback", "callback": true},
    {"from": "property_components", "to": "headless_table", "label": "Passes loadRooms, row actions, RoomCard", "tech": "props"},
    {"from": "headless_table", "to": "property_components", "label": "Calls loader, action and card template", "tech": "callback", "callback": true},
    {"from": "reusable_components", "to": "headless_action_button", "label": "Button gives action and look", "tech": "props"},
    {"from": "reusable_components", "to": "headless_confirm", "label": "Dialog gives texts and look", "tech": "props"},
    {"from": "reusable_components", "to": "headless_form_field", "label": "TextField gives rule and look", "tech": "props"},
    {"from": "headless_table", "to": "use_headless_table", "label": "Uses state and handlers", "tech": "hook call"},
    {"from": "headless_action_button", "to": "use_action_button", "label": "Uses state and handlers", "tech": "hook call"},
    {"from": "headless_confirm", "to": "use_confirm", "label": "Uses state and handlers", "tech": "hook call"},
    {"from": "headless_form_field", "to": "use_form_field", "label": "Uses state and handlers", "tech": "hook call"},
    {"from": "use_headless_table", "to": "use_paged_loader", "label": "Loads pages", "tech": "hook call"},
    {"from": "use_headless_table", "to": "use_selection", "label": "Tracks selection", "tech": "hook call"},
    {"from": "use_headless_table", "to": "use_polling", "label": "Schedules refresh", "tech": "hook call"}
  ] }
```

## 5. Design discussion

### 1. Cloud data migration

The headless layer stores no business data. It keeps rows, load state, selection and form values in memory while a screen uses it, and imports no store (H2).

### 2. Deployment strategy

It ships inside the single SPA build and has no release cycle of its own.

### 3. Resilience

Kafka is not used. A changed query cancels the old request and a late answer is ignored (H5). A refresh keeps the selection by row ID (H6). A failed refresh keeps the old rows, a failed next page keeps the pages already loaded and offers a retry, and polling stops while the tab is hidden. Leaving the page cancels requests and timers.

### 4. Observability

The headless layer reports nothing on its own. It hands the error to its caller, and the booking screen shows the request ID that the gateway logged (C4 06).

### 5. Multi-tenancy

Not needed: the layer has no business term and no notion of a provider (H4).

### 6. Security service

The layer holds no token and calls no backend (H2). Authorisation is enforced by the backend.

### 7. Instances and scaling

Components have no instances of their own. The SPA runs once per browser.

## 6. Checklist C4

- [x] Excalidraw, đúng thư mục, index đã cập nhật
- [x] Mọi component có công nghệ, mọi mũi tên có nhãn và kênh
- [x] Là headless **của** component nghiệp vụ ở C4 06 (ARCH-D03); container khác là hộp đóng (ARCH-D04)
- [x] Tầng UI và hook nhận ra được; không có mũi tên tới service, store hay backend (FE-L02, H2)
- [x] 11 component, 14 mũi tên, 0 cắt nhau, 0 chồng (script)
- [x] L1: không áp dụng (không phải backend); L2: không áp dụng
- [x] MI: không có element nhiều instance
- [x] Tên hàng xóm trùng frontend container
- [ ] Mở trong Obsidian để kiểm hình
- [ ] Đối chiếu kênh với C4 03 ở S2-10: C4 03 ghi Reusable → Headless là `[hook]`, sơ đồ này ghi `[props]`, và nhãn ở C4 03 chỉ nhắc nút và ô nhập
- [ ] Review

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough|D13 Walkthrough]]
- [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]]
- [[technical-documents/c4/06-component-booking-components|C4 L3 - Booking Components]]
- [[technical-documents/c4/03-container-frontend|C4 L2 - Frontend Container]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[c4-rules/00-index|C4 Rules]]
