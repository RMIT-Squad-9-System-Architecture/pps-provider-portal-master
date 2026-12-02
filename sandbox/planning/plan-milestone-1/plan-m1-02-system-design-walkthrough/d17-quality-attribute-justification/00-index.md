---
id: PLAN-M1-02
design: D17
tags: [moc, planning, milestone-1, design-walkthrough, quality-attributes, pps]
aliases: [PLAN-M1-02 D17, Quality Attribute Justification]
---
# D17 - Quality Attribute Justification - Mục lục

> [!abstract] Phạm vi
> Hai ưu điểm và hai hạn chế cho mỗi thuộc tính maintainability, extensibility, resilience, scalability, security, performance, dẫn chứng từ D03 → D16.
>
> **Requirement:** M1-P03, rubric Functional Requirements · **Đầu ra cuối:** Report M1, `design-rationales/` · **Trạng thái:** 🟡 Có v1, chờ review; 2026-12-02 đã gộp `main` và cập nhật theo PQ-42, PQ-55, PQ-58, 59, 61, Contract 1.0.0, D16 đã merge

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design|Danh sách design]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/01-quality-attributes-walkthrough\|Quality Attributes Walkthrough]] | Sáu thuộc tính, mỗi cái 2 ưu và 2 hạn chế có ví dụ và nguồn; ID bị thay thế; câu vấn đáp |

## 📦 Output

- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d17-quality-attribute-justification/01-quality-attributes-walkthrough|Walkthrough D17]]
- [[design-rationales/architecture-design-rationales/13-quality-attribute-justification-rationale|Rationale 13]] · [[sandbox/handoffs/handoffs-milestone-1/ho-m1-14-d17-quality-attributes/00-index|HO-M1-14]]

## 📥 Đầu vào đã chốt

| PQ / nguồn | Nội dung | Trạng thái |
|---|---|---|
| D05 | Phản biện, câu vấn đáp và trade-off theo thuộc tính ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#9. Sẵn sàng và bền dữ liệu\|D05 §9]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#11. Trade-off theo quality attributes\|§11]]); tìm tiếng Thái ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7. Tìm kiếm\|D05 §7.1]]) | ✅ Bố trí, bộ chữ chốt · ✅ giao thức (PQ-48, 2026-11-30) |
| D05 §3.2, §7.8 | Ngân sách CPU, ngưỡng ES → B1 và câu vấn đáp liên quan ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#3.2. CPU\|D05 §3.2]], [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d05-data-storage-strategy/01-data-storage-strategy-walkthrough#7.8. Ngưỡng chuyển ES → B1\|§7.8]]) | ✅ Team PP duyệt 2026-11-30 (PQ-62) |
| D06 | đánh đổi RF1, thứ tự, bảo mật, độ trễ và khả năng phục hồi ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough#5. Consumer, lỗi, DLT và broker outage\|D06]]) | ✅ Đã duyệt (PQ-52) |
| D07 | Bảng hành vi khi hỏng, câu vấn đáp, trade-off ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d07-edge-security-resilience/01-edge-security-resilience-walkthrough#13. Chuẩn bị vấn đáp\|D07]]) | ✅ E1, E2 chốt 2026-11-25; E3 → E13 team duyệt 2026-11-28 (PQ-61, E4 giữ đề xuất) |
| D09 | Trade-off frontend và câu vấn đáp ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough#12. Chuẩn bị vấn đáp\|D09]]) | ✅ Team duyệt 2026-11-28 (PQ-58) |
| D13 | Ví dụ maintainability, extensibility; câu vấn đáp D12, D13 ([[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d13-fe-component-headless/01-headless-components-walkthrough#10. Chuẩn bị vấn đáp\|D13]]) | ✅ Team duyệt 2026-11-28 (PQ-59) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[assignment-requirements/vi/01-common-requirements-vi|Common Requirements (VI)]]
