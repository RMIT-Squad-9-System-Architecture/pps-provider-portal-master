---
tags: [c4, container, frontend, headless-component, architecture, pps]
aliases: [Frontend Container Diagram, C4 L2 Frontend, Provider Web App Container]
status: Draft
created: 2026-11-25
design: D09
---
# 🖥️ C4 L2 - Frontend Container của Provider Portal

> [!abstract] Tóm tắt
> **Frontend container diagram duy nhất** của Provider Portal (ARCH-D01), vẽ bằng Excalidraw. v1 (2026-11-25), team duyệt 2026-11-28 (PQ-58); v2 (2026-11-30, S2-10) đã đối chiếu tên và kênh với D08, C4 06, C4 07, chờ review. Lý do và quy tắc: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Walkthrough]].

**Điều hướng:** [[technical-documents/c4/00-index|🏠 C4 Architecture]] · ← Prev [[technical-documents/c4/01-context-provider-portal|C4 L1 Context]] · [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]]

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

![[technical-documents/c4/03-container-frontend.excalidraw]]

| Hạng mục | Nội dung |
|---|---|
| File | [[technical-documents/c4/03-container-frontend.excalidraw\|03-container-frontend.excalidraw]]; SVG do script sinh, Obsidian xuất lại khi lưu |
| Hình cho report | [[technical-documents/c4/03-container-frontend-for-report.png\|03-container-frontend-for-report.png]]: bản PNG đưa vào report M1, bỏ tiêu đề và phụ đề (phiên bản, ngày, mã PQ, S2), vì người chấm không biết các mã này; chú thích của hình này không có mã nội bộ. Hộp, mũi tên, nhãn giữ nguyên. Sửa sơ đồ thì xuất lại hình này. Chú thích bị bỏ phải nằm ở caption hoặc Explanatory note của report: quy ước mỗi nhóm module React là một container, lúc chạy là một SPA |
| Đánh số | `02` dành cho backend container (D08) |
| Màu chữ và tiêu đề | Chữ trắng trên Person, container và hệ thống ngoài theo [[c4-rules/03-excalidraw-c4-drawing#2. Ký hiệu element\|C4 Rules §2]] và D08 hiện tại (D08 đổi sang chữ trắng sau 2026-11-26, bản trước dùng `#111827`); chữ `#1a1a1a` trên component và nền trắng; tiêu đề dạng `[<Level> Diagram] <tên>` |
| Bố cục và v2 (2026-11-30) | Một trang dọc rộng 1200 px, chữ nhỏ nhất 16 px, in rộng 170 mm còn khoảng 6,4 pt (v1 khoảng 1,6 pt); build thử report thật (XeLaTeX) thì hình và caption vừa một trang ở bề rộng hết trang. Khung ghi chú luật đã bỏ khỏi hình, luật còn đủ ở [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale\|Rationale FE 02]] (F1 → F10). v2 đổi: chữ trắng trên container và hệ thống ngoài; loại ghi của Google Identity, PayPal Sandbox, Cloudflare R2 theo D08; Reusable → Headless thành `Uses button, field, dialog behaviour [props]` theo [[technical-documents/c4/07-component-headless\|C4 07]]; ba nhãn khác rút còn dưới 6 từ (`cookie` là refresh cookie trên `/auth`, D07); chú thích thêm dòng về box chồng. Bố cục xếp lại để mũi tên vào giữa cạnh hộp (cạnh có hai mũi tên thì chia đều): mỗi hệ thống ngoài đứng thẳng dưới gói gọi nó, hai gói Discount, Booking lên đầu hàng nên tên các khung ở góc trái dưới không bị mũi tên cắt, `Services send REST requests` vào cạnh phải của HttpUtil, legend thành dải ở đáy; mũi tên từ Accommodation Provider chạm đúng hộp, để không bị đọc là đi ra từ khung. Element và hai đầu mũi tên giữ như v1. Chờ review |
| v2.1 (2026-12-01) | Thêm container **Locale Messages** (`en`, `vi`, `th`) và mũi tên Business Components → Locale Messages `Reads labels [import]`; Browser Router ghi thêm việc đọc ngôn ngữ từ URL (F11, [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design\|D09 i18n]]). Box mới đặt bên phải Assets; mũi tên đi lên giữa Reusable và đường tới State Management rồi vào giữa cạnh phải của box, nên không cắt đường nào. Reusable dịch trái 20 px, nhãn của nó và của Reusable → Headless dịch theo. Chiều cao không đổi; ảnh cho report làm lại, cùng 3600 × 4515 px. Sau đó Tran Dinh Hai chỉnh tay trong Obsidian cho dễ đọc (Reusable, Utility, URL Config, nhãn "Reads labels" sang trái mũi tên, nhãn "Renders feature components" sang trái); giữ bản này, ảnh report làm lại từ SVG mới. Chờ review |
| Convention 1 | **Mỗi nhóm module React là một container**, theo slide W3 và cùng cách với CP. Lúc chạy tất cả là một SPA. Cùng ngoại lệ C4 Rules dùng cho modular monolith |
| Convention 2 | C4 Rules đòi một container diagram chung; ARCH-D01 đòi một BE + một FE. Theo đề bài |
| Khung | `Provider Portal [Software System]` chứa `Provider Web App [Frontend subsystem]` và API Gateway. Backend chỉ vẽ Gateway vì là thứ duy nhất FE gọi |
| Không vẽ | 7 microservice, Kafka, database (D08); nginx (D15) |

