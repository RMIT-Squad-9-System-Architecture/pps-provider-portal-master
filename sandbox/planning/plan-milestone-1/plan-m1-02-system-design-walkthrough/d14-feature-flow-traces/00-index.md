---
id: PLAN-M1-02
design: D14
tags: [moc, planning, milestone-1, design-walkthrough, sequence, pps]
aliases: [PLAN-M1-02 D14, Feature Flow Traces]
---
# D14 - Feature Flow Traces - Mục lục

> [!abstract] Phạm vi
> Chọn các luồng tính năng tiêu biểu và trace qua container, component, kho dữ liệu, partner và hệ thống ngoài phục vụ report và phỏng vấn.
>
> **Requirement:** M1-P02, rubric Presentation · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D14.

| # | Note | Nội dung |
|---|---|---|

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D05 | Luồng cần vẽ: login cache miss, đổi shard (SM-04), tạo booking gửi lại, Elasticsearch lỗi lùi B1, mất Máy 6 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#12. Tác động tới các design sau\|D05 §12]]) | 📝 Đề xuất D05, chờ PQ-48 |
| D05 §7.8 | Luồng ES chậm → B1 tạm → B1 hẳn → quay lại ES ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1\|D05 §7.8]]) | 📝 Đề xuất, chờ PQ-62 |
| D06 | request/resend, offset, DLT và nhánh CP/PMS commit sát timeout ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#4. Request/response, thời gian và idempotency\|D06]]) | 📝 Đề xuất, xem PQ-52/53/55 |
| D07 | Luồng login + breaker, logout, refresh, hai cơ chế failover booking ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#8. Booking failover\|D07]]) | ✅ E1, E2 chốt 2026-11-25 · 📝 phần còn lại chờ PQ-61 |
| D09 | Luồng mở trang, refresh, duyệt booking bắt đầu từ Page → gói → HttpUtil → Gateway ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#9. Màn hình, gói và API\|D09]]) | 📝 Đề xuất, chờ PQ-58 |
| D12 | Luồng duyệt booking, `504` thì đọc lại trạng thái ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d12-fe-component-business/01-booking-components-walkthrough#6. Duyệt và hủy từng bước\|D12]]) | 📝 Đề xuất, chờ PQ-59 |
| D10 | Lifeline component Booking và luồng tạo, duyệt, hủy, hoàn tiền, failover, khi hỏng ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d10-be-component-reservation-payment/01-booking-service-walkthrough\|D10 Walkthrough]] §1 → §7) | 🟡 D10 v1 chờ review; tên component cố định ở HO-M1-07 |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/03-administrative-division-model#5. Quy tắc chọn shard|Geo Model §5]] - đầu vào S1-02: luồng tạo branch kiểm tra policy, luồng đổi cư trú chuyển shard
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|PP SRS (VI)]]
- [[c4-rules/00-index|C4 Rules]]
