---
id: PLAN-M2-12
tags: [planning, milestone-2, domain, pps]
domain: I02
status: Draft
created: 2026-12-21
updated: 2026-12-31
---

# 📊 PLAN-M2-12 - I02 Phạm vi và truy vết

> [!abstract] TL;DR
> Tổng quan và chuông không có service riêng: chúng ghép số của Properties, Ratings, PMS và Bookings. Code ghép đã có trên `main`. Còn lại là phần gói PMS (chờ I07), kiểm số liệu, và thử chuông trên web.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-12-i02-dashboard-notifications/00-index|PLAN-M2-12]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-12-i02-dashboard-notifications/02-pending-questions/00-index|Pending Questions]]

**PIC:** Luong Chi Bach · **Hạn trên board:** 02/01 23:59 · **Ước tính trên board:** 3.5 h · **Issue:** [#316](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/316)

## 1. Màn có gì

```mermaid
%%{init: {"theme": "base", "themeVariables": {"git0": "#2C3E50", "gitBranchLabel0": "#ffffff", "cScale0": "#1F618D", "cScaleLabel0": "#ffffff", "cScale1": "#1E8449", "cScaleLabel1": "#ffffff", "cScale2": "#935116", "cScaleLabel2": "#ffffff", "cScale3": "#922B21", "cScaleLabel3": "#ffffff", "cScale4": "#6C3483", "cScaleLabel4": "#ffffff", "cScale5": "#117A65", "cScaleLabel5": "#ffffff", "cScale6": "#A04000", "cScaleLabel6": "#ffffff", "cScale7": "#1A5276", "cScaleLabel7": "#ffffff", "cScale8": "#7D6608", "cScaleLabel8": "#ffffff", "cScale9": "#4A235A", "cScaleLabel9": "#ffffff", "cScale10": "#0E6655", "cScaleLabel10": "#ffffff", "cScale11": "#2C3E50", "cScaleLabel11": "#ffffff"}}}%%
mindmap
  root((I02))
    Tổng quan
      Công suất phòng
      Điểm đánh giá
      Gói PMS còn bao nhiêu ngày
      Công suất theo chi nhánh
      Phân bố sao
    Chuông
      Booking chờ duyệt
      Gói PMS sắp hết hạn
      Đánh giá mới trong 7 ngày
```

## 2. Số liệu lấy từ đâu

```mermaid
flowchart LR
    CA["Catalogue<br/>chi nhánh, phòng"] --> DB["Tổng quan"]
    RA["Rating<br/>điểm, bình luận"] --> DB
    PM["PMS Integration<br/>gói PMS"] -. "chờ I07" .-> DB
    BK["Booking<br/>số chờ duyệt"] --> BE["Chuông"]
    RA --> BE
    PM -. "chờ I07" .-> BE
    style DB fill:#1F618D,stroke:#154360,color:#ffffff
    style BE fill:#1F618D,stroke:#154360,color:#ffffff
    style PM fill:#fdedec,stroke:#c0392b,color:#1a1a1a
```

| Phần | Code trên `main` (kiểm 31/12) | Còn thiếu |
|---|---|---|
| Công suất phòng, theo chi nhánh | ✅ Tính từ API chi nhánh và phòng | Đối chiếu số với màn Properties |
| Điểm và phân bố sao | ✅ Đọc bản đã lưu của Rating | Đối chiếu số với màn Ratings |
| Booking chờ duyệt | ✅ Hỏi lại mỗi 30 giây | Thử duyệt một booking |
| Đánh giá mới | ✅ Đếm trong 20 bình luận đầu | Nhiều hơn 20 trong 7 ngày thì chỉ hiện 20 |
| Gói PMS | 🟡 Web đã gọi API, nhưng PMS Integration trên `main` chưa có API này | Chờ `pps-pms-integration-service#10` và `pps-provider-client#13` của Tran Nhat Minh |

## 3. Một dòng trên chuông sống bao lâu

Chuông không lưu "đã đọc". Dòng tự mất khi việc đã xử lý xong (PQ-1905).

```mermaid
stateDiagram-v2
    state "Không có dòng" as N
    state "Hiện một dòng, kèm số việc" as Y
    [*] --> N
    N --> Y: Có booking chờ duyệt
    Y --> Y: Duyệt bớt, số trong dòng giảm
    Y --> N: Duyệt hết
```

> [!important] Chấm đỏ đếm số loại việc (PQ-1201, chốt 31/12)
> Có 2 booking chờ, duyệt 1 cái thì dòng còn "1 booking", chấm đỏ giữ nguyên. Duyệt cái cuối cùng thì dòng mất và chấm giảm 1. Giải thích bằng hình: [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/01-decision-qna/qa-01-bell-count|QA-01]].

## 4. Truy vết

| Việc | Requirement | Màn | API |
|---|---|---|---|
| S5-26 | PP-RATING-S01, PP-PMS-S01 | `/dashboard` | Chi nhánh và phòng (Catalogue), `/ratings/me/saved` (Rating), `/pms/subscription` (PMS Integration) |
| S5-27 | PP-BOOK-S02, PP-PMS-S02 | Chuông trên thanh đầu trang | `/bookings/counts` (Booking), `/ratings/me/comments` (Rating), `/pms/subscription` |

## 5. Xong khi

- [ ] Số ở Tổng quan khớp màn Properties, Ratings, PMS
- [ ] Duyệt bớt booking thì số trong dòng giảm; duyệt cái cuối cùng thì dòng mất và chấm đỏ giảm 1 (PQ-1201), chậm nhất 30 giây
- [ ] Tài khoản chưa có dữ liệu thấy màn trống, không báo lỗi
- [ ] Bấm từng dòng của chuông thì mở đúng màn

## 6. Ngoài phạm vi

- Không thêm API tổng hợp ở backend và không đưa doanh thu, booking lên Tổng quan ([[design-rationales/frontend-design-rationales/04-provider-dashboard-rationale|Rationale FE 04]] §3).
- Không tự làm phần PMS của I07.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/02-screen-domains/02-dashboard-notifications|I02 ở Sprint 6]] · [[sandbox/planning/plan-milestone-2/plan-m2-23-t02-test-dashboard-notifications/00-index|PLAN-M2-23 T02 Test Tổng quan & chuông]]
- [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/00-index|PLAN-M2-17 I07 PMS]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-12-i02-dashboard-notifications/00-index|HO-M2-12 giải thích quyết định]]
