---
id: PLAN-M1-02
design: D12
tags: [moc, planning, milestone-1, design-walkthrough, c4, pps]
aliases: [PLAN-M1-02 D12, FE Component 1 - Business Component]
---
# D12 - FE Component 1 - Business Component - Mục lục

> [!abstract] Phạm vi
> Component diagram của một component nghiệp vụ frontend (đề xuất: duyệt booking) với tầng UI / hook / service / state.
>
> **Requirement:** ARCH-D03, FE-U01, FE-L01 → FE-L05 · **Đầu ra cuối:** `technical-documents/c4/`

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

Chưa có note walkthrough nào; thêm note khi bắt đầu walkthrough D12.

| # | Note | Nội dung |
|---|---|---|

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D05, PQ-51 | Form provider, branch, phòng nhận tên chữ Latin hoặc Thái, FE kiểm cùng luật với BE, gợi ý ghi cả tên Latin ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7. Tìm kiếm\|D05 §7.1]]) | ✅ Bộ chữ (Latin, Thái) chốt 2026-11-25 · 📝 luật ký tự chi tiết và gợi ý tên Latin theo G11, chờ PQ-48 |

## 🔗 Liên kết kiến thức
- [[design-rationales/geography-design-rationales/03-administrative-division-model#4. Design pattern theo quốc gia|Geo Model §4]] - đầu vào S1-02: form branch đổi số ô địa chỉ theo `CountryAddressPolicy` (VN 1 cấp, TH 2 cấp)
- [[design-rationales/geography-design-rationales/01-country-selection-rationale|Country Selection Rationale]] (S1-02)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
- [[c4-rules/00-index|C4 Rules]]
