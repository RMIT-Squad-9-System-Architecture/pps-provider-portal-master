---
id: PLAN-M1-02
design: D07
tags: [planning, milestone-1, design-walkthrough, api-gateway, service-discovery, security, resilience, pps]
aliases: [D07 Walkthrough, Edge Security and Resilience Walkthrough]
status: proposed
created: 2026-11-25
---
# 🛡️ D07 - Walkthrough Edge, Security & Resilience

> [!abstract] Tóm tắt
> Request từ ngoài đi qua **một API Gateway**, được giới hạn tốc độ, kiểm token, rồi định tuyến tới instance khỏe do Service Discovery cung cấp. Hai điểm **đã chốt** (Tran Dinh Hai, 2026-11-25): Token Revocation Store lỗi thì **từ chối và trả `503`**; frontend giữ **access JWE 15 phút trong bộ nhớ, refresh token 7 ngày trong cookie HttpOnly**. E3 → E13 **team duyệt 2026-11-28** theo đề xuất (PQ-61); CP đồng ý quota Kafka E11 (K75) và mã `503` cho PP-API-01 (K74) ngày 2026-11-28. Con số và cấu hình nằm ở [[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]; note này giải thích **vì sao** và **chuyện gì xảy ra khi hỏng**.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/00-index|D07 Index]] · ← Prev [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] · Next → [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/00-index|D09 Frontend Container]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Đầu vào và phạm vi]] |
| 2 | [[#2. Bức tranh chung]] |
| 3 | [[#3. Đường đi của một request]] |
| 4 | [[#4. Service Discovery]] |
| 5 | [[#5. Rate limit]] |
| 6 | [[#6. Token và phiên đăng nhập]] |
| 7 | [[#7. Login và circuit breaker]] |
| 8 | [[#8. Booking failover]] |
| 9 | [[#9. Khi từng thành phần hỏng]] |
| 10 | [[#10. Quyền truy cập các kho và Kafka]] |
| 11 | [[#11. Độ phủ requirement và thay đổi truy vết]] |
| 12 | [[#12. Tác động tới các design sau]] |
| 13 | [[#13. Chuẩn bị vấn đáp]] |

## 1. Đầu vào và phạm vi

| Nguồn | D07 dùng gì | Trạng thái nguồn |
|---|---|---|
| D03 §3, R7, R13 | 7 service, Gateway x 1, Discovery x 2, Kafka x 1 ở Máy 4; Gateway chỉ đọc `revoked:*`; từng service tự kiểm token | ✅ PQ-17 |
| D04 R11, R12, SM-01 → SM-03 | Bộ đếm login sai, khóa 15 phút, refresh token xoay vòng theo `family_id` | ✅ R11, R12 |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#8. Redis và vô hiệu hóa cache\|D05 §8, §9]] | 15 PostgreSQL + 4 Redis + Elasticsearch ở Máy 6, không standby | ✅ PQ-44, PQ-119 |
| D05 §5.1, G2 | Token mang `providerId` để định tuyến | ✅ D05 (PQ-48, duyệt 2026-11-30) |
| [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#8. ACL và phân vùng tin cậy\|D06 §3, §8]] | Consumer group, SASL principal theo service | ✅ D06 (PQ-52) · ✅ PQ-53 |
| API contract PR #3 (`05b3393`) | Partner key, mã lỗi, ngưỡng 50 / 10 / 5 request mỗi giây, quota 5 MiB/s | PR chưa merge. Phần D07 dùng giống bản D06 ghim (`5e71144`) |
| Forum D02, CL-01 | Máy 4 chung Kafka + Gateway + Discovery là đủ; CL-01 không có ID nào thuộc D07 | ✅ |
| [[assignment-requirements/forum-qna/discussion-04/00-index\|Forum D04]] (PQ-02) | JWE sau SSO cũng bị thu hồi | ✅ Giảng viên xác nhận (ghi nhận 2026-11-29) |

**Ngoài phạm vi:** circuit breaker PayPal (D04 R13a), giao thức Kafka (D06), sơ đồ container chính thức (D08), bố trí máy (D15), runbook và đo đạc (GĐ2, D15).

Nhãn dùng trong note: ✅ đã chốt · 📝 đề xuất D07, team đã duyệt 2026-11-28 (PQ-61), con số đo lại ở GĐ2 · 🤝 cần CP đồng ý. Mã **E1 → E13** trỏ tới [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07]].

## 2. Bức tranh chung

Có **hai cửa vào**: REST đi qua Gateway, Kafka đi thẳng vào broker. Vì vậy bảo vệ phải đặt ở cả hai cửa.

```mermaid
flowchart TB
    FE["PP Web App<br/>trình duyệt"] -- "HTTPS 443" --> GW
    CPR["CP backend<br/>PP-API-01, PP-API-09"] -- "HTTPS 443 + partner key" --> GW
    CPK["CP, PMS"] -- "SASL + TLS" --> K["Kafka x 1<br/>ACL + quota"]
    subgraph M4["Máy 4"]
        GW["API Gateway x 1<br/>rate limit, token, breaker"]
        SD["Discovery Service x 2<br/>bắt buộc credential"]
        K
    end
    GW -- "tra instance" --> SD
    GW -- "chỉ đọc revoked:*" --> RV["Máy 6<br/>Token Revocation Store"]
    GW --> ACC["Account x 2"] & CAT["Catalogue x 1"] & BKG["Booking x 2"] & RAT["Rating x 1"] & PMSI["PMS Integration x 1"]
    K <--> BKG
    ACC -- "ghi" --> RV
    style M4 fill:#ffffff,stroke:#1F618D,color:#1a1a1a
    style GW fill:#1F618D,stroke:#154360,color:#ffffff
    style SD fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style K fill:#935116,stroke:#6E2C00,color:#ffffff
    style RV fill:#6C3483,stroke:#4A235A,color:#ffffff
```

Sơ đồ Mermaid trên là bản rút gọn để đọc nhanh. Bản đầy đủ của D07:

![[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/02-edge-security-view.excalidraw]]

| Hạng mục | Nội dung |
|---|---|
| File | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/02-edge-security-view.excalidraw\|02-edge-security-view]] |
| Vai trò | **Bản làm việc** của D07, ký hiệu C4 level Container, đầu vào cho D08. Không nộp như container diagram thứ hai (ARCH-D01) nên để trong sandbox, cùng cách với D03 §8 |
| Phạm vi | Hai cửa vào (REST, Kafka), Discovery, Token Revocation Store. Không vẽ database, 3 Redis còn lại, Google, Email, PayPal, R2 và Kafka của Account, Catalogue, Rating: xem D08 và D03 View 1, View 2 |
| L1 (4 layer) | Không áp dụng (không có component diagram) |
| L2 (Discovery) | ✅ `Discovery Service x 2`; 7 service "Registers / sends heartbeat"; Gateway "Resolves service instances" |
| Multi-instance | ✅ Account, Booking, Search, Discovery vẽ 2 box chồng lệch phải + xuống, nhãn `x 2` (MI-1 → MI-3) |
| Kết nối | ✅ Script kiểm (v2, 2026-11-30): 15 element thành một khối liền, 24 mũi tên giữ đúng hai đầu như v0.1, 24 nhãn nằm cạnh đúng mũi tên, 0 cắt nhau, 0 cắt qua box, 0 nhãn chồng |
| Bố cục và v2 (2026-11-30) | Một trang dọc rộng 1200 px, chữ nhỏ nhất 16 px: in rộng 170 mm còn khoảng 6,4 pt (v0.1 khoảng 1,8 pt). Khung luật E1 → E13 bỏ khỏi hình, luật còn đủ ở [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale#2. Quyết định và đề xuất\|Rationale 07 §2]]. Loại và kênh theo D08 và D15 V5: Kafka `Kafka KRaft`, Discovery `Eureka`, Customer Portal và Shared PMS là `External System`; Gateway → service và đăng ký Discovery `[HTTPS]` (v0.1 ghi `[REST]`, `[HTTP]`), Redis `[RESP]`, Kafka với CP và PMS `[Kafka, SASL_SSL]`. Quota 5 MiB/s bỏ chữ "proposed" vì CP đã đồng ý (K75, 2026-11-28). Bốn nhãn rút còn dưới 6 từ (`cookie` là refresh cookie trên `/auth`, E2). Mũi tên vào giữa cạnh hộp, cạnh có hai mũi tên thì chia đều; trừ ba thanh dài API Gateway, Discovery, Kafka. Hộp và quan hệ giữ như v0.1. Tran Dinh Hai sửa, chờ review |
| v2.1 (2026-12-01) | Theo CL-04: thêm mũi tên Gateway → Search "Routes /search [HTTPS]" đi từ mép phải Gateway; Search đổi chỗ với Event Notification để mũi tên vào được cạnh phải của Search; mô tả Search thành "Answers CP and provider search"; legend bỏ "Search ... have no REST route". Theo Forum D07: Shared PMS ghi `[External System: Shared by both squads]` thay cho "Cross-squad partner". Sau đó Tran Dinh Hai kéo lại bố cục trong Obsidian (Account, Discovery, Search, Event dịch trái; mũi tên mới đi làn bên phải Gateway); script dựng thẳng các mũi tên bị nghiêng và gắn lại các đầu bị rời, rồi Tran Dinh Hai chỉnh vị trí chữ và chốt bản cuối. **Còn 1 chỗ cắt** giữa mũi tên mới và Booking → Kafka, Tran Dinh Hai chấp nhận vì Search nằm giữa Discovery, Kafka và hai mũi tên Kafka của PMS, Booking nên lối nào cũng phải cắt một đường. Ảnh Phụ lục C làm lại từ bản cuối, vẫn 3600 × 4785 px, vừa một trang. Chờ review |
| Hình cho report | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/02-edge-security-view-for-report.png\|02-edge-security-view-for-report.png]]: bản PNG cho Phụ lục C của report, bỏ tiêu đề và phụ đề (phiên bản, ngày, mã PQ, D07, D08) vì người chấm không biết các mã này; chú thích của hình không có mã nội bộ. Build thử report: hình rộng hết trang, cao 226 mm, vừa một trang cùng caption. Sửa sơ đồ thì xuất lại hình này |
| SVG | Sinh cùng lúc bằng script để xem trên GitHub; Obsidian tự xuất lại khi mở và lưu file |

Event Notification **không có** route REST nên không nằm sau Gateway. Từ 2026-12-01 Search có thêm route `/search/**` cho provider tìm phòng ([[assignment-requirements/clarifications/04-2026-11-30-room-search-requirement|CL-04]]): kiểm JWE, giới hạn tốc độ theo provider và breaker theo instance như các route khác ([[technical-documents/sdd/01-edge-security-resilience|SDD Edge]]).

## 3. Đường đi của một request

Thứ tự kiểm được chọn để **việc rẻ chạy trước, việc đắt chạy sau**, và không gì vào service khi chưa qua đủ các bước.

```mermaid
flowchart TB
    A["1. Gắn X-Request-Id<br/>xóa header nội bộ do client gửi"] --> B["2. CORS, giới hạn kích thước body"]
    B --> D{"3. Rate limit theo IP<br/>(route /auth)"}
    D -- "Vượt" --> D4["429 + Retry-After"]
    D -- "Đạt hoặc không áp dụng" --> E{"4. Danh tính hợp lệ?<br/>JWE, partner key hoặc route công khai"}
    E -- "Không" --> E4["401 hoặc 403"]
    E -- "JWE hợp lệ" --> F{"5. Đã thu hồi?"}
    F -- "Đã thu hồi" --> E4
    F -- "Không kiểm được" --> F5["503 AUTH_STATE_UNAVAILABLE"]
    F -- "Chưa" --> G{"6. Rate limit theo<br/>providerId, upload hoặc partner"}
    E -- "Partner key đúng" --> G
    E -- "Route công khai" --> R{"7. Rate limit<br/>toàn Gateway"}
    G -- "Vượt" --> D4
    G -- "Đạt" --> R
    R -- "Vượt" --> D4
    R -- "Đạt" --> C{"8. Có route?"}
    C -- "Không" --> C4["404"]
    C -- "Có" --> H{"9. Có instance khỏe?"}
    H -- "Không" --> H5["503 có kiểm soát"]
    H -- "Có" --> I["10. Chuyển tới service<br/>service tự kiểm lại token và quyền sở hữu"]
    style F5 fill:#922B21,stroke:#641E16,color:#ffffff
    style H5 fill:#922B21,stroke:#641E16,color:#ffffff
    style I fill:#1E8449,stroke:#145A32,color:#ffffff
    style A fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
```

Đường dẫn `/api/v1` lạ được coi là route cần đăng nhập: không có token thì `401`, có token hợp lệ thì `404`.

Bảng route, timeout, mã lỗi: [[technical-documents/sdd/01-edge-security-resilience#2. Route|SDD §2]] và [[technical-documents/sdd/01-edge-security-resilience#9. Mã lỗi|§9]].

**Ba lớp kiểm quyền, mỗi lớp một câu hỏi:**

| Lớp | Câu hỏi | Ví dụ |
|---|---|---|
| Gateway | Anh là ai, token còn hiệu lực không? | Token đã logout → `401 TOKEN_REVOKED` |
| Security filter của service | Token có thật do Account phát không, đúng role không? | Gọi thẳng vào Booking, bỏ qua Gateway, không có token → `401` |
| Tầng service nghiệp vụ | Anh có **sở hữu** bản ghi này không? | Provider A duyệt booking của provider B → `403` |

Gateway **không** gửi danh tính bằng header kiểu `X-User-Id`: header thường giả được nếu ai đó vào được mạng nội bộ. Service đọc danh tính từ chính JWE.

## 4. Service Discovery

Dùng Eureka x 2 peer trên Máy 4 (D03 R13). Gateway **chỉ** định tuyến bằng danh sách lấy từ Eureka, không ghi cứng địa chỉ (BE-U06).

### 4.1. Credential theo từng service (E9 📝)

| User | Được làm | Không được làm |
|---|---|---|
| `eureka-<service>` (7 user) | Đăng ký, heartbeat, hủy **đúng tên ứng dụng của mình** | Đăng ký dưới tên service khác |
| `eureka-pp-gateway` | Đọc registry | Ghi |
| `eureka-peer` | Sao chép giữa hai peer | Dùng từ ngoài Máy 4 |

**Vì sao không dùng một mật khẩu chung:** một mật khẩu chung chặn được người ngoài, nhưng nếu service Rating bị chiếm thì kẻ đó đăng ký được một instance giả tên `PP-ACCOUNT` và nhận mật khẩu của mọi provider. Credential theo tên ứng dụng chặn đúng trường hợp này.

CP đồng ý dùng chung Eureka (K76, 2026-11-28): tên ứng dụng có tiền tố `pp-` / `cp-` (Eureka lưu tên app dạng chữ hoa nên hiện là `PP-*`, `CP-*`), mỗi team một user Eureka, team nào đổi cấu hình Eureka server thì báo team kia trước. Gateway PP chỉ định tuyến tới `PP-*`.

### 4.2. Tắt self-preservation (E9 📝)

Mặc định khi mất quá nhiều heartbeat, Eureka **ngừng xóa** instance vì nghĩ là lỗi mạng. Cluster của PP chỉ có 10 instance: tắt Máy 1 là mất 5 trên 10 (50%), Eureka sẽ giữ nguyên 5 instance đã chết. Với cluster nhỏ, hành vi này gây hại nhiều hơn lợi.

**Đánh đổi:** nếu mạng giữa Máy 4 và Máy 1, 2 đứt thật, Eureka xóa hết và Gateway trả `503`. Điều đó đúng sự thật vì Gateway cũng ở Máy 4 và cũng không gọi tới được.

### 4.3. Readiness không phụ thuộc database (E10 📝)

Endpoint readiness chỉ trả lời "process này nhận request được không". Nó **không** gồm trạng thái của từng PostgreSQL. Nếu gồm, `booking_vn` chết sẽ làm **cả hai** instance Booking "không khỏe", Gateway loại cả hai và khách Thái cũng không được phục vụ, trái với lý do tách shard.

### 4.4. Không còn instance (BE-U07)

| Tình huống | Gateway làm gì |
|---|---|
| Một instance chết, còn instance khác | Chuyển sang instance kia (§7, §8) |
| Không còn instance nào | `503` ngay kèm `Retry-After`, không chờ hết timeout |
| Cả hai Eureka chết | Dùng danh sách lần cuối còn trong bộ nhớ, kết hợp health check của Gateway |
| Gateway khởi động lại **trong lúc** cả hai Eureka chết | Không có danh sách → mọi route `503` tới khi một Eureka lên |

## 5. Rate limit

BE-U04 đòi bốn thứ: **phạm vi, ngưỡng, cửa sổ, phản hồi**. Bảng đầy đủ ở [[technical-documents/sdd/01-edge-security-resilience#4. Rate limit|SDD §4]].

| Cửa vào | Phạm vi | Cách chặn | Phản hồi |
|---|---|---|---|
| REST từ CP | Mỗi partner key, mỗi nhóm API | Ngưỡng trong contract: 50 và 10 request mỗi giây | `429 RATE_LIMITED` + `Retry-After` |
| REST từ PP FE, chưa đăng nhập | Mỗi IP, mỗi nhóm route `/auth` | 📝 ví dụ login 20 request mỗi 60 s | như trên |
| REST từ PP FE, đã đăng nhập | Mỗi `providerId` | 📝 30 request mỗi giây | như trên |
| Kafka từ CP | SASL principal của CP | 🤝 Quota byte của broker | Broker làm chậm, không từ chối |

Nhóm "event suggestions 5 request mỗi giây" của contract chỉ dùng ở cấp Simplex/Medium (REST, WebSocket); ở Ultimo luồng này đi Kafka nên Gateway PP không có route đó.

**Đếm ở đâu (E6 📝):** trong bộ nhớ Gateway, cửa sổ trượt chính xác. Gateway chỉ có **một** instance (D03 R13) nên bộ nhớ là đủ đúng, không thêm Redis thứ năm và không thêm thứ có thể hỏng trên đường đi của mọi request. Bộ đếm nằm sau một interface để đổi sang Redis khi có Gateway thứ hai. Đánh đổi: Gateway khởi động lại thì bộ đếm về 0.

**Vì sao Kafka dùng quota byte:** request Kafka không qua Gateway nên không trả `429` được. CP cũng hiểu BE-U04 như vậy cho chiều PP → CP (contract `03-quality-attributes` §4), nên hai team giải trình giống nhau.

**Ba cơ chế chống dò mật khẩu không trùng nhau:**

| Cơ chế | Chặn | Không chặn được |
|---|---|---|
| Rate limit theo IP ở Gateway | Một máy thử nhiều tài khoản | Nhiều IP cùng thử một tài khoản |
| Khóa sau 5 lần sai trong 60 s (PP-LOGIN-M02) | Nhiều IP cùng thử một tài khoản | Một máy thử mỗi tài khoản vài lần |
| `login_attempt` | Không chặn; để điều tra | - |

Ngưỡng IP (20) cố ý cao hơn ngưỡng khóa (5) để demo PP-LOGIN-M02 không bị Gateway chặn trước.

## 6. Token và phiên đăng nhập

### 6.1. Hai loại token (E2 ✅)

| | Access token | Refresh token |
|---|---|---|
| Dạng | JWE | Chuỗi ngẫu nhiên, **không** phải JWE |
| Thời hạn | 15 phút | 7 ngày |
| Giữ ở đâu trên FE | Bộ nhớ JavaScript, mất khi tải lại trang | Cookie `HttpOnly`, JavaScript không đọc được |
| Gửi đi đâu | Header `Authorization` của mọi API | Trình duyệt chỉ tự gửi tới `/api/v1/auth` |
| Lưu ở backend | Không lưu | Chỉ lưu hash SHA-256 (`refresh_token`) |

Phần ✅ là: thời hạn, nơi giữ, FE và Gateway cùng domain gốc, có CORS. Thuộc tính chi tiết của cookie là 📝 (SDD §6).

**Hệ quả cho triển khai:** trình duyệt gọi thẳng Gateway bằng CORS, tức phương án (a) của PLAN-M2-01 PQ-118. Domain (PQ-106) trở thành điều kiện bắt buộc của phiên đăng nhập, không chỉ của Google SSO.

**CSRF:** API thường dùng header `Authorization` nên trang khác không giả được. Chỉ `/auth/refresh` và `/auth/logout` dùng cookie; hai route này kiểm `SameSite=Strict`, `Origin` đúng danh sách và bắt buộc một header riêng.

### 6.2. JWE có chữ ký bên trong (E3 📝)

Token trả cho frontend là **JWE** (PP-LOGIN-M01, U01). Nội dung được mã hóa bên trong là một JWT **đã ký** bằng khóa riêng của Account.

```mermaid
flowchart LR
    subgraph J["JWE - mã hóa A256GCM"]
        S["JWT ký ES256<br/>sub, role, jti, sid, exp, idp"]
    end
    ACC["Account<br/>giữ khóa ký riêng + khóa mã hóa"] --> J
    J --> V["Gateway và 6 service có REST<br/>giải mã + kiểm chữ ký bằng khóa công khai"]
    style J fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style S fill:#1F618D,stroke:#154360,color:#ffffff
    style ACC fill:#1E8449,stroke:#145A32,color:#ffffff
```

**Vì sao cần chữ ký:** muốn kiểm token thì mỗi service phải có khóa giải mã. Với khóa đối xứng, ai **giải mã** được thì cũng **tạo** được token. Không có chữ ký, một service bị chiếm sẽ tự phát được token của bất kỳ provider nào. Có chữ ký thì chỉ Account tạo được.

Event Notification không có REST nên không được cấp khóa. Search có route `/search/**` từ 2026-12-01 (CL-04) nên được cấp khóa như các service có REST khác. Định dạng, claim, xoay khóa: [[technical-documents/sdd/01-edge-security-resilience#5. Access token|SDD §5]].

### 6.3. Logout và thu hồi (E1 ✅, E4 📝)

```mermaid
sequenceDiagram
    autonumber
    participant FE as PP Web App
    participant GW as API Gateway
    participant AC as Account Service
    participant DB as Account shard
    participant RV as Token Revocation Store
    FE->>GW: POST /auth/logout (JWE + cookie)
    GW->>AC: chuyển tiếp
    AC->>DB: revoked_at = now cho cả family
    AC->>RV: SET revoked:{jti} và revoked:sid:{familyId} có TTL
    alt Redis ghi xong
        AC-->>FE: 204, xóa cookie
    else Redis lỗi
        AC-->>FE: 503 LOGOUT_PENDING, xóa cookie
        Note over AC,RV: Refresh token đã chết trong DB, job ghi lại Redis mỗi 10 s
    end
    FE->>GW: Dùng lại JWE cũ
    GW->>RV: MGET revoked:ready, revoked:{jti}, revoked:sid:{sid}
    GW-->>FE: 401 TOKEN_REVOKED
```

| Câu hỏi | Trả lời |
|---|---|
| Vì sao thu hồi cả `sid`? | Trong 15 phút một phiên có thể có nhiều access token còn hạn vì đã refresh. Chỉ thu hồi token đang cầm thì token cũ hơn vẫn dùng được |
| Redis mất dữ liệu thì thu hồi theo `jti` có mất không? | Key `jti` mất, nhưng không hở. Logout luôn thu hồi **cả phiên**, không có thao tác nào chỉ thu hồi `jti`; Account dựng lại `revoked:sid` từ `refresh_token.revoked_at` |
| Áp cho phiên SSO không? | Có, mọi JWE do ứng dụng phát (✅ giảng viên xác nhận, [[assignment-requirements/forum-qna/discussion-04/03-interpretation\|Forum D04]]). Token của Google nằm ngoài phạm vi |
| Token đã logout có bị giải mã không? | Có, một lần: `jti`, `sid` nằm trong phần mã hóa nên Gateway chỉ biết token đã logout sau khi tra thu hồi. Biết rồi thì trả `401 TOKEN_REVOKED` ngay, không dùng claim, không chuyển tới service. Đây là cách nhóm đọc câu "You shall not decrypt a token if you know it is already logged out"; phương án không chọn ở [[assignment-requirements/forum-qna/discussion-04/03-interpretation#2. Câu về giải mã token đã logout\|Forum D04 §2]] |
| Token hết hạn? | Bị từ chối bằng `exp`, không cần Redis (PP-LOGIN-M03) |
| Khóa tài khoản có đá phiên đang mở không? | **Không** (E13 📝). Nếu có, ai biết email của provider đều đá được họ ra bằng cách cố tình gõ sai 5 lần |
| Reset mật khẩu, đóng tài khoản? | Thu hồi **mọi** family của tài khoản |

**Redis mất sạch dữ liệu thì sao (E4).** Khi đó không còn key `revoked:*` nào, nhìn giống như "chưa ai bị thu hồi". Để không nhầm, Gateway bắt buộc phải thấy key `revoked:ready`; không thấy thì coi như không kiểm được và trả `503`. Account chỉ đặt key này sau khi ghi lại các family bị thu hồi trong 16 phút gần nhất từ cả hai shard, hoặc sau khi chờ đủ 16 phút (lúc đó mọi token cũ đã hết hạn).

**Giới hạn đã biết:** logout gặp đúng lúc Redis lỗi thì trả `503`, không báo thành công. Sau khi Redis chạy lại, token đó có thể còn dùng được **tối đa 10 s** tới khi job ghi lại.

### 6.4. Refresh (E5 📝)

| Tình huống | Kết quả |
|---|---|
| Token đúng, còn hạn | Token mới, token cũ `ROTATED` (SM-03 T2). Hạn 7 ngày tính từ lúc đăng nhập, **không** kéo dài mỗi lần refresh |
| Token vừa bị thay **trong 10 s** | `409 REFRESH_IN_PROGRESS`, không phát token, không thu hồi. FE thử lại với cookie mới |
| Token đã bị thay **quá 10 s** | Thu hồi cả family (SM-03 T4), vì đây là dấu hiệu token bị đánh cắp |
| Tài khoản `DEACTIVATED` | `401` |
| Shard của tài khoản lỗi | `503`, **không** xóa cookie |

Khoảng 10 s cần cho trường hợp hai tab cùng refresh. FE vẫn phải chủ động tránh bằng cách chỉ cho một tab refresh tại một thời điểm (D09).

## 7. Login và circuit breaker

### 7.1. Breaker theo từng instance (E7 📝)

Tutorial W8 gắn **một** breaker cho cả route. Với Account x 2, cách đó có lỗ hổng: một instance bị treo làm khoảng 50% lời gọi lỗi, breaker mở và chặn luôn instance đang khỏe. PP-LOGIN-U06 lại đòi "tiếp tục gửi request tới đích khỏe". Vì vậy mỗi instance có breaker riêng, và bộ cân bằng tải bỏ qua instance có breaker mở.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> CLOSED
    CLOSED --> OPEN: đủ 5 lời gọi và lỗi từ 50%
    OPEN --> HALF_OPEN: sau 10 s và health check báo khỏe
    HALF_OPEN --> CLOSED: 2 lời gọi thử đạt
    HALF_OPEN --> OPEN: lời gọi thử lỗi
```

```mermaid
sequenceDiagram
    autonumber
    participant FE as PP Web App
    participant GW as API Gateway
    participant A1 as account-1
    participant A2 as account-2
    FE->>GW: POST /auth/login
    alt Cả hai khỏe
        GW->>A1: chuyển tiếp
        A1-->>FE: 200 + JWE + cookie, hoặc 401 INVALID_CREDENTIALS
    else account-1 không nhận kết nối
        GW-xA1: kết nối bị từ chối
        GW->>A2: gửi lại, vì chắc chắn A1 chưa nhận
        A2-->>FE: 200 hoặc 401
    else Breaker cả hai đang mở
        GW-->>FE: 503 AUTH_SERVICE_UNAVAILABLE ngay lập tức
    end
```

### 7.2. Lỗi nào được tính là "instance hỏng" (E10 📝)

| Kết quả | Tính vào breaker? | Vì sao |
|---|---|---|
| Từ chối kết nối, đứt kết nối, hết timeout, `500`, `502`, `504` | **Có** | Instance có vấn đề |
| `503` không có `X-Dependency-Failure` | **Có** | Service không chỉ ra phụ thuộc phía sau, nên coi là lỗi của instance |
| `400`, `401`, `403`, `409`, `423`, `429` | Không | Service vẫn sống; sai mật khẩu không phải là sự cố |
| `503` có `X-Dependency-Failure` | Không | Instance khỏe, một shard phía sau lỗi. Tính vào thì `account_vn` chết sẽ chặn cả provider Thái |

Để timeout của shard không biến thành timeout của instance, timeout SQL (1 s) phải **ngắn hơn** timeout của Gateway (3 s).

**Ngoại lệ về chậm:** route `/auth/sso/**`, `/ratings/**`, `/pms/**` và hai route upload ảnh chờ Google, CP, PayPal hoặc R2 nên câu trả lời chậm ở đó không tính vào luật chậm của breaker; lỗi và hết timeout vẫn tính. `503` có `X-Dependency-Failure` cũng không tính là chậm, dù trả lời sau bao lâu.

### 7.3. Không bao giờ lẫn "sai mật khẩu" với "hệ thống lỗi"

| Trả về | Khi nào | Cộng bộ đếm khóa? |
|---|---|---|
| `401 INVALID_CREDENTIALS` | Đã so mật khẩu và sai; hoặc email / phone không tồn tại (vẫn chạy một lần hash giả để thời gian trả lời giống nhau) | Có, nếu tài khoản tồn tại |
| `423 ACCOUNT_LOCKED` + thời điểm mở | Đang khóa | Không |
| `403 ACCOUNT_NOT_ACTIVATED` | Mật khẩu đúng, chưa kích hoạt | Không |
| `503 AUTH_SERVICE_UNAVAILABLE` | Không còn instance Account nào | Không |
| `503 AUTH_DATA_UNAVAILABLE` | `account_global` chết và route không có trong cache; hoặc shard chết | Không |
| `503 SSO_PROVIDER_UNAVAILABLE` | Google lỗi | Không |
| `429 RATE_LIMITED` | Vượt ngưỡng IP | Không |

Mọi đường lỗi đều **không phát token**. Không có nhánh nào cấp quyền khi chưa xác thực.

### 7.4. Gửi lại có chọn lọc (E8 📝)

Gateway chỉ tự gửi lại **một lần**, sang instance khác, và chỉ khi **chắc chắn request chưa tới** (không mở được kết nối). Hết thời gian chờ thì **không** gửi lại thao tác ghi: instance cũ có thể đã xử lý xong, gửi lại sẽ đếm login sai hai lần hoặc duyệt booking hai lần. `GET` được gửi lại cả khi đứt kết nối.

### 7.5. SSO Google

FE dùng Authorization Code + PKCE, đưa `code` cho Account; Account đổi code, kiểm ID token (chữ ký, `iss`, `aud`, `exp`, `nonce`), tra `sso_subject` ra shard (D05 §4.2), rồi phát **JWE của ứng dụng** chứa danh tính Google cùng `providerId` và role (PP-LOGIN-U01). Account gọi Google qua breaker riêng: Google lỗi không ảnh hưởng login bằng mật khẩu.

## 8. Booking failover

PP-BOOK-U01 đòi **hai cửa vào** đều tự chuyển sang instance dự phòng. Hai cửa dùng hai cơ chế khác nhau (A12 ✅):

| | PP FE (lễ tân) | CP |
|---|---|---|
| Cửa vào | `/api/v1/bookings` qua Gateway | Kafka `rs.booking.*.request` |
| Ai phát hiện instance chết | Gateway: kết nối lỗi, breaker, health check | Kafka: mất heartbeat |
| Chuyển sang đâu | `booking-2` | Partition gán lại cho `booking-2` trong cùng group |
| Mất bao lâu (chưa đo) | Process chết: gần như ngay. VM chết: tối đa 500 ms kết nối cho mỗi lần chọn trúng | Tối đa 10 s `session.timeout`, cộng rebalance |
| Vì sao không xử lý trùng | Duyệt, hủy kiểm trạng thái và `version` (SM-08) | Business key `orderId`, `cancel-{bookingId}` (D06 §4) |
| Client phải đổi gì | Không | Không |

```mermaid
sequenceDiagram
    autonumber
    participant LT as PP Web App
    participant GW as API Gateway
    participant B1 as booking-1
    participant B2 as booking-2
    participant K as Kafka
    participant CP as Customer Portal
    Note over B1: booking-1 bị tắt
    LT->>GW: Duyệt booking
    GW-xB1: không kết nối được
    GW->>B2: gửi lại
    B2-->>LT: 200 CONFIRMED
    CP->>K: rs.booking.create.request lần 1
    Note over K,B2: tối đa 10 s, partition chuyển sang booking-2
    K->>B2: giao request chưa commit
    B2-->>K: response cùng correlationId
    K-->>CP: kết quả, không tạo booking trùng
```

Nếu lần 1 của CP hết 10 s, lần gửi lại mang cùng `orderId` nên nhận đúng kết quả đã lưu. Tắt có chủ đích thì instance rời group ngay, không phải chờ 10 s.

**Duyệt booking mà hết thời gian chờ:** Gateway trả `504 OUTCOME_UNKNOWN`; FE **đọc lại trạng thái** thay vì bấm lại. Duyệt một booking đã `CONFIRMED` trả lại trạng thái hiện tại, không tạo hiệu ứng lần hai (D10 xác nhận).

**Client web chờ lâu hơn Gateway** (upload logo 35 s, Gateway 30 s; Tran Nhat Minh 2026-12-25): khi service chậm, FE nhận được `504 OUTCOME_UNKNOWN` của Gateway rồi đọc lại trạng thái, thay vì tự cắt trước và gửi lại một thao tác có thể vẫn đang chạy.

**Nói thẳng giới hạn:** dự phòng ở đây là dự phòng **service**, đúng chữ của PP-BOOK-U01. Cả hai instance dùng chung DB ở Máy 6, không có standby (PQ-44).

## 9. Khi từng thành phần hỏng

| Hỏng | Người dùng thấy gì | Cơ chế |
|---|---|---|
| 1 instance Account hoặc Booking | Không thấy gì, có thể chậm một lần | §7, §8 |
| Cả 2 Account | Đăng nhập, refresh `503`; **người đang có access token vẫn làm việc** tới khi token hết hạn | Gateway tự kiểm JWE, không gọi Account |
| Catalogue, Rating hoặc PMS Integration (1 instance) | Riêng phần đó `503`, phần khác chạy | Breaker và fallback theo route |
| 1 Eureka | Không thấy gì | Peer còn lại |
| 2 Eureka | Không thấy gì cho tới khi instance đổi địa chỉ hoặc Gateway khởi động lại | Danh sách lần cuối |
| Token Revocation Store | API cần đăng nhập `503`; API partner, login vẫn chạy | E1; bộ đếm khóa lùi về DB (R11) |
| `account_global` | Login có trong cache vẫn chạy, còn lại `503` | D05 §9.1 |
| 1 shard | Nước đó `503`, nước kia bình thường | §4.3, §7.2 |
| Kafka | REST chạy; luồng với CP và PMS dừng tạm | D03 R13, outbox |
| API Gateway | **Toàn bộ REST dừng**; CP ↔ PP qua Kafka vẫn chạy | Docker tự khởi động lại |
| Máy 4 | REST và Kafka dừng | Điểm lỗi đơn do DEP-U04 |
| Máy 6 | Gateway còn sống, trả `503` có kiểm soát | D05 §9 |
| Mất mạng FE ↔ Gateway | FE báo mất kết nối, giữ dữ liệu đang nhập | D09 |

> [!warning] Điểm yếu lớn nhất
> Fail-closed biến Token Revocation Store thành điểm mà **mọi API cần đăng nhập** phụ thuộc, và nó nằm chung Máy 6 với mọi database. Chấp nhận vì Máy 6 chết thì các service cũng không phục vụ được, nên fail-open gần như không mua thêm được thời gian chạy; còn khi chỉ riêng container Redis chết thì Docker dựng lại nhanh. Con số phục hồi **chưa đo**.

## 10. Quyền truy cập các kho và Kafka

| Tài nguyên | Nguyên tắc | Chi tiết |
|---|---|---|
| Token Revocation Store | Account ghi; Gateway chỉ đọc `revoked:*` | SDD §7 |
| 3 Redis còn lại | Một user, chỉ service sở hữu | SDD §7 |
| Elasticsearch | TLS, một user chỉ trên `pp-rooms-*` | SDD §7 |
| PostgreSQL | Một user ứng dụng + một user migration mỗi instance | D05 §2.1 |
| Kafka | Một principal mỗi service, ACL theo topic, quota | D06 §8, SDD §8 |
| API partner | Chỉ hai endpoint của contract; Gateway chứng minh mình với service bằng secret riêng (E12 📝) | SDD §3 |

### Chia quota Kafka (E11 🤝)

Contract tính 5 MiB/s cho **một** principal PP. D06 tách thành 7 principal, mà Kafka tính quota riêng từng principal, nên phải chia sao cho **tổng không vượt 5 MiB/s**.

| Principal | KiB/s | Căn cứ |
|---|---|---|
| `pp-search` | 3072 | Contract ước tính trả lời search khoảng 2.5 MB/s |
| `pp-booking` | 1024 | Response, outcome, ảnh chụp tồn kho |
| `pp-catalogue` | 256 | Ảnh chụp phòng, branch |
| `pp-rating` | 256 | Summary mỗi 10 phút |
| `pp-pms` | 256 | Listing, reservation PMS |
| `pp-account` | 128 | Ít thay đổi |
| `pp-event` | 128 | Bonus 🎁, lưu lượng thấp |
| **Tổng** | **5120 KiB/s = 5 MiB/s** | Đúng trần contract |

Số chia là ước tính, phải đo ở GĐ2. Mất đi: service rảnh không cho service bận mượn phần của mình. Nếu CP chọn một principal PP chung thì bảng này không cần. Lưu ý gửi CP: quota theo principal tính **cả** topic nội bộ `pp.*`, trong khi contract mới ước tính theo luồng search.

## 11. Độ phủ requirement và thay đổi truy vết

| ID | Đáp ứng ở | Bằng chứng ở M2 |
|---|---|---|
| BE-U04 | §5 | Drill T07 |
| BE-U05 | §3, SDD §2 | Route và `404` |
| BE-U06 | §4.1 | Drill T03, gồm cả đăng ký sai tên ứng dụng |
| BE-U07 | §4.4, §9 | Drill T02, T06 |
| BE-U08, PP-LOGIN-U06 | §7 | Drill T01, T02, và một instance **treo** (không chỉ tắt) |
| PP-LOGIN-S01 | §7.3; chuẩn hóa phone E.164 (D04) | Login bằng hai định danh |
| PP-LOGIN-S02 | Bị PP-LOGIN-M01 thay thế (AGENTS §3b.1); JWT ký chỉ nằm **bên trong** JWE | - |
| PP-LOGIN-M01 | §6.2 | Giải mã và xem claim |
| PP-LOGIN-M02 | §5, D04 R11, R12 | 5 lần sai trộn email và phone |
| PP-LOGIN-M03, M04 | §6.3 | Logout, hết hạn, Redis mất dữ liệu |
| PP-LOGIN-U01 | §7.5 | Claim có danh tính Google |
| PP-LOGIN-U02 | §6.1, §6.4 | Refresh cho phiên local và SSO |
| PP-LOGIN-U03, U04 | D05 §4.2; §7.3 không dò shard khi lỗi | Cache miss |
| PP-BOOK-U01 | §8 | Drill T04 |
| INT-M03 | §10, SDD §3, §8 | Sai partner key; ACL Kafka từ chối |
| BE-S03 (không bị thay thế) | Cookie, security, filter tách khỏi tầng nghiệp vụ: §3, §6 | Cấu trúc package ở D10, D11 |
| BE-M05 | JWE chỉ chứa claim cần dùng, không có `shard_id`, phone, mật khẩu | Claim mẫu ở SDD §5 |

### Thay đổi truy vết để dán vào PR

| Hạng mục D01 | Đề xuất cập nhật |
|---|---|
| BE-U04 → BE-U08 | Trỏ D07 §3 → §5, §7 và SDD Edge |
| PP-LOGIN-M01 → M04, U01, U02, U06 | Trỏ D07 §6, §7; thêm `revoked:sid:*`, `revoked:ready` |
| PP-BOOK-U01 | Trỏ D07 §8 cho cửa Gateway, D06 §3 cho cửa Kafka |
| INT-M03 | Trỏ D07 §10 |

Câu hỏi còn mở: [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|sổ PQ]] (PQ-61, PQ-57 và phần quota của PQ-53 đã chốt 2026-11-28).

## 12. Tác động tới các design sau

| Design | Phải làm |
|---|---|
| D08 | Gateway x 1, `Discovery Service` x 2; mũi tên Gateway → Token Revocation Store **chỉ đọc**; Event không có mũi tên từ Gateway; từ 2026-12-01 có thêm Gateway → Search (CL-04, Tran Nhat Minh sửa D08); không thêm Redis cho rate limit |
| D09 | Token trong bộ nhớ, refresh bằng cookie, một tab refresh tại một thời điểm, xử lý từng mã lỗi ở SDD §9, CORS |
| D10 | Duyệt và hủy booking lặp lại an toàn; readiness không gồm DB; timeout SQL 1 s |
| D11 | Như D10 cho PMS Integration; secret Gateway không áp dụng vì không có API partner |
| D12 | Hiển thị `504 OUTCOME_UNKNOWN` bằng cách đọc lại trạng thái |
| D14 | Vẽ chính thức login, logout, refresh, failover (Mermaid ở đây là nháp) |
| D15 | PQ-118 theo (a), domain PQ-106, IP thật khi có reverse proxy, TLS nội bộ, thứ tự khởi động, RAM Redis rate limit ở Máy 4 không cần nữa |
| D17 | §9, §13 và bảng trade-off ở Rationale 07 |
| ERD | **Không thêm cột.** Thêm index `refresh_token (revoked_at)` cho việc ghi lại Redis; ghi ở field guide Account (hình ERD v0.2.1 không vẽ index) |

## 13. Chuẩn bị vấn đáp

| Question | Answer |
|---|---|
| Why does the gateway reject requests when Redis is down? | *"PP-LOGIN-M03 says a revoked token must be refused. If we cannot check, we cannot promise that. Most outages that take this Redis down also take the databases down, because they share one machine, so failing open would buy very little."* |
| Do you decrypt a token that is already logged out? | *"The token ids are inside the encrypted part, so the gateway learns that a token is logged out only after it decrypts it and checks Redis. From that moment it rejects the request, uses none of the claims and forwards nothing. Putting the ids in the protected header would let us check first; we kept the approved design and noted it as an option."* |
| Why sign the token if it is already encrypted? | *"With a shared key, whoever can decrypt can also create a token. The inner signature means only Account Service can issue one, even if another service is compromised. What the frontend receives is still a JWE."* |
| Why not keep tokens in localStorage? | *"Any script on the page can read localStorage. The refresh token lives in an HttpOnly cookie, so a script cannot steal a seven-day session. The access token lives in memory and expires in fifteen minutes."* |
| Why one circuit breaker per instance? | *"With one breaker per route, a single hung instance produces about fifty percent errors and blocks the healthy one too. PP-LOGIN-U06 asks us to keep sending requests to the healthy destination."* |
| Is a wrong password counted as a failure by the breaker? | *"No. It is a correct answer from a healthy service. Only connection errors, timeouts and server errors count."* |
| Your gateway is a single point of failure. | *"Yes, and so is Machine 4, which the assignment asks to share. The gateway is stateless and restarts on its own, and CP bookings use Kafka, so they do not depend on it. A second gateway on the same machine would not survive that machine."* |
| Why is the rate limiter in memory? | *"There is exactly one gateway, so memory is accurate and adds no new dependency to every request. The counter sits behind an interface, so a second gateway would switch it to Redis."* |
| Could an attacker lock a provider out by typing wrong passwords? | *"They can block new logins for fifteen minutes, which the requirement demands. They cannot end sessions already open, because locking does not revoke tokens."* |
| What if both booking instances share one database that fails? | *"Then bookings of that country stop. PP-BOOK-U01 asks for a redundant service instance, and we provide that. We chose not to run a standby database, and we state that limit openly."* |

## 🔗 Liên kết kiến thức
- [[design-rationales/architecture-design-rationales/07-edge-security-resilience-rationale|Rationale 07 - Edge, Security & Resilience]]
- [[technical-documents/sdd/01-edge-security-resilience|SDD - Edge, Security & Resilience]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-06-s1-29-edge-frontend-design/00-index|HO-M1-06]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough|D05 Data Storage]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-03-d04-data-model-erd-conventions/04-state-machines|State Machines]]
- [[sandbox/planning/plan-milestone-2/plan-m2-01-deployment-research/05-network-and-security|PLAN-M2-01 Network & Security]]
- [[knowledge/w8/04-circuit-breaker/04-tutorial-resilience4j|W8 Resilience4j Tutorial]]
- [[knowledge/w6/04-api-gateway-vs-service-discovery|W6 Gateway vs Discovery]]