## 2. Element

| id | Element | Công nghệ | Trách nhiệm |
|---|---|---|---|
| `accommodation_provider` | Accommodation Provider | Person | Provider, lễ tân dùng chung tài khoản (A13) |
| `main` | Main | React | Component gốc, gắn store và router |
| `browser_router` | Browser Router | React Router | Đọc ngôn ngữ ở đầu URL; URL → trang, áp chặn truy cập |
| `security` | Security | React | Chặn trang, mở phiên, refresh, logout |
| `layout` | Layout | React | Khung trang, menu, thông báo |
| `page` | Page | React | Một trang mỗi màn hình, ghép component |
| `state_management` | State Management | Redux Toolkit | Phiên, tóm tắt provider, city, thông báo; chỉ bộ nhớ |
| `business_components` | 7 gói Auth, PMS, Profile, Property, Discount, Booking, Rating | React | Mỗi gói có UI, hook, service |
| `headless_components` | Headless Components | React hooks | Hành vi dùng chung, không service, không nghiệp vụ |
| `reusable_components` | Reusable Components | React, CSS | Nút, ô nhập, bảng, hộp thoại đã có kiểu |
| `utility` | Utility | TypeScript | Kiểm dữ liệu, địa chỉ theo nước, tiền, ngày |
| `http_util` | HttpUtil | Axios | Class REST dùng chung |
| `url_config` | URL Config | JSON | URL backend lúc chạy |
| `assets` | Assets | Static files | Icon, ảnh, font (có chữ Thái) |
| `locale_messages` | Locale Messages | TypeScript | Nhãn giao diện `en.ts`, `vi.ts`, `th.ts`; mỗi file tải khi cần (F11) |
| `api_gateway` | API Gateway | Spring Cloud Gateway | Cửa vào REST duy nhất của backend |
| `google_identity`, `payment_gateway`, `object_storage` | Google Identity, PayPal Sandbox, Cloudflare R2 | External | Trang đăng nhập, trang duyệt phí PMS, ảnh công khai |

## 3. Quan hệ và traceability

