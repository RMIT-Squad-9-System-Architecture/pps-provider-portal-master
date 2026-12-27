---
id: PLAN-M2-13
tags: [planning, milestone-2, domain, pps]
domain: I03
status: In Progress
created: 2026-12-21
updated: 2026-12-27
---
# 🎯 PLAN-M2-13 - I03 Phạm vi và truy vết

> [!abstract] TL;DR
> I03 gồm hai phần: màn Properties và Room detail chạy trên Catalogue, và Search trả kết quả cho CP qua Kafka.
> 11 task, trong đó S5-36 được trễ sang Sprint 6.

**Điều hướng:** ⬆ [[sandbox/planning/plan-milestone-2/plan-m2-13-i03-properties-search/00-index|PLAN-M2-13]]

## Chuỗi truy vết US → AC → task → API → màn → service

| US | Điều kiện chấp nhận (AC) | Task | API, topic | Màn | Service |
|---|---|---|---|---|---|
| M2-05.1 | Thành phố thuộc VN, TH; phát event chi nhánh | S5-28 [#273](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/273) | `GET`, `POST`, `PUT /branches`; `pp.catalogue.branch-changed` | Properties, tab Chi nhánh | Catalogue |
| M2-05.8 | REST qua Gateway với partner key, khớp contract | S5-28 [#273](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/273) | `GET /partner/locations/cities` (PP-API-01) | Không | Catalogue |
| M2-05.2 | Một listing là một loại phòng có số lượng; phát event | S5-29 [#274](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/274) | `POST /rooms`; `pp.catalogue.listing-changed` | Hộp thoại phòng mới | Catalogue |
| M2-05.3 | Trang danh sách và chi tiết; chỉ chủ phòng sửa được | S5-30 [#275](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/275) | `GET /rooms`, `GET`, `PUT /rooms/{id}` | Properties, Room detail | Catalogue |
| M2-05.6 | 4 tiện nghi cố định, không tag tự do | S5-31 [#276](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/276) | `PUT /rooms/{id}/amenities` | Room detail | Catalogue |
| M2-05.5 | WebP 1600 px và thumbnail 400 px trên R2 | S5-32 [#277](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/277) | `POST`, `DELETE /rooms/{id}/images` | Room detail | Catalogue |
| M2-05.4 | Chuyển bảng archive, giữ ID; chặn khi còn booking; báo Search, PMS | S5-33 [#278](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/278) | `POST /rooms/{id}/archive` | Room detail | Catalogue |
| M2-06.7 | Read model dựng từ snapshot Kafka | S5-34 [#279](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/279) | 4 topic `pp.*` | Không | Search |
| M2-06.1 | Tìm theo từ khóa, thành phố, loại | S5-35 [#280](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/280) | `rs.search.providers` | Không | Search |
| M2-06.2 | Tóm tắt, chi tiết provider | S5-36 [#281](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/281) 🟡 | `rs.search.providers` | Không | Search |
| M2-06.3 | Phòng còn trống kèm ảnh | S5-37 [#282](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/282) | `rs.search.rooms` | Không | Search |
| M2-13.1 | Dữ liệu mẫu cho mọi tính năng | S5-38 [#283](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/283) | Seed, `topics.txt` | Properties | Catalogue, `pps-deploy` |

## Ngoài phạm vi

- Gói giảm giá: I04 (S5-39, S5-40). Trường `discountPolicy` trong event có giá trị khi phòng có gói, `null` khi không có.
- Xóa chi nhánh: UI chưa có nút, không có task Sprint 5.
- Full-text search, cursor kết quả, cache đúng shard của Search: Sprint 6 (M2-06.4 → M2-06.6).

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/02-screen-domains/03-properties|PLAN-M2-08 I03]]
- [[sandbox/planning/plan-milestone-2/plan-m2-02-epic-user-story-breakdown/02-user-stories|PLAN-M2-02 User Stories]]
