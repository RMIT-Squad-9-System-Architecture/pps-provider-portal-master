---
id: PLAN-M2-36
tags: [domain, planning, milestone-2, sprint-6, code-review, pps]
status: In Progress
created: 2026-12-28
updated: 2026-12-28
---
# 📝 S6-17 - Comment pps-catalogue-service#7

> [!abstract] TL;DR
> 1 comment, không có 🔴. Trạng thái ở [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/02-summary|Tóm tắt review]].

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/00-index|PR Review]] · ← Prev [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/05-pps-search-service-pr-7|pps-search-service-pr-7]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/07-pr-review/07-pps-booking-service-pr-8|pps-booking-service-pr-8]]

| Mục | Nội dung |
|---|---|
| PR | [pps-catalogue-service#7](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/7), commit `f417202` |
| Domain | I03 Properties, I04 Discounts |
| Trọng tâm | K2 đúng tầng, K5 JSON |
| Điểm ổn | So từng dòng code với `main`: khác 3 dòng, đều là cách gọi tên record. JSON giữ nguyên |
| Chưa kiểm | Không tự chạy test ở máy; dựa vào CI xanh (51/51 test). Chưa chạy trên server |

## Comment

| Mã    | File:dòng                                                               | Khía cạnh | Mức | Vấn đề                                                                            | Đề xuất sửa                                                       | Link PR   | Trạng thái |
| ----- | ----------------------------------------------------------------------- | --------- | --- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------- | --------- | ---------- |
| RC-01 | `dto/request/Night`, `PolicyFilter`; `dto/response/Usage`, `PolicyPage` | K2        | 🟡  | Bốn record này chỉ dùng trong backend mà nằm ở `dto`, dễ tưởng là dữ liệu của web | Không cần sửa ở PR này: Catalogue#8 đã chuyển sang `domain/model` | Chưa đăng | Nháp       |

## 🔗 Liên kết kiến thức
- [[technical-documents/codestyles/01-pr-review-checklist|PR Review Checklist]]
- [[sandbox/planning/plan-milestone-2/plan-m2-36-s6-17-code-cleanup/04-module-architecture|Module architecture]]