| Quan hệ | Kênh | Requirement |
|---|---|---|
| Provider → Main → Browser Router → Page → Business Components | HTTPS, render, props | FE-L01, FE-L02 |
| Browser Router → Security, Layout | render | PP-LOGIN-U02 |
| Security → State Management; Layout → State Management | dispatch, selector | FE-L05 |
| Security → HttpUtil | function call | PP-LOGIN-U02, U06; D07 E2, E5 |
| Business Components → State Management | selector, dispatch (qua hook) | FE-L03, FE-L05 |
| Business Components → HttpUtil → API Gateway | function call; REST/HTTPS, JSON | FE-L04, FE-S03, BE-U05 |
| Business Components → Headless Components | props | FE-U01, FE-U02 |
| Business Components → Reusable Components → Headless Components | props | FE-M01, FE-U01 |
| Business Components → Utility; HttpUtil → URL Config | import | FE-S02, PP-REG-M01 → M03 |
| Layout, Business Components → Assets | import | FE-S02 |
| Business Components → Locale Messages | import | Mở rộng của team, không có ID requirement (F11) |
| Auth Components → Google Identity | HTTPS redirect | PP-REG-U01, PP-LOGIN-U01 |
| PMS Components → PayPal Sandbox | HTTPS redirect | PP-PMS-S01 |
| Profile, Property Components → Cloudflare R2 | HTTPS | PP-PROFILE-M01, PP-ROOM-S05 |

Gói → API → service: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#9. Màn hình, gói và API|D09 §9]].

## 4. Spec

