---
id: PLAN-M1-02
tags: [moc, planning, milestone-1, design-walkthrough, pending-questions, decision-log, pps]
aliases: [PLAN-M1-02 Pending Questions, Câu hỏi chờ chốt PLAN-M1-02, Pending Questions]
---
# 📋 PLAN-M1-02 - Sổ câu hỏi - Mục lục

> [!abstract] Phạm vi
> Sổ tập trung câu hỏi, việc chờ và quyết định của PLAN-M1-02. Hai câu hỏi thầy có giả định đang dùng. D06 giữ mở các đề xuất cần team hoặc partner duyệt.
>
> Mã `PQ-NN` tăng dần. **Mã kế tiếp PQ-64**, PQ-45 đã bỏ. Khi chốt, chuyển mục sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]] kèm nguồn và cập nhật tài liệu liên quan cùng đợt (AGENTS §3c.8, §4).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| #   | Note                                                                                                                                               | Ai làm        | Nội dung                                                                                                                                                           | Còn mở                   |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------ |
| 01  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions\|Hỏi thầy]]                    | Thầy (PP gửi) | PQ-02, PQ-04: giả định đã ✅, đã đăng ở [[assignment-requirements/forum-qna/discussion-04/00-index\|Forum D04]], chờ thầy xác nhận. PQ-01, PQ-03 đã đóng 2026-11-25. PQ-56 (Elasticsearch cho FTS) đã đóng theo [[assignment-requirements/clarifications/02-2026-11-25-elasticsearch-fts\|CL-02]] | 2 câu, không chặn design |
| 02  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Team PP]] | Team PP | Câu mở PQ-52. Việc chờ PQ-16, 30, 46, 48, 49, 54, 62 (PQ-38 ✅ 2026-11-29) | 1 câu, 7 việc chờ |
| 03  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team\|Team CP]] | Team CP | Câu mở PQ-53. Việc chờ PQ-09, 47 (PQ-40 ✅ 2026-11-29) | 1 câu, 2 việc chờ |
| 04  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Đã chốt]] | - | 83 mục đã chốt, kèm nguồn và mã gốc | - |
| 05  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis\|Phân tích D04 D1 → D4]]    | -             | Phương án, ưu nhược của 4 quyết định D04 (tham khảo)                                                                                                               | -                        |
| 06  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24\|Phản hồi CP 2026-11-24]] | -             | CP trả lời C1 → C10, P1 → P4, X1 → X11, O1 → O4 và PP xử lý từng điểm (tham khảo)                                                                                  | -                        |

