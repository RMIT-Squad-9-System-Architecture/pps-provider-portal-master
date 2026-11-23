---
tags: [moc, design-rationales, geography, country-selection, pps]
aliases: [Geography Design Rationales, Country Selection, Chọn quốc gia]
---
# 🌏 Geography Design Rationales - Mục lục

> [!abstract] Phạm vi
> Folder riêng cho ticket **S1-02** ([#6](https://github.com/8Knights-Squad-System-Architecture/pps-provider-portal-master/issues/6)): chọn sub-region, chọn ≥ 2 quốc gia có phân cấp hành chính tương đồng, và mô hình địa lý (city, địa chỉ branch, shard) mà thiết kế PP dùng. Đề xuất hiện tại: **Đông Nam Á, Việt Nam + Thái Lan** (đã cân nhắc và bỏ phương án 3 nước). Trạng thái: **đề xuất**, chờ team PP và CP duyệt (S1-14).

**Điều hướng:** ⬆ [[design-rationales/00-index|Design Rationales]] · [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog#S1-02 - Chọn quốc gia|S1-02 DoD]] · [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]]

## 📚 Danh sách

| # | Note / Folder | Nội dung |
|---|---|---|
| 01 | [[design-rationales/geography-design-rationales/01-country-selection-rationale\|Country Selection Rationale]] | Quyết định đề xuất: SEA + VN + TH, phương án 3 nước đã bỏ, lựa chọn thay thế, trade-off, tác động quality attributes, việc còn mở |
| 02 | [[design-rationales/geography-design-rationales/02-southeast-asia-administrative-division-research\|SEA Administrative Division Research]] | Phân cấp hành chính 11 nước Đông Nam Á, bảng chấm điểm, phân tích nước thứ ba KH vs LA (không chọn), nguồn trích dẫn |
| 03 | [[design-rationales/geography-design-rationales/03-administrative-division-model\|Administrative Division Model]] | Mô hình địa lý chuẩn hóa, 12 `cityCode` đề xuất, Strategy + Registry theo quốc gia, ánh xạ 2 shard |
| 📁 | `references/` | Tài liệu gốc đã tải: UN M49 Rev.4 (PDF), Esri Thailand Methodology 2024 (PDF, số liệu từ DOPA), Prakas mã bưu chính Campuchia 2025 (PDF scan tiếng Khmer) |

```mermaid
flowchart LR
    R["02 Research<br/>11 nước SEA"] --> D["01 Rationale<br/>VN + TH"]
    D --> M["03 Model<br/>city, địa chỉ, shard"]
    M --> P["PLAN-M1-02<br/>D04, D05, D11"]
    style D fill:#1F618D,stroke:#154360,color:#ffffff
    style P fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
```

Thứ tự đọc đề xuất: 02 (dữ kiện) → 01 (quyết định) → 03 (áp dụng vào thiết kế).

## 🔗 Liên kết kiến thức
- [[assignment-requirements/forum-qna/discussion-02/03-interpretation|Forum D02 - Cách hiểu (quốc gia, sub-region)]]
- [[design-rationales/integration-design-rationales/01-api-contract-pp-side-rationale|API Contract PP Side Rationale]] (D2 `cityCode`, D13 cache city)
- [[design-rationales/architecture-design-rationales/02-system-context-and-service-decomposition-rationale|Rationale D02/D03]] (SD5, SD12 shard)
- [[sandbox/status-tracking|Sandbox Status Tracking]]
