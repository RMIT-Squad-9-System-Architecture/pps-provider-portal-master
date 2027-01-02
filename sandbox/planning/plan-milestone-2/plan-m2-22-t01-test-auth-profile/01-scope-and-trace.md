---
id: PLAN-M2-22
tags: [planning, milestone-2, sprint-6, testing, pps]
domain: I01
status: Draft
created: 2026-12-27
updated: 2026-12-31
---

# 🧪 PLAN-M2-22 - T01 Phạm vi và truy vết

> [!abstract] TL;DR
> Thử trên web thật: đăng ký, đăng nhập, khóa tài khoản, đăng xuất, hồ sơ, và hệ thống có đứng vững khi một service chết. **Chưa bắt đầu được**, vì còn chờ nợ I01-TD.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-22-t01-test-auth-profile/00-index|PLAN-M2-22]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-22-t01-test-auth-profile/03-test-design/00-index|Test design]]

**PIC:** Luong Chi Bach · **Hạn trên board:** 06/01 23:59 · **Ước tính trên board:** 3 h · **Issue:** [#327](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/327)

## 1. Chín bước, bốn nhóm

```mermaid
%%{init: {"theme": "base", "themeVariables": {"git0": "#2C3E50", "gitBranchLabel0": "#ffffff", "cScale0": "#1F618D", "cScaleLabel0": "#ffffff", "cScale1": "#1E8449", "cScaleLabel1": "#ffffff", "cScale2": "#935116", "cScaleLabel2": "#ffffff", "cScale3": "#922B21", "cScaleLabel3": "#ffffff", "cScale4": "#6C3483", "cScaleLabel4": "#ffffff", "cScale5": "#117A65", "cScaleLabel5": "#ffffff", "cScale6": "#A04000", "cScaleLabel6": "#ffffff", "cScale7": "#1A5276", "cScaleLabel7": "#ffffff", "cScale8": "#7D6608", "cScaleLabel8": "#ffffff", "cScale9": "#4A235A", "cScaleLabel9": "#ffffff", "cScale10": "#0E6655", "cScaleLabel10": "#ffffff", "cScale11": "#2C3E50", "cScaleLabel11": "#ffffff"}}}%%
mindmap
  root((T01))
    Vào hệ thống
      1 Đăng ký và kích hoạt
      2 Đăng nhập Google
      3 Quên mật khẩu
    Bảo vệ tài khoản
      4 Sai mật khẩu 5 lần
      6 Đăng xuất hai tab
      7 Checklist SEC1 đến SEC10
    Hồ sơ
      5 Đổi quốc gia, đổi logo
    Chịu lỗi
      8 Tắt một bản Booking
      9 Tắt cả hai bản Booking
```

Chi tiết từng bước và kết quả phải thấy: [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/09-testing-tasks/t01-auth-profile|T01 trong PLAN-M2-21]] §3.

## 2. Đang chờ gì

```mermaid
flowchart LR
    A["TD-M2-I1-02<br/>kiểm tay Eureka, form, local"] --> TD["I01-TD, issue 311<br/>Tran Nhat Minh"]
    B["TD-M2-I1-09<br/>Eureka dùng HTTPS"] --> TD
    C["TD-M2-I1-10<br/>Gateway ngắt client treo"] --> TD
    K["INF-TD-02<br/>quyền Kafka, xong 31/12"] --> T["T01 bắt đầu"]
    TD --> T
    H["INF-TD-11<br/>HTTPS Gateway tới service"] --> T
    style K fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style TD fill:#fdedec,stroke:#c0392b,color:#1a1a1a
    style H fill:#fdedec,stroke:#c0392b,color:#1a1a1a
    style T fill:#1F618D,stroke:#154360,color:#ffffff
```

INF-TD-11 nằm trong điều kiện chung chốt 29/12: trả hết nợ rồi mới test.

## 3. Bước dễ hiểu nhầm: khóa tài khoản

```mermaid
stateDiagram-v2
    state "Bình thường" as OK
    state "Đang đếm lần sai" as CNT
    state "Bị khóa 15 phút" as LOCK
    [*] --> OK
    OK --> CNT: Sai mật khẩu
    CNT --> OK: Đăng nhập đúng, hoặc qua 60 giây
    CNT --> LOCK: Sai lần thứ 5 trong 60 giây
    LOCK --> OK: Hết 15 phút
```

Sai bằng email và sai bằng số điện thoại tính **chung** một tài khoản (PP-LOGIN-M02), nên thử cả cách trộn hai kiểu.

## 4. Truy vết

| Bước | Requirement |
|---|---|
| 1 | PP-REG-S01, PP-REG-S03, PP-LOGIN-S01 |
| 2 | PP-REG-U01, PP-REG-U02, PP-LOGIN-U01 |
| 4 | PP-LOGIN-M02 |
| 5 | PP-REG-U03 (chuyển shard khi đổi quốc gia) |
| 6 | PP-LOGIN-M03, PP-LOGIN-M04 |
| 8, 9 | PP-BOOK-U01, PP-LOGIN-U06 (circuit breaker) |

Bước 3 và 7 theo thiết kế và DoD của PP, không gắn một mã riêng trong SRS.

## 5. Lưu ý khi chạy

> [!warning] Bước 8 và 9 làm gián đoạn hệ thống thật
> Bước 9 tắt cả hai bản Booking, nên trong lúc đó CP không đặt phòng được. Phải báo CP và team, chọn giờ, và có sẵn lệnh bật lại trước khi tắt.

- Bước 1 và 3 cần hộp thư thật để nhận email.
- Mật khẩu của tài khoản thử lấy từ account pool, không ghi vào note.

## 6. Ngoài phạm vi

- Sửa lỗi: Tran Nhat Minh sửa, T01 chỉ ghi lỗi và thử lại.
- Đăng nhập của Customer Portal.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/00-index|PLAN-M2-11 I01 Auth & Profile]] · [[sandbox/planning/plan-milestone-2/plan-m2-34-inf-td-11-internal-https/00-index|PLAN-M2-34 INF-TD-11]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS]]