```mermaid
flowchart LR
    L["Hỏi thầy<br/>2 câu, đã có giả định"] --> H["Đã chốt<br/>83 mục"]
    PP["Team PP<br/>1 câu, 7 việc chờ"] --> H
    CP["Team CP<br/>1 câu, 2 việc chờ"] --> H
    style L fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style PP fill:#1F618D,stroke:#154360,color:#ffffff
    style CP fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style H fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 1. Dashboard

Còn **4 câu và 9 việc chờ**, gồm 2 câu mở của team/partner và 2 câu chờ giảng viên xác nhận giả định. Walkthrough D06 dùng các quyết định Q0–Q5 và đánh dấu đề xuất. Các mục dưới đây giới hạn phần có thể chốt của từng thiết kế.

| Mục | Phần còn chờ | Design / task ảnh hưởng |
|---|---|---|
| PQ-52 | PP duyệt giao thức, cách phục hồi và quyền cắt chuyển. Phần D15 đã xong: V11 chỉ giữ backup ngoài GCP (PQ-63, 2026-11-28) | D05, D06, D08, D10, D11, D14, D15, D17 |
| PQ-53 | CP xác nhận attempt, deadline, kết quả create chưa xác định và ACL trước khi sửa contract chung; phần quota CP đồng ý 2026-11-28 (K75) | D06, D07, D10, D11, S1-15 |
| PQ-54 | Team/Bách rà trường đề xuất trước khi vẽ phạm vi đã duyệt vào ERD | D04, D16, PQ-38, PQ-46 |
| PQ-55 | ✅ CP đồng ý 2026-11-28 (`OUTCOME_UNKNOWN`, đối soát cùng khóa, `deadlineAt` từng lần gửi, hủy theo khóa); chờ Squad 10, xem Đã chốt | D11, D18, S1-16 |
| PQ-57 | ✅ Đã chốt 2026-11-28: CP đồng ý `LOCATIONS_UNAVAILABLE` (K74), xem Đã chốt | D07, S1-15 |
| PQ-62 | Team PP duyệt ngân sách CPU Máy 6, ngưỡng chuyển ES → B1 (G12) và ngưỡng vận hành của D05; số đo ở GĐ2 | D05, D07, D08, D14, D15, D17, ERD |

## 2. Tra mã gốc D06

| Mã trong phỏng vấn / plan | Mục sổ | Trạng thái |
|---|---|---|
| D06 Q0–Q5 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | Đã chốt phạm vi và hướng thiết kế |
| D06 P1–P9, P13 và phục hồi mở rộng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#3. PQ-52 - Giao thức nội bộ và phục hồi D06\|PQ-52]]; phần giao tiếp CP ở PQ-53 | Đề xuất |
| D06 P5–P6, P12 và Bộ câu hỏi PR #3 về deadline / orderId | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team#PQ-53 - Deadline, đối soát Booking và quyền Kafka\|PQ-53]] | Mở với CP |
| D06 P3, P5, P9 và mô hình hỗ trợ phục hồi | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#4. PQ-54 - Đề xuất cho vòng review ERD\|PQ-54]] | Chờ rà trước khi vẽ thêm vào ERD |
| D06 P10–P11 và create PMS commit muộn | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#5. PQ-55 - Đối soát kết quả commit muộn với PMS\|PQ-55]]. P10 dùng lại PQ-32/33/41/42. P11 áp dụng quyết định nội bộ Q2 khi cập nhật SM-08/17 | Câu hỏi đối soát mở ở D18/S1-16 |

## 3. Tra mã gốc D07

PQ-61 trước ngày 2026-11-26 mang mã PQ-56; đổi vì D05 dùng PQ-56 cho CL-02 (Tran Dinh Hai).

| Mã | Mục sổ | Trạng thái |
|---|---|---|
| D07 Q1, Q2 (E1, E2) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | Đã chốt |
| E3 → E10, E12, E13 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | ✅ Đã chốt 2026-11-28 (PQ-61) |
| E11 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team#PQ-53 - Deadline, đối soát Booking và quyền Kafka\|PQ-53]] | ✅ CP đồng ý 2026-11-28 (K75) |

## 4. Tra mã gốc D09

| Mã | Mục sổ | Trạng thái |
|---|---|---|
| F1 → F10 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | ✅ Đã chốt 2026-11-28 (PQ-58) |
| Nơi giữ token | D07 Q2 trong [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | Đã chốt |

## 5. Tra mã gốc D12, D13

| Mã | Mục sổ | Trạng thái |
|---|---|---|
| B1 → B7, H1 → H7 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | ✅ Đã chốt 2026-11-28 (PQ-59) |
| B7, chi tiết API | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#8. PQ-59, PQ-60 - Đề xuất D12, D13\|PQ-60]] | ✅ Đã chốt ở D10 (2026-11-26) |

## 6. Tra mã gốc D15

| Mã | Mục sổ | Trạng thái |
|---|---|---|
| V1, V2, V3 (PQ-50) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | Đã chốt |
| V5 (TLS của PP) | [[design-rationales/architecture-design-rationales/11-deployment-view-rationale#6. Trạng thái phê duyệt\|Rationale 11 §6]] | Đã chốt; TLS trên Máy 4 dùng chung CP đồng ý 2026-11-28 (K78) |
| V4 (công cụ đo) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | ✅ Đã chốt: theo Rationale 09 GCP (2026-11-28) |
| V6 → V12 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | ✅ Đã chốt 2026-11-28 (PQ-63) |

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d06-messaging-integration/01-messaging-integration-walkthrough|D06 Messaging & Integration]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
