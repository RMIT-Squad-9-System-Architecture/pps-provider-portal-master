---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, definition-of-done, pps]
aliases: [Sprint 5 DoD, PLAN-M2-08 Definition of Done]
status: Draft
created: 2026-12-19
updated: 2026-12-20
---
# ✅ Sprint 5 - Definition of Done

> [!abstract] TL;DR
> Task Done khi đủ **DoD chung** dưới đây và mục "Kiểm" của task trong note domain; task có API phải qua **checklist bảo mật** §4. Sprint Done khi 7 màn chạy bằng API thật và được nghiệm thu ở PLAN-M2-10 ngày 29/12.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|🏠 PLAN-M2-08]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/04-dependencies|Dependencies]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-pending-questions/00-index|Pending Questions]]

```mermaid
flowchart LR
    C["Code trên nhánh"] --> P["PR: 1 review,<br/>CI xanh"] --> M["Merge = deploy"] --> V["Kiểm trên main"] --> I["Tick DoD,<br/>đóng issue"]
    style M fill:#1F618D,stroke:#154360,color:#ffffff
    style V fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style I fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

## 1. Mọi task code

| # | Điều kiện |
|---|---|
| G1 | Nhánh `feature/<owner>/s5-NN-<slug>`, PR vào `main`, link issue `[S5-NN]` |
| G2 | 1 review approve, CI xanh, merge commit (không squash, không rebase) |
| G3 | Deploy trong `pps-deploy` xanh, container `healthy` |
| G4 | Kiểm trên `main`: REST qua `api-pp.roomscanner.me`, Kafka bằng message mẫu, log có trong Datadog |
| G5 | Không log secret, token, dữ liệu cá nhân; không commit IP, secret |
| G6 | Infra của domain (topic, biến môi trường) qua PR `pps-deploy`, Luong Chi Bach review; secret mới đưa Bach nhập env pool |
| G7 | Khớp API contract và catalog D06; cần đổi thì sửa contract trước |
| G8 | Theo design PLAN-M1-02 và tầng L1; lệch design thì hỏi |

## 2. Thêm theo loại

| Loại | # | Điều kiện |
|---|---|---|
| Backend | B1 | Đổi schema bằng Flyway migration |
| Backend | B2 | Unit test logic chính; Testcontainers khi đụng DB hoặc Kafka |
| Backend | B3 | Consumer idempotent; producer qua outbox khi design yêu cầu |
| Backend | B4 | Mã lỗi, body theo contract (400, 401, 403, 404, 409, 429, 503) |
| Backend | B5 | Dùng security filter chung (S5-09); chủ sở hữu lấy từ security context, không từ body hay query |
| Màn | F1 | Bỏ nhánh mock trong `service/`, giữ chữ ký hàm; `VITE_USE_MOCK=false` vẫn chạy |
| Màn | F2 | Tick cột API của màn ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance\|PLAN-M2-10]] |
| Infra | I1 | Tài liệu liên quan cập nhật cùng đợt; bước kiểm ghi trong issue |

## 3. DoD sprint

| # | Điều kiện | Task |
|---|---|---|
| SG1 | Đăng ký, đăng nhập, đăng xuất trên `main`; Gateway chặn token thu hồi; service chặn request bỏ qua Gateway | S5-06 → S5-25 |
| SG2 | 7 domain màn chạy bằng API thật, nghiệm thu theo PLAN-M2-10 ngày 29/12 | Mọi task 🔴 |
| SG3 | Search, booking từ CP trả đúng với message mẫu | S5-34 → S5-37, S5-44 |
| SG4 | Seed VN, TH nạp trên `main` | S5-25, S5-38, S5-46, S5-53 |
| SG5 | Checklist bảo mật §4 chạy trên `main`, kết quả ghi vào S5-24 | S5-24 |

Task 🟡 chưa xong không chặn Sprint Done; ghi lại, làm tiếp ở Sprint 6. Màn chưa đạt khi nghiệm thu cũng vậy.

## 4. Checklist bảo mật

Chạy cho mọi API mới trước khi đóng task; S5-24 chạy lại toàn bộ trên `main` ngày 29/12.

| # | Thử | Kết quả đúng |
|---|---|---|
| SEC1 | Gọi thẳng service (bỏ qua Gateway) với header user giả | `401` |
| SEC2 | Token hết hạn, token sau đăng xuất | `401` |
| SEC3 | Dùng lại refresh token đã xoay | Cả phiên bị thu hồi |
| SEC4 | Provider A đọc, sửa dữ liệu của provider B (đổi ID trên URL) | `403` hoặc `404` |
| SEC5 | Upload file giả đổi đuôi, file quá dung lượng | `400`; ảnh lưu không còn EXIF |
| SEC6 | Gửi quá ngưỡng rate limit trên `/api/v1/auth/login` | `429` kèm `Retry-After` |
| SEC7 | Preflight CORS từ origin lạ | Bị từ chối |
| SEC8 | Route `/api/v1/partner` không có hoặc sai partner key | `401` |
| SEC9 | Log khi lỗi | Không có mật khẩu, token, email đầy đủ |
| SEC10 | Message Kafka sai schema | Vào DLT, consumer vẫn chạy |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]] · [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/05-rules-and-faq|Onboarding 05 Quy tắc]]
- [[technical-documents/git-flow/04-ci-and-branch-health|CI và sức khỏe nhánh]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough|D07 Edge, Security]]
