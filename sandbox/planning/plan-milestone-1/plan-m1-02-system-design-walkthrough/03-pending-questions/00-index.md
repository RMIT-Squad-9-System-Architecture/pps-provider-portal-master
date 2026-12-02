---
id: PLAN-M1-02
tags: [moc, planning, milestone-1, design-walkthrough, pending-questions, decision-log, pps]
aliases: [PLAN-M1-02 Pending Questions, Câu hỏi chờ chốt PLAN-M1-02, Pending Questions]
---
# 📋 PLAN-M1-02 - Sổ câu hỏi - Mục lục

> [!abstract] Phạm vi
> Sổ tập trung câu hỏi, việc chờ và quyết định của PLAN-M1-02. Hai câu hỏi thầy có giả định đang dùng. D14 ghi lại quyết định về phạm vi và cách vẽ, đồng thời dẫn về các đề xuất đang chờ team hoặc partner duyệt.
>
> Mã `PQ-NN` tăng dần. **Mã kế tiếp PQ-71** (PQ-68, PQ-69 giữ cho D19; PQ-70 là CL-04, 2026-12-01), PQ-45 và PQ-67 đã bỏ. PQ-63 thuộc D15 (PR #89); câu D11 từng mang mã đó nay là PQ-65 (đóng 2026-11-29 theo D18-2). Khi chốt, chuyển mục sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]] kèm nguồn và cập nhật tài liệu liên quan cùng đợt (AGENTS §3c.8, §4).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| #   | Note                                                                                                                                               | Ai làm        | Nội dung                                                                                                                                                           | Còn mở                   |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------ |
| 01  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions\|Hỏi thầy]]                    | Thầy (PP gửi) | PQ-02, PQ-04: ✅ thầy đã trả lời, đúng giả định (ghi nhận 2026-11-29, [[assignment-requirements/forum-qna/discussion-04/03-interpretation\|Forum D04]]); PQ-01, PQ-03: ✅ thầy đã trả lời, khớp giả định ([[assignment-requirements/forum-qna/discussion-03/03-interpretation\|Forum D03]]). PQ-70 ✅ 2026-12-02 (giữ giả định). PQ-67 bỏ 2026-12-02 (không hỏi thầy) | - |
| 02  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Team PP]] | Team PP | Không còn câu mở và việc chờ (PQ-38, PQ-64, PQ-65 ✅ 2026-11-29; PQ-48, PQ-52, PQ-62 ✅ 2026-11-30; PQ-16, PQ-30, PQ-46, PQ-49, PQ-54 ✅ 2026-12-02) | 0 câu, 0 việc chờ |
| 03  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team\|Team CP]] | Team CP | Không còn câu mở và việc chờ (PQ-53 ✅ 2026-12-02, CP đồng ý chữ contract 2026-12-03; PQ-40 ✅ 2026-11-29; PQ-09 ✅ 2026-12-01; PQ-47 ✅ 2026-12-02) | 0 câu, 0 việc chờ |
| 04  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Đã chốt]] | - | 109 mục đã chốt, kèm nguồn và mã gốc | - |
| 05  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis\|Phân tích D04 D1 → D4]]    | -             | Phương án, ưu nhược của 4 quyết định D04 (tham khảo)                                                                                                               | -                        |
| 06  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24\|Phản hồi CP 2026-11-24]] | -             | CP trả lời C1 → C10, P1 → P4, X1 → X11, O1 → O4 và PP xử lý từng điểm (tham khảo)                                                                                  | -                        |

