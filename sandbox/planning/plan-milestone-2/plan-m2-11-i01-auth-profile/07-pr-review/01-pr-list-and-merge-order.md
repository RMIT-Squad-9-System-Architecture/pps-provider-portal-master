---
id: PLAN-M2-11
tags: [planning, milestone-2, domain, pps]
domain: I01
status: Draft
created: 2026-12-24
updated: 2026-12-24
---
# 🔍 PLAN-M2-11 - I01 Danh sách PR và thứ tự merge

> [!abstract] TL;DR
> 12 PR chia hai nhóm: 5 PR merge trước theo đúng thứ tự, 7 PR chỉ merge sau khi xong hướng dẫn tới bước 9 (S5-09). Merge vào `main` là tự deploy, nên chưa xong bước 1 đến 3 của hướng dẫn thì không merge PR nào.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/00-index|PR Review]] · Next → [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/07-pr-review/02-summary|Tóm tắt review]] (trạng thái review)

**Nguồn:** `bach-review-i01 (2).md`, người dùng cung cấp 2026-12-24. Bảng PR đối chiếu với GitHub ngày 2026-12-24; cột Local so branch và commit đang checkout ở `codebase/` với head của PR.

## 1. Trước khi merge

- [ ] Đọc hướng dẫn triển khai trong mô tả [pps-deploy PR#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27).
- [ ] Làm xong bước 1 đến 3 của hướng dẫn (biến mới, user Redis, secret). Chưa xong thì đừng merge PR nào.

CI và deploy chạy trên runner ở Máy 3, nên **merge vào `main` là tự deploy**.

## 2. Nhóm 1: duyệt trước, merge đúng thứ tự

| Thứ tự | PR | Nội dung | Quy mô | Branch | Commit | Local |
|---|---|---|---|---|---|---|
| 1 | [pps-deploy PR#27](https://github.com/RMIT-Squad-9-System-Architecture/pps-deploy/pull/27) | S5-25: I01 infra: secrets, per-service Eureka and Redis users, Account topic, rollout | 21 file, +632 -152 | `feature/minh/s5-25-i01-infra` | `c8aefa0` | ✅ Khớp |
| 2 | [pps-discovery-service PR#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-discovery-service/pull/4) | S5-06: Discovery: evict a dead instance in seconds, self-preservation off | 14 file, +785 -15 | `feature/minh/i01-discovery` | `61ad72f` | ✅ Khớp |
| 3 | [pps-account-service PR#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-account-service/pull/4) | I01: Auth & Profile: Account Service (integration PR, starts with S5-09) | 81 file, +11898 -40 | `feature/minh/s5-09-security-lib` | `ff32a62` | ✅ Khớp |
| 4 | [pps-gateway-service PR#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-gateway-service/pull/5) | I01: Gateway: routes, token check, revocation, rate limit, partner key (S5-06, 07, 08, 10, 11) | 38 file, +2629 -38 | `feature/minh/i01-gateway` | `0e634b5` | ✅ Khớp |
| 5 | [pps-provider-client PR#8](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-client/pull/8) | I01: Client: Auth and Profile against the real Account Service | 83 file, +3111 -205 | `fix/minh/error-body-and-codes` | `d915fde` | ✅ Khớp |

## 3. Nhóm 2: chỉ merge sau khi xong cả hướng dẫn, tới bước 9

Bước 9 là S5-09, gắn security filter. Service chưa merge và deploy thì API cần đăng nhập của nó trả `401` qua Gateway mới.

| PR | Nội dung | Quy mô | Branch | Commit | Local |
|---|---|---|---|---|---|
| [pps-catalogue-service PR#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-catalogue-service/pull/5) | S5-09: Use the shared security filter (Catalogue) | 9 file, +133 -34 | `feature/minh/s5-09-security-lib` | `f16b2ef` | ✅ Khớp |
| [pps-booking-service PR#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-booking-service/pull/4) | S5-09: Use the shared security filter (Booking) | 9 file, +134 -34 | `feature/minh/s5-09-security-lib` | `aafa731` | ✅ Khớp |
| [pps-search-service PR#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-search-service/pull/4) | S5-09: Use the shared security filter (Search) | 9 file, +125 -34 | `feature/minh/s5-09-security-lib` | `d477e22` | ✅ Khớp |
| [pps-rating-service PR#5](https://github.com/RMIT-Squad-9-System-Architecture/pps-rating-service/pull/5) | S5-09: Use the shared security filter (Rating) | 9 file, +125 -34 | `feature/minh/s5-09-security-lib` | `a1ef2a7` | ✅ Khớp |
| [pps-event-notification-service PR#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-event-notification-service/pull/4) | S5-09: Use the shared security filter (Event Notification) | 8 file, +90 -33 | `feature/minh/s5-09-security-lib` | `1e0927d` | ✅ Khớp |
| [pps-pms-integration-service PR#4](https://github.com/RMIT-Squad-9-System-Architecture/pps-pms-integration-service/pull/4) | S5-09: Use the shared security filter (PMS Integration) | 9 file, +125 -34 | `feature/minh/s5-09-security-lib` | `a41279f` | ✅ Khớp |
| [pps-security-lib PR#2](https://github.com/RMIT-Squad-9-System-Architecture/pps-security-lib/pull/2) | docs: how a service reads the package (PACKAGES_TOKEN) | 1 file, +13 -3 | `docs/minh/readme-packages-token` | `94370dc` | ✅ Khớp |

### PR tài liệu (ngoài 12 PR code)

[pps-provider-portal-master PR#305](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/pull/305): trạng thái, triển khai, biến DevOps của I01, branch `feature/minh/i01-docs`. Merge PR này không deploy gì. Folder review này cũng đi cùng branch đó (Luong Chi Bach quyết định 2026-12-24); PIC vẫn không được viết vào đây (AGENTS §3m).

## 4. PR của Hải phải chờ

- Đừng merge `pps-deploy` PR#26 cho tới khi xong.
- Catalogue PR#4, Booking PR#5, Search PR#5 cũng chờ, vì cần biến database VN, TH của PR#26.

## 5. Trạng thái CI

Cả 12 PR đã gộp `main` mới và CI xanh trên runner mới (24/12, 10:42).

Kiểm lại trên GitHub 2026-12-24: cả 12 PR đang mở, không conflict, không thiếu commit nào của `main`, các check đã chạy đều pass. Job `publish` hiện `skipping` ở 10 PR có job này. Chưa PR nào có review; cả 12 đang chờ `lbibi1805-dot`.

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/01-auth-profile|PLAN-M2-08 I01]] (task, API, kiểm)
- [[sandbox/planning/plan-milestone-2/plan-m2-11-i01-auth-profile/06-rollout/00-index|Rollout]]
