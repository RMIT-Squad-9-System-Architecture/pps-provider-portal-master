---
id: PLAN-M2-17
tags: [moc, planning, milestone-2, domain, pps]
aliases: [PLAN-M2-17, I07 PMS]
domain: I07
status: Draft
created: 2026-12-20
updated: 2027-01-02
---
# 🔌 PLAN-M2-17 - I07 PMS (Mục lục)

> [!abstract] Phạm vi
> Plan của domain màn I07. **Đang trống:** người làm domain đọc breakdown ở [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms|PLAN-M2-08 I07]] rồi tự thêm note (frontmatter `id: PLAN-M2-17`) và cập nhật bảng dưới.

**PIC:** Tran Nhat Minh · **Deadline:** 27/12 12:00 · **Reviewer:** Luong Chi Bach

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/01-scope-and-trace\|Phạm vi và truy vết]] | Phạm vi, truy vết US → AC → task → API → màn |
| 02 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/02-pending-questions/00-index\|Pending Questions (Mục lục)]] | Câu hỏi mở và đã chốt |
| 03 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/03-design/00-index\|Design (Mục lục)]] | Luồng, API và sự kiện, dữ liệu, bảo mật, frontend |
| 04 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/04-implementation\|Triển khai]] | Việc theo lớp, branch, PR, phụ thuộc |
| 05 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/05-test-and-dod\|Kiểm và DoD]] | Test case, kiểm local và thật, DoD |
| 06 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/06-rollout/00-index\|Rollout (Mục lục)]] | Cấu hình, deploy, kiểm trên main, rollback |
| 07 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/07-status-tracking\|Status Tracking]] | Trạng thái từng task, PR, bằng chứng |
| 08 | [[sandbox/planning/plan-milestone-2/plan-m2-17-i07-pms/08-technical-debt\|Technical Debt]] | Việc trễ, chỗ làm tắt, rủi ro |

## 📊 Trạng thái PR (02/01)

**I07 chưa code xong, cả ba PR đang là draft** (Tran Nhat Minh xác nhận 02/01). Chưa review và chưa merge.

| PR | Conflict với `main` |
|---|---|
| `pps-pms-integration-service#10` | Không |
| `pps-provider-client#13` | `src/test/screens.test.tsx` |
| `pps-deploy#36` | `machines/m2/compose.yaml` |

Conflict để Tran Nhat Minh xử lý khi làm xong, không cần gỡ bây giờ.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/07-pms|PLAN-M2-08 I07]] (task, API, kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance|PLAN-M2-10 Screen Acceptance]]
