---
tags:
  - meeting-minutes
  - pps
  - stand-up
aliases:
  - Daily Stand-up 2026-11-24
  - Sprint 1 Stand-up 1
date: 2026-11-24
time: 22:00-00:00
meeting-type: Stand-up
channel: Microsoft Teams
milestone: Milestone-1
sprint: Sprint 1
facilitator: Luong Chi Bach
note-taker: Luong Chi Bach
github-board-uploaded: true
---
# 📝 Daily Stand-up - 2026-11-24

> [!abstract] Tóm tắt
> Stand-up đầu tiên của Sprint 1: anh Minh chia sẻ deploy strategy cho Milestone 2 (cách đăng ký GCP), hướng dẫn anh em làm việc với branch master, và chốt quan điểm PP tự chủ động design PMS rồi handoff cho các team khác. Bách đã design xong tới D04; các design D05 → D18 (trừ D16) được chia thành 3 batch cho Minh và Hải với deadline 25/11, 26/11, 27/11; Hải clear pending questions 01 → 04 trước 9h sáng 25/11.

**Điều hướng:** [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|🏃 Sprint 1]] · [[pps-provider-portal-master/meeting-minutes/00-index|🏠 Meeting Minutes]] · ← Prev [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/01-2026-11-22-sprint-planning|Sprint Planning - 2026-11-22]]

## 1. Thông tin cuộc họp

| Hạng mục | Nội dung |
|---|---|
| Ngày / giờ | 2026-11-24, 22:00-00:00 |
| Loại họp | Stand-up (daily meeting, Sprint 1) |
| Kênh | Microsoft Teams - PPS Channel |
| Record | [Bản ghi buổi họp (SharePoint)](https://rmiteduau.sharepoint.com/:v:/s/8-Knights-Squad-SA-PPS-Product-Portal/IQBq7ZjJ8kKrQZdZEvs4oR81AfHc7L60QrbR1Zqe3EDQXR8?e=CkXn70) |
| Có mặt | 1. Luong Chi Bach (s4029308)<br>2. Tran Nhat Minh (s3977767)<br>3. Tran Dinh Hai (s4041605) |
| Vắng (lý do) | Không |
| Chủ trì / Thư ký | Luong Chi Bach (s4029308) / Luong Chi Bach (s4029308) |

## 2. Agenda

1. Anh Minh sharing về deploy strategy (cho Milestone 2, cách đăng ký GCP)
2. Hướng dẫn tutorial anh em làm việc với branch master
3. Quan điểm design PMS
4. Hiện trạng design và chia design task
5. Biên bản họp + record, pending questions

## 3. Stand-up: Did / Do / Blocks

Ghi theo nội dung ghi nhận trong buổi họp; ô chưa có nội dung báo cáo để `[CẦN ĐIỀN]`.

| Thành viên | Did (đã làm) | Do (sẽ làm) | Blocks (vướng mắc) | GitHub task |
|---|---|---|---|---|
| Luong Chi Bach | Design hết D04 | Đẩy meeting minutes + record cho anh Hải anh Minh; check prompt implement design task của Minh, Hải trước khi chạy | Không | [#13](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/13) (S1-09) |
| Tran Nhat Minh | Sharing về deploy strategy (cho Milestone 2, cách đăng ký GCP) | Batch 1: D05, D06 · Batch 2: D08, D10, D11, D14 · Batch 3: D17 | Không | [#75](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/75), [#76](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/76), [#77](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/77) |
| Tran Dinh Hai | [CẦN ĐIỀN] | Clear pending questions tồn đọng (01, 02, 03, 04) · Batch 1: D07, D09, D12, D13 · Batch 2: D15 · Batch 3: D18 | Không | [#78](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/78), [#79](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/79), [#80](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/80), [#81](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/81) |

## 4. Nội dung thảo luận

Ghi raw theo nội dung ghi nhận trong buổi họp:

**Nội dung họp**

1. Anh Minh sharing về deploy strategy. Z (cho milestone 2, cách đăng ký GCP)
2. Hướng dẫn tutorial anh em làm việc với branch master.

Quan điểm design PMS: Mình tự quyết → Tại vì mấy nhóm khác phải follow. Chủ động trong việc design PMS sau này handoff cho các team khác sau.

**Todo**

2. Hiện trạng: Em Bách design hết D04.

Chia design task:

- **Neko Tran (Tran Nhat Minh):**
  - Batch 1: D05, D06 (Deadline: 9h tối mai) (trong quá trình có câu hỏi gì cần thầy thì phải log luôn ngay cho em, urgent quá thì ping luôn qua Teams cho thầy)
  - Batch 2: D08, D09, D10, D11, D14 (10h tối thứ 5)
  - Batch 3: D17 (10h tối thứ 6)
- **Hai Dinh Tran (Tran Dinh Hai):**
  - Batch 1: D07, D09, D12, D13 (Deadline: 9h tối mai)
  - Batch 2: D15 (Deadline: 9h tối thứ 5)
  - Batch 3: D18 (9h tối thứ 6)

Lưu ý: khi làm task design thì check out branch theo format `feature/<tên>/d01-d02 <mã-task-design>`. Nếu có discussion hay requirement mới thì push luôn vào main xong rebase vào branch đang làm.

Trước khi prompt implement design của design task thì check với Bách trước xem prompt có vấn đề gì không để tiết kiệm thời gian.

3. Bách đẩy meeting minutes + record cho anh Hải anh Minh.
4. A Hải clear pending questions tồn đọng của em. Pending question PP team a Hải tự quyết → push main xong các branch đang làm design task rebase về. (Chỉ cần quan tâm 01, 02, 03, 04) (trước 9h sáng mai) (ping luôn qua Teams cho thầy bảo thầy trả lời cái discussion em đang vội)

NOTE: Trong quá trình làm việc mà log thêm 03-pending question thì tự đi clear xong update lên.

## 5. Quyết định

| # | Quyết định | Người đề xuất | Trạng thái | Rationale liên quan |
|---|---|---|---|---|
| 1 | Design PMS: team PP tự quyết, chủ động design PMS vì các nhóm khác phải follow; sau này handoff cho các team khác | N/A | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/d18-pms-shared-design/00-index\|D18 PMS shared design]] (rationale chưa ghi) |
| 2 | Chia design D05 → D18 thành 3 batch cho Minh và Hải (chi tiết §4, §6) | N/A | Đã chốt (D09 → Hải, xem §9) | - |
| 3 | Branch design task theo format `feature/<tên>/d01-d02 <mã-task-design>`; discussion/requirement mới push vào main rồi rebase vào branch đang làm | N/A | Đã chốt | - |
| 4 | Trước khi prompt implement design, check prompt với Bách | N/A | Đã chốt | - |
| 5 | Pending question của PP team: anh Hải tự quyết, push main, các branch design rebase về; câu hỏi `03-pending-questions` phát sinh thêm thì người làm tự clear và update | N/A | Đã chốt | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index\|PLAN-M1-02 Pending Questions]] |
| 6 | Câu hỏi cần thầy: log ngay cho Bách; urgent thì ping thầy qua Teams | N/A | Đã chốt | - |

