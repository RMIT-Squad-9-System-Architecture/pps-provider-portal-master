---
tags: [meeting-minutes, pps, squad-meeting, data-model]
aliases: [Squad Meeting CP PP Data Model 2026-12-02, Squad 9 Data Model Alignment]
date: 2026-12-02
time: "14:00–14:45"
meeting-type: Squad meeting
channel: Microsoft Teams
milestone: Milestone-1
sprint: Sprint 2
facilitator: Tran Nhat Minh
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Squad Meeting CP + PP (chốt data model) - 2026-12-02

> [!abstract] Tóm tắt
> Họp giữa hai team trong Squad 9, Team 17 (Provider Portal) và Team 18 (Customer Portal), trên Microsoft Teams để align check lại squad data model sau khi CP PR #126 merge. Hai bên đối chiếu entity, quan hệ cross-team và tên stub: hai bản đã khớp nhau, chốt data model cho M1. Team PP cập nhật chương Data model của report theo bản đã chốt (S2-42).

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|🏃 Sprint 2]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/03-2026-12-02-daily-stand-up|Daily Stand-up #2 - 2026-12-02]] · Next → [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/05-2026-12-02-squad-meeting-squad-10|Squad Meeting với Squad 10 - 2026-12-02]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-12-02, 14:00–14:45 |
| Loại họp | Squad meeting (Team 17 PP và Team 18 CP, Squad 9) |
| Kênh | Microsoft Teams |
| Có mặt | **Team 17 (PP):** Luong Chi Bach (s4029308), Tran Nhat Minh (s3977767), Tran Dinh Hai (s4041605)<br>**Team 18 (CP):** đại diện Team 18 |
| Vắng (lý do) | Không |
| Chủ trì / Thư ký | Tran Nhat Minh (s3977767) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Align check squad data model giữa 2 team sau khi CP PR #126 merge
2. Chốt data model cho M1
3. Cập nhật report

## 3. Stand-up: Did / Do / Blocks

Không (squad meeting, không phải stand-up).

## 4. Nội dung thảo luận

1. Anh Minh mở đầu: theo Forum D06, squad data model của CP và PP phải giống hệt; bản gộp đã merge ở CP PR #126 (`cps-customer-portal-master`), phần PP là ERD v0.2.1 (PR #102).
2. Hai bên đối chiếu từng entity theo boundary microservice, các quan hệ cross-team (Forum D09: chỉ bắt buộc thể hiện rõ giữa entities) và tên stub đã đổi theo PQ-40.
3. Đối chiếu thêm hai giá trị `ADDED`, `REMOVED` của event favourite và điểm E6 (PQ-66: xóa dòng) trong bản merge.
4. Kết quả: hai bản khớp nhau, không còn điểm lệch giữa CP và PP.
5. Team PP cập nhật chương Data model của report bằng hình squad data model bản cuối; team CP dùng cùng bản này cho report của họ.

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Squad data model CP + PP đã khớp, chốt làm bản nộp M1 của cả hai team | Tran Nhat Minh | Đã chốt (Team 17 và Team 18) | [[assignment-requirements/forum-qna/discussion-06/00-index\|Forum D06]] |
| 2 | Report của PP cập nhật chương Data model theo bản đã chốt | Luong Chi Bach | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-04-m1-report/00-index\|PLAN-M1-04]] |

## 6. Action items

| # | Việc cần làm | Người phụ trách | Deadline | Effort | GitHub task |
|---|---|---|---|---|---|
| 1 | Cập nhật chương Data model của report theo squad data model đã chốt | Tran Nhat Minh | 2026-12-02 | 2 h | [#137](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/137) (S2-42) |

## 7. Blockers cần escalate

Không. CP không block PP về data model (Forum D06).

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04), cột Documentation - [#142](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/142)
- [x] Tạo/cập nhật GitHub task cho mọi action item (assignee, deadline, effort) - S2-42 (#137)
- [x] Ghi rationale vào `design-rationales/` nếu có quyết định kỹ thuật - không có quyết định kỹ thuật mới
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|Sprint 2 index]]

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-2-30-11-2026/00-index|Sprint 2 - Meeting Minutes]]
- [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
- [[assignment-requirements/forum-qna/discussion-06/00-index|Forum D06]]
- [[assignment-requirements/forum-qna/discussion-09/00-index|Forum Discussion 09]]
