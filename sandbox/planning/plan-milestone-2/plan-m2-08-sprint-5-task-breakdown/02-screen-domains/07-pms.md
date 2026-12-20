---
id: PLAN-M2-08
tags: [planning, milestone-2, sprint-5, domain, pms-integration, pps]
aliases: [I07 PMS, Sprint 5 PMS]
domain: I07
status: Draft
created: 2026-12-20
updated: 2026-12-20
---
# 🔌 I07 PMS

> [!abstract] TL;DR
> Màn PMS: mua, gia hạn gói 200 USD/năm, tự động gia hạn, lịch sử thanh toán. Phần ẩn: replica provider, chi nhánh, phòng và chặn PMS khi gói hết hạn.
> **4 task · 11.5 h · PIC Tran Nhat Minh · Deadline 27/12 12:00 · Reviewer Luong Chi Bach**

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|🧩 Screen Domains]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/06-ratings|I06 Ratings]]

Plan của domain: [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/00-index|PLAN-M2-17]] (người làm domain tự thêm note)

## 1. Luồng

```mermaid
flowchart LR
    UI["🖥️ PMS"] --> GW["Gateway"] --> PI["PMS Integration<br/>S5-54, S5-55"]
    PI --> PP["Adapter PayPal<br/>(giả tới TD-07)"]
    K["Kafka: ProviderChanged,<br/>chi nhánh, listing"] --> REP["Replica<br/>S5-56"]
    REP --- PI
    PI -. "M2-04.3, 04.4<br/>(Sprint 6)" .-> SP["Shared PMS"]
    style UI fill:#1F618D,stroke:#154360,color:#ffffff
    style K fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style SP fill:#eaecee,stroke:#7f8c8d,color:#1a1a1a
```

## 2. Việc

Mức: 🔴 bắt buộc trước deadline domain (27/12 12:00) · 🟡 được trễ sang Sprint 6.

| ID | Việc | US | Loại | Mức | Deadline | Giờ |
|---|---|---|---|---|---|---|
| S5-54 | Mua, gia hạn, tự động gia hạn, lịch sử thanh toán | M2-04.1 | Màn | 🔴 | 27/12 12:00 | 5 h |
| S5-55 | Gói hết hạn: chặn thao tác PMS | M2-04.5 | Ẩn | 🟡 | 27/12 12:00 | 2 h |
| S5-56 | Replica provider, chi nhánh, listing từ event | M2-04.2 | Ẩn | 🔴 | 27/12 12:00 | 4 h |
| S5-57 | Infra: topic, biến môi trường, key PayPal | M2-12.1 | Infra | 🔴 | 27/12 12:00 | 0.5 h |
| | **Tổng** | | | | | **11.5 h** |

Sau Sprint 5: M2-04.3 chia phòng lên Shared PMS, M2-04.4 chuyển booking partner sang Booking (Sprint 6, dùng replica của S5-56).

## 3. API màn đang gọi

| Method | Path | Task |
|---|---|---|
| `GET` | `/api/v1/pms/subscription` | S5-54 |
| `POST` | `/api/v1/pms/subscription/checkout` | S5-54 |
| `PUT` | `/api/v1/pms/subscription/auto-renew` | S5-54 |

Tiền tố `/api/v1` (client tự ghép). Nguồn: `pmsService.ts`.

## 4. Chi tiết task

### S5-54 Gói PMS

| Phần       | Nội dung                                                                                                                          |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------- |
| 🖥️ Màn    | Thẻ gói (trạng thái, hạn, ngày còn lại), thẻ quyền lợi, bảng lịch sử thanh toán                                                   |
| ⚙️ Backend | `checkout` qua adapter PayPal; kích hoạt 365 ngày; gia hạn cộng tiếp từ hạn cũ; lưu từng lần thanh toán; bật, tắt tự động gia hạn |
| 📌 Ghi chú | Chưa có PayPal Sandbox (TD-07) thì adapter trả thành công; đổi sang thật không sửa API                                            |
| 🔍 Kiểm    | `owner.th` đăng ký → còn 365 ngày · `owner.vn` gia hạn → hạn cũ + 1 năm, thêm một dòng thanh toán                                 |

### S5-55 Chặn khi hết hạn

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Job kiểm hạn; hết hạn thì đổi trạng thái, từ chối request partner kèm lý do, gỡ phòng đã chia (khi M2-04.3 có) |
| 🔍 Kiểm | Sửa hạn về hôm qua, chạy job: màn hiện hết hạn, chuông có cảnh báo |

### S5-56 Replica

| Phần | Nội dung |
|---|---|
| ⚙️ Backend | Consumer `ProviderChanged`, event chi nhánh, listing; upsert theo ID, bỏ event cũ (version); dựng lại được từ đầu topic. DB `pms_integration` |
| 🔍 Kiểm | Tạo provider, chi nhánh, phòng trên app-pp; pgAdmin thấy bảng replica |

### S5-57 Infra

Topic, biến môi trường qua PR `pps-deploy`; khóa PayPal để trống tới TD-07.

## 5. Phụ thuộc

| Hướng | Domain | Cái gì |
|---|---|---|
| ⬅ Cần | I01, I03 | `ProviderChanged`; event chi nhánh, listing |
| ⬅ Cần | PLAN-M2-07 TD-07 | PayPal Sandbox |
| ➡ Cho | I01 Profile, I02 | Trạng thái gói, hạn dùng |
| ➡ Cho | Sprint 6 | Replica cho M2-04.3, M2-04.4 |

## 6. Xong khi

- [ ] Mua, gia hạn, tự động gia hạn chạy trên app-pp
- [ ] Replica có trong `pms_integration` sau khi tạo provider, chi nhánh, phòng
- [ ] Đủ [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD]]; màn 9 ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10]] tick cột API

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d11-be-component-room-catalogue-pms/01-pms-integration-walkthrough|D11 PMS Integration]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/01-pms-shared-design-walkthrough|D18 Shared PMS]]
- [[sandbox/planning/plan-milestone-2/plan-m2-07-repo-and-infra-rollout/06-technical-debt|PLAN-M2-07 Technical Debt]] (TD-07)