Spec đầy đủ, sinh từ file sơ đồ theo [[c4-rules/02-c4-level-rules#4. Spec trước khi vẽ|Level Rules §4]]; `id` trùng element id trong file Excalidraw. Mọi quan hệ có `covers`; element không có `covers` là đầu mút của ít nhất một quan hệ có (U2). `business_components` là khung nhóm 7 gói trên hình; quan hệ bắt đầu từ khung áp cho cả 7 gói.

```json
{ "title": "[Container Diagram] Provider Web App",
  "elements": [
    {"id": "pp_boundary", "kind": "system_boundary", "name": "Provider Portal", "parent": "web_boundary"},
    {"id": "web_boundary", "kind": "system_boundary", "name": "Provider Web App", "parent": "pp_boundary"},
    {"id": "business_components", "kind": "container_boundary", "name": "Business Components (group of 7 packages)", "parent": "web_boundary"},
    {"id": "accommodation_provider", "kind": "person", "name": "Accommodation Provider", "tech": "", "parent": null},
    {"id": "api_gateway", "kind": "container", "name": "API Gateway", "tech": "Spring Cloud Gateway", "parent": "pp_boundary", "covers": ["BE-U05"]},
    {"id": "main", "kind": "container", "name": "Main", "tech": "React", "parent": "web_boundary"},
    {"id": "http_util", "kind": "container", "name": "HttpUtil", "tech": "Axios", "parent": "web_boundary", "covers": ["FE-L04", "FE-S03"]},
    {"id": "browser_router", "kind": "container", "name": "Browser Router", "tech": "React Router", "parent": "web_boundary"},
    {"id": "security", "kind": "container", "name": "Security", "tech": "React", "parent": "web_boundary"},
    {"id": "state_management", "kind": "container", "name": "State Management", "tech": "Redux Toolkit", "parent": "web_boundary", "covers": ["FE-L05"]},
    {"id": "url_config", "kind": "container", "name": "URL Config", "tech": "JSON", "parent": "web_boundary"},
    {"id": "layout", "kind": "container", "name": "Layout", "tech": "React", "parent": "web_boundary"},
    {"id": "page", "kind": "container", "name": "Page", "tech": "React", "parent": "web_boundary"},
    {"id": "assets", "kind": "container", "name": "Assets", "tech": "Static Files", "parent": "web_boundary"},
    {"id": "locale_messages", "kind": "container", "name": "Locale Messages", "tech": "TypeScript", "parent": "web_boundary"},
    {"id": "headless_components", "kind": "container", "name": "Headless Components", "tech": "React hooks", "parent": "web_boundary", "covers": ["FE-U01", "FE-U02"]},
    {"id": "reusable_components", "kind": "container", "name": "Reusable Components", "tech": "React, CSS", "parent": "web_boundary"},
    {"id": "utility", "kind": "container", "name": "Utility", "tech": "TypeScript", "parent": "web_boundary"},
    {"id": "auth_components", "kind": "container", "name": "Auth Components", "tech": "React", "parent": "business_components"},
    {"id": "pms_components", "kind": "container", "name": "PMS Components", "tech": "React", "parent": "business_components"},
    {"id": "profile_components", "kind": "container", "name": "Profile Components", "tech": "React", "parent": "business_components"},
    {"id": "property_components", "kind": "container", "name": "Property Components", "tech": "React", "parent": "business_components"},
    {"id": "discount_components", "kind": "container", "name": "Discount Components", "tech": "React", "parent": "business_components"},
    {"id": "booking_components", "kind": "container", "name": "Booking Components", "tech": "React", "parent": "business_components", "covers": ["PP-ROOM-M02", "PP-BOOK-S02"]},
    {"id": "rating_components", "kind": "container", "name": "Rating Components", "tech": "React", "parent": "business_components"},
    {"id": "google_identity", "kind": "system", "name": "Google Identity", "tech": "OIDC provider", "parent": null, "external": true},
    {"id": "payment_gateway", "kind": "system", "name": "PayPal Sandbox", "tech": "Payment gateway", "parent": null, "external": true},
    {"id": "object_storage", "kind": "system", "name": "Cloudflare R2", "tech": "S3 object storage", "parent": null, "external": true}
  ],
  "rels": [
    {"from": "accommodation_provider", "to": "main", "label": "Uses in browser", "tech": "HTTPS", "covers": ["FE-L01"]},
    {"from": "main", "to": "browser_router", "label": "Sets up routing", "tech": "render", "covers": ["FE-L01"]},
    {"from": "browser_router", "to": "security", "label": "Checks page access", "tech": "render", "covers": ["PP-LOGIN-U02"]},
    {"from": "browser_router", "to": "layout", "label": "Wraps pages", "tech": "render", "covers": ["PP-LOGIN-U02"]},
    {"from": "browser_router", "to": "page", "label": "Renders matched page", "tech": "render", "covers": ["FE-L01", "FE-L02"]},
    {"from": "layout", "to": "assets", "label": "Loads icons, fonts", "tech": "import", "covers": ["FE-S02"]},
    {"from": "layout", "to": "state_management", "label": "Hook reads session and notices", "tech": "selector", "covers": ["FE-L05"]},
    {"from": "security", "to": "state_management", "label": "Stores session", "tech": "dispatch", "covers": ["FE-L05"]},
    {"from": "security", "to": "http_util", "label": "Supplies token, sends refresh, logout", "tech": "function call", "covers": ["PP-LOGIN-U02", "PP-LOGIN-U06"]},
    {"from": "page", "to": "business_components", "label": "Renders feature components", "tech": "props", "covers": ["FE-L01", "FE-L02"]},
    {"from": "business_components", "to": "assets", "label": "Loads images, icons", "tech": "import", "covers": ["FE-S02"]},
    {"from": "business_components", "to": "state_management", "label": "Hooks read, update shared state", "tech": "selector, dispatch", "covers": ["FE-L03", "FE-L05"]},
    {"from": "business_components", "to": "http_util", "label": "Services send REST requests", "tech": "function call", "covers": ["FE-L04", "FE-S03", "BE-U05"]},
    {"from": "http_util", "to": "url_config", "label": "Reads backend URL", "tech": "import", "covers": ["FE-S02"]},
    {"from": "http_util", "to": "api_gateway", "label": "Calls /api/v1 with JWE, cookie", "tech": "REST/HTTPS, JSON", "covers": ["FE-L04", "FE-S03", "BE-U05"]},
    {"from": "business_components", "to": "utility", "label": "Validates and formats", "tech": "import", "covers": ["FE-S02", "PP-REG-M01", "PP-REG-M02", "PP-REG-M03"]},
    {"from": "business_components", "to": "locale_messages", "label": "Reads labels", "tech": "import", "covers": []},
    {"from": "business_components", "to": "headless_components", "label": "Passes loader, actions and templates", "tech": "props", "covers": ["FE-U01", "FE-U02"]},
    {"from": "business_components", "to": "reusable_components", "label": "Uses styled elements", "tech": "props", "covers": ["FE-M01", "FE-U01"]},
    {"from": "reusable_components", "to": "headless_components", "label": "Uses button, field, dialog behaviour", "tech": "props", "covers": ["FE-M01", "FE-U01"]},
    {"from": "auth_components", "to": "google_identity", "label": "Redirects to sign in", "tech": "HTTPS, OIDC", "covers": ["PP-REG-U01", "PP-LOGIN-U01"]},
    {"from": "pms_components", "to": "payment_gateway", "label": "Redirects to approve fee", "tech": "HTTPS", "covers": ["PP-PMS-S01"]},
    {"from": "profile_components", "to": "object_storage", "label": "Loads logo", "tech": "HTTPS", "covers": ["PP-PROFILE-M01", "PP-ROOM-S05"]},
    {"from": "property_components", "to": "object_storage", "label": "Loads room images", "tech": "HTTPS", "covers": ["PP-PROFILE-M01", "PP-ROOM-S05"]}
  ] }
```

## 5. Design discussion

### 1. Cloud data migration

The frontend stores no business data. The browser keeps the access token in memory and an HttpOnly refresh cookie. Room images and logos are read directly from Cloudflare R2 over public URLs, so image traffic does not pass through the team's machines.

### 2. Deployment strategy

The SPA is built once into a Docker image with nginx and deployed on Machine 3, separately from the backend (Common Requirements section 5). The backend URL is read from a configuration file at start-up, so the same image runs in every environment. Hosting details belong to D15.

### 3. Resilience

Kafka is not used by the frontend. HttpUtil applies timeouts, retries only safe GET requests, and turns every failure into one typed error. Circuit breaking happens at the gateway (D07). The interface distinguishes an expired session, a service that is temporarily unavailable and an unknown outcome. The gateway enforces rate limits and HttpUtil respects `Retry-After`. The single nginx instance is not replicated, which is an accepted limit.

### 4. Observability

Every request carries `X-Request-Id`, which appears in error messages so that a user report can be matched to backend logs. No observability product is drawn because no requirement asks for one at Milestone 1.

### 5. Multi-tenancy

Not needed: each provider is an account of one platform, and isolation is done by ownership checks in the backend, not by separate tenants.

### 6. Security service

Account Service issues the JWE and the gateway checks it. The Security container guards pages only for usability; authorisation is always enforced by the backend. The refresh token cannot be read by JavaScript, and a content security policy limits scripts to the application itself.

### 7. Instances and scaling

All module groups run in one SPA inside each browser, so no instance count applies to them. The static files are served by one nginx instance. The API Gateway has one instance (D03 R13).

## 6. Checklist C4

- [x] Vẽ bằng Excalidraw, đúng thư mục, đã cập nhật index
- [x] Mọi container có công nghệ, mọi mũi tên có nhãn và kênh
- [x] 24 element liên thông, 23 mũi tên, 0 cắt nhau, 0 cắt qua box, 0 nhãn chồng (script, chạy lại 2026-11-30 trên bố cục mới)
- [x] L1: không áp dụng (không phải backend component)
- [x] L2: không áp dụng ở frontend; Gateway tra Discovery ở D08
- [x] MI: không có container nhiều instance; lý do ở §5.7
- [x] Tên và id trùng D03, D07, D08 (`api_gateway`, `token_revocation_store`, `provider_web_app` là khung)
- [x] Tên, loại, công nghệ và kênh khớp D08, C4 06, C4 07 (S2-10, kiểm bằng script 2026-11-30)
- [x] Review của team cho v1 (PQ-58, 2026-11-28)
- [ ] Review v2

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Walkthrough]]
- [[design-rationales/frontend-design-rationales/02-frontend-architecture-rationale|Rationale FE 02]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]
- [[c4-rules/00-index|C4 Rules]]
- [[knowledge/w3/04-frontend-architecture-styles|W3 Frontend Architecture Styles]]