```mermaid
flowchart LR
    L["Hỏi thầy<br/>không còn câu chờ"] --> H["Đã chốt<br/>109 mục"]
    PP["Team PP<br/>0 mục chờ"] --> H
    CP["Team CP<br/>0 mục chờ"] --> H
    style L fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style PP fill:#1F618D,stroke:#154360,color:#ffffff
    style CP fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style H fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 1. Dashboard

**Sổ không còn câu mở hay việc chờ.** PQ-53 đóng 2026-12-02 theo quyết định của người dùng; ngày 2026-12-03 người dùng xác nhận CP đã đồng ý chữ trong contract cho hai điểm còn lại (lookup theo `orderId`, deadline cho `rs.booking.*`). Chưa thấy commit sửa contract trên repo (`d290c63`), xem AGENTS §6.3 #7c. Không còn câu nào chờ giảng viên (PQ-70 chốt 2026-12-02; PQ-67 bỏ 2026-12-02, không hỏi thầy). Walkthrough D06 và D14 dùng các quyết định đã chốt và đánh dấu đề xuất theo từng nguồn. D14 đã có bản v1, các PQ dưới đây tiếp tục giới hạn phần có thể chốt của từng thiết kế (xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d14-feature-flow-traces/01-feature-flow-traces-walkthrough|walkthrough D14]] và [[sandbox/handoffs/handoffs-milestone-1/ho-m1-10-d14-feature-flow-traces/00-index|HO-M1-10]]).

| Mục | Phần còn chờ | Design / task ảnh hưởng |
|---|---|---|
| PQ-42 | ✅ Chốt cho M1 2026-12-02: PMS contract phần 2 ([`pms-master` PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/6)) và phần 3 ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11)) merge 2026-12-02, draft 0.1, trạng thái Proposed; còn mở cho M2: phần 2 §12, phần 3 §14. Việc cũ: CP và Squad 10 xác nhận giao thức với Shared PMS. Xem [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Team PP]] | D06, D11, D14, D18, S1-16 |
| PQ-48 | ✅ Đã chốt 2026-11-30: team PP duyệt G1 → G11 của D05 theo đề xuất, xem Đã chốt. Việc cũ ở [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Team PP]] | D05, D06, D07, D08, D10, D11, D12, D14, D15, D18 |
| PQ-52 | ✅ Đã chốt 2026-11-30: team PP duyệt giao thức Kafka nội bộ, phân quyền theo service và cách phục hồi của D06 theo đề xuất, xem Đã chốt. Phần D15 đã xong trước đó (V11, PQ-63) | D05, D06, D08, D10, D11, D14, D15, D17 |
| PQ-53 | ✅ Đã chốt 2026-12-02 (người dùng duyệt): lookup theo `orderId` và deadline cho `rs.booking.*` PP duyệt, CP đồng ý chữ contract 2026-12-03 (người dùng xác nhận); quota, ACL CP đồng ý 2026-11-28 (K75); chống trùng khớp contract | D06, D07, D10, D11, D14, S1-15 |
| PQ-54 | ✅ Đã chốt 2026-12-02 (theo PQ-52), xem Đã chốt; việc vẽ vào ERD ở AGENTS §6.3 #13 | D04, D16, PQ-38, PQ-46 |
| PQ-55 | ✅ Chốt 2026-12-02: CP đồng ý 2026-11-28 (K81 → K85: `OUTCOME_UNKNOWN`, đối soát cùng khóa, `deadlineAt` từng lần gửi, hủy theo khóa); Squad 10 (Team 20) nêu lập trường M1 trên [`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11), hai phần merge 2026-12-02, xem Đã chốt | D11, D14, D18, S1-16 |
| PQ-57 | ✅ Đã chốt 2026-11-28: CP đồng ý `LOCATIONS_UNAVAILABLE` (K74), xem Đã chốt | D07, S1-15 |
| PQ-62 | ✅ Đã chốt 2026-11-30: team PP duyệt ngân sách CPU Máy 6, ngưỡng chuyển ES → B1 (G12) và ngưỡng vận hành của D05 theo đề xuất; số vẫn là ước tính, đo ở GĐ2 | D05, D07, D08, D14, D15, D17, ERD |
| PQ-64 | ✅ Đã chốt 2026-11-29 (D18-7), xem Đã chốt | D11, D14 (cập nhật theo HO-M1-12 §8) |

