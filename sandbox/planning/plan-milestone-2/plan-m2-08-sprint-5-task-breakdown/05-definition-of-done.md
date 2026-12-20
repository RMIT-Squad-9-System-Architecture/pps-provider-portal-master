---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, definition-of-done, pps]
aliases: [Sprint 5 DoD, PLAN-M2-08 Definition of Done]
status: Draft
created: 2026-12-19
updated: 2026-12-19
---
# ✅ Sprint 5 - Definition of Done

> [!abstract] TL;DR
> Ba lớp DoD: **chung** theo loại task (code BE, code FE, infra và tài liệu), **riêng** từng task (lấy từ acceptance criteria của US cha), và **DoD sprint** (sprint goal). Task chỉ Done khi đủ DoD chung + DoD riêng; checklist dán vào issue khi tạo.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies|Dependencies]]

## 📑 Mục lục

| # | Mục |
|---|---|
| 1 | [[#1. DoD chung]] |
| 2 | [[#2. DoD riêng từng task]] |
| 3 | [[#3. DoD sprint]] |

```mermaid
flowchart LR
    C["Code xong<br/>trên nhánh"] --> P["PR: review 1,<br/>CI xanh"] --> M["Merge = deploy"] --> V["Kiểm trên main<br/>api-pp, Datadog"] --> I["Tick DoD riêng,<br/>đóng issue"]
    style P fill:#d6eaf8,stroke:#2980b9,color:#1a1a1a
    style M fill:#1F618D,stroke:#154360,color:#ffffff
    style V fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style I fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 1. DoD chung

### 1.1. Mọi task code (BE và FE)

| # | Điều kiện |
|---|---|
| G1 | Nhánh `feature/<owner>/s5-NN-<slug>` (sửa lỗi: `fix/...`), PR vào `main`, PR template điền đủ, link issue `[S5-NN]` |
| G2 | 1 review approve, CI xanh; merge commit (không squash, không rebase) |
| G3 | Merge xong, run **deploy** trong `pps-deploy` Actions xanh; container `healthy` |
| G4 | Kiểm trên `main`: REST qua `https://api-pp.roomscanner.me`, Kafka bằng message mẫu; log thấy trong Datadog |
| G5 | Không in secret, token, mật khẩu hay dữ liệu cá nhân ra log; không commit IP, secret (hook chặn) |
| G6 | PIC tự làm infra của Epic: topic Kafka, biến môi trường (`env.example`, compose) qua PR vào `pps-deploy`, Luong Chi Bach review; secret mới đưa Bach nhập env pool, GitHub Secrets |
| G7 | Khớp API contract và Kafka message catalog (D06); cần đổi thì sửa contract qua PR trước |
| G8 | Theo design PLAN-M1-02 (AGENTS §3k) và tầng L1; lệch design thì hỏi, không tự đổi |

### 1.2. Thêm cho task backend

| # | Điều kiện |
|---|---|
| B1 | Đổi schema bằng Flyway migration (`src/main/resources/db/migration`), không sửa tay database |
| B2 | Unit test cho logic chính; test tích hợp (Testcontainers) khi đụng database hoặc Kafka |
| B3 | Consumer Kafka idempotent; producer đi qua outbox khi design yêu cầu |
| B4 | Lỗi trả đúng mã và body theo contract (400, 401, 403, 404, 409, 503) |

### 1.3. Thêm cho task frontend

| # | Điều kiện |
|---|---|
| F1 | Tầng UI / hook / service / state theo D09 |
| F2 | Chạy được trên mobile và desktop |
| F3 | Chữ hiển thị lấy từ file locale `en`, `vi`, `th`, không hard-code |
| F4 | Màu, font, khoảng cách theo design guideline của branding (AGENTS §3l) |
| F5 | Có trạng thái loading, rỗng, lỗi |

### 1.4. Task infra và tài liệu

| # | Điều kiện |
|---|---|
| I1 | Tài liệu liên quan cập nhật cùng đợt (runbook, DevOps registry, env pool, plan) |
| I2 | Không ghi IP, secret vào repo, PR, issue; secret mới vào env pool và GitHub Secrets |
| I3 | Có bước kiểm và kết quả kiểm ghi trong issue |

## 2. DoD riêng từng task

| Task | DoD chung | DoD riêng |
|---|---|---|
| S5-01 | I1 | ☐ Mỗi dev chạy được `.\scripts\pps-repos.ps1 list` ☐ Có quyền Datadog, env pool ☐ Dev có tài khoản máy kết nối được pgAdmin ☐ Ghi vào biên bản Sprint Planning |
| S5-02 | I1, I3 | ☐ 7 task S3 còn mở đóng completed (kèm link bằng chứng) hoặc đóng "not planned" kèm lý do ☐ Nhật ký đồng bộ PLAN-M2-04 ghi lại |
| S5-03 | I1 | ☐ PLAN-M2-03 ghi T1, T2 thực tế và lịch mới ☐ PLAN-M2-04 có bảng tuần → sprint mới, Sprint Allocation mới ☐ Nhật ký đồng bộ, Status Tracking cập nhật |
| S5-04 | G1 → G8, B1 → B4 | ☐ Route tới Account, Catalogue, Booking, Rating, PMS Integration như D08 ☐ Instance lấy qua Discovery ☐ Không route tới service không có REST trong D08 |
| S5-05 | G1 → G8, B1 → B4 | ☐ JWE kiểm trên mọi route bảo vệ ☐ Đọc `revoked:*` chỉ từ Token Revocation Store ☐ Store không trả lời thì `503 AUTH_STATE_UNAVAILABLE` |
| S5-06 | G1 → G8, B1 → B4 | ☐ Thiếu hoặc sai key trả `401` ☐ Key lưu là secret, không nằm trong repo |
| S5-07 | G1 → G8, I1 | ☐ Mỗi service một credential, lưu là secret ☐ Đủ service đăng ký và gửi heartbeat ☐ Instance chết bị loại sau khi lỡ heartbeat ☐ Gateway dùng danh sách sống |
| S5-08 | G1 → G8, B1 → B4, F1 → F5 | ☐ Mọi trường bắt buộc; quốc gia cư trú là danh sách chọn ☐ Email trùng bị từ chối ☐ Luật mật khẩu, email, số điện thoại kiểm cả client lẫn server |
| S5-09 | G1 → G8, B1 → B4, F1 → F5 | ☐ Link kích hoạt có hạn, gửi qua SMTP Resend ☐ Chưa kích hoạt thì đăng nhập mật khẩu bị từ chối |
| S5-10 | G1 → G8, B1 → B4, F1 → F5 | ☐ Đăng nhập số điện thoại dùng mã quốc gia ☐ Account Service là nơi duy nhất cấp JWE ☐ User ID, role mã hóa trong token |
| S5-11 | G1 → G8, B1 → B4, F1 → F5 | ☐ Logout ghi token vào Redis thu hồi riêng ☐ Token đã thu hồi hoặc hết hạn bị từ chối |
| S5-12 | G1 → G8, B1 → B4, F1 → F5 | ☐ Kiểm hợp lệ giống đăng ký ☐ Giá trị đã lưu hiện lại ở lần đọc sau, đúng shard |
| S5-13 | G1 → G8, B1 → B4 | ☐ Schema event theo Kafka message catalog, có `logoObjectKey` ☐ Phát qua outbox |
| S5-14 | I3 | ☐ Đăng ký, kích hoạt, đăng nhập, gọi route bảo vệ, đăng xuất, gọi lại bị từ chối: chạy trên `main` ☐ Kết quả ghi vào issue và PLAN-M2-07 tracker (S11-7 ✅) |
| S5-15 | G1 → G8, F1 → F5 | ☐ Responsive mobile, desktop ☐ Thiếu token thì chuyển về trang đăng nhập |
| S5-16 | G1 → G8, F1 → F5 | ☐ Tầng UI / hook / service / state như D09 ☐ Một API client gắn token, xử lý lỗi chung |
| S5-17 | G1 → G8, F1 → F5 | ☐ Route có tiền tố `/en`, `/vi`, `/th` ☐ Đổi ngôn ngữ giữ trang hiện tại ☐ Thiếu tiền tố thì dùng ngôn ngữ mặc định |
| S5-18 | G1 → G8, F1 → F5, I1 | ☐ `https://app-pp.roomscanner.me/privacy` và homepage trả 200 ☐ Nội dung nói rõ dữ liệu Google dùng gì ☐ Đóng TD-08 trong PLAN-M2-07 |
| S5-19 | G1 → G8, B1 → B4, F1 → F5 | ☐ Thành phố, quốc gia chỉ trong VN, TH ☐ Event chi nhánh phát lên Kafka |
| S5-20 | G1 → G8, B1 → B4, F1 → F5 | ☐ Một listing = một loại phòng có số lượng ☐ Event listing phát lên Kafka |
| S5-21 | G1 → G8, B1 → B4, F1 → F5 | ☐ Có trang danh sách và chi tiết ☐ Chỉ chủ sở hữu được sửa |
| S5-22 | G1 → G8, B1 → B4, F1 → F5 | ☐ Bản ghi chuyển sang bảng archive, giữ ID và tham chiếu ☐ Bị chặn khi còn booking active ☐ Báo Search và PMS gỡ phòng |
| S5-23 | G1 → G8, B1 → B4, F1 → F5 | ☐ Ảnh ở bucket `pp-room-images`, WebP 1600 px và thumbnail 400 px ☐ Ảnh trả kèm chi tiết phòng ☐ Luồng như D19 |
| S5-24 | G1 → G8, B1 → B4 | ☐ REST qua Gateway với partner key ☐ Khớp API contract |
| S5-25 | G1 → G8, B1 → B4 | ☐ Index dựng lại được từ PostgreSQL ☐ Consumer idempotent |
| S5-26 | G1 → G8, B1 → B4 | ☐ Lọc tên chứa từ khóa, thành phố, loại provider ☐ Response gắn correlation ID của request ☐ Chạy được dù CP là monolith hay microservices |
| S5-27 | G1 → G8, B1 → B4 | ☐ Chỉ trả trường trong API contract ☐ Không lộ dữ liệu riêng của provider |
| S5-28 | G1 → G8, B1 → B4 | ☐ Ảnh là URL R2 công khai hoặc object key theo contract ☐ Tình trạng trống lấy từ inventory snapshot |
| S5-29 | G1 → G8, B1 → B4 | ☐ Khách và thành viên lưu cùng reservation ☐ Response lên reply topic kèm correlation ID |
| S5-30 | G1 → G8, B1 → B4 | ☐ Số phòng yêu cầu ≤ người lớn + trẻ em ☐ Inventory snapshot gửi cho Search và Catalogue |
| S5-31 | G1 → G8, B1 → B4, F1 → F5 | ☐ Danh sách pending mới nhất lên đầu ☐ Chỉ lễ tân được duyệt ☐ CP được báo mỗi quyết định |
| S5-32 | G1 → G8, B1 → B4, F1 → F5 | ☐ Điểm tổng 1-5 và bình luận của provider đang chọn |
| S5-33 | G1 → G8, B1 → B4 | ☐ Event theo Kafka message catalog |
| S5-34 | G1 → G8, B1 → B4 | ☐ Chỉ nhận dữ liệu sự kiện của CP |
| S5-35 | G1 → G8, B1 → B4 | ☐ Dữ liệu lấy từ snapshot Search và Account ☐ Trường theo API contract |
| S5-36 | G1 → G8, B1 → B4 | ☐ Nhận `ProviderChanged` và event catalogue ☐ Replica dựng lại được từ event |
| S5-37 | I1 → I3 | ☐ Topic tạo trên Máy 4 đúng tên catalog D06 ☐ Danh sách topic ghi vào DevOps registry ☐ Service dùng topic chạy được trên `main` |
| S5-38 | G1 → G8, B1 | ☐ Provider, chi nhánh, phòng, ảnh, booking cho VN và TH ☐ Nạp bằng một script hoặc migration ☐ Không có dữ liệu cá nhân thật |
| S5-39 | I1, I3 | ☐ Query loại container `*init*` ☐ Mất dữ liệu thì tự về OK ☐ Monitor về OK; Guide S7 §7 cập nhật |
| S5-40 | G1 → G2, I1, I3 | ☐ `-Via m1` lấy CA qua máy được chọn ☐ Smoke test `pps-deploy` xanh ☐ Note Onboarding 03 bỏ cách tránh tạm |

## 3. DoD sprint

Sprint 5 coi là xong khi đủ 6 điều kiện (sprint goal ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/01-overview#2. Sprint goal|Overview §2]]):

| # | Điều kiện | Task |
|---|---|---|
| SG1 | Provider đăng ký, kích hoạt, đăng nhập, đăng xuất trên `main`; Gateway chặn token thu hồi | S5-04, S5-05, S5-08 → S5-11, S5-14 |
| SG2 | Provider tạo chi nhánh, phòng, ảnh trên web app | S5-15, S5-16, S5-19 → S5-23 |
| SG3 | Tìm kiếm trả provider và phòng còn trống từ read model | S5-25 → S5-28 |
| SG4 | Booking tạo từ message mẫu, lễ tân duyệt được | S5-29 → S5-31 |
| SG5 | Rating, sự kiện, PMS replica nhận event và trả dữ liệu | S5-32 → S5-36 |
| SG6 | Seed data VN, TH nạp trên `main`; không task nào Done mà thiếu DoD | S5-38, mọi task |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]] (nhánh, PR, deploy, rollback)
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/05-rules-and-faq|Onboarding 05 Quy tắc]]
- [[technical-documents/git-flow/04-ci-and-branch-health|CI và sức khỏe nhánh]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]] (nguồn acceptance criteria)
