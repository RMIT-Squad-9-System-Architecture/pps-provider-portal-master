---
tags: [meeting-minutes, pps, sprint-planning, onboarding, devops]
aliases: [Sprint 5 Planning 2026-12-21, Sprint 5 Planning]
date: 2026-12-21
time: "Buổi tối"
meeting-type: Sprint Planning
channel: "Online"
milestone: Milestone-2
sprint: Sprint 5
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Sprint 5 Planning - 2026-12-21

> [!abstract] Tóm tắt
> PMS Integration (contract và rà soát thay đổi với các squad) đã xong. Bách hướng dẫn dev: clone repo, IntelliJ + Maven, kiểm build trước khi merge, `pps-deploy`, `repo-scripts`, đọc CI/CD, env pool và account pool, setup máy theo 07 Dev Onboarding. Giao Sprint 5 theo domain màn: anh Minh làm I01 Auth (hạn 23:59 23/12, PR sớm trước 23:59 22/12) và I07 PMS (12:00 27/12); anh Hải làm I03, I05, I06 (23:59 23/12) và I04 Discounts (12:00 26/12). Bách review mọi PR.

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-5-21-12-2026/00-index|🏃 Sprint 5]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-12-21, buổi tối |
| Loại họp | Sprint Planning (Sprint 5) kèm onboarding dev |
| Kênh | Online |
| Có mặt | 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s4041605) |
| Vắng (lý do) | Không |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Tình trạng PMS Integration
2. Onboarding dev: clone repo, IntelliJ + Maven, kiểm build, quy tắc code frontend
3. Giải thích `pps-deploy`
4. `repo-scripts` để checkout nhánh nhanh
5. Đọc CI/CD
6. Env pool và account pool
7. Setup máy theo 07 Dev Onboarding
8. Giao task Sprint 5

## 3. Stand-up: Did / Do / Blocks

| Người | Did | Do | Blocks |
|---|---|---|---|
| Luong Chi Bach | UI mock 9 màn; chia Sprint 5 theo domain màn (PLAN-M2-08) | Review mọi PR Sprint 5 | Không |
| Tran Nhat Minh | PMS Integration: contract v1.0, rà soát thay đổi với các squad | I01 Auth & Profile, rồi I07 PMS | Không |
| Tran Dinh Hai | Domain, CI/CD, mạng giữa 10 VM (Sprint 3, 4) | I03, I05, I06, rồi I04 | Cần security filter và `ProviderChanged` của anh Minh trước 22/12 |

## 4. Nội dung thảo luận

Ghi raw theo nội dung ghi nhận trong buổi họp:

```text
PMS hiện tại xong hết các contract hộ tôi --> xong rồi

____
1-Hướng dẫn clone từng repository
cho mọi người tải intelij IDEA rồi setup maven project/dependancies
khi làm việc. trước khi merge thì cần check build
mvn clean package
mvn clean install -DskipTests

Đối với frontend thì phải check npm run build (xem slint, check build,etc.)
Lưu ý khi code frontend hạn chế không được as any, type phải rõ ràng, phải clean.

2- giải thích nguyên lý của pps-deploy, vẫn chưa hiểu lắm.

2-Hướng dẫn cách cách dùng repo-scripts để checkout branch nhanh, dễ dàng hơn.

3- hướng đẫn cách đọc ci/cd khi làm việc
ci: lên đọc trên github actions.
về cd thì chỉ cần lên datadog kiểm tra health của nó sau khi merge code là được

4- hướng dẫn về env pool và account pool
(nếu có changes gì thì phải thay đổi trên đó để mọi người cùng sử dụng, cùng biết)

5- setup máy theo 07-dev-onboarding
- secrets
- cách đọc datadog logs
- setup database pgadmin to view
- cicd workflow

6- Assign tasks
D01- Auth (anh Minh - 23h59 Thứ 4) cho em một PR sớm trước 24h để review
D03 + D06 + D05 - Properties and Search (anh Hải - Thứ 4 23h59)
D04 Discounts (anh Hải) (Deadline: 12h trưa T7)
D07 PMS (anh Minh) (Deadline: 12h trưa Chủ Nhật)
```

