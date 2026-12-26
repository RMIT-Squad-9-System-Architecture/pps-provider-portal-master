---
tags: [design-rationale, frontend, headless-component, architecture, milestone-1, pps]
aliases: [Frontend Architecture Rationale, Rationale D09, Rationale FE 02]
status: approved
created: 2026-11-25
---
# 🖥️ Frontend Architecture (D09) - Design Rationale

> [!abstract] Tóm tắt
> Ghi lý do của D09: React SPA kiểu headless, gói theo tính năng, state toàn cục tối thiểu, một lối ra backend. Nơi giữ token theo D07 E2 (**đã chốt**); **F1 → F10 team duyệt 2026-11-28** (PQ-58), F1 vẽ theo quy ước tuần 3 của môn.

**Điều hướng:** [[design-rationales/00-index|Design Rationales]] · [[design-rationales/frontend-design-rationales/00-index|Frontend Rationale Index]] · ← Prev [[design-rationales/frontend-design-rationales/01-ui-styles-rationale|UI Styles]]

## Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bối cảnh]] |
| 2 | [[#2. Đề xuất]] |
| 3 | [[#3. Lựa chọn thay thế đã cân nhắc]] |
| 4 | [[#4. Trade-off và rủi ro]] |
| 5 | [[#5. Tác động tới quality attributes]] |
| 6 | [[#6. Trạng thái phê duyệt]] |
| 7 | [[#7. Sửa sơ đồ 2026-11-30]] |
| 8 | [[#8. Đổi tài khoản giữa các tab 2026-12-25]] |

## 1. Bối cảnh

| Hạng mục | Nội dung |
|---|---|
| Yêu cầu | ARCH-D01, D03, D05, D06; FE-L01 → L05, FE-U01, FE-U02; FE-M01 → M03, FE-S02, FE-S03; PP-LOGIN-U01, U02, U06 |
| Đầu vào | D03 (`provider_web_app`), [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale\|Rationale 07]] E2, E5, SDD Edge, Geo Model, PQ-51 |
| Vấn đề | (1) C4 chuẩn coi SPA là một container, không vẽ được kiến trúc. (2) Booking, phòng, giảm giá cùng mẫu danh sách + hành động, dễ lặp code. (3) Token trong bộ nhớ mất khi tải lại trang và khi mở nhiều tab. (4) Nhiều mã lỗi của D07 phải hiện đúng nghĩa |
| Nguồn | S1-29, issue #78; trao đổi với Tran Dinh Hai 2026-11-25 |

Giải thích: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Walkthrough]].

## 2. Đề xuất

| # | Nội dung | Vì sao |
|---|---|---|
| F1 | Mỗi nhóm module React vẽ thành một container | Quy ước khóa học W3, cùng cách CP; C4 Rules đã dùng ngoại lệ này cho modular monolith |
| F2 | Gói theo tính năng (UI + hook + service) và lớp headless | FE-U01, FE-U02; giảm lặp giữa booking, phòng, giảm giá |
| F3 | Vite + React + TypeScript, React Router, Redux Toolkit, Axios | React là bắt buộc; Redux, Axios trùng ví dụ của thầy; TypeScript bắt lỗi DTO sớm |
| F4 | Store toàn cục chỉ giữ dữ liệu nhiều màn hình dùng; không lưu xuống đĩa | FE-L05; tránh dữ liệu cũ; giữ E2 |
| F5 | Refresh một lần cho cả tab, khóa giữa các tab bằng `navigator.locks` | Không làm E5 thu hồi nhầm phiên |
| F6 | `HttpUtil` đổi mọi lỗi thành `ApiError`; chỉ tự thử lại `GET` | Một chỗ xử lý mã lỗi; không nhân đôi thao tác ghi |
| F7 | Headless: action button, form field, table, confirm | Đủ 2 phần tử UI chung + 2 component nghiệp vụ |
| F8 | Headless không import service, State hay gói nghiệp vụ | Dùng lại và test độc lập (FE-U02) |
| F9 | Danh sách booking hỏi lại mỗi 15 s khi tab đang hiện | Không có yêu cầu thời gian thực; không mở thêm kênh |
| F10 | URL backend đọc lúc khởi động từ file cấu hình | Một image chạy được mọi môi trường |
| F11 | Đa ngôn ngữ chỉ ở client: `en` (mặc định), `vi`, `th`; ngôn ngữ ở đầu URL; nhãn trong `en.ts`, `vi.ts`, `th.ts` có kiểu chung (container Locale Messages); ngày, số, USD định dạng bằng `Intl`, năm Dương lịch ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/02-i18n-design\|D09 i18n]]) | Provider ở VN và TH; backend đã trả mã lỗi nên không phải sửa; thêm ngôn ngữ chỉ thêm một file (extensibility). Không có ID requirement: phần mở rộng của team |

## 3. Lựa chọn thay thế đã cân nhắc

| Điểm | Phương án | Vì sao không chọn |
|---|---|---|
| F1 | Một hộp SPA | Không thể hiện kiến trúc, không trace được luồng (M1-P02) |
| F1 | Vẽ FE chung hình với BE | Trái ARCH-D01 |
| F2 | N-Tier (thư mục hook, service chung) | Cấp Simplex; phải mở ba thư mục cho một tính năng |
| F2 | Modularized không headless | Cấp Medium; lặp logic bảng và nút |
| F2 | Micro-frontend | Quá nặng cho 3 người, không có yêu cầu |
| F3 | Next.js | Render phía server làm token trong bộ nhớ và cookie phức tạp hơn; app sau đăng nhập không cần SEO |
| F3 | Context API thay Redux | Mỗi lần đổi làm render lại rộng; khó tách lớp state rõ |
| F3 | Thư viện headless có sẵn (Radix, TanStack Table) | Dùng được nhưng không chứng minh team tự tách hành vi; phần bảng tự viết để trình bày FE-U02. [[assignment-requirements/forum-qna/discussion-08/03-interpretation\|Forum D08]] (2026-12-01): thầy cho dùng thư viện như ShadCN, Radix để làm đẹp hoặc dùng lại cấu trúc HTML, miễn headless để component nghiệp vụ tùy biến theo trang; M2 vẫn dùng được chúng cho dialog, select, popover |
| F4 | Mọi dữ liệu server vào Redux | Dữ liệu cũ, nhiều code đồng bộ |
| F4 | TanStack Query | Thêm một lớp cache phải giải trình; hook của gói đã đủ |
| F5 | `BroadcastChannel` chia sẻ access token | Đưa token ra khỏi bộ nhớ của tab |
| F6 | Mỗi service tự bắt lỗi | Lặp và lệch nhau |
| F8 | Headless nhận service (slide W3 truyền service vào hook) | Truyền **hàm** tải dữ liệu đạt cùng mục đích mà headless không biết service |
| F9 | WebSocket, SSE | Thêm kênh giữ kết nối qua Gateway, không có requirement |
| F10 | URL nằm trong bản build | Mỗi môi trường phải build lại |
| F11 | Dịch ở backend (`Accept-Language`) | Sửa mọi service và contract; mã lỗi đã đủ |
| F11 | Ngôn ngữ chỉ ở `localStorage` hay cookie | Gửi link thì mất ngôn ngữ |
| F11 | Tên miền con theo ngôn ngữ | Thêm DNS, chứng chỉ, CORS, cookie (D07 E2) |
| F11 | JSON với `react-i18next` | Khóa không được TypeScript kiểm; có thể dùng ở M2 nếu cần |

## 4. Trade-off và rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Người chấm theo C4 thuần hỏi vì sao nhiều container | Quy ước ghi trên hình và trong note; câu trả lời soạn sẵn |
| Headless khó đọc với người mới | Đặt tên theo hành vi, có component mẫu và test hook |
| Tải lại trang tốn một lượt refresh | Hiện khung chờ; một request nhẹ |
| `navigator.locks` không có ở trình duyệt cũ | Còn lớp `409` của backend |
| Polling trễ tối đa 15 s | Chấp nhận; có nút tải lại |
| Luật kiểm ở FE lệch BE | BE là nguồn đúng; test cùng bộ ví dụ |
| SSO làm mất trang đang nhập | Cảnh báo trước khi chuyển sang Google |
| Thiếu bản dịch, dịch sai (F11) | Kiểu `Messages = typeof en` báo thiếu khóa lúc build; người nói tiếng Việt, tiếng Thái đọc lại trước demo |
| `th-TH` mặc định ghi năm Phật lịch (F11) | Dùng `th-TH-u-ca-gregory` |
| Email từ backend vẫn tiếng Anh (F11) | Giới hạn đã biết của cách chỉ làm ở client |

## 5. Tác động tới quality attributes

| Thuộc tính | Tốt | Xấu |
|---|---|---|
| Maintainability | Một tính năng một thư mục; một chỗ xử lý lỗi | Nhiều lớp hơn để đọc |
| Extensibility | Màn hình danh sách mới chỉ cần loader + template | Headless đổi API là ảnh hưởng nhiều gói |
| Resilience | Phân biệt rõ 401, 503, 504; không mất phiên khi 503 | Không có chế độ offline |
| Performance | Tải theo route; ảnh lấy thẳng từ R2 | Thêm một lượt refresh khi mở trang |
| Security | Token không chạm đĩa; một lối ra; CSP | Vẫn phụ thuộc không có XSS trong lúc phiên mở |
| Scalability | File tĩnh, nginx phục vụ nhẹ | Polling tăng theo số lễ tân |

## 6. Trạng thái phê duyệt

| Mục | Trạng thái |
|---|---|
| Nơi giữ token (D07 E2) | ✅ Tran Dinh Hai 2026-11-25 |
| F1 → F10 | ✅ Team PP 2026-11-28 (PQ-58): theo đề xuất |
| Sơ đồ v1 | 📝 Chờ review; v2 ở S2-10 sau D12, D13 |
| F11 và sơ đồ v2.1 (Locale Messages) | 📝 Tran Dinh Hai đề xuất 2026-12-01 theo yêu cầu của Luong Chi Bach; chờ team review |

## 7. Sửa sơ đồ 2026-11-30

Tran Dinh Hai chốt, chờ team review. Không đổi các quyết định đã duyệt ở mục 2.

| Thay đổi | Vì sao |
|---|---|
| Sơ đồ một trang dọc, không chia view | Chữ đọc được trong report (6,4 pt). CL-03 cho chia nhưng không bắt buộc; muốn chia Container diagram thì nhóm hiểu là cần hỏi thêm |
| Chữ trắng trên container và hệ thống ngoài | Theo C4 Rules §2 và D08 hiện tại |
| Loại của ba hệ thống ngoài ghi như D08 | Một thứ một tên ở mọi sơ đồ (ARCH-D06) |
| Reusable → Headless là `[props]`, có cả hộp thoại | Khớp C4 07: Reusable đi qua component headless, component đó mới gọi hook |
| Nhãn quan hệ dưới 6 từ | C4 Level Rules §1 |
| Xếp lại để mũi tên vào giữa cạnh hộp; mỗi hệ thống ngoài đứng dưới gói gọi nó | Nhiều mũi tên chạm sát góc hộp nên khó đọc (Tran Dinh Hai xem sơ đồ). Đổi thứ tự bảy gói trên hình, không đổi gói hay quan hệ |

## 8. Đổi tài khoản giữa các tab 2026-12-25

Tran Nhat Minh chốt; cách làm ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#7.2. Nhiều tab (F5)|D09 §7.2]]. Các tab dùng chung cookie refresh, nên sau khi một tab đăng nhập tài khoản khác, tab cũ có thể nhận token của provider đó và ghi vào nhầm tài khoản. Tab cũ chỉ đóng phiên tại chỗ; gọi logout hoặc gửi `signed-out` bị loại vì sẽ đăng xuất luôn tài khoản vừa đăng nhập. Tin chỉ mang `providerId`, access token vẫn không rời bộ nhớ của tab (khác phương án chia sẻ token đã loại ở §3).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Walkthrough]]
- [[technical-documents/c4/03-container-frontend|C4 L2 - Frontend Container]]
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]]
- [[knowledge/w3/04-frontend-architecture-styles|W3 Frontend Architecture Styles]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]]