## 6. Action items

| #   | Việc cần làm                                                                                                               | Người phụ trách | Deadline                                | Effort     | GitHub task                                                                                               |
| --- | -------------------------------------------------------------------------------------------------------------------------- | --------------- | --------------------------------------- | ---------- | --------------------------------------------------------------------------------------------------------- |
| 1   | Design Batch 1: D05, D06                                                                                                   | Tran Nhat Minh  | 2026-11-25, 21:00                       | [CẦN ĐIỀN] | [#75](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/75) (S1-26) |
| 2   | Design Batch 2: D08, D10, D11, D14                                                                                         | Tran Nhat Minh  | 2026-11-26, 22:00                       | [CẦN ĐIỀN] | [#76](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/76) (S1-27) |
| 3   | Design Batch 3: D17                                                                                                        | Tran Nhat Minh  | 2026-11-27, 22:00                       | [CẦN ĐIỀN] | [#77](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/77) (S1-28) |
| 4   | Design Batch 1: D07, D09, D12, D13                                                                                         | Tran Dinh Hai   | 2026-11-25, 21:00                       | [CẦN ĐIỀN] | [#78](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/78) (S1-29) |
| 5   | Design Batch 2: D15                                                                                                        | Tran Dinh Hai   | 2026-11-26, 21:00                       | [CẦN ĐIỀN] | [#79](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/79) (S1-30) |
| 6   | Design Batch 3: D18                                                                                                        | Tran Dinh Hai   | 2026-11-27, 21:00                       | [CẦN ĐIỀN] | [#80](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/80) (S1-31) |
| 7   | Clear pending questions tồn đọng (01, 02, 03, 04), PP team tự quyết, push main; ping thầy qua Teams về discussion đang chờ | Tran Dinh Hai   | 2026-11-25, 09:00                       | [CẦN ĐIỀN] | [#81](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/81) (S1-32) |
| 8   | Đẩy meeting minutes + record cho anh Hải, anh Minh                                                                         | Luong Chi Bach  | 2026-11-25, 01:00                       | 1 h        | [#13](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/13) (S1-09) |
| 9   | Check prompt implement design của từng design task trước khi chạy                                                          | Luong Chi Bach  | Trước khi Minh/Hải implement từng batch | [CẦN ĐIỀN] | Reviewer của S1-26 → S1-31                                                                                |

Danh sách issue đầy đủ ghi tại [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog#6. Issue trên GitHub Project|Sprint 1 Backlog §6]].

## 7. Blockers cần escalate

- Discussion đang chờ thầy trả lời (ping thầy qua Teams - action item #7).

## 8. Hậu kiểm

- [x] Upload biên bản lên GitHub Project Board trong vòng 24 giờ (TW-S04), cột Documentation - [#82](https://github.com/RMIT-Squad-9-System-Architecture/pps-provider-portal-master/issues/82)
- [x] Tạo/cập nhật GitHub task cho mọi action item (assignee, deadline, effort) - S1-26 → S1-32, cập nhật S1-09
- [ ] Ghi rationale vào `design-rationales/` cho quyết định #1 (PP tự design PMS rồi handoff) - làm cùng D18
- [x] Thêm biên bản vào [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|Sprint 1 index]]
- [x] Đẩy record buổi họp cho anh Hải, anh Minh - link ở §1 và issue #82

## 9. Cập nhật sau họp (2026-11-24)

Phần này ghi bổ sung sau buổi họp, không sửa nội dung raw ở các mục trên.

| Mục | Cập nhật | Nguồn |
|---|---|---|
| D09 | Nội dung raw có D09 ở cả Batch 2 của Minh và Batch 1 của Hải → chốt **Hải làm D09** (cùng D12, D13 phụ thuộc D09); bỏ D09 khỏi Batch 2 của Minh | Người dùng xác nhận 2026-11-24 |
| D16 | Squad system design + data model (CP + PP) chưa được giao trong buổi họp; giữ task S2-04 như plan | [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog\|Sprint 1 Backlog]] |
| Issue sơ đồ cũ | Design task D-NN là issue mới (walkthrough trong PLAN-M1-02); issue vẽ sơ đồ chính thức (S1-20, S1-21, S2-05 → S2-08, S2-12, S2-13) giữ nguyên owner/hạn | Người dùng xác nhận 2026-11-24 |
| Stand-up 1 | Stand-up 1 dự kiến 25/11 (S1-09) diễn ra sớm hơn vào 24/11; thư ký là Bách | Biên bản này |
| Deadline batch | Batch 2, Batch 3 của Minh và Batch 2 của Hải lùi về 00:00 29/11 (cập nhật 2026-11-28) | [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/04-2026-11-28-team-meeting\|Team Meeting 2026-11-28]] |
| Sprint của design | Mọi design D01 → D18 của PLAN-M1-02 thuộc Sprint 1; các issue sơ đồ S2-04 → S2-13c chuyển sang Sprint 1 trên board (cập nhật 2026-11-30) | [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/01-overview#3. Danh sách design\|PLAN-M1-02 §3]] |

## 🔗 Liên kết kiến thức
- [[pps-provider-portal-master/meeting-minutes/sprint-1-22-11-2026/00-index|Sprint 1 - Meeting Minutes]]
- [[pps-provider-portal-master/meeting-minutes/00-index|Meeting Minutes]]
- [[communications-chanel/01-communication-channels|Communication Channels]]
- [[sandbox/planning/plan-milestone-1/plan-m1-01-sprint-1-2-task-breakdown/02-sprint-1-backlog|PLAN-M1-01 Sprint 1 Backlog]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/00-index|PLAN-M1-02 System Design Walkthrough]]
- [[sandbox/planning/plan-milestone-1/plan-m1-02-system-design-walkthrough/03-pending-questions/00-index|PLAN-M1-02 Pending Questions]]