> [!note] Bổ sung sau họp (người dùng xác nhận 2026-12-21)
> - Mã domain đổi `D0x` → `I0x` để không trùng mã design D01 → D20 của PLAN-M1-02.
> - Ngày quy đổi: Thứ 4 = 23/12/2026, Thứ 7 = 26/12/2026, Chủ nhật = 27/12/2026. "PR sớm trước 24h" = PR I01 gửi trước 23:59 22/12.
> - Bách review mọi PR. I02 Tổng quan và việc chung (S5-01 → S5-05) là việc phi chức năng, chưa giao và chưa log board.
> - Board: đóng 15 issue đã xong, chuyển US Sprint 5 sang Sprint 5 theo PIC domain, US còn lại sang Sprint 6.

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | PMS Integration xong: contract v1.0 và rà soát thay đổi với các squad; đóng [#236](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/236), [#238](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/238) | Tran Nhat Minh | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index\|D18]] |
| 2 | Trước khi merge: backend chạy `mvn clean package` và `mvn clean install -DskipTests`; frontend chạy `npm run build` (lint, kiểm type) | Luong Chi Bach | Đã chốt | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow\|Onboarding 04 CI/CD]] |
| 3 | Code frontend: không dùng `as any`, type rõ ràng, code sạch | Luong Chi Bach | Đã chốt | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/05-rules-and-faq\|Onboarding 05 Quy tắc]] |
| 4 | CI đọc trên GitHub Actions; CD: sau khi merge kiểm health service trên Datadog | Luong Chi Bach | Đã chốt | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/04-cicd-workflow\|Onboarding 04 CI/CD]] |
| 5 | Thay đổi env pool hoặc account pool phải ghi lên đó để mọi người cùng dùng, cùng biết | Luong Chi Bach | Đã chốt | - |
| 6 | Mọi dev setup máy theo 07 Dev Onboarding: secrets, đọc log Datadog, pgAdmin qua tunnel DB, CI/CD workflow | Luong Chi Bach | Đã chốt | [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index\|07 Dev Onboarding]] |
| 7 | Sprint 5 chia theo domain màn (PLAN-M2-08), mỗi domain gồm cả backend ẩn; Bách review mọi PR | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index\|PLAN-M2-08]] |
| 8 | Sprint 5 chạy 21/12 → 29/12/2026 (đóng PQ-901) | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/06-pending-questions/02-closed-history\|PLAN-M2-08 Closed History]] |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | I01 Auth & Profile: Discovery, Gateway, security filter, rate limit, partner key, Account, Kafka ACL | Tran Nhat Minh | 2026-12-23, 23:59 (PR sớm 2026-12-22, 23:59) | 58.5 h | [#253](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/253) → [#272](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/272) (S5-06 → S5-25) |
| 2 | I03 Properties & Search | Tran Dinh Hai | 2026-12-23, 23:59 | 38 h | [#273](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/273) → [#283](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/283) (S5-28 → S5-38) |
| 3 | I05 Bookings | Tran Dinh Hai | 2026-12-23, 23:59 | 20 h | [#286](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/286) → [#291](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/291) (S5-41 → S5-46) |
| 4 | I06 Ratings & Event | Tran Dinh Hai | 2026-12-23, 23:59 | 17 h | [#292](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/292) → [#298](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/298) (S5-47 → S5-53) |
| 5 | I04 Discounts | Tran Dinh Hai | 2026-12-26, 12:00 | 6 h | [#284](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/284), [#285](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/285) (S5-39, S5-40) |
| 6 | I07 PMS | Tran Nhat Minh | 2026-12-27, 12:00 | 11.5 h | [#299](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/299) → [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302) (S5-54 → S5-57) |
| 7 | Setup máy theo 07 Dev Onboarding | Tran Nhat Minh, Tran Dinh Hai | 2026-12-22 | 1 h mỗi người | Không tạo issue (onboarding) |

## 7. Blockers cần escalate

- Anh Hải cần security filter ([#256](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/256)) và `ProviderChanged` ([#269](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/269)) của anh Minh trong 22/12.
- Anh Minh cần event chi nhánh, listing ([#273](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/273), [#274](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/274)) của anh Hải trong 22/12 cho replica PMS.
- Tải nặng: anh Minh 58.5 h, anh Hải 75 h cùng hạn 23/12; task 🟡 được trễ sang Sprint 6.

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04) - [#303](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/303) (cột Documentation)
- [x] Tạo GitHub task cho mọi action item (assignee, deadline, effort, reviewer): 50 issue [#253](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/253) → [#302](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/302), là sub-issue của US
- [x] Dọn board: đóng 15 issue đã xong (#147, #155, #176, #177, #216 → #219, #228, #233, #234, #236, #238, #246, #250); US Sprint 5 gán PIC domain; 11 US hoãn sang Sprint 6
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-5-21-12-2026/00-index|Sprint 5 index]] và [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes index]]

## 🔗 Liên kết kiến thức
- [[sandbox/planning/plan-milestone-2/plan-m2-08-sprint-5-task-breakdown/00-index|PLAN-M2-08 Sprint 5 Task Breakdown]]
- [[sandbox/handoffs/handoffs-milestone-2/ho-m2-07-infra-rollout/07-dev-onboarding/00-index|HO-M2-07 Dev Onboarding]]
- [[pps-provider-portal-master/meeting-minutes/sprint-3-07-12-2026/00-index|Sprint 3 - Meeting Minutes]]
