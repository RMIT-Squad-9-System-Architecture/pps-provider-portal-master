---
tags: [meeting-minutes, pps, squad-meeting, pms]
aliases: [Squad Meeting Squad 10 2026-12-02, PMS Integration Squad 9 Squad 10]
date: 2026-12-02
time: "20:00–20:45"
meeting-type: Squad meeting
channel: Microsoft Teams
milestone: Milestone-1
sprint: Sprint 2
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Squad Meeting với Squad 10 (PMS integration) - 2026-12-02

> [!abstract] Tóm tắt
> Cuộc họp mở đầu giữa Squad 9 và Squad 10 trên Microsoft Teams để thống nhất tích hợp PMS dùng chung. Hai bên thống nhất: Squad 10 sửa hệ thống của mình theo bản PMS mà Squad 9 khởi tạo (PMS contract draft 0.1 trong `pms-master`), và hai squad dùng chung repo `pms-master`.

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|🏃 Sprint 2]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/04-2026-12-02-squad-meeting-data-model|Squad Meeting CP + PP (data model) - 2026-12-02]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-12-02, 20:00–20:45 |
| Loại họp | Squad meeting (liên squad: Squad 9 và Squad 10) |
| Kênh | Microsoft Teams |
| Có mặt | **Squad 9 - Team 17 (PP):** Luong Chi Bach (s4029308), Tran Nhat Minh (s3977767), Tran Dinh Hai (s4041605)<br>**Squad 9 - Team 18 (CP):** đại diện Team 18<br>**Squad 10:** đại diện Team 19 và Team 20 |
| Vắng (lý do) | Không |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Mở đầu cuộc họp giữa Squad 9 và Squad 10
2. Thống nhất PMS integration giữa hai squad
3. Repo dùng chung cho PMS

## 3. Stand-up: Did / Do / Blocks

Không (squad meeting, không phải stand-up).

## 4. Nội dung thảo luận

1. Mở đầu cuộc họp giữa hai bên Squad 9 và Squad 10: giới thiệu thành phần tham dự, mục đích là thống nhất PMS integration cho Milestone 1 (Forum D02: cả 4 team của 2 squad phải đóng góp và kết nối PMS).
2. Squad 9 (anh Hải) trình bày bản PMS đã khởi tạo trong `pms-master`: PMS contract draft 0.1, phần 2 ([`pms-master` PR #6](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/6)) và phần 3 Provider Portals ([`pms-master` PR #11](https://github.com/RMIT-Squad-9-System-Architecture/pms-master/pull/11)), đã merge 2026-12-02.
3. Hai bên thống nhất Squad 10 sửa hệ thống của mình theo bản PMS do Squad 9 khởi tạo, thay vì hai squad giữ hai bản thiết kế khác nhau.
4. Hai team share chung repo `pms-master`; thay đổi PMS đi qua PR trên repo này để cả hai squad cùng review.

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Squad 10 sửa hệ thống theo bản PMS Squad 9 khởi tạo (PMS contract draft 0.1) | Squad 9 | Đã chốt (Squad 9 và Squad 10) | [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale\|Rationale tích hợp 04 (D18)]] |
| 2 | Hai squad dùng chung repo `pms-master`; mọi thay đổi PMS đi qua PR trên repo này | Squad 9 | Đã chốt (Squad 9 và Squad 10) | [[assignment-requirements/forum-qna/discussion-02/00-index\|Forum D02]] |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | Cấp quyền cho Squad 10 trên repo `pms-master` | Tran Dinh Hai | 2026-12-02 | 0.5 h | [#40](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/40) (S2-11) |
| 2 | Squad 10 sửa hệ thống theo PMS contract draft 0.1 của Squad 9 | Squad 10 | 2026-12-04 | - | Board của Squad 10 |

## 7. Blockers cần escalate

Không.

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04), cột Documentation - [#141](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/141)
- [x] Tạo/cập nhật GitHub task cho mọi action item (assignee, deadline, effort) - S2-11 (#40)
- [x] Ghi rationale vào `design-rationales/` nếu có quyết định kỹ thuật - dùng Rationale tích hợp 04 (D18) đã có
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|Sprint 2 index]]

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|Sprint 2 - Meeting Minutes]]
- [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
- [[sandbox/handoffs/handoffs-milestone-1/ho-m1-12-d18-pms-shared-design/00-index|HO-M1-12 D18 PMS Shared Design]]
- [[design-rationales/integration-design-rationales/04-pms-shared-design-d18-rationale|Rationale tích hợp 04 (D18)]]
- [[assignment-requirements/forum-qna/discussion-02/00-index|Forum D02]]
