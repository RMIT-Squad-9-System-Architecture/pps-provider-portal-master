---
id: PLAN-M2-21
tags: [planning, milestone-2, sprint-6, definition-of-done, pps]
aliases: [Sprint 6 DoD]
status: In Progress
created: 2026-12-27
updated: 2026-12-29
---
# ✅ Sprint 6 - Definition of Done

> [!abstract] TL;DR
> - **Implementation task (`I0x`, khối nợ):** Done khi code đã **approve, merge, deploy**.
> - **Testing task (`T0x`):** Done khi mọi lỗi đã **sửa, merge, deploy** và thử lại **không còn defect**.

**Điều hướng:** [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/00-index|🏠 PLAN-M2-21]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/04-dependencies|Dependencies]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-21-sprint-6-task-breakdown/06-pending-questions/00-index|Pending Questions]]

## 1. Implementation task

| # | Điều kiện Done | Ai |
|---|---|---|
| D1 | PR đủ test, CI xanh, gửi review | PIC |
| D2 | **Approve PR** | **Luong Chi Bach**; PR của Luong Chi Bach: Tran Dinh Hai hoặc Tran Nhat Minh |
| D3 | **Merge vào `main`** (merge commit) | **Luong Chi Bach** |
| D4 | **Deploy xanh** | PIC |

PIC không tự merge. Thử trên web thật là việc của testing task. Chi tiết theo [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/05-definition-of-done|DoD Sprint 5]] (G1 → G8 trừ G4 vì đã chuyển sang testing task, B1 → B5, F1 → F2, SEC1 → SEC10). Nhánh đặt `feature/<name>/i<x>`: mỗi domain một nhánh, **cùng tên ở mọi repo**, không tách nhánh hay PR nhỏ theo từng task.

## 2. Thêm cho Sprint 6

| Loại | # | Điều kiện |
|---|---|---|
| Khối nợ | N1 | Mỗi nợ có test hoặc bằng chứng riêng; tick đủ ô mới đóng issue |
| Khối nợ | N2 | Đổi trạng thái ở note `08-technical-debt` của domain cùng ngày; nợ hạ tầng đổi ở `07-inf-td` và sổ gốc |
| Khối nợ | N3 | Nợ không trả kịp phải ghi hạn mới hoặc lý do chấp nhận |
| Tắt server (T01, T05) | R1 | Ghi giờ tắt, giờ phục hồi, request lỗi; giữ log hoặc ảnh Datadog cho report |
| Testing | K1 | Luong Chi Bach ghi mỗi lỗi thành một issue; **PIC của màn sửa**; Luong Chi Bach approve, merge, thử lại; mọi bước đạt và **không còn defect nào** |
| Testing | K2 | Mỗi bước có ảnh hoặc log |
| Bonus | X1 | Ghi rõ là bonus trong issue và report |

## 3. DoD sprint

| # | Điều kiện | Task |
|---|---|---|
| SG1 | 9 màn ở [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance\|PLAN-M2-10]] chạy bằng API thật | T01 → T07 |
| SG2 | Search, booking, rating, PMS chạy trọn vòng với CP và Shared PMS | T03, T05, T06, T07 |
| SG3 | Tắt một instance Booking, web và CP vẫn đặt phòng được | T01, T05 |
| SG4 | Checklist bảo mật chạy đủ trên `main` | T01 |
| SG5 | Mọi khối nợ 🔴 đã đóng | INF-TD-01 → 05, I01-TD, I04-TD |

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
