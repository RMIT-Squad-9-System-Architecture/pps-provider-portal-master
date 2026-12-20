---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, dependencies, pps]
aliases: [Sprint 5 Dependencies, PLAN-M2-08 Dependencies]
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# 🔗 Sprint 5 - Bảng phụ thuộc

> [!abstract] TL;DR
> Hai đường găng: **sự kiện dữ liệu** (topic Kafka → chi nhánh, listing → booking giữ phòng → read model Search → API tìm kiếm), toàn bộ nằm trên một owner; và **đăng nhập** (đăng ký → JWE → logout → Gateway kiểm token → kiểm thật S11-7). Phụ thuộc ngoài lớn nhất là **CP chưa có client Kafka**: task phía PP tự kiểm bằng message mẫu theo catalog D06.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/03-github-backlog|Backlog]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. Bảng phụ thuộc]] |
| 2 | [[#2. Sơ đồ]] |
| 3 | [[#3. Đường găng]] |
| 4 | [[#4. Phụ thuộc ngoài sprint]] |

## 1. Bảng phụ thuộc

Loại: **Cứng** = chưa xong thì không bắt đầu được. **Mềm** = làm song song được bằng dữ liệu giả, nối thật khi bên kia xong. **Ngoài** = ngoài Sprint 5 (mục 4).

| Task | Cần trước | Loại | Lý do | Nếu chưa có |
|---|---|---|---|---|
| S5-01 | - | - | - | - |
| S5-02 | - | - | - | - |
| S5-03 | PQ-901 → PQ-904 | Cứng | Lịch và phạm vi phải chốt trước khi sửa PLAN-M2-03 (AGENTS §3j.2) | Giữ bản Draft, chưa tạo issue |
| S5-04 | S5-07 | Cứng | Gateway lấy instance từ Discovery (M2-01.1 AC 2) | Route tĩnh tạm tới Máy 1, 2 |
| S5-05 | S5-10, S5-11 | Mềm | Cần JWE thật và key `revoked:*` để kiểm | Kiểm bằng token sinh từ khóa test |
| S5-06 | S5-04; partner key trong env pool | Cứng | Partner key đi qua route của Gateway | - |
| S5-07 | - | - | Eureka 2 instance đã chạy trên Máy 4 (PLAN-M2-07) | - |
| S5-08 | S5-15, S5-16 | Mềm | Trang đăng ký cần shell và API client | Làm API trước, trang sau |
| S5-09 | S5-08; SMTP Resend | Cứng | Kích hoạt tài khoản vừa đăng ký; SMTP đã xong (PLAN-M2-07 S12) | Mailpit ở local |
| S5-10 | S5-08; khóa token | Cứng | Đăng nhập tài khoản đã có; khóa ký JWE đã có (HO-M2-07 06) | - |
| S5-11 | S5-10; Redis thu hồi | Cứng | Thu hồi token đã cấp; user Redis đã có (HO-M2-07 05) | - |
| S5-12 | S5-10, S5-05 | Mềm | Profile là route bảo vệ | Gọi thẳng service ở local |
| S5-13 | S5-08, S5-37 | Cứng | Phát event khi provider đổi; cần topic | Topic tự tạo ở Kafka local |
| S5-14 | S5-05, S5-10, S5-11 | Cứng | Kiểm cả chuỗi trên `main` (#160, #166, #168) | Dời sang đầu Sprint 6 |
| S5-15 | - | - | Repo FE đã có từ Sprint 3 (S3-02) | - |
| S5-16 | S5-15, S5-04 | Mềm | Gọi API thật qua Gateway | Mock response |
| S5-17 | S5-15 | Cứng | Tiền tố ngôn ngữ nằm trên router | - |
| S5-18 | S5-15 | Cứng | Trang nằm trong app shell | - |
| S5-19 | S5-37, S5-16 | Cứng (topic), Mềm (FE) | Event chi nhánh cần topic | Topic local |
| S5-20 | S5-19 | Cứng | Listing thuộc một chi nhánh | - |
| S5-21 | S5-20 | Cứng | Cần listing để xem, sửa | - |
| S5-22 | S5-21; S5-30 | Cứng; Mềm | Chặn archive khi còn booking active | Kiểm bằng bản ghi booking giả |
| S5-23 | S5-20; bucket R2 | Cứng | Ảnh gắn với listing; R2 đã xong (PLAN-M2-07 S9) | - |
| S5-24 | S5-19, S5-06 | Cứng | Danh sách thành phố lấy từ chi nhánh; CP gọi bằng partner key | - |
| S5-25 | S5-13, S5-20, S5-30, S5-33, S5-37 | Cứng | Read model dựng từ 4 loại snapshot | Dựng từng loại khi có |
| S5-26 | S5-25; request từ CP | Cứng; Ngoài | Tìm trên read model; CP gửi request qua Kafka | Message mẫu theo catalog D06 |
| S5-27 | S5-25 | Cứng | - | - |
| S5-28 | S5-25, S5-23 | Cứng | Listing còn trống kèm ảnh | Không ảnh: trả object key rỗng |
| S5-29 | S5-20, S5-37; request từ CP | Cứng; Ngoài | Booking cho listing có thật | Message mẫu |
| S5-30 | S5-29 | Cứng | Giữ phòng khi booking tạo | - |
| S5-31 | S5-29, S5-16, S5-05 | Cứng; Mềm | Lễ tân duyệt booking đã có; trang bảo vệ | Gọi API ở local |
| S5-32 | S5-16; dữ liệu rating từ CP | Mềm; Ngoài | Trang cần API client; rating do CP gửi | Seed rating giả |
| S5-33 | S5-37 | Cứng | Cần topic | Topic local |
| S5-34 | S5-37; dữ liệu sự kiện từ CP | Cứng; Ngoài | Chỉ nhận dữ liệu CP (M2-09.1 AC) | Message mẫu |
| S5-35 | S5-13, S5-25, S5-34 | Cứng | Lấy từ snapshot Search và Account | - |
| S5-36 | S5-13, S5-19, S5-20, S5-37 | Cứng | Replica dựng từ event Account, Catalogue | - |
| S5-37 | Danh sách topic từ owner | Mềm | Tên topic theo catalog D06; owner báo trước khi merge | Kafka local tự tạo topic |
| S5-38 | S5-19 → S5-31 merge | Cứng | Seed theo schema cuối của Flyway | Seed phần đã có |
| S5-39 | - | - | - | - |
| S5-40 | - | - | - | - |

## 2. Sơ đồ

```mermaid
flowchart TB
    subgraph AUTH["Đăng nhập"]
        A08["S5-08 Đăng ký"] --> A10["S5-10 JWE"] --> A11["S5-11 Logout"]
        A10 --> G05["S5-05 Gateway JWE"]
        A11 --> G05 --> A14["S5-14 Kiểm trên main"]
    end
    subgraph EDGE["Gateway, Discovery"]
        D07["S5-07 Discovery"] --> G04["S5-04 Route"] --> G06["S5-06 Partner key"]
    end
    subgraph DATA["Sự kiện dữ liệu"]
        K37["S5-37 Topic Kafka"] --> C19["S5-19 Chi nhánh"] --> C20["S5-20 Listing"]
        C20 --> B29["S5-29 Booking"] --> B30["S5-30 Giữ phòng"]
        B30 --> S25["S5-25 Read model"] --> S26["S5-26 Tìm kiếm"]
        K37 --> A13["S5-13 ProviderChanged"] --> S25
        K37 --> R33["S5-33 Rating summary"] --> S25
        C20 --> P36["S5-36 PMS replica"]
        A13 --> P36
    end
    subgraph WEB["Web app"]
        W15["S5-15 Shell"] --> W16["S5-16 API client"]
    end
    W16 --> A08
    G04 --> W16
    S25 --> X38["S5-38 Seed data"]
    style K37 fill:#1F618D,stroke:#154360,color:#ffffff
    style S25 fill:#922B21,stroke:#641E16,color:#ffffff
    style A14 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style X38 fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style AUTH fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style EDGE fill:#f4ecf7,stroke:#8e44ad,color:#1a1a1a
    style DATA fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style WEB fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

Sơ đồ chỉ vẽ phụ thuộc cứng chính; đủ cặp ở bảng mục 1.

## 3. Đường găng

| Đường | Chuỗi | Rủi ro | Cách giảm |
|---|---|---|---|
| Sự kiện dữ liệu | S5-37 → S5-19 → S5-20 → S5-29 → S5-30 → S5-25 → S5-26 | 7 task, ~26 h, cùng owner Epic Tran Nhat Minh; một task trễ đẩy cả Search | Chia lại owner (PQ-902); S5-37 xong ngày đầu; Search dựng read model từng loại snapshot khi có |
| Đăng nhập | S5-08 → S5-10 → S5-11 → S5-05 → S5-14 | Mọi trang bảo vệ và S11-7 chờ chuỗi này | Làm ở đợt 1 (24/12); trang khác dùng token test tới khi xong |
| Web app | S5-15 → S5-16 → trang của mọi service | Owner Epic M2-11 chưa có | Chốt owner ở Sprint Planning (PQ-903) |

## 4. Phụ thuộc ngoài sprint

| Phụ thuộc | Task bị ảnh hưởng | Trạng thái | Cách làm trong Sprint 5 |
|---|---|---|---|
| CP gửi request qua Kafka (search, booking, sự kiện, rating) | S5-26, S5-29, S5-32, S5-34 | CP chưa xong infra | Kiểm bằng message mẫu theo catalog D06; E2E với CP ở M2-13.2 (W2) |
| API contract và Kafka message catalog (D06) | S5-06, S5-13, S5-24 → S5-29, S5-33 → S5-36 | Đã có | Lệch thì sửa contract qua PR trước, không sửa ngầm trong code |
| Partner key PP ↔ CP | S5-06, S5-24 | Đã gửi CP (PLAN-M2-07 S11) | - |
| PayPal Sandbox (TD-07) | M2-04.1 (không vào Sprint 5) | Hoãn | Ra khỏi phạm vi (Overview §3) |
| Redirect URI Google | M2-02.7 (W3) | Chờ dev chốt | Ra khỏi phạm vi |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging]] (topic, message catalog)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|D14 Feature Flows]]
- [[sandbox/planning/plan-milestone-2/plan-m2-03-squad-milestone-planning/01-squad-milestone-plan|PLAN-M2-03 Squad Milestone Plan]] (phụ thuộc D01 → D12 giữa squad)
