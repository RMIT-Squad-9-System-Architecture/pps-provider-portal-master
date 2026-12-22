---
id: PLAN-M2-16
tags: [planning, milestone-2, domain, pps]
domain: I06
status: In Progress
created: 2026-12-21
updated: 2026-12-22
---
# 🛠️ PLAN-M2-16 - I06 Triển khai

> [!abstract] TL;DR
> Làm Rating trước, Event sau. S5-52 phải chờ Search (S5-35).

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-16-i06-ratings-event/00-index|PLAN-M2-16]]

## Việc theo lớp BE / FE / infra

| Lớp | Việc |
|---|---|
| BE Rating | Bảng, seed, 2 API, hỏi CP và gửi lại, gửi điểm cho Search |
| BE Event | Nhận yêu thích, hỏi Search |
| BE Search | Trả lời top 2 (thuộc I03, sau S5-34) |
| FE | `refresh`, câu báo lỗi, bỏ mock |
| Infra | Chỉ thêm topic. **Không cần secret mới**: mỗi service một database, đã có sẵn cấu hình |

## Branch và PR

`pps-rating-service`: nhánh `feature/hai/s5-47-ratings`, [PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/6). UI ở `pps-provider-client` #9, topic ở `pps-deploy` #26:

| Repo | Nội dung | PR |
|---|---|---|
| `pps-rating-service` | S5-47 → S5-50, seed | 1 |
| `pps-event-notification-service` | S5-51, rồi S5-52 | 1 đến 2 |
| `pps-deploy` | Topic của S5-53; gộp vào nhánh deploy của I05 nếu nhánh đó chưa mở PR | 0 đến 1 |

## Thứ tự làm và phụ thuộc

```mermaid
flowchart LR
    Q["Chốt PQ-1601<br/>→ PQ-1603"] --> S["S5-53 seed"] --> A["S5-47, S5-48<br/>màn Ratings"]
    A --> P["S5-50<br/>điểm cho Search"]
    A --> K["S5-49<br/>hỏi CP"]
    P --> SE["I03 Search<br/>S5-34, S5-35"]
    SE --> T["S5-52 top 2"]
    F["S5-51 favorite"] --> T
    style Q fill:#fdebd0,stroke:#e67e22,color:#1a1a1a
    style A fill:#1F618D,stroke:#154360,color:#ffffff
```

Cần từ I01: S5-07, S5-09; S5-22 cho PQ-1605. Cần từ CP: 3 topic `rs.rating.*.request`, `rs.event.favorite`. Chưa có thì dùng tin mẫu.

## 🔗 Liên kết kiến thức
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow|Onboarding 04 CI/CD]]
