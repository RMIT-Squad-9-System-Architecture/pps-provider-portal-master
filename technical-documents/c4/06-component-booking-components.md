---
tags: [c4, component, frontend, booking, headless-component, pps]
aliases: [Booking Components Diagram, C4 L3 Booking Components, FE Component 1]
status: Draft
created: 2026-11-25
design: D12
---
# 🧾 C4 L3 - Booking Components (Frontend component 1/2)

> [!abstract] Tóm tắt
> Frontend component diagram thứ nhất (ARCH-D03): phóng to container **Booking Components** của [[technical-documents/c4/03-container-frontend|Frontend Container]]. v1 (2026-11-25) team duyệt 2026-11-28 (PQ-59); v2 (2026-11-30, S2-10) thêm `Assets` và đối chiếu tên, kênh, chờ review; API REST đã được D10 xác nhận (PQ-60, 2026-11-26). Diagram thứ hai là headless component của nó: [[technical-documents/c4/07-component-headless|C4 07]].

**Điều hướng:** [[technical-documents/c4/00-index|🏠 C4 Architecture]] · ← Prev [[technical-documents/c4/03-container-frontend|Frontend Container]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 Walkthrough]]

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

![[technical-documents/c4/06-component-booking-components.excalidraw]]

| Hạng mục | Nội dung |
|---|---|
| File | [[technical-documents/c4/06-component-booking-components.excalidraw\|06-component-booking-components.excalidraw]] |
| Hình cho report | [[technical-documents/c4/06-component-booking-components-for-report.png\|06-component-booking-components-for-report.png]]: bản PNG đưa vào report M1, bỏ tiêu đề, phụ đề (phiên bản, ngày, mã PQ, S2) và mã nội bộ trong chú thích (`ARCH-D04`), vì người chấm không biết các mã này. Hộp, mũi tên, nhãn giữ nguyên. Sửa sơ đồ thì xuất lại hình này. Chú thích bị bỏ phải nằm ở caption hoặc Explanatory note của report: đây là sơ đồ 1/2, component nghiệp vụ; headless component của nó là C4 07 |
| Đánh số | `04`, `05` dành cho hai backend component (D10, D11); `07` cho headless (S2-08) |
| Màu chữ và tiêu đề | Box component nền `#1F618D`, viền `#154360`, chữ trắng, cùng màu component của D10 (Tran Dinh Hai chọn 2026-11-30). **Lệch** [[c4-rules/03-excalidraw-c4-drawing#2. Ký hiệu element\|C4 Rules §2]] (component nền `#85BBF0`, chữ `#1a1a1a`). Container giữ nền `#438DD5`, chữ trắng; tiêu đề dạng `[<Level> Diagram] <tên>` |
| Bố cục và v2 (2026-11-30) | Một trang dọc rộng 1200 px, chữ nhỏ nhất 16 px, in rộng 170 mm trong report còn khoảng 6,4 pt (v1 khoảng 1,6 pt); build thử report thật thì hình và caption vừa một trang. So với v1: box component đổi sang nền đậm, chữ trắng; khung ghi chú luật bỏ khỏi hình, luật còn đủ ở [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale\|Rationale FE 03]] (B1 → B7); chú thích thêm dòng về box chồng; thêm container `Assets` và quan hệ `Loads images, icons [import]` từ tầng UI (D09 ghi mọi gói đều tải `Assets`); Gateway → Booking thành `[REST/HTTPS]` như D08, D09; Hook → Utility thành `Validates and formats [import]` như D09; hai nhãn khác rút còn dưới 6 từ; mũi tên tới Headless Components bắt đầu từ Booking Workflow, nhãn thành `Passes loader, actions, template` (v1 vẽ từ khung UI trong khi nhãn chỉ nói Workflow, trái với chú thích "mũi tên trên nhóm là mọi component trong nhóm"); hai mũi tên còn lại của khung UI chạm đúng viền khung UI. Các element và đầu mũi tên khác giữ như v1 (kiểm bằng script). Chờ review |
| Phạm vi | Bên trong Booking Components; container khác là hộp đóng (ARCH-D04) |
| Convention | Component Group nét đứt cho tầng UI và tầng hook; nét đứt = gọi ngược qua template được truyền |

## 2. Element

| id | Component | Công nghệ | Trách nhiệm |
|---|---|---|---|
| `booking_workflow` | Booking Workflow | React | Bốn danh sách quy trình, archive |
| `booking_row` | Booking Row | React | Template một dòng |
| `booking_detail` | Booking Detail | React | Chi tiết booking |
| `decision_panel` | Decision Panel | React | Duyệt, hủy, thử lại tiền |
| `use_booking_workflow` | useBookingWorkflow | React hook | Bộ lọc, loader, archive |
| `use_booking_detail` | useBookingDetail | React hook | Tải và tải lại |
| `use_booking_decision` | useBookingDecision | React hook | Chạy hành động, đọc lại khi chưa biết kết quả |
| `booking_api` | Booking API | TypeScript service | REST qua HttpUtil |
| `booking_mapper` | Booking Mapper | TypeScript | DTO → model |

Hàng xóm: `page`, `headless_components`, `reusable_components`, `assets`, `utility`, `state_management`, `http_util` (cùng tên frontend container), `api_gateway`, `booking_service` (cùng tên D03, D08).

## 3. Quan hệ và traceability

| Quan hệ | Kênh | Requirement |
|---|---|---|
| Page → Booking Workflow, Booking Detail | props | FE-L02 |
| UI → hook | hook call | FE-L02, FE-L03 |
| Hook → Booking API → HttpUtil → API Gateway → Booking Service | function call, REST/HTTPS JSON | FE-L03, FE-L04, BE-U05, PP-BOOK-S02, PP-MONEY-S01 |
| Booking API → Booking Mapper | function call | BE-M05 (chỉ dùng trường cần) |
| Booking Workflow → Headless Components → Booking Row | props, callback | FE-U01, FE-U02 |
| UI → Reusable Components | props | FE-M01 |
| UI → Assets | import | FE-S02 |
| Booking Workflow → Booking Row (template dòng) | props | FE-U01 |
| Booking Detail → Decision Panel | props | FE-L02 |
| Hook → State Management | selector, dispatch | FE-L05 |
| Hook → Utility | import | FE-S02 |
| Decision Panel → useBookingDecision | hook call | PP-MONEY-M03, U01 🎁, PP-BOOK-U01 |
| Booking Workflow → useBookingWorkflow | hook call | PP-ROOM-M02 |

## 4. Spec

Spec đầy đủ, sinh từ file sơ đồ theo [[c4-rules/02-c4-level-rules#4. Spec trước khi vẽ|Level Rules §4]]; `id` trùng element id trong file Excalidraw. Mọi quan hệ có `covers`; element không có `covers` là đầu mút của ít nhất một quan hệ có (U2).

```json
{ "title": "[Component Diagram] Booking Components",
  "elements": [
    {"id": "pp_boundary", "kind": "system_boundary", "name": "Provider Portal", "parent": "hook_group"},
    {"id": "web_boundary", "kind": "system_boundary", "name": "Provider Web App", "parent": "hook_group"},
    {"id": "booking_components", "kind": "container_boundary", "name": "Booking Components", "parent": "hook_group"},
    {"id": "ui_group", "kind": "component_group", "name": "UI", "parent": "booking_components"},
    {"id": "hook_group", "kind": "component_group", "name": "Hook", "parent": "booking_components"},
    {"id": "headless_components", "kind": "container", "name": "Headless Components", "tech": "React hooks", "parent": "web_boundary"},
    {"id": "page", "kind": "container", "name": "Page", "tech": "React", "parent": "web_boundary"},
    {"id": "assets", "kind": "container", "name": "Assets", "tech": "Static Files", "parent": "web_boundary"},
    {"id": "reusable_components", "kind": "container", "name": "Reusable Components", "tech": "React, CSS", "parent": "web_boundary"},
    {"id": "booking_row", "kind": "component", "name": "Booking Row", "tech": "React", "parent": "ui_group"},
    {"id": "booking_workflow", "kind": "component", "name": "Booking Workflow", "tech": "React", "parent": "ui_group", "covers": ["PP-ROOM-M02"]},
    {"id": "booking_detail", "kind": "component", "name": "Booking Detail", "tech": "React", "parent": "ui_group"},
    {"id": "decision_panel", "kind": "component", "name": "Decision Panel", "tech": "React", "parent": "ui_group", "covers": ["PP-MONEY-S01", "PP-MONEY-U01"]},
    {"id": "use_booking_workflow", "kind": "component", "name": "useBookingWorkflow", "tech": "React hook", "parent": "hook_group"},
    {"id": "use_booking_detail", "kind": "component", "name": "useBookingDetail", "tech": "React hook", "parent": "hook_group"},
    {"id": "use_booking_decision", "kind": "component", "name": "useBookingDecision", "tech": "React hook", "parent": "hook_group", "covers": ["PP-MONEY-M03", "PP-BOOK-U01"]},
    {"id": "booking_mapper", "kind": "component", "name": "Booking Mapper", "tech": "TypeScript", "parent": "booking_components"},
    {"id": "booking_api", "kind": "component", "name": "Booking API", "tech": "TypeScript service", "parent": "booking_components", "covers": ["FE-L04"]},
    {"id": "utility", "kind": "container", "name": "Utility", "tech": "TypeScript", "parent": "web_boundary"},
    {"id": "http_util", "kind": "container", "name": "HttpUtil", "tech": "Axios", "parent": "web_boundary"},
    {"id": "state_management", "kind": "container", "name": "State Management", "tech": "Redux Toolkit", "parent": "web_boundary"},
    {"id": "api_gateway", "kind": "container", "name": "API Gateway", "tech": "Spring Cloud Gateway", "parent": "pp_boundary"},
    {"id": "booking_service", "kind": "container", "name": "Booking Service x 2", "tech": "Spring Boot", "parent": "pp_boundary"}
  ],
  "rels": [
    {"from": "page", "to": "booking_workflow", "label": "Renders list", "tech": "props", "covers": ["FE-L02"]},
    {"from": "page", "to": "booking_detail", "label": "Renders detail", "tech": "props", "covers": ["FE-L02"]},
    {"from": "booking_workflow", "to": "booking_row", "label": "Supplies as template", "tech": "props", "covers": ["FE-U01"]},
    {"from": "booking_detail", "to": "decision_panel", "label": "Renders", "tech": "props", "covers": ["FE-L02"]},
    {"from": "booking_workflow", "to": "headless_components", "label": "Passes loader, actions, template", "tech": "props", "covers": ["FE-U01", "FE-U02"]},
    {"from": "headless_components", "to": "booking_row", "label": "Renders rows through passed template", "tech": "callback", "covers": ["FE-U01", "FE-U02"]},
    {"from": "ui_group", "to": "reusable_components", "label": "Uses buttons, fields, dialogs, badges", "tech": "props", "covers": ["FE-M01"]},
    {"from": "booking_workflow", "to": "use_booking_workflow", "label": "User filters, pages, archives", "tech": "hook call", "covers": ["FE-L02", "FE-L03", "PP-ROOM-M02"]},
    {"from": "booking_detail", "to": "use_booking_detail", "label": "Opens a booking", "tech": "hook call", "covers": ["FE-L02", "FE-L03"]},
    {"from": "decision_panel", "to": "use_booking_decision", "label": "Confirms a decision", "tech": "hook call", "covers": ["FE-L02", "FE-L03", "PP-MONEY-M03", "PP-MONEY-U01", "PP-BOOK-U01"]},
    {"from": "hook_group", "to": "utility", "label": "Validates and formats", "tech": "import", "covers": ["FE-S02"]},
    {"from": "hook_group", "to": "state_management", "label": "Reads session, cities; posts notices", "tech": "selector, dispatch", "covers": ["FE-L05"]},
    {"from": "use_booking_workflow", "to": "booking_api", "label": "Lists, archives, restores", "tech": "function call", "covers": ["FE-L03", "FE-L04"]},
    {"from": "use_booking_detail", "to": "booking_api", "label": "Reads one booking", "tech": "function call", "covers": ["FE-L03", "FE-L04"]},
    {"from": "use_booking_decision", "to": "booking_api", "label": "Approves, cancels, retries, rechecks", "tech": "function call", "covers": ["FE-L03", "FE-L04", "PP-MONEY-S01"]},
    {"from": "booking_api", "to": "booking_mapper", "label": "Converts DTO", "tech": "function call", "covers": ["BE-M05"]},
    {"from": "booking_api", "to": "http_util", "label": "Sends REST requests", "tech": "function call", "covers": ["FE-L04", "BE-U05", "PP-BOOK-S02"]},
    {"from": "http_util", "to": "api_gateway", "label": "Calls /api/v1/bookings with JWE", "tech": "REST/HTTPS, JSON", "covers": ["FE-L04", "BE-U05"]},
    {"from": "api_gateway", "to": "booking_service", "label": "Routes /bookings to healthy instance", "tech": "REST/HTTPS", "covers": ["BE-U05", "PP-BOOK-S02"]},
    {"from": "ui_group", "to": "assets", "label": "Loads images, icons", "tech": "import", "covers": ["FE-S02"]}
  ] }
```

## 5. Design discussion

### 1. Cloud data migration

The package stores nothing. Booking data stays in the Booking databases and is read page by page through the gateway.

### 2. Deployment strategy

The package ships inside the single SPA build and is loaded with its route. It has no release cycle of its own.

### 3. Resilience

The package does not use Kafka. A conflict reloads the booking, an unavailable service offers a retry, and an unknown outcome is read again instead of being sent again. If one country's shard fails, the list still shows the other country. Rate limits and circuit breakers belong to the gateway (D07).

### 4. Observability

Each failed action shows the request ID that the gateway logged, so a receptionist's report can be traced.

### 5. Multi-tenancy

Not needed: a provider sees only its own bookings, which Booking Service enforces by ownership.

### 6. Security service

The gateway and Booking Service check the JWE and ownership. The allowed actions returned by the backend only drive which buttons are shown; they never grant a right.

### 7. Instances and scaling

Components have no instances of their own. The SPA runs once per browser. Booking Service runs two instances behind the gateway (D03, PP-BOOK-U01).

## 6. Checklist C4

- [x] Excalidraw, đúng thư mục, index đã cập nhật
- [x] Mọi component có công nghệ, mọi mũi tên có nhãn và kênh
- [x] Tầng UI / hook / service nhận ra được; UI không gọi service (FE-L02)
- [x] 18 element, 20 mũi tên, 0 cắt nhau, 0 chồng (script, chạy lại 2026-11-30 trên bố cục mới)
- [x] L1: không áp dụng (không phải backend); L2: không áp dụng
- [x] MI: Booking Service x 2 vẽ hai box chồng
- [x] Tên hàng xóm trùng frontend container
- [x] Đối chiếu API với D10 (PQ-60 đã chốt 2026-11-26, [[technical-documents/c4/04-component-booking-service#4. API REST cho frontend (PQ-60)|C4 L3 Booking Service §4]])
- [x] Review (PQ-59, 2026-11-28); S2-07 hoàn thiện sau
- [x] Tên, loại, công nghệ và kênh khớp D08, C4 03, C4 07 (S2-10, kiểm bằng script 2026-11-30)
- [ ] Review v2

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough|D12 Walkthrough]]
- [[design-rationales/frontend-design-rationales/03-booking-and-headless-components-rationale|Rationale FE 03]]
- [[technical-documents/c4/03-container-frontend|C4 L2 - Frontend Container]]
- [[c4-rules/00-index|C4 Rules]]