## 2. Tra mã gốc D06

| Mã trong phỏng vấn / plan | Mục sổ | Trạng thái |
|---|---|---|
| D06 Q0–Q5 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] | Đã chốt phạm vi và hướng thiết kế |
| D06 P1–P9, P13 và phục hồi mở rộng | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#3. PQ-52 - Giao thức nội bộ và phục hồi D06\|PQ-52]] (✅ 2026-11-30); phần giao tiếp CP ở PQ-53 | ✅ Đã chốt; phần giao tiếp CP đóng ở PQ-53 (2026-12-03) |
| D06 P5–P6, P12 và Bộ câu hỏi PR #3 về deadline / orderId | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team#PQ-53 - Deadline, đối soát Booking và quyền Kafka\|PQ-53]] | ✅ PP duyệt 2026-12-02; CP đồng ý chữ contract 2026-12-03 |
| D06 P3, P5, P9 và mô hình hỗ trợ phục hồi | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#4. PQ-54 - Đề xuất cho vòng review ERD\|PQ-54]] | ✅ Đã chốt 2026-12-02; vẽ vào ERD ở #13 |
| D06 P10–P11 và create PMS commit muộn | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#5. PQ-55 - Đối soát kết quả commit muộn với PMS\|PQ-55]]. P10 dùng lại PQ-32/33/41/42. P11 áp dụng quyết định nội bộ Q2 khi cập nhật SM-08/17 | ✅ Đối soát chốt ở D18 và PMS contract phần 2, 3 (2026-12-02) |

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

## 6. Tra mã gốc D11

| Mã | Mục sổ | Trạng thái |
|---|---|---|
| D11 Q1 → Q4 | [[design-rationales/architecture-design-rationales/12-pms-integration-component-rationale#2. Quyết định\|Rationale 12 §2]] | Đã chốt (Tran Nhat Minh, 2026-11-26) |
| Khóa rating snapshot, nguồn listing khi kích hoạt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team#9. PQ-64, PQ-65 - Câu hỏi của D11\|PQ-64, PQ-65]] | PQ-65 ✅ D18-2; PQ-64 ✅ D18-7 |
| Giao thức với Shared PMS | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|PQ-42]], PQ-55 | ✅ Chốt cho M1 2026-12-02 (PMS contract phần 2, 3, draft 0.1 Proposed) |

## 7. Tra mã gốc D14

| Mã | Mục sổ | Trạng thái |
|---|---|---|
| D14 Q0 → Q5 | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history#1. Danh sách\|Lịch sử quyết định]] · [[design-rationales/architecture-design-rationales/10-feature-flow-traces-rationale\|Rationale 10]] | Tran Nhat Minh chốt phạm vi và cách trình bày (2026-11-27) |
| S1, S3 (booking, escrow, failover, resend) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Team CP]]: PQ-53 | PQ-53 đã chốt (CP đồng ý 2026-12-03); PQ-59, PQ-61 đã chốt 2026-11-28; PQ-48, PQ-52 đã chốt 2026-11-30 |
| S2 (phiên đăng nhập) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Đã chốt]]: PQ-57, PQ-58, PQ-61 | E1/E2 và các đề xuất liên quan đã chốt; PQ-57 CP trả lời 2026-11-28 (K74) |
| S4 (Elasticsearch → B1) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Đã chốt]]: PQ-48, PQ-62 (2026-11-30) | CL-02 xác nhận công nghệ. Ngưỡng chuyển và quay lại đã duyệt; số đo ở GĐ2 |
| S5, S6 và các luồng PMS ở walkthrough | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Team PP]]: PQ-42/52/55/64/65 | Giao thức Shared PMS chốt cho M1 2026-12-02 (PQ-42, PQ-55). Chi tiết ở HO-M1-10 |

## 8. Tra mã gốc D15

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
