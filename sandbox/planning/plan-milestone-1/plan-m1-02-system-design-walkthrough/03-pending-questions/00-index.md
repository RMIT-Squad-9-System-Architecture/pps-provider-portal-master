---
id: PLAN-M1-02
tags: [moc, planning, milestone-1, design-walkthrough, pending-questions, decision-log, pps]
aliases: [PLAN-M1-02 Pending Questions, Câu hỏi chờ chốt PLAN-M1-02, Pending Questions]
---
# 📋 PLAN-M1-02 - Sổ câu hỏi - Mục lục

> [!abstract] Phạm vi
> Nơi duy nhất chứa câu hỏi mở và việc còn treo của PLAN-M1-02, chia theo **ai chịu trách nhiệm**: hỏi thầy, team PP, team CP. Gọn lại ngày 2026-11-24: **mục nào đã có giả định / đề xuất thì đã ✅ chốt** (người dùng: "cái gì assume rồi thì tích xanh"); thầy hoặc CP trả lời khác giả định thì mở lại. Chỉ câu hỏi thầy được gọi là "chờ", và cả 2 câu còn lại (PQ-02, PQ-04) đều không chặn design.
>
> Quy tắc: mã `PQ-NN` tăng dần, không tái sử dụng, **mã kế tiếp PQ-52** (PQ-45 bỏ, không dùng). Chốt một mục = chuyển dòng sang [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history|Đã chốt]] kèm nguồn, sửa tài liệu liên quan cùng đợt (AGENTS §3c.8, §4). Note design không giữ bảng câu hỏi riêng.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02]] · [[sandbox/status-tracking|Status Tracking]]

## 📚 Danh sách

| #   | Note                                                                                                                                               | Ai làm        | Nội dung                                                                                                                                                           | Còn mở                   |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------ |
| 01  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/01-lecturer-questions\|Hỏi thầy]]                    | Thầy (PP gửi) | PQ-02, PQ-04: giả định đã ✅, đã đăng ở [[assignment-requirements/forum-qna/discussion-04/00-index\|Forum D04]], chờ thầy xác nhận. PQ-01, PQ-03 đã đóng 2026-11-25 | 2 câu, không chặn design |
| 02  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/02-pp-team\|Team PP]]                                | Team PP       | 7 việc chờ xác nhận / gửi đi (PQ-16, 30, 38, 42; từ D05: 46, 48, 49) và 1 câu mở PQ-50 (backup, biến devops, `lc_ctype`)                                                             | 1 câu, 7 việc chờ                        |
| 03  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/03-cp-team\|Team CP]]                                | Team CP       | PP đã quyết cả ba; chờ CP làm PQ-09 (PR #3), PQ-40 (tên bảng), PQ-41 (thu tiền chiều CP → Squad 10); PQ-47 báo CP ba điểm của D05 (chờ gửi)                                                                                          | 0 câu, 4 việc chờ                        |
| 04  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/04-closed-history\|Đã chốt]]                         | -             | 60 mục đã chốt, kèm nguồn và mã gốc                                                                                                                                | -                        |
| 05  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/05-d04-decision-analysis\|Phân tích D04 D1 → D4]]    | -             | Phương án, ưu nhược của 4 quyết định D04 (tham khảo)                                                                                                               | -                        |
| 06  | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/06-cp-alignment-2026-11-24\|Phản hồi CP 2026-11-24]] | -             | CP trả lời C1 → C10, P1 → P4, X1 → X11, O1 → O4 và PP xử lý từng điểm (tham khảo)                                                                                  | -                        |

```mermaid
flowchart LR
    L["Hỏi thầy<br/>2 câu, design đã chốt"] --> H["Đã chốt<br/>60 mục"]
    PP["Team PP<br/>7 việc chờ, 1 câu mở"] --> H
    CP["Team CP<br/>4 việc chờ"] --> H
    style L fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style PP fill:#1F618D,stroke:#154360,color:#ffffff
    style CP fill:#e9f7ef,stroke:#27ae60,color:#1a1a1a
    style H fill:#1E8449,stroke:#145A32,color:#ffffff
```

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview|PLAN-M1-02 Overview]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/02-dependency-matrix|Dependency Matrix]]
- [[assignment-requirements/clarifications/00-index|Clarifications]]
- [[assignment-requirements/forum-qna/00-index|Forum Q&A]]
