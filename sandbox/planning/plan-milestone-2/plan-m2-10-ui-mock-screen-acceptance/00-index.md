---
id: PLAN-M2-10
tags: [moc, planning, milestone-2, frontend, mock, acceptance, pps]
aliases: [PLAN-M2-10, UI Mock Screen Acceptance, Mock toàn bộ UI]
status: In Progress
created: 2026-12-20
updated: 2026-12-20
---
# 🖼️ PLAN-M2-10 - Mock toàn bộ UI, nghiệm thu theo màn (Mục lục)

> [!abstract] Phạm vi
> Code toàn bộ UI Provider Portal trước trên `pps-provider-client`, chạy bằng dữ liệu giả (`VITE_USE_MOCK=true`), rồi nghiệm thu **theo màn**. Màn và tính năng lấy từ [[assignment-requirements/vi/03-provider-portal-srs-vi|Provider Portal SRS]] và [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]]. Gom còn 9 màn để tránh quá tải giao diện. Khi service xong, chỉ thay nhánh mock trong `service/` bằng API thật.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/00-index|Milestone 2 Planning]] · [[sandbox/status-tracking|Status Tracking]] · [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08]] · [[sandbox/planning/plan-milestone-2/plan-m2-09-web-app-shell/00-index|PLAN-M2-09]]

## 📚 Danh sách

| # | Note | Nội dung |
|---|---|---|
| 01 | [[sandbox/planning/plan-milestone-2/plan-m2-10-ui-mock-screen-acceptance/01-screen-acceptance\|Screen Acceptance]] | 9 màn: route, ID SRS, Epic Sprint 5, checklist nghiệm thu, cách chạy mock |

## 📊 Trạng thái

🟡 In Progress. UI 9 màn xong trên nhánh `feature/bach/s5-ui-mock-all` (7 commit, chưa push, tách từ nhánh PR #6 đang chờ merge); 29 test pass, tsc, lint, build sạch. Chưa nghiệm thu màn nào với team.

## 📦 Output
- Repo [pps-provider-client](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client), nhánh `feature/bach/s5-ui-mock-all` (chưa push).

## 🧭 Design Source
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]] (nguồn chuẩn, AGENTS §3k)
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d09-frontend-container/01-frontend-architecture-walkthrough|D09 Frontend]] · D12, D13 FE Components (AGENTS §6.9)

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/00-index|PLAN-M2-08 Screen Domains]]
- [[assignment-requirements/vi/03-provider-portal-srs-vi|Provider Portal SRS (VI)]]
